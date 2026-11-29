const SHELL_CACHE = 'baolong-shell-v20261129v24';
const MEDIA_CACHE = 'baolong-media-v1';
const CORE_SHELL = [
  './',
  './index.html',
  './manifest.webmanifest',
  './style.css?v=20261129v24',
  './data.js?v=20261129v24',
  './speech.js?v=20261129v24',
  './math.js?v=20261129v24',
  './ethics.js?v=20261129v24',
  './english.js?v=20261129v24',
  './japanese.js?v=20261129v24',
  './science_life.js?v=20261129v24',
  './arts_pe.js?v=20261129v24',
  './arcade.js?v=20261129v24',
  './dragons.js?v=20261129v24',
  './dino_dragon_games.js?v=20261129v24',
  './story_scenes.js?v=20261129v24',
  './learning_plus.js?v=20261129v24',
  './living_media.js?v=20261129v24',
  './app.js?v=20261129v24',
  './images/icons/icon-192.png',
  './images/icons/icon-512.png',
  './images/ethics/sit_shinkansen.svg',
  './images/ethics/sit_spill_water.svg',
  './images/ethics/sit_help_friend.svg',
  './images/ethics/sit_stranger_gate.svg',
  './images/stories/vn_story_7.svg',
  './images/stories/vn_story_8.svg',
  './images/stories/vn_story_9.svg',
  './images/stories/vn_story_10.svg',
  './images/stories/vn_story_11.svg',
  './images/stories/vn_story_12.svg'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(SHELL_CACHE)
      .then((cache) => cache.addAll(CORE_SHELL))
      .then(() => self.skipWaiting())
      .catch(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys
          .filter((k) => k !== SHELL_CACHE && k !== MEDIA_CACHE)
          .map((k) => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

async function handleMediaRangeRequest(req, cacheKeyUrl) {
  const mediaCache = await caches.open(MEDIA_CACHE);
  let fullRes = await mediaCache.match(cacheKeyUrl, { ignoreSearch: true });
  if (!fullRes) {
    fullRes = await caches.match(cacheKeyUrl, { ignoreSearch: true });
  }
  if (!fullRes) {
    const netRes = await fetch(cacheKeyUrl, { method: 'GET', credentials: 'same-origin' });
    if (netRes && netRes.ok) {
      await mediaCache.put(cacheKeyUrl, netRes.clone()).catch(() => {});
    }
    fullRes = netRes;
  }
  if (!fullRes || !fullRes.ok) return fullRes || Response.error();

  const rangeHeader = req.headers.get('range');
  if (!rangeHeader) return fullRes;

  const buf = await fullRes.arrayBuffer();
  const total = buf.byteLength;
  const m = /bytes=(\d*)-(\d*)/.exec(rangeHeader);
  if (!m) {
    return new Response(buf, {
      status: 200,
      headers: {
        'Content-Type': fullRes.headers.get('Content-Type') || 'audio/mpeg',
        'Accept-Ranges': 'bytes',
        'Content-Length': String(total)
      }
    });
  }
  let start = m[1] === '' ? Math.max(0, total - Number(m[2] || 0)) : Number(m[1]);
  let end = m[2] === '' ? total - 1 : Math.min(total - 1, Number(m[2]));
  if (!Number.isFinite(start) || !Number.isFinite(end) || start > end || start >= total) {
    return new Response(null, {
      status: 416,
      headers: { 'Content-Range': `bytes */${total}` }
    });
  }
  const sliced = buf.slice(start, end + 1);
  return new Response(sliced, {
    status: 206,
    statusText: 'Partial Content',
    headers: {
      'Content-Type': fullRes.headers.get('Content-Type') || (cacheKeyUrl.endsWith('.mp3') ? 'audio/mpeg' : 'application/octet-stream'),
      'Content-Range': `bytes ${start}-${end}/${total}`,
      'Content-Length': String(sliced.byteLength),
      'Accept-Ranges': 'bytes'
    }
  });
}

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  const isMedia = url.pathname.includes('/audio/') || url.pathname.includes('/images/');
  if (isMedia) {
    if (req.headers.get('range')) {
      event.respondWith(
        handleMediaRangeRequest(req, url.href).catch(() => Response.error())
      );
      return;
    }
    event.respondWith(
      caches.open(MEDIA_CACHE).then(async (mediaCache) => {
        const cached = await mediaCache.match(req, { ignoreSearch: true }) || await caches.match(req, { ignoreSearch: true });
        if (cached) return cached;
        return fetch(req).then((res) => {
          if (res && res.ok) {
            mediaCache.put(req, res.clone()).catch(() => {});
          }
          return res;
        }).catch(() => Response.error());
      })
    );
    return;
  }

  if (req.headers.get('range')) return;

  event.respondWith(
    fetch(req).then((res) => {
      if (res && res.ok) {
        const copy = res.clone();
        caches.open(SHELL_CACHE).then((c) => c.put(req, copy)).catch(() => {});
      }
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }))
  );
});
