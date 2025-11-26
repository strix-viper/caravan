'use client';

import { useMemo } from 'react';
import dynamic from 'next/dynamic';
import 'leaflet/dist/leaflet.css';

const MapPage = () => {
  const Map = useMemo(
    () =>
      dynamic(() => import('@/app/components/Map'), {
        loading: () => <p>A map is loading</p>,
        ssr: false,
      }),
    []
  );

  return (
    <div>
      <h1 className="text-2xl font-bold mb-4">Campsite Map</h1>
      <Map />
    </div>
  );
};

export default MapPage;
