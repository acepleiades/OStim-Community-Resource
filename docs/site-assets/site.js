"use strict";

const byId = id => document.getElementById(id);
const mod = byId("mod");

function checkMod() {
  const selected = mod.options[mod.selectedIndex].text;
  let title = "ESP required";
  let text = selected + " needs OStimCommunityResource.esp. Keep the file enabled in your mod manager.";
  if (["oare", "oa3pp"].includes(mod.value)) {
    title = "ESP optional";
    text = mod.value.toUpperCase() + " uses OCR’s shared files. You can disable the ESP if no other mod in your load order needs it.";
  } else if (mod.value === "neet") {
    text = "NEET Moan uses the plugin’s voice conditions to select sounds such as audible breathing. Keep the ESP enabled.";
  } else if (mod.value === "unknown") {
    title = "Check the mod’s requirements";
    text = "Leave the ESP enabled while you check the mod page and your mod manager’s list of required masters.";
  }
  byId("verdict-label").textContent = title;
  byId("verdict-text").textContent = text;
}
mod.addEventListener("change", checkMod);
checkMod();

function selectButton(group, selected) {
  group.forEach(button => button.setAttribute("aria-pressed", String(button === selected)));
}

const locations = document.querySelectorAll("[data-place]");
locations.forEach(button => button.addEventListener("click", () => {
  const camp = button.dataset.place === "camp";
  selectButton(locations, button);
  byId("location").classList.toggle("camp", camp);
  byId("location-image").alt = camp
    ? "Creation Kit view of two tents, a campfire and idle markers in the pine forest"
    : "A firelit inn room with a double bed and wooden furnishings";
  byId("location-description").textContent = camp
    ? "The pine forest campsite in the Creation Kit. The colored markers show where characters can sit or spend time together."
    : "Gameplay mods can take a couple to a private room at the inn.";
}));

const roles = document.querySelectorAll("[data-role]");
const interaction = byId("interaction");
const copy = byId("copy");
const call = byId("call");
let initiator = "player";
let timeout;
function clearStatus() {
  clearTimeout(timeout);
  copy.querySelector("span").textContent = "Copy";
  byId("copy-status").textContent = "";
}

function updateCall() {
  const playerOnly = interaction.value.startsWith("StandingConversation");
  const active = playerOnly ? "player" : initiator;
  roles.forEach(button => {
    button.disabled = playerOnly && button.dataset.role === "npc";
    button.setAttribute("aria-pressed", String(button.dataset.role === active));
  });
  byId("role-hint").hidden = !playerOnly;
  call.textContent = "Romance." + interaction.value + (active === "npc" ? "NPC" : "") + "(akSpeaker)";
  clearStatus();
}
roles.forEach(button => button.addEventListener("click", () => {
  initiator = button.dataset.role;
  updateCall();
}));
interaction.addEventListener("change", updateCall);
updateCall();

copy.addEventListener("click", async () => {
  clearStatus();
  const code = call.textContent;
  try {
    await navigator.clipboard.writeText(code);
    if (call.textContent !== code) return;
    copy.querySelector("span").textContent = "Copied";
    byId("copy-status").textContent = "Copied to the clipboard.";
    timeout = setTimeout(clearStatus, 2200);
  } catch {
    const range = document.createRange();
    range.selectNodeContents(call);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    byId("copy-status").textContent = "Code selected. Use your device’s Copy command.";
  }
});

function revealNotes() {
  if (location.hash === "#changes") byId("changes").open = true;
}
window.addEventListener("hashchange", revealNotes);
document.querySelector('a[href="#changes"]').addEventListener("click", () => { byId("changes").open = true; });
revealNotes();
