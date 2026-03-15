const API_ROOT = location.hostname === "localhost" ? "http://localhost:8000" : location.origin;

document.getElementById("api-root").textContent = API_ROOT;

function prettyPrint(obj) {
  try {
    return JSON.stringify(obj, null, 2);
  } catch {
    return String(obj);
  }
}

function bindForm(formId, handler) {
  const form = document.getElementById(formId);
  const output = document.getElementById(`${formId.replace(/-form$/, "-output")}`);

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    output.textContent = "...loading";

    try {
      const data = handler(new FormData(form));
      const response = await fetch(data.url, data.options);
      const result = await response.json();

      output.textContent = response.ok
        ? prettyPrint(result)
        : `Error ${response.status}: ${result.detail ?? JSON.stringify(result)}`;
    } catch (err) {
      output.textContent = `Request failed: ${err.message}`;
    }
  });
}

bindForm("create-profile-form", (formData) => {
  const body = {
    id: formData.get("id"),
    name: formData.get("name"),
    university: formData.get("university"),
    bio: formData.get("bio"),
    interests: formData
      .get("interests")
      .split(",")
      .map((i) => i.trim())
      .filter(Boolean),
    vibe_tag: formData.get("vibe_tag"),
    profile_photo_url: formData.get("profile_photo_url"),
  };

  return {
    url: `${API_ROOT}/profiles`,
    options: {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    },
  };
});

bindForm("discover-form", (formData) => {
  const university = encodeURIComponent(formData.get("university"));
  return { url: `${API_ROOT}/discover/${university}`, options: { method: "GET" } };
});

bindForm("linkup-form", (formData) => {
  const body = {
    sender_id: formData.get("sender_id"),
    receiver_id: formData.get("receiver_id"),
    suggested_location: formData.get("suggested_location"),
    suggested_time: formData.get("suggested_time"),
  };

  return {
    url: `${API_ROOT}/requests/linkup`,
    options: {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    },
  };
});

bindForm("requests-form", (formData) => {
  const userId = encodeURIComponent(formData.get("user_id"));
  return { url: `${API_ROOT}/requests/user/${userId}`, options: { method: "GET" } };
});
