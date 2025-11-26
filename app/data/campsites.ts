export interface Campsite {
  id: number;
  name: string;
  position: [number, number];
  description: string;
}

export const campsites: Campsite[] = [
  {
    id: 1,
    name: 'Riverside Camp',
    position: [51.505, -0.09],
    description: 'A beautiful campsite by the river.',
  },
  {
    id: 2,
    name: 'Mountain View',
    position: [51.51, -0.1],
    description: 'Enjoy stunning views of the mountains.',
  },
  {
    id: 3,
    name: 'Forest Retreat',
    position: [51.515, -0.12],
    description: 'A quiet and peaceful campsite in the forest.',
  },
];
