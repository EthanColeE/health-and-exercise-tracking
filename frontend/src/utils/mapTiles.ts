// Basemap tiles shared by every map in the app.
// Esri's Canvas basemaps are free, need no API key, and allow CORS (RouteThumb draws them to a canvas).
// Note Esri's URL order is {z}/{y}/{x}.

const ESRI_CANVAS = "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas";

export const DARK_TILE_URL = `${ESRI_CANVAS}/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}`;
export const LIGHT_TILE_URL = `${ESRI_CANVAS}/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}`;

// Highest zoom the Canvas basemaps serve; Leaflet upscales beyond this.
export const TILE_MAX_NATIVE_ZOOM = 16;

export const TILE_ATTRIBUTION =
  'Tiles &copy; <a href="https://www.esri.com">Esri</a> &mdash; Esri, HERE, Garmin, &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors';

export function tileUrl(isDark: boolean): string {
  return isDark ? DARK_TILE_URL : LIGHT_TILE_URL;
}

export function darkTileUrlFor(z: number, x: number, y: number): string {
  return `${ESRI_CANVAS}/World_Dark_Gray_Base/MapServer/tile/${z}/${y}/${x}`;
}
