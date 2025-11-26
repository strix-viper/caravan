'use client';

const SocialPage = () => {
  return (
    <div className="container mx-auto p-4">
      <h1 className="text-2xl font-bold mb-4">Social Feed</h1>
      <div className="border rounded-lg p-4 mb-4">
        <p className="font-bold">John Doe</p>
        <p>Just arrived at Riverside Camp! The view is amazing! 🚐 #caravanlife</p>
      </div>
      <div className="border rounded-lg p-4">
        <p className="font-bold">Jane Smith</p>
        <p>Any recommendations for good campsites near the coast? 🌊</p>
      </div>
    </div>
  );
};

export default SocialPage;
