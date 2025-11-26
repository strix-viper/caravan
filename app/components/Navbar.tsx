import Link from 'next/link';

const Navbar = () => {
  return (
    <nav className="bg-white shadow-md">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex h-16 justify-between">
          <div className="flex">
            <div className="flex flex-shrink-0 items-center">
              <Link href="/" className="text-2xl font-bold text-gray-800">
                Caravan
              </Link>
            </div>
          </div>
          <div className="hidden sm:ml-6 sm:flex sm:items-center">
            <div className="flex space-x-4">
              <Link
                href="/"
                className="rounded-md px-3 py-2 text-sm font-medium text-gray-900 hover:bg-gray-100"
              >
                Home
              </Link>
              <Link
                href="/map"
                className="rounded-md px-3 py-2 text-sm font-medium text-gray-900 hover:bg-gray-100"
              >
                Campsite Map
              </Link>
              <Link
                href="/checklist"
                className="rounded-md px-3 py-2 text-sm font-medium text-gray-900 hover:bg-gray-100"
              >
                Checklist
              </Link>
              <Link
                href="/social"
                className="rounded-md px-3 py-2 text-sm font-medium text-gray-900 hover:bg-gray-100"
              >
                Social
              </Link>
            </div>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
