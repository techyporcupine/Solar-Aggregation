// if you plan to use this, change anythign with "TODO:"
// set this up in appsscript to run every 10 mins (5 mins should also work, just don't get ratelimited...)

function triggerHartzlerAction() {
  const url = "https://api.github.com/repos/techyporcupine/Solar-Aggregation/actions/workflows/hartzler-script.yml/dispatches"; // TODO:UPDATE
  const token = "TODO:UPDATE"; // fine-grained PAT with write access to Actions

  const options = {
    method: "post",
    headers: {
      "Accept": "application/vnd.github+json",
      "Authorization": "Bearer " + token,
    },
    contentType: "application/json",
    payload: JSON.stringify({ ref: "main" }),
    muteHttpExceptions: true
  };

  const response = UrlFetchApp.fetch(url, options);
  Logger.log("GitHub API status: " + response.getResponseCode());

  Utilities.sleep(60000);
  slideUpdate();
}


function slideUpdate() {
  let presentation = SlidesApp.openById('TODO:UPDATE');
  const slide = presentation.getSlides()[0]; // get slide 0
  const images = slide.getImages(); // image array

  Logger.log("Images found: " + images.length);
  const newImageURL = 'https://raw.githubusercontent.com/techyporcupine/Solar-Aggregation/refs/heads/main/solar_plot.png' // TODO: image to replace with
  images.forEach(image => {
    // see which image has "REPLACE" in alt text title
    if (image.getTitle() === 'REPLACE') {
      image.replace(newImageURL, true); // replace image, and crop it (the true does that)
      image.setTitle('REPLACE')
    }
  });
}
