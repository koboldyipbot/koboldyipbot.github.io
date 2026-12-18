// based on localStorage engine

class StorageEngine {
  async getItem(username) {
    let urlParams = new URLSearchParams();
    urlParams.append('username', username);
    let url = `${window.location.origin}/api/tf_machine?${urlParams.toString()}`;

    let resp = await fetch(url, {method: 'GET'});
    return await resp.text();
  }

  async setItem(username, code) {
    let urlParams = new URLSearchParams();
    urlParams.append('username', username);
    let url = `${window.location.origin}/api/tf_machine?${urlParams.toString()}`;

    let resp = await fetch(
      url, {
        method: 'POST',
        headers: {
          'Content-Type': 'text/plain'
        },
        body: code
      }
    );
  }
}

let storage = new StorageEngine();


function getStorage() {
  return storage;
}

export function saveCode(username, code) {
  getStorage().setItem(username, code);
}

export function loadCode(username) {
  return getStorage().getItem(username);
}