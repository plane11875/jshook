(() => {
  window.__aiHooks = window.__aiHooks || {};
  window.__aiHookMetadata = window.__aiHookMetadata || {};
  const hookId = 'fetch-hook';
  if (window.__fetch_hook_installed__) return;
  window.__fetch_hook_installed__ = true;
  const originalFetch = window.fetch;
  if (typeof originalFetch !== 'function') return;
  window.__aiHooks[hookId] = window.__aiHooks[hookId] || [];
  window.__aiHookMetadata[hookId] = { installedAt: Date.now(), type: 'api', target: 'fetch' };
  window.fetch = async function (...args) {
    const ts = Date.now();
    const start = performance.now();
    const req = args[0];
    const init = args[1] || {};
    const rec = {
      timestamp: ts,
      url: typeof req === 'string' ? req : (req && req.url) || null,
      method: (init.method || (req && req.method) || 'GET').toUpperCase(),
      headers: init.headers || null,
      stack: new Error().stack,
    };
    try {
      const res = await originalFetch.apply(this, args);
      rec.ok = res.ok; rec.status = res.status;
      rec.elapsedMs = Number((performance.now() - start).toFixed(2));
      window.__aiHooks[hookId].push(rec);
      return res;
    } catch (e) {
      rec.error = String(e && e.message ? e.message : e);
      rec.elapsedMs = Number((performance.now() - start).toFixed(2));
      window.__aiHooks[hookId].push(rec);
      throw e;
    }
  };
})();
