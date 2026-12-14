const imageNames = [
  'IMG_8935.JPG',
  'IMG_8941.JPG',
  'IMG_8949.JPG',
  'IMG_8950.JPG',
  'IMG_8952.JPG',
  'IMG_8953.JPG',
  'IMG_8955.JPG',
  'IMG_8957.JPG',
  'IMG_8963.JPG',
  'IMG_8966.JPG',
  'IMG_8968.JPG',
  'IMG_8972.JPG',
  'IMG_9009.JPG',
  'IMG_9011.JPG'
];
const selectionStorageKey = 'selectedImages_v3';
const musicTracks = [1, 3, 5, 7, 9];
const images = imageNames.map((name, index) => ({
  name,
  path: `img/Select/${name}`,
  number: index + 1,
  music: `music/track${musicTracks[index % musicTracks.length]}.mp3`
}));
