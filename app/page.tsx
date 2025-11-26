'use client';

import React, { useState } from 'react';
import { Tent, Calendar, User, MapPin, CheckCircle, Plus } from 'lucide-react';

// 초기 데이터
const INITIAL_DATA = [
  { id: 1, name: '오션뷰 럭셔리 카라반', price: '180,000', location: '강원도 양양', img: 'https://images.unsplash.com/photo-1523987355523-c7b5b0dd90a7?auto=format&fit=crop&w=800&q=80' },
  { id: 2, name: '포레스트 힐링 캠프', price: '150,000', location: '경기도 가평', img: 'https://images.unsplash.com/photo-1478131143081-80f7f84ca84d?auto=format&fit=crop&w=800&q=80' },
];

export default function Home() {
  const [caravans, setCaravans] = useState(INITIAL_DATA); // 카라반 목록 상태 관리
  const [modal, setModal] = useState(false);
  const [registerModal, setRegisterModal] = useState(false); // 등록 모달 상태
  const [selected, setSelected] = useState<any>(null);

  // 새 카라반 등록용 상태
  const [newCaravan, setNewCaravan] = useState({ name: '', location: '', price: '' });

  const handleRegister = (e: any) => {
    e.preventDefault();
    const newItem = {
      id: Date.now(),
      name: newCaravan.name,
      price: newCaravan.price,
      location: newCaravan.location,
      img: 'https://images.unsplash.com/photo-1510312305653-8ed496efae75?auto=format&fit=crop&w=800&q=80' // 이미지 랜덤 고정
    };
    setCaravans([...caravans, newItem]); // 목록에 추가
    setRegisterModal(false);
    alert('새로운 카라반이 등록되었습니다!');
  };

  const submitReserve = (e: any) => {
    e.preventDefault();
    alert(`[예약 완료]\n숙소: ${selected.name}\n\n예약이 확정되었습니다. (데모)`);
    setModal(false);
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 pb-20">
      {/* Header */}
      <header className="bg-white shadow-sm sticky top-0 z-10">
        <div className="max-w-4xl mx-auto px-6 py-4 flex justify-between items-center">
          <div className="flex items-center gap-2 text-green-700 font-bold text-xl">
            <Tent size={28} /> <span>CaravanMate</span>
          </div>
          <div className="flex gap-2">
             <button onClick={() => setRegisterModal(true)} className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg text-sm font-bold flex items-center gap-1">
              <Plus size={16}/> 차량 등록
            </button>
            <button className="bg-gray-900 text-white px-4 py-2 rounded-lg text-sm font-medium">로그인</button>
          </div>
        </div>
      </header>

      {/* List */}
      <main className="max-w-4xl mx-auto px-6 py-10">
        <h2 className="text-2xl font-bold mb-6">예약 가능한 카라반</h2>
        <div className="grid gap-6">
          {caravans.map((c) => (
            <div key={c.id} className="bg-white rounded-xl shadow-lg overflow-hidden flex flex-col md:flex-row">
              <img src={c.img} alt={c.name} className="w-full md:w-64 h-48 object-cover" />
              <div className="p-6 flex flex-col justify-between flex-1">
                <div>
                  <h3 className="text-xl font-bold">{c.name}</h3>
                  <div className="flex items-center gap-1 text-gray-500 text-sm mt-1"><MapPin size={16} /> {c.location}</div>
                </div>
                <div className="flex justify-between items-end mt-4">
                  <span className="text-lg font-bold text-green-700">{c.price}원</span>
                  <button onClick={() => { setSelected(c); setModal(true); }} className="bg-green-600 text-white px-6 py-2 rounded-lg font-bold">예약하기</button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </main>

      {/* 예약 모달 */}
      {modal && (
        <div className="fixed inset-0 bg-black/60 flex items-center justify-center p-4 z-50">
          <div className="bg-white w-full max-w-md rounded-2xl p-8">
            <h2 className="text-xl font-bold mb-4">예약 하기</h2>
            <p className="mb-4 text-green-600 font-bold">{selected?.name}</p>
            <form onSubmit={submitReserve} className="space-y-4">
              <input type="date" required className="w-full border p-2 rounded" />
              <input type="text" placeholder="예약자명" required className="w-full border p-2 rounded" />
              <div className="flex gap-2"><button type="button" onClick={() => setModal(false)} className="flex-1 bg-gray-200 py-2 rounded">취소</button><button type="submit" className="flex-1 bg-green-600 text-white py-2 rounded">확정</button></div>
            </form>
          </div>
        </div>
      )}

      {/* 등록 모달 (새 기능) */}
      {registerModal && (
        <div className="fixed inset-0 bg-black/60 flex items-center justify-center p-4 z-50">
          <div className="bg-white w-full max-w-md rounded-2xl p-8">
            <h2 className="text-xl font-bold mb-4">새 카라반 등록</h2>
            <form onSubmit={handleRegister} className="space-y-4">
              <input placeholder="카라반 이름" required className="w-full border p-2 rounded" value={newCaravan.name} onChange={e => setNewCaravan({...newCaravan, name: e.target.value})} />
              <input placeholder="위치 (예: 부산 해운대)" required className="w-full border p-2 rounded" value={newCaravan.location} onChange={e => setNewCaravan({...newCaravan, location: e.target.value})} />
              <input placeholder="가격 (예: 200,000)" required className="w-full border p-2 rounded" value={newCaravan.price} onChange={e => setNewCaravan({...newCaravan, price: e.target.value})} />
              <div className="flex gap-2"><button type="button" onClick={() => setRegisterModal(false)} className="flex-1 bg-gray-200 py-2 rounded">취소</button><button type="submit" className="flex-1 bg-blue-600 text-white py-2 rounded">등록</button></div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
}