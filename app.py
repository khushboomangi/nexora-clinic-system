import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Nexora Private Clinic System",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Top bar aur sidebar ka extra padding kam karne ke liye clean styling
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
            padding-left: 0.75rem;
            padding-right: 0.75rem;
            max-width: 100%;
        }
        header[data-testid="stHeader"] {
            height: 2.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

CLINIC_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nexora Private Clinic System</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        nue: {
                            bg: '#F4F7FE',
                            sidebar: '#0B1021',
                            accent: '#0084FF'
                        }
                    }
                }
            }
        }
    </script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Libre+Barcode+39&display=swap');
        body { font-family: 'Plus Jakarta Sans', sans-serif; }
        ::-webkit-scrollbar { width: 5px; height: 5px; }
        ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
        .barcode-text {
            font-family: 'Libre Barcode 39', monospace;
            font-size: 46px;
            line-height: 1;
            letter-spacing: 1px;
        }
    </style>
</head>
<body class="bg-nue-bg font-sans antialiased text-slate-800 min-h-screen flex flex-col overflow-x-hidden">

    <div id="vc-toast" class="hidden fixed bottom-5 right-5 z-[120] bg-slate-900 text-white text-xs font-bold px-4 py-3 rounded-xl shadow-xl border border-slate-700 flex items-center gap-2.5 transition-all">
        <i class="fa-solid fa-circle-check text-emerald-400 text-sm"></i>
        <span id="vc-toast-text">Saved</span>
    </div>

    <div class="bg-white border-b border-slate-200 px-6 py-2.5 flex flex-wrap justify-between items-center gap-2 text-xs shadow-xs sticky top-0 z-50">
        <div class="flex flex-wrap items-center gap-3">
            <span class="font-extrabold text-slate-900 text-sm tracking-tight">Nexora Clinic System</span>
            <div class="bg-slate-100 p-1 rounded-xl border border-slate-200 flex flex-wrap items-center gap-1 font-bold">
                <button id="role-receptionist" onclick="switchRole('receptionist')" class="px-2.5 py-1 rounded-lg bg-slate-900 text-white text-[10px] shadow-2xs transition">
                    <i class="fa-solid fa-cash-register mr-1"></i> Receptionist
                </button>
                <button id="role-doctor" onclick="switchRole('doctor')" class="px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900 text-[10px] transition">
                    <i class="fa-solid fa-user-md mr-1"></i> Doctor View
                </button>
                <button id="role-patient" onclick="switchRole('patient')" class="px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900 text-[10px] transition">
                    <i class="fa-solid fa-mobile-screen mr-1"></i> Patient Kiosk
                </button>
                <button id="role-admin" onclick="switchRole('admin')" class="px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900 text-[10px] transition">
                    <i class="fa-solid fa-user-shield mr-1"></i> Admin
                </button>
            </div>
        </div>
        <div class="flex items-center space-x-3">
            <button onclick="exportToCSV()" id="header-export-btn" class="flex items-center gap-1.5 bg-emerald-50 hover:bg-emerald-100 text-emerald-700 font-semibold px-3 py-1.5 rounded-lg transition border border-emerald-200">
                <i class="fa-solid fa-file-csv text-emerald-600"></i> Export CSV
            </button>
            <div class="h-4 w-px bg-slate-300 mx-1"></div>
            <button onclick="window.print()" class="text-slate-400 hover:text-slate-700"><i class="fa-solid fa-print"></i></button>
        </div>
    </div>

    <div class="flex flex-1 min-h-[calc(100vh-45px)]">
        <aside class="w-64 bg-nue-sidebar flex-shrink-0 flex flex-col justify-between text-slate-300">
            <div>
                <div class="p-5 border-b border-slate-800 flex items-center gap-3">
                    <div class="w-10 h-10 rounded-2xl bg-blue-600 text-white flex items-center justify-center font-black text-xl shadow">
                        <i class="fa-solid fa-heart-pulse"></i>
                    </div>
                    <div>
                        <h1 class="text-base font-extrabold text-white tracking-wide leading-tight">Nexora</h1>
                        <p class="text-[9px] text-slate-400 font-bold tracking-widest uppercase">PRIVATE CLINIC SYSTEM</p>
                    </div>
                </div>

                <nav class="p-3 space-y-6 text-xs" id="sidebar-nav-container">
                    <div id="nav-group-clinical">
                        <p class="px-3 text-[10px] font-black text-slate-500 uppercase tracking-widest mb-2">CLINICAL</p>
                        <div class="space-y-1">
                            <button onclick="switchTab('dashboard')" id="nav-dashboard" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-bold bg-slate-800 text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-solid fa-chart-line text-sm w-4"></i> Dashboard</span>
                                <span id="badge-waiting-count" class="bg-blue-500/20 text-blue-400 px-2 py-0.5 rounded-full text-[10px] font-bold">2 Waiting</span>
                            </button>
                            <button onclick="switchTab('appointments')" id="nav-appointments" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-regular fa-calendar-check text-sm w-4"></i> Appointments</span>
                                <span id="badge-total-count" class="bg-slate-800 text-slate-400 px-2 py-0.5 rounded-full text-[10px]">3</span>
                            </button>
                            <button onclick="switchTab('patients')" id="nav-patients" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-solid fa-user-group text-sm w-4"></i> Patients</span>
                            </button>
                            <button onclick="switchTab('prescriptions')" id="nav-prescriptions" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-solid fa-prescription text-sm w-4"></i> Digital Rx</span>
                            </button>
                        </div>
                    </div>

                    <div id="nav-group-operations">
                        <p class="px-3 text-[10px] font-black text-slate-500 uppercase tracking-widest mb-2">OPERATIONS</p>
                        <div class="space-y-1">
                            <button onclick="switchTab('inventory')" id="nav-inventory" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-solid fa-pills text-sm w-4"></i> Pharmacy Stock</span>
                            </button>
                            <button onclick="switchTab('finance')" id="nav-finance" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-solid fa-receipt text-sm w-4"></i> Finance & Closing</span>
                            </button>
                        </div>
                    </div>

                    <div id="nav-group-system">
                        <p class="px-3 text-[10px] font-black text-slate-500 uppercase tracking-widest mb-2">SYSTEM</p>
                        <div class="space-y-1">
                            <button onclick="switchTab('selfcheck')" id="nav-selfcheck" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition">
                                <span class="flex items-center gap-3"><i class="fa-solid fa-mobile-screen text-sm w-4"></i> Patient Self-Check</span>
                            </button>
                        </div>
                    </div>
                </nav>
            </div>

            <div class="p-4 border-t border-slate-800 bg-slate-950/40">
                <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-full bg-blue-600 text-white flex items-center justify-center font-extrabold text-sm border border-blue-400/30">
                        DA
                    </div>
                    <div class="overflow-hidden">
                        <p class="text-xs font-extrabold text-white truncate">Dr. Awais</p>
                        <p class="text-[10px] text-slate-400 truncate">Sakrand Road, Nawabshah</p>
                    </div>
                </div>
            </div>
        </aside>

        <main class="flex-grow flex flex-col min-w-0 bg-white">
            <header class="border-b border-slate-100 px-8 py-4 flex flex-wrap justify-between items-center gap-4 bg-white">
                <div class="flex items-center gap-3 w-full sm:w-auto flex-1 max-w-md">
                    <div class="relative w-full">
                        <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 text-xs"></i>
                        <input type="text" id="global-search" onkeyup="renderDashboard()" placeholder="Search patient name, Token ID (e.g. NX-1001)..." class="w-full bg-slate-100 text-xs text-slate-800 rounded-xl pl-9 pr-4 py-2.5 border border-slate-200 focus:outline-none focus:border-blue-500 focus:bg-white transition">
                    </div>
                </div>

                <div class="flex items-center space-x-3">
                    <div class="flex items-center gap-2 bg-slate-100 text-slate-700 border border-slate-200 px-4 py-2 rounded-xl text-xs font-bold">
                        <i class="fa-solid fa-phone text-blue-600 text-xs"></i>
                        <span>03013815237</span>
                    </div>

                    <button onclick="openBookingModal()" class="bg-slate-900 hover:bg-slate-800 text-white font-extrabold text-xs px-5 py-2.5 rounded-xl transition shadow-xs flex items-center gap-2">
                        <i class="fa-solid fa-plus text-xs"></i>
                        <span>+ New Patient Token</span>
                    </button>
                </div>
            </header>

            <div class="p-8 space-y-8 flex-grow bg-white">
                <section id="view-dashboard" class="space-y-6">
                    <div class="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-2 border-b border-slate-100 pb-5">
                        <div>
                            <h2 class="text-2xl font-black text-slate-900 tracking-tight">Clinic Dashboard</h2>
                            <p class="text-xs text-slate-500 mt-0.5">Live OPD Queue for Dr. Awais (Evening Shift: 06:00 PM - 12:00 AM • Standard Fee: Rs. 500)</p>
                        </div>
                        <span class="bg-blue-50 text-blue-700 border border-blue-200 text-xs px-4 py-1.5 rounded-full font-bold flex items-center gap-2 shadow-2xs">
                            <span class="w-2 h-2 rounded-full bg-blue-500 animate-pulse"></span> Sakrand Road Clinic (06:00 PM - 12:00 AM)
                        </span>
                    </div>

                    <div id="low-stock-alert-banner" class="hidden bg-amber-50 border border-amber-200 text-amber-900 p-4 rounded-2xl flex items-center justify-between">
                        <div class="flex items-center gap-3">
                            <i class="fa-solid fa-triangle-exclamation text-amber-600 text-lg"></i>
                            <div>
                                <h4 class="font-extrabold text-xs">Pharmacy Low Stock Warning</h4>
                                <p class="text-[11px] text-amber-700" id="low-stock-alert-text"></p>
                            </div>
                        </div>
                        <button onclick="switchTab('inventory')" class="bg-amber-600 text-white px-3 py-1.5 rounded-xl font-bold text-xs hover:bg-amber-700">View Stock</button>
                    </div>

                    <div class="grid grid-cols-2 md:grid-cols-4 gap-5">
                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs flex justify-between items-center">
                            <div>
                                <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">TODAY REVENUE</p>
                                <h3 class="text-2xl font-black text-slate-900 mt-1" id="stat-revenue">Rs. 0</h3>
                            </div>
                            <div class="w-11 h-11 rounded-2xl bg-emerald-50 text-emerald-600 flex items-center justify-center text-lg"><i class="fa-solid fa-wallet"></i></div>
                        </div>

                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs flex justify-between items-center">
                            <div>
                                <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">TOTAL PATIENTS</p>
                                <h3 class="text-2xl font-black text-blue-600 mt-1" id="stat-total">0</h3>
                            </div>
                            <div class="w-11 h-11 rounded-2xl bg-blue-50 text-blue-600 flex items-center justify-center text-lg"><i class="fa-solid fa-users"></i></div>
                        </div>

                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs flex justify-between items-center">
                            <div>
                                <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">WAITING QUEUE</p>
                                <h3 class="text-2xl font-black text-amber-500 mt-1" id="stat-waiting">0</h3>
                            </div>
                            <div class="w-11 h-11 rounded-2xl bg-amber-50 text-amber-500 flex items-center justify-center text-lg"><i class="fa-regular fa-clock"></i></div>
                        </div>

                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs flex justify-between items-center">
                            <div>
                                <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">OPD FEE</p>
                                <h3 class="text-2xl font-black text-slate-900 mt-1">Rs. 500</h3>
                            </div>
                            <div class="w-11 h-11 rounded-2xl bg-slate-100 text-slate-700 flex items-center justify-center text-lg"><i class="fa-solid fa-user-doctor"></i></div>
                        </div>
                    </div>

                    <div id="active-chamber-banner" class="hidden bg-emerald-50 border border-emerald-200 text-emerald-950 px-5 py-3 rounded-2xl flex items-center justify-between text-xs">
                        <span class="font-bold flex items-center gap-2">
                            <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-ping"></span>
                            Active in Chamber: <strong id="active-chamber-patient" class="font-black"></strong>
                        </span>
                        <span class="text-[11px] text-emerald-700 font-semibold">Consultation in progress</span>
                    </div>

                    <div class="bg-gradient-to-r from-slate-900 to-slate-800 text-white p-6 rounded-2xl shadow-md flex flex-col md:flex-row justify-between items-center gap-4">
                        <div class="flex items-center gap-4">
                            <div class="w-12 h-12 rounded-2xl bg-white/10 flex items-center justify-center text-amber-400 text-xl border border-white/10">
                                <i class="fa-solid fa-bullhorn"></i>
                            </div>
                            <div>
                                <h3 class="text-base font-extrabold text-white">Doctor Consultation Chamber</h3>
                                <p class="text-xs text-slate-300 mt-0.5">Click to call the next waiting patient into doctor's room.</p>
                            </div>
                        </div>
                        <button onclick="callNextPatient()" class="w-full md:w-auto bg-blue-600 hover:bg-blue-700 text-white font-black text-xs px-6 py-3 rounded-xl transition shadow flex items-center justify-center gap-2">
                            <i class="fa-solid fa-bell text-sm"></i>
                            <span>CALL NEXT PATIENT</span>
                        </button>
                    </div>

                    <div class="bg-white rounded-2xl border border-slate-200 shadow-2xs overflow-hidden">
                        <div class="p-4 border-b border-slate-100 flex justify-between items-center bg-slate-50/50">
                            <h3 class="font-extrabold text-slate-900 text-sm">Today's OPD Queue</h3>
                            <span class="text-xs text-slate-500 font-medium">1-click PDF slip download</span>
                        </div>
                        <div class="overflow-x-auto">
                            <table class="w-full text-left text-xs">
                                <thead class="bg-slate-50 text-slate-700 uppercase font-bold text-[10px] tracking-wider">
                                    <tr>
                                        <th class="p-4">Token ID</th>
                                        <th class="p-4">Patient Name</th>
                                        <th class="p-4">Phone Number</th>
                                        <th class="p-4">Slot Time</th>
                                        <th class="p-4">Reports</th>
                                        <th class="p-4">Payment</th>
                                        <th class="p-4">Status</th>
                                        <th class="p-4 text-right">Actions</th>
                                    </tr>
                                </thead>
                                <tbody id="dash-table-body" class="divide-y divide-slate-100 text-slate-700 font-medium"></tbody>
                            </table>
                        </div>
                    </div>
                </section>

                <section id="view-appointments" class="hidden space-y-6">
                    <div class="flex justify-between items-center border-b border-slate-100 pb-5">
                        <div>
                            <h2 class="text-2xl font-black text-slate-900 tracking-tight">Appointments & Time Slots</h2>
                            <p class="text-xs text-slate-500 mt-0.5">Manage OPD slots (Evening Hours: 06:00 PM to 12:00 AM)</p>
                        </div>
                        <button onclick="openBookingModal()" class="bg-blue-600 text-white font-extrabold text-xs px-5 py-2.5 rounded-xl shadow-xs hover:bg-blue-700 transition">+ Book Appointment</button>
                    </div>

                    <div class="grid md:grid-cols-3 gap-6">
                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs space-y-4">
                            <h3 class="font-bold text-slate-900 text-sm border-b pb-3 flex justify-between items-center">
                                <span>Available OPD Slots</span>
                                <span class="text-[10px] text-blue-600 font-bold bg-blue-50 px-2.5 py-1 rounded-md">06:00 PM - 12:00 AM</span>
                            </h3>
                            <div id="opd-slots-grid" class="grid grid-cols-2 gap-2 text-xs font-bold"></div>
                        </div>

                        <div class="md:col-span-2 bg-white rounded-2xl border border-slate-200 shadow-2xs overflow-hidden">
                            <div class="p-4 border-b border-slate-100 bg-slate-50/50">
                                <h3 class="font-bold text-slate-900 text-sm">Scheduled Appointments List</h3>
                            </div>
                            <div class="overflow-x-auto">
                                <table class="w-full text-left text-xs">
                                    <thead class="bg-slate-50 text-slate-700 uppercase font-bold text-[10px]">
                                        <tr>
                                            <th class="p-4">TOKEN</th>
                                            <th class="p-4">PATIENT</th>
                                            <th class="p-4">SLOT TIME</th>
                                            <th class="p-4">REPORTS</th>
                                            <th class="p-4">STATUS</th>
                                            <th class="p-4 text-right">ACTION</th>
                                        </tr>
                                    </thead>
                                    <tbody id="appointments-table-body" class="divide-y divide-slate-100 font-medium"></tbody>
                                </table>
                            </div>
                        </div>
                    </div>
                </section>

                <section id="view-patients" class="hidden space-y-6">
                    <div class="flex justify-between items-center border-b border-slate-100 pb-5">
                        <div>
                            <h2 class="text-2xl font-black text-slate-900 tracking-tight">Patients Directory</h2>
                            <p class="text-xs text-slate-500 mt-0.5">View registered patients, uploaded reports, and visit history</p>
                        </div>
                        <button onclick="openBookingModal()" class="bg-slate-900 text-white font-extrabold text-xs px-5 py-2.5 rounded-xl shadow-xs">+ Register Patient</button>
                    </div>

                    <div class="bg-white rounded-2xl border border-slate-200 shadow-2xs overflow-hidden">
                        <div class="overflow-x-auto">
                            <table class="w-full text-left text-xs">
                                <thead class="bg-slate-50 text-slate-700 uppercase font-bold text-[10px]">
                                    <tr>
                                        <th class="p-4">Patient Name</th>
                                        <th class="p-4">Patient ID</th>
                                        <th class="p-4">Phone Number</th>
                                        <th class="p-4">Reports</th>
                                        <th class="p-4">Location</th>
                                        <th class="p-4 text-right">Actions</th>
                                    </tr>
                                </thead>
                                <tbody id="patients-table-body" class="divide-y divide-slate-100 font-medium"></tbody>
                            </table>
                        </div>
                    </div>
                </section>

                <section id="view-prescriptions" class="hidden space-y-6">
                    <div class="border-b border-slate-100 pb-5">
                        <h2 class="text-2xl font-black text-slate-900 tracking-tight">Digital Prescription Generator (Rx)</h2>
                        <p class="text-xs text-slate-500 mt-0.5">Fill in clinical details and save prescription to patient's medical history</p>
                    </div>

                    <div class="grid md:grid-cols-2 gap-6">
                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs space-y-4">
                            <h3 class="font-bold text-slate-900 text-sm border-b pb-3 flex items-center gap-2">
                                <i class="fa-solid fa-user-doctor text-blue-600"></i> Doctor Prescription Form
                            </h3>
                            <form onsubmit="handleRxFormSubmit(event)" class="space-y-3 text-xs">
                                <div>
                                    <label class="block font-bold text-slate-700 mb-1">Select Patient *</label>
                                    <select id="rx-patient-select" class="w-full p-2.5 border border-slate-200 rounded-xl bg-slate-50 font-bold focus:outline-none focus:border-blue-500"></select>
                                </div>
                                <div>
                                    <label class="block font-bold text-slate-700 mb-1">Diagnosis / Clinical Findings *</label>
                                    <input type="text" id="rx-diagnosis" required placeholder="e.g. Acute Viral Fever & Throat Infection" class="w-full p-2.5 border border-slate-200 rounded-xl focus:outline-none focus:border-blue-500">
                                </div>
                                <div>
                                    <label class="block font-bold text-slate-700 mb-1">Prescribed Medicines & Dosage *</label>
                                    <textarea id="rx-medicines" rows="5" required placeholder="1. Tab Panadol 500mg - 1+1+1 (3 Days)&#10;2. Syr Hydryllin 2 tsp 3 times daily" class="w-full p-3 border border-slate-200 rounded-xl font-mono text-xs focus:outline-none focus:border-blue-500 bg-slate-50"></textarea>
                                </div>
                                <div class="flex gap-2 pt-2">
                                    <button type="submit" class="flex-1 bg-emerald-600 hover:bg-emerald-700 text-white font-bold py-2.5 rounded-xl transition text-xs shadow-xs">
                                        Save to Patient History
                                    </button>
                                    <button type="button" onclick="window.print()" class="bg-slate-900 hover:bg-slate-800 text-white font-bold px-4 py-2.5 rounded-xl transition text-xs shadow-xs flex items-center gap-1.5">
                                        <i class="fa-solid fa-print"></i> Print Rx
                                    </button>
                                </div>
                            </form>
                        </div>

                        <div class="bg-white p-6 rounded-2xl border border-slate-200 shadow-2xs space-y-4">
                            <div class="border-b-2 border-slate-900 pb-4 text-center space-y-1">
                                <h3 class="font-black text-slate-900 text-lg tracking-wider">NEXORA CLINIC</h3>
                                <p class="text-xs text-slate-600 font-medium">Sakrand Road, Nawabshah • Phone: 03013815237</p>
                                <p class="text-xs font-bold text-blue-600">Dr. Awais (Senior General Physician)</p>
                            </div>
                            <div class="text-xs space-y-1 border-b pb-3 bg-slate-50 p-3 rounded-xl border border-slate-200">
                                <div class="flex justify-between">
                                    <span>Patient: <strong id="preview-rx-patient-name" class="text-slate-900 font-black">-</strong></span>
                                    <span class="font-mono text-slate-500">Date: <span id="preview-rx-date"></span></span>
                                </div>
                                <div>Diagnosis: <strong id="preview-rx-diag-text" class="text-slate-900 font-bold">-</strong></div>
                            </div>
                            <div class="space-y-2 min-h-[160px]">
                                <span class="font-black text-2xl text-blue-600 font-serif">Rx</span>
                                <div id="preview-rx-meds-list" class="text-xs font-mono whitespace-pre-line text-slate-800 bg-slate-50 p-4 rounded-xl border border-slate-200">
                                    1. Tab Panadol 500mg - 1+1+1 (3 Days)
                                </div>
                            </div>
                            <div class="border-t pt-4 text-[10px] text-slate-400 flex justify-between items-center">
                                <span>Nexora Electronic Health Record</span>
                                <span class="font-bold text-slate-800">Doctor Signature: _____________</span>
                            </div>
                        </div>
                    </div>
                </section>

                <section id="view-inventory" class="hidden space-y-6">
                    <div class="flex justify-between items-center border-b border-slate-100 pb-5">
                        <div>
                            <h2 class="text-2xl font-black text-slate-900 tracking-tight">Pharmacy Medicine Stock</h2>
                            <p class="text-xs text-slate-500 mt-0.5">Manage medicine stock levels, pricing, and low-stock alerts</p>
                        </div>
                        <button onclick="openActionModal('medicine')" class="bg-emerald-600 text-white font-extrabold text-xs px-5 py-2.5 rounded-xl shadow-xs hover:bg-emerald-700 transition">+ Add Medicine</button>
                    </div>

                    <div class="bg-white rounded-2xl border border-slate-200 shadow-2xs overflow-hidden">
                        <div class="overflow-x-auto">
                            <table class="w-full text-left text-xs">
                                <thead class="bg-slate-50 text-slate-700 uppercase font-bold text-[10px]">
                                    <tr>
                                        <th class="p-4">Medicine Name</th>
                                        <th class="p-4">Category</th>
                                        <th class="p-4">Price (PKR)</th>
                                        <th class="p-4">Stock Level</th>
                                        <th class="p-4">Status</th>
                                        <th class="p-4 text-right">Action</th>
                                    </tr>
                                </thead>
                                <tbody id="inventory-table-body" class="divide-y divide-slate-100 font-medium"></tbody>
                            </table>
                        </div>
                    </div>
                </section>

                <section id="view-finance" class="hidden space-y-6">
                    <div class="flex flex-wrap justify-between items-center gap-3 border-b border-slate-100 pb-5">
                        <div>
                            <h2 class="text-2xl font-black text-slate-900 tracking-tight">Finance & Daily Cash Closing</h2>
                            <p class="text-xs text-slate-500 mt-0.5">Manage OPD revenue, track clinic expenses, and view net cash handover</p>
                        </div>
                        <div class="flex gap-2">
                            <button onclick="openActionModal('expense')" class="bg-amber-600 text-white font-bold text-xs px-4 py-2.5 rounded-xl shadow-2xs hover:bg-amber-700">+ Add Expense</button>
                            <button onclick="openActionModal('procedure')" class="bg-blue-600 text-white font-bold text-xs px-4 py-2.5 rounded-xl shadow-2xs hover:bg-blue-700">+ Add Procedure</button>
                        </div>
                    </div>

                    <div class="grid md:grid-cols-3 gap-5">
                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs">
                            <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">GROSS OPD REVENUE</p>
                            <h3 class="text-2xl font-black text-emerald-600 mt-1" id="finance-gross-rev">Rs. 0</h3>
                        </div>
                        <div class="bg-white p-5 rounded-2xl border border-slate-200 shadow-2xs">
                            <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">TOTAL EXPENSES</p>
                            <h3 class="text-2xl font-black text-rose-600 mt-1" id="finance-total-exp">Rs. 0</h3>
                        </div>
                        <div class="bg-slate-900 text-white p-5 rounded-2xl shadow-md">
                            <p class="text-[10px] font-black text-slate-400 uppercase tracking-widest">NET CASH DRAWER</p>
                            <h3 class="text-2xl font-black text-amber-400 mt-1" id="finance-net-cash">Rs. 0</h3>
                        </div>
                    </div>

                    <div class="bg-white rounded-2xl border border-slate-200 shadow-2xs overflow-hidden">
                        <div class="p-4 border-b border-slate-100 bg-slate-50">
                            <h3 class="font-bold text-slate-900 text-sm">Income & Expense Transactions Ledger</h3>
                        </div>
                        <div class="overflow-x-auto">
                            <table class="w-full text-left text-xs">
                                <thead class="bg-slate-50 text-slate-700 uppercase font-bold text-[10px]">
                                    <tr>
                                        <th class="p-4">Type</th>
                                        <th class="p-4">Description / Patient</th>
                                        <th class="p-4">Method / Category</th>
                                        <th class="p-4 text-right">Amount</th>
                                    </tr>
                                </thead>
                                <tbody id="finance-table-body" class="divide-y divide-slate-100 font-medium"></tbody>
                            </table>
                        </div>
                    </div>
                </section>

                <section id="view-selfcheck" class="hidden space-y-6">
                    <div class="border-b border-slate-100 pb-5">
                        <h2 class="text-2xl font-black text-slate-900 tracking-tight">Patient Self-Check & OPD PDF Slip</h2>
                        <p class="text-xs text-slate-500 mt-0.5">Check live queue status and download your official OPD Token Slip (PDF)</p>
                    </div>

                    <div class="max-w-md mx-auto bg-slate-50 p-6 rounded-2xl border border-slate-200 shadow-xs space-y-4">
                        <div class="text-center">
                            <div class="w-12 h-12 bg-blue-100 text-blue-600 rounded-2xl flex items-center justify-center font-bold text-xl mx-auto mb-2"><i class="fa-solid fa-file-pdf"></i></div>
                            <h3 class="font-extrabold text-slate-900 text-base">Track & Download OPD Token</h3>
                            <p class="text-xs text-slate-500">Enter your Token ID (e.g. NX-1001) or Phone Number</p>
                        </div>
                        <div class="flex gap-2">
                            <input type="text" id="self-track-input" placeholder="Token ID (NX-1001) or Phone" class="w-full text-xs p-3 border rounded-xl focus:outline-none focus:border-blue-500 uppercase font-bold">
                            <button onclick="trackTokenSelf()" class="bg-blue-600 text-white font-bold text-xs px-5 py-3 rounded-xl hover:bg-blue-700 transition">Search</button>
                        </div>
                        <div id="self-track-result" class="hidden bg-white p-4 rounded-xl border border-slate-200 text-xs space-y-3"></div>
                    </div>
                </section>
            </div>
        </main>
    </div>

    <div id="pdf-capture-overlay" class="hidden fixed inset-0 bg-white/95 z-[999] flex items-center justify-center p-4">
        <div id="opd-pdf-slip-template" style="width: 240px; background: #ffffff; padding: 12px; color: #000000; font-family: Arial, sans-serif; font-size: 10px; border: 1.5px solid #000; box-sizing: border-box;">
            <div style="text-align: center; font-weight: 800; font-size: 13px; margin-bottom: 2px;">Nexora Clinic</div>
            <div style="text-align: center; font-weight: 700; font-size: 10px; margin-bottom: 8px;">OPD Slip</div>
            <div style="border: 1.5px solid #000; padding: 5px 8px; margin-bottom: 6px; display: flex; justify-content: space-between; align-items: center;">
                <span style="font-weight: 800; font-size: 12px;">Token#</span>
                <span id="slip-token-num" style="font-weight: 900; font-size: 14px; letter-spacing: 0.5px;">NX-1001</span>
            </div>
            <div style="text-align: center; margin: 4px 0; overflow: hidden;">
                <div id="slip-barcode" class="barcode-text" style="color: #000;">*NX1001*</div>
            </div>
            <div style="margin-top: 6px; margin-bottom: 6px; font-size: 9.5px; line-height: 1.5;">
                <div style="display: flex; justify-content: space-between;">
                    <span style="font-weight: 700;">Slip Date :</span>
                    <span id="slip-date"></span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span style="font-weight: 700;">Checkup Time :</span>
                    <span id="slip-checkup-time"></span>
                </div>
            </div>
            <div style="border-top: 1px dashed #000; margin: 5px 0;"></div>
            <div style="font-size: 9.5px; line-height: 1.6;">
                <div style="display: flex; justify-content: space-between; gap: 4px;">
                    <span style="font-weight: 700; white-space: nowrap;">Patient:</span>
                    <span id="slip-patient-name" style="font-weight: 600; text-transform: uppercase; text-align: right; word-break: break-word;"></span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span style="font-weight: 700;">Phone :</span>
                    <span id="slip-patient-phone"></span>
                </div>
                <div style="display: flex; justify-content: space-between;">
                    <span style="font-weight: 700;">Doctor :</span>
                    <span id="slip-doctor-name" style="font-weight: 600;">DR. AWAIS</span>
                </div>
                <div style="display: flex; justify-content: space-between; gap: 4px;">
                    <span style="font-weight: 700; white-space: nowrap;">Remarks :</span>
                    <span id="slip-remarks" style="text-align: right; word-break: break-word;"></span>
                </div>
                <div style="display: flex; justify-content: space-between; margin-top: 4px; padding-top: 4px; border-top: 1px solid #ddd;">
                    <span style="font-weight: 700;">Fee Type:</span>
                    <span id="slip-fee-type" style="font-weight: 800; text-transform: uppercase;"></span>
                </div>
            </div>
            <div style="border-top: 1px dashed #000; margin: 6px 0;"></div>
            <div style="text-align: right; font-size: 8.5px; font-weight: 600; margin-bottom: 2px;">
                User : <span id="slip-user-role">RECEPTIONIST</span>
            </div>
            <div style="text-align: center; font-size: 7.5px; color: #333; border-top: 1px solid #ccc; padding-top: 3px;">
                Nexora Clinic Sakrand Road, 03013815237
            </div>
        </div>
    </div>

    <div id="booking-modal" class="hidden fixed inset-0 bg-slate-900/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
        <div class="bg-white rounded-2xl shadow-2xl max-w-md w-full p-6 relative border border-slate-200 max-h-[92vh] overflow-y-auto">
            <button onclick="closeBookingModal()" class="absolute top-4 right-4 text-slate-400 hover:text-slate-600 text-lg"><i class="fa-solid fa-xmark"></i></button>
            <div class="mb-4">
                <div class="w-10 h-10 rounded-xl bg-blue-50 text-blue-600 flex items-center justify-center font-bold text-lg mb-2">
                    <i class="fa-solid fa-ticket"></i>
                </div>
                <h3 class="text-lg font-extrabold text-slate-900">New OPD Appointment Token</h3>
                <p class="text-xs text-slate-500">Doctor: <strong class="text-slate-800">Dr. Awais (Standard Fee: Rs. 500)</strong></p>
            </div>
            <form onsubmit="handleBookingSubmit(event)" class="space-y-3 text-xs">
                <div>
                    <label class="block font-bold text-slate-700 mb-1">Patient Full Name *</label>
                    <input type="text" id="modal-patient-name" required placeholder="e.g. Muhammad Mudasser" class="w-full p-2.5 border border-slate-200 rounded-xl focus:outline-none focus:border-blue-500">
                </div>
                <div>
                    <label class="block font-bold text-slate-700 mb-1">Phone Number *</label>
                    <input type="tel" id="modal-patient-phone" required placeholder="e.g. 03013815237" class="w-full p-2.5 border border-slate-200 rounded-xl focus:outline-none focus:border-blue-500">
                </div>
                <div class="grid grid-cols-2 gap-2">
                    <div>
                        <label class="block font-bold text-slate-700 mb-1">Age</label>
                        <input type="number" id="modal-patient-age" placeholder="28" class="w-full p-2.5 border border-slate-200 rounded-xl">
                    </div>
                    <div>
                        <label class="block font-bold text-slate-700 mb-1">Gender</label>
                        <select id="modal-patient-gender" class="w-full p-2.5 border border-slate-200 rounded-xl bg-white font-semibold">
                            <option value="male">Male</option>
                            <option value="female">Female</option>
                        </select>
                    </div>
                </div>
                <div>
                    <label class="block font-bold text-slate-700 mb-1">Select Evening Time Slot</label>
                    <select id="modal-patient-slot" class="w-full p-2.5 border border-slate-200 rounded-xl bg-slate-50 font-bold"></select>
                </div>
                <div>
                    <label class="block font-bold text-slate-700 mb-1">Fee Type / Payment Method</label>
                    <select id="modal-patient-payment" class="w-full p-2.5 border border-slate-200 rounded-xl bg-slate-50 font-bold">
                        <option value="FULL FEE (Cash)" data-fee="500">FULL FEE (Cash - Rs. 500)</option>
                        <option value="FULL FEE (Online)" data-fee="500">FULL FEE (JazzCash/EasyPaisa - Rs. 500)</option>
                        <option value="FREE / FOLLOW-UP" data-fee="0">FREE / FOLLOW-UP (Rs. 0)</option>
                    </select>
                </div>
                <div class="bg-blue-50/70 border border-blue-200 p-3 rounded-xl space-y-1.5">
                    <label class="block font-extrabold text-blue-900">
                        <i class="fa-solid fa-file-medical mr-1 text-blue-600"></i> Upload Lab Reports / Test Images
                    </label>
                    <p class="text-[10px] text-blue-700">Attach reports now so the patient doesn't need to carry hard copies to the clinic.</p>
                    <input type="file" id="modal-patient-reports" multiple accept="image/*,.pdf" class="w-full text-[11px] text-slate-700 bg-white border border-blue-200 rounded-lg p-1.5 cursor-pointer">
                    <div id="modal-selected-reports-preview" class="text-[10px] text-slate-600 font-semibold pt-0.5"></div>
                </div>
                <div>
                    <label class="block font-bold text-slate-700 mb-1">Remarks (Optional)</label>
                    <input type="text" id="modal-patient-remarks" placeholder="e.g. Fever & CBC attached" class="w-full p-2.5 border border-slate-200 rounded-xl focus:outline-none focus:border-blue-500">
                </div>
                <button type="submit" class="w-full bg-slate-900 hover:bg-slate-800 text-white font-extrabold py-3 rounded-xl transition text-xs shadow-xs mt-2 flex items-center justify-center gap-2">
                    <i class="fa-solid fa-file-pdf text-rose-400"></i>
                    <span>CONFIRM & SAVE PDF SLIP</span>
                </button>
            </form>
        </div>
    </div>

    <div id="action-modal" class="hidden fixed inset-0 bg-slate-900/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
        <div class="bg-white rounded-2xl shadow-2xl max-w-sm w-full p-6 relative border border-slate-200">
            <button onclick="closeActionModal()" class="absolute top-4 right-4 text-slate-400 hover:text-slate-600 text-lg"><i class="fa-solid fa-xmark"></i></button>
            <h3 id="action-modal-title" class="text-base font-extrabold text-slate-900 mb-3">Action</h3>
            <form id="action-modal-form" onsubmit="handleActionModalSubmit(event)" class="space-y-3 text-xs">
                <div id="action-modal-fields" class="space-y-3"></div>
                <button type="submit" class="w-full bg-slate-900 hover:bg-slate-800 text-white font-extrabold py-2.5 rounded-xl transition">Save</button>
            </form>
        </div>
    </div>

    <div id="vip-patient-modal" class="hidden fixed inset-0 bg-slate-900/60 backdrop-blur-xs z-50 flex items-center justify-center p-4">
        <div class="bg-white rounded-2xl shadow-2xl max-w-2xl w-full p-6 relative border border-slate-200 max-h-[90vh] overflow-y-auto">
            <button onclick="closeVipPatientModal()" class="absolute top-4 right-4 text-slate-400 hover:text-slate-600 text-lg"><i class="fa-solid fa-xmark"></i></button>
            <div class="border-b pb-4 mb-4 flex items-center gap-3">
                <div class="w-12 h-12 rounded-full bg-blue-600 text-white flex items-center justify-center font-black text-xl shadow" id="vip-avatar">SC</div>
                <div>
                    <h3 id="vip-name" class="text-xl font-black text-slate-900">Patient</h3>
                    <p class="text-xs text-slate-500 font-mono" id="vip-id"></p>
                </div>
            </div>
            <div class="space-y-4 text-xs">
                <div class="grid grid-cols-2 gap-3 bg-slate-50 p-3.5 rounded-xl border border-slate-200">
                    <div><span class="text-slate-500">Phone:</span> <strong id="vip-phone" class="text-slate-800 font-bold"></strong></div>
                    <div><span class="text-slate-500">Slot:</span> <strong id="vip-next-app" class="text-slate-800 font-bold"></strong></div>
                    <div><span class="text-slate-500">Payment:</span> <strong id="vip-payment-type" class="text-slate-800 font-bold"></strong></div>
                    <div><span class="text-slate-500">Fee Charged:</span> <strong id="vip-fee-display" class="text-emerald-600 font-bold"></strong></div>
                </div>
                <div class="bg-slate-50 p-4 rounded-xl border border-slate-200 space-y-2">
                    <h4 class="font-extrabold text-slate-900"><i class="fa-solid fa-notes-medical text-blue-600 mr-1"></i> Past Visit History & Rx</h4>
                    <div id="vip-history-list" class="space-y-2 max-h-40 overflow-y-auto"></div>
                </div>
                <div class="bg-slate-50 p-4 rounded-xl border border-slate-200 space-y-2">
                    <h4 class="font-bold text-slate-900"><i class="fa-solid fa-paperclip text-blue-600 mr-1"></i> Uploaded Lab Reports</h4>
                    <div id="lab-reports-list" class="flex flex-wrap gap-2"></div>
                </div>
            </div>
        </div>
    </div>

    <div id="report-preview-modal" class="hidden fixed inset-0 bg-slate-900/75 backdrop-blur-xs z-[60] flex items-center justify-center p-4">
        <div class="bg-white rounded-2xl shadow-2xl max-w-2xl w-full p-5 relative border border-slate-200 space-y-3">
            <div class="flex justify-between items-center border-b pb-2.5">
                <h3 class="font-extrabold text-slate-900 text-sm" id="report-preview-title">Report Preview</h3>
                <div class="flex items-center gap-3">
                    <a id="report-preview-download" download class="bg-blue-600 hover:bg-blue-700 text-white text-[11px] font-bold px-3 py-1.5 rounded-lg">
                        <i class="fa-solid fa-download mr-1"></i> Download
                    </a>
                    <button onclick="closeReportPreviewModal()" class="text-slate-400 hover:text-slate-700 text-lg"><i class="fa-solid fa-xmark"></i></button>
                </div>
            </div>
            <div id="report-preview-body" class="max-h-[70vh] overflow-auto flex items-center justify-center bg-slate-50 p-3 rounded-xl border border-slate-200"></div>
        </div>
    </div>

    <script>
        let currentRole = 'receptionist';
        let activeActionType = null;
        let activeRestockId = null;

        const allOPDSlots = [
            "06:00 PM", "06:30 PM", "07:00 PM", "07:30 PM", 
            "08:00 PM", "08:30 PM", "09:00 PM", "09:30 PM", 
            "10:00 PM", "10:30 PM", "11:00 PM", "11:30 PM"
        ];
        
        let appointments = JSON.parse(localStorage.getItem('nx_appointments')) || [
            { id: "NX-1001", name: "Muhammad Mudasser", phone: "03013815237", age: "32", gender: "male", slot: "06:00 PM", payment: "FULL FEE (Cash)", fee: 500, remarks: "", status: "In-Consultation", history: [], reports: [] },
            { id: "NX-1002", name: "Ali Raza", phone: "0300-1234567", age: "29", gender: "male", slot: "07:00 PM", payment: "FULL FEE (Cash)", fee: 500, remarks: "", status: "Waiting", history: [], reports: [] },
            { id: "NX-1003", name: "Fatima Noor", phone: "0312-9876543", age: "42", gender: "female", slot: "08:30 PM", payment: "FREE / FOLLOW-UP", fee: 0, remarks: "", status: "Waiting", history: [], reports: [] }
        ];

        let medicines = JSON.parse(localStorage.getItem('nx_medicines')) || [
            { id: 1, name: "Panadol 500mg", cat: "Tablet", price: 30, stock: 450 },
            { id: 2, name: "Hydryllin Syrup", cat: "Syrup", price: 120, stock: 8 },
            { id: 3, name: "Augmentin 625mg", cat: "Antibiotic", price: 380, stock: 10 }
        ];

        let expenses = JSON.parse(localStorage.getItem('nx_expenses')) || [
            { id: 1, desc: "Clinic Tea & Refreshment", cat: "Sundry", amount: 250 }
        ];

        function showToast(msg) {
            const toast = document.getElementById('vc-toast');
            document.getElementById('vc-toast-text').innerText = msg;
            toast.classList.remove('hidden');
            clearTimeout(window._vcToastTimer);
            window._vcToastTimer = setTimeout(() => toast.classList.add('hidden'), 2800);
        }

        function getTodayFormatted() {
            return new Date().toISOString().split('T')[0];
        }

        function saveData() {
            try {
                localStorage.setItem('nx_appointments', JSON.stringify(appointments));
                localStorage.setItem('nx_medicines', JSON.stringify(medicines));
                localStorage.setItem('nx_expenses', JSON.stringify(expenses));
            } catch (err) {
                showToast("Storage full for large files. Try smaller files.");
            }
            renderAll();
        }

        function readFilesAsDataURLs(fileList) {
            const files = Array.from(fileList || []);
            return Promise.all(files.map(file => new Promise((resolve, reject) => {
                const reader = new FileReader();
                reader.onload = () => resolve({ name: file.name, type: file.type || 'application/octet-stream', dataUrl: reader.result });
                reader.onerror = reject;
                reader.readAsDataURL(file);
            })));
        }

        function renderReportsBadge(patient) {
            const count = (patient.reports && patient.reports.length) || 0;
            if (!count) return `<span class="text-[10px] text-slate-400">None</span>`;
            return `<button onclick="openVipPatientModal('${patient.id}')" class="px-2 py-0.5 rounded-md text-[10px] font-bold bg-indigo-50 text-indigo-700 border border-indigo-200 hover:bg-indigo-100"><i class="fa-solid fa-file-medical mr-1"></i>${count} File${count > 1 ? 's' : ''}</button>`;
        }

        function openReportPreview(patientId, reportIndex) {
            const patient = appointments.find(a => a.id === patientId);
            const rep = patient && patient.reports && patient.reports[reportIndex];
            if (!rep) return;

            document.getElementById('report-preview-title').innerText = `${rep.name} (${patient.name})`;
            const dl = document.getElementById('report-preview-download');
            dl.href = rep.dataUrl;
            dl.download = rep.name;

            const body = document.getElementById('report-preview-body');
            if (rep.type.startsWith('image/')) {
                body.innerHTML = `<img src="${rep.dataUrl}" alt="${rep.name}" class="max-w-full max-h-[62vh] rounded-lg object-contain">`;
            } else if (rep.type === 'application/pdf') {
                body.innerHTML = `<iframe src="${rep.dataUrl}" class="w-full h-[62vh] rounded-lg border-0"></iframe>`;
            } else {
                body.innerHTML = `<p class="text-xs font-bold text-slate-700 py-8">${rep.name}</p>`;
            }
            document.getElementById('report-preview-modal').classList.remove('hidden');
        }

        function closeReportPreviewModal() {
            document.getElementById('report-preview-modal').classList.add('hidden');
            document.getElementById('report-preview-body').innerHTML = '';
        }

        function switchTab(tabId) {
            const tabs = ['dashboard', 'appointments', 'patients', 'prescriptions', 'inventory', 'finance', 'selfcheck'];
            tabs.forEach(t => {
                const view = document.getElementById(`view-${t}`);
                const nav = document.getElementById(`nav-${t}`);
                if (view) view.classList.add('hidden');
                if (nav) nav.className = "w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-semibold text-slate-400 hover:bg-slate-800 hover:text-white transition";
            });
            const activeView = document.getElementById(`view-${tabId}`);
            const activeNav = document.getElementById(`nav-${tabId}`);
            if (activeView) activeView.classList.remove('hidden');
            if (activeNav) activeNav.className = "w-full flex items-center justify-between px-3 py-2.5 rounded-xl font-bold bg-slate-800 text-white transition";
        }

        function switchRole(role) {
            currentRole = role;
            ['receptionist', 'doctor', 'patient', 'admin'].forEach(r => {
                const btn = document.getElementById(`role-${r}`);
                if (btn) {
                    btn.className = (r === role)
                        ? "px-2.5 py-1 rounded-lg bg-slate-900 text-white text-[10px] shadow-2xs transition font-extrabold"
                        : "px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900 text-[10px] transition font-semibold";
                }
            });

            const navClinical = document.getElementById('nav-group-clinical');
            const navOps = document.getElementById('nav-group-operations');
            const navSys = document.getElementById('nav-group-system');
            const navRx = document.getElementById('nav-prescriptions');
            const exportBtn = document.getElementById('header-export-btn');

            if (role === 'receptionist') {
                navClinical.style.display = 'block';
                navRx.style.display = 'none';
                navOps.style.display = 'none';
                navSys.style.display = 'block';
                exportBtn.style.display = 'none';
                switchTab('dashboard');
            } else if (role === 'admin') {
                navClinical.style.display = 'block';
                navRx.style.display = 'flex';
                navOps.style.display = 'block';
                navSys.style.display = 'block';
                exportBtn.style.display = 'flex';
                switchTab('dashboard');
            } else if (role === 'doctor') {
                navClinical.style.display = 'block';
                navRx.style.display = 'flex';
                navOps.style.display = 'none';
                navSys.style.display = 'block';
                exportBtn.style.display = 'none';
                switchTab('prescriptions');
            } else if (role === 'patient') {
                navClinical.style.display = 'none';
                navOps.style.display = 'none';
                navSys.style.display = 'block';
                exportBtn.style.display = 'none';
                switchTab('selfcheck');
            }
        }

        function saveSlipOneClick(patientId) {
            const patient = appointments.find(a => a.id === patientId);
            if (!patient) return;

            const now = new Date();
            const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
            document.getElementById('slip-token-num').innerText = patient.id;
            document.getElementById('slip-barcode').innerText = `*${patient.id.replace('-', '')}*`;
            document.getElementById('slip-date').innerText = `${String(now.getDate()).padStart(2, '0')}-${months[now.getMonth()]}-${String(now.getFullYear()).slice(-2)}`;
            document.getElementById('slip-checkup-time').innerText = `${now.getMonth() + 1}/${now.getDate()}/${String(now.getFullYear()).slice(-2)} ${patient.slot}`;
            document.getElementById('slip-patient-name').innerText = patient.name.toUpperCase();
            document.getElementById('slip-patient-phone').innerText = patient.phone || "03013815237";
            document.getElementById('slip-remarks').innerText = patient.remarks || "-";
            document.getElementById('slip-fee-type').innerText = `${patient.payment || "FULL FEE"} (Rs. ${patient.fee ?? 500})`;
            document.getElementById('slip-user-role').innerText = currentRole.toUpperCase();

            const overlay = document.getElementById('pdf-capture-overlay');
            const element = document.getElementById('opd-pdf-slip-template');
            overlay.classList.remove('hidden');

            html2pdf().set({
                margin: [5, 5, 5, 5],
                filename: `OPD_Slip_${patient.id}_${patient.name.replace(/\s+/g, '_')}.pdf`,
                image: { type: 'jpeg', quality: 0.98 },
                html2canvas: { scale: 2, useCORS: true, scrollY: 0 },
                jsPDF: { unit: 'mm', format: [80, 145], orientation: 'portrait' }
            }).from(element).save().finally(() => overlay.classList.add('hidden'));
        }

        function queueRowHTML(a) {
            const feeVal = a.fee ?? 500;
            return `
                <tr class="hover:bg-slate-50 border-b border-slate-100">
                    <td class="p-4 font-mono font-extrabold text-blue-600">${a.id}</td>
                    <td class="p-4 font-bold text-slate-900">${a.name} <span class="text-slate-400 font-normal">(${a.age}/${a.gender})</span></td>
                    <td class="p-4 font-mono text-slate-600">${a.phone}</td>
                    <td class="p-4 font-bold text-slate-800">${a.slot}</td>
                    <td class="p-4">${renderReportsBadge(a)}</td>
                    <td class="p-4"><span class="px-2.5 py-1 rounded text-[10px] font-bold bg-emerald-100 text-emerald-800">${a.payment} • Rs. ${feeVal}</span></td>
                    <td class="p-4"><span class="px-2.5 py-1 rounded text-[10px] font-bold ${a.status === 'In-Consultation' ? 'bg-sky-100 text-sky-800 animate-pulse' : a.status === 'Completed' ? 'bg-slate-100 text-slate-600' : 'bg-amber-100 text-amber-800'}">${a.status}</span></td>
                    <td class="p-4 text-right space-x-1">
                        ${a.status === 'Waiting' ? `<button onclick="updateStatus('${a.id}', 'In-Consultation')" class="bg-blue-600 text-white px-2.5 py-1 rounded-lg text-[10px] font-bold hover:bg-blue-700">Call In</button>` : ''}
                        ${a.status === 'In-Consultation' ? `<button onclick="updateStatus('${a.id}', 'Completed')" class="bg-emerald-600 text-white px-2.5 py-1 rounded-lg text-[10px] font-bold hover:bg-emerald-700">Complete</button>` : ''}
                        <button onclick="saveSlipOneClick('${a.id}')" class="bg-rose-600 text-white px-2.5 py-1 rounded-lg text-[10px] font-bold hover:bg-rose-700"><i class="fa-solid fa-download"></i> Save Slip</button>
                        <button onclick="deleteAppointment('${a.id}')" class="text-red-600 hover:text-red-800 px-2 py-1 font-bold text-[10px]">Cancel</button>
                    </td>
                </tr>
            `;
        }

        function renderDashboard() {
            const waitingCount = appointments.filter(a => a.status === 'Waiting').length;
            const revenue = appointments.reduce((sum, a) => sum + (a.fee ?? 500), 0);

            document.getElementById('stat-revenue').innerText = `Rs. ${revenue}`;
            document.getElementById('stat-total').innerText = appointments.length;
            document.getElementById('stat-waiting').innerText = waitingCount;
            document.getElementById('badge-waiting-count').innerText = `${waitingCount} Waiting`;
            document.getElementById('badge-total-count').innerText = appointments.length;

            const activePatient = appointments.find(a => a.status === 'In-Consultation');
            const chamberBanner = document.getElementById('active-chamber-banner');
            if (activePatient) {
                chamberBanner.classList.remove('hidden');
                document.getElementById('active-chamber-patient').innerText = `${activePatient.name} (${activePatient.id})`;
            } else {
                chamberBanner.classList.add('hidden');
            }

            const lowStockItems = medicines.filter(m => m.stock <= 15);
            const alertBanner = document.getElementById('low-stock-alert-banner');
            if (lowStockItems.length > 0) {
                alertBanner.classList.remove('hidden');
                document.getElementById('low-stock-alert-text').innerText = `Low stock: ${lowStockItems.map(m => `${m.name} (${m.stock} left)`).join(', ')}`;
            } else {
                alertBanner.classList.add('hidden');
            }

            const query = (document.getElementById('global-search').value || '').toLowerCase().trim();
            const list = query
                ? appointments.filter(a => a.name.toLowerCase().includes(query) || a.id.toLowerCase().includes(query) || a.phone.includes(query))
                : appointments;

            document.getElementById('dash-table-body').innerHTML = list.map(queueRowHTML).join('');
        }

        function renderAppointments() {
            document.getElementById('appointments-table-body').innerHTML = appointments.map(a => `
                <tr class="hover:bg-slate-50 border-b border-slate-100">
                    <td class="p-4 font-mono font-bold text-blue-600">${a.id}</td>
                    <td class="p-4 font-bold text-slate-900">${a.name} (${a.age}/${a.gender})</td>
                    <td class="p-4 font-bold text-slate-800">${a.slot}</td>
                    <td class="p-4">${renderReportsBadge(a)}</td>
                    <td class="p-4"><span class="px-2.5 py-1 rounded text-[10px] font-bold bg-slate-100 text-slate-700">${a.status}</span></td>
                    <td class="p-4 text-right">
                        <button onclick="deleteAppointment('${a.id}')" class="text-red-600 font-bold hover:underline">Cancel</button>
                    </td>
                </tr>
            `).join('');
        }

        function renderOPDSlotsGrid() {
            const grid = document.getElementById('opd-slots-grid');
            grid.innerHTML = allOPDSlots.map(slot => {
                const booked = appointments.find(a => a.slot === slot);
                if (booked) {
                    return `<div class="p-3 rounded-xl border border-red-200 bg-red-50 text-red-700 flex flex-col items-center space-y-1 opacity-80"><span class="line-through text-xs font-bold">${slot}</span><span class="bg-red-600 text-white text-[9px] px-1.5 py-0.5 rounded font-black uppercase">Booked</span></div>`;
                }
                return `<div class="p-3 rounded-xl border border-emerald-200 bg-emerald-50 text-emerald-800 flex flex-col items-center space-y-1 cursor-pointer hover:bg-emerald-100 transition" onclick="openBookingModalWithSlot('${slot}')"><span class="text-xs font-bold">${slot}</span><span class="bg-emerald-600 text-white text-[9px] px-1.5 py-0.5 rounded font-black uppercase">Available</span></div>`;
            }).join('');
        }

        function renderPatients() {
            document.getElementById('patients-table-body').innerHTML = appointments.map(a => `
                <tr class="hover:bg-slate-50 border-b border-slate-100">
                    <td class="p-4 font-bold text-slate-900">${a.name} (${a.age}/${a.gender})</td>
                    <td class="p-4 font-mono font-bold text-blue-600">${a.id}</td>
                    <td class="p-4 font-mono text-slate-600">${a.phone}</td>
                    <td class="p-4">${renderReportsBadge(a)}</td>
                    <td class="p-4 text-slate-600">Sakrand Road, Nawabshah</td>
                    <td class="p-4 text-right">
                        <button onclick="openVipPatientModal('${a.id}')" class="bg-slate-900 hover:bg-slate-800 text-white font-bold px-3 py-1.5 rounded-lg text-[10px]">View Record</button>
                    </td>
                </tr>
            `).join('');
        }

        function renderInventory() {
            document.getElementById('inventory-table-body').innerHTML = medicines.map(m => `
                <tr class="hover:bg-slate-50 border-b border-slate-100">
                    <td class="p-4 font-bold text-slate-900">${m.name}</td>
                    <td class="p-4 text-slate-600">${m.cat}</td>
                    <td class="p-4 font-bold text-emerald-600">Rs. ${m.price}</td>
                    <td class="p-4 font-mono text-slate-700">${m.stock} units</td>
                    <td class="p-4"><span class="px-2.5 py-1 rounded text-[10px] font-bold ${m.stock <= 15 ? 'bg-amber-100 text-amber-800' : 'bg-emerald-100 text-emerald-800'}">${m.stock <= 15 ? 'Low Stock' : 'In Stock'}</span></td>
                    <td class="p-4 text-right">
                        <button onclick="openRestockModal(${m.id})" class="bg-slate-100 hover:bg-slate-200 text-slate-800 font-bold px-2.5 py-1 rounded text-[10px]">Restock</button>
                    </td>
                </tr>
            `).join('');
        }

        function renderFinance() {
            const grossRev = appointments.reduce((sum, a) => sum + (a.fee ?? 500), 0);
            const totalExp = expenses.reduce((sum, ex) => sum + ex.amount, 0);

            document.getElementById('finance-gross-rev').innerText = `Rs. ${grossRev}`;
            document.getElementById('finance-total-exp').innerText = `Rs. ${totalExp}`;
            document.getElementById('finance-net-cash').innerText = `Rs. ${grossRev - totalExp}`;

            let html = appointments.map(a => `
                <tr class="hover:bg-slate-50 border-b border-slate-100">
                    <td class="p-4 font-bold text-emerald-600"><i class="fa-solid fa-arrow-down"></i> Income</td>
                    <td class="p-4 font-bold text-slate-900">${a.name} (${a.id})</td>
                    <td class="p-4 text-slate-600">${a.payment}</td>
                    <td class="p-4 text-right font-bold text-emerald-600">+ Rs. ${a.fee ?? 500}</td>
                </tr>
            `).join('');

            html += expenses.map(ex => `
                <tr class="hover:bg-slate-50 border-b border-slate-100">
                    <td class="p-4 font-bold text-rose-600"><i class="fa-solid fa-arrow-up"></i> Expense</td>
                    <td class="p-4 font-bold text-slate-900">${ex.desc}</td>
                    <td class="p-4 text-slate-600">${ex.cat}</td>
                    <td class="p-4 text-right font-bold text-rose-600">- Rs. ${ex.amount}</td>
                </tr>
            `).join('');

            document.getElementById('finance-table-body').innerHTML = html;
        }

        function populateRxPatientsSelect() {
            const select = document.getElementById('rx-patient-select');
            if (!select) return;
            select.innerHTML = appointments.map(a => `<option value="${a.id}">${a.name} (${a.id}) - ${a.slot}</option>`).join('');
            if (appointments[0]) {
                document.getElementById('preview-rx-patient-name').innerText = appointments[0].name;
            }
        }

        function renderAll() {
            document.getElementById('preview-rx-date').innerText = getTodayFormatted();
            renderDashboard();
            renderAppointments();
            renderOPDSlotsGrid();
            renderPatients();
            renderInventory();
            renderFinance();
            populateRxPatientsSelect();
        }

        function callNextPatient() {
            const nextPatient = appointments.find(a => a.status === 'Waiting');
            if (!nextPatient) {
                showToast("No waiting patients in queue.");
                return;
            }
            nextPatient.status = 'In-Consultation';
            saveData();
            showToast(`Calling ${nextPatient.name} (${nextPatient.id}) to chamber`);
        }

        function updateStatus(id, status) {
            const patient = appointments.find(a => a.id === id);
            if (patient) {
                patient.status = status;
                saveData();
                showToast(`Status updated: ${status}`);
            }
        }

        function deleteAppointment(id) {
            appointments = appointments.filter(a => a.id !== id);
            saveData();
            showToast("Token removed");
        }

        function openBookingModal(selectedSlot = null) {
            const select = document.getElementById('modal-patient-slot');
            const available = allOPDSlots.filter(slot => !appointments.some(a => a.slot === slot));
            select.innerHTML = available.length
                ? available.map(slot => `<option value="${slot}" ${selectedSlot === slot ? 'selected' : ''}>${slot}</option>`).join('')
                : `<option value="">No Slots Available Today</option>`;
            document.getElementById('modal-patient-reports').value = '';
            document.getElementById('modal-selected-reports-preview').innerText = '';
            document.getElementById('booking-modal').classList.remove('hidden');
        }

        function openBookingModalWithSlot(slot) {
            openBookingModal(slot);
        }

        function closeBookingModal() {
            document.getElementById('booking-modal').classList.add('hidden');
        }

        document.getElementById('modal-patient-reports').addEventListener('change', function(e) {
            const files = Array.from(e.target.files || []);
            document.getElementById('modal-selected-reports-preview').innerText = files.length
                ? `Attached (${files.length}): ${files.map(f => f.name).join(', ')}`
                : '';
        });

        async function handleBookingSubmit(e) {
            e.preventDefault();
            const name = document.getElementById('modal-patient-name').value.trim();
            const phone = document.getElementById('modal-patient-phone').value.trim();
            const age = document.getElementById('modal-patient-age').value || "30";
            const gender = document.getElementById('modal-patient-gender').value;
            const slot = document.getElementById('modal-patient-slot').value;
            const paymentSelect = document.getElementById('modal-patient-payment');
            const payment = paymentSelect.value;
            const fee = Number(paymentSelect.selectedOptions[0]?.dataset.fee ?? 500);
            const remarks = document.getElementById('modal-patient-remarks').value.trim();
            const uploadedReports = await readFilesAsDataURLs(document.getElementById('modal-patient-reports').files);

            if (!slot) {
                showToast("No available time slot selected");
                return;
            }

            const newId = `NX-${Math.floor(1000 + Math.random() * 9000)}`;
            appointments.unshift({
                id: newId, name, phone, age, gender, slot, payment, fee, remarks,
                status: 'Waiting', history: [], reports: uploadedReports
            });
            saveData();
            closeBookingModal();
            saveSlipOneClick(newId);
        }

        function openActionModal(type) {
            activeActionType = type;
            const title = document.getElementById('action-modal-title');
            const fields = document.getElementById('action-modal-fields');

            if (type === 'expense') {
                title.innerText = "Add Clinic Expense";
                fields.innerHTML = `
                    <div><label class="block font-bold mb-1">Description *</label><input id="act-desc" required placeholder="e.g. Electricity / Tea" class="w-full p-2.5 border rounded-xl"></div>
                    <div><label class="block font-bold mb-1">Amount (PKR) *</label><input id="act-amt" type="number" required placeholder="500" class="w-full p-2.5 border rounded-xl"></div>
                `;
            } else if (type === 'procedure') {
                title.innerText = "Add Patient Procedure / Billing";
                fields.innerHTML = `
                    <div><label class="block font-bold mb-1">Patient Name *</label><input id="act-pname" required placeholder="e.g. Bilal Ahmed" class="w-full p-2.5 border rounded-xl"></div>
                    <div><label class="block font-bold mb-1">Procedure *</label><input id="act-proc" required value="ECG Test" class="w-full p-2.5 border rounded-xl"></div>
                    <div><label class="block font-bold mb-1">Amount (PKR) *</label><input id="act-amt" type="number" required value="1000" class="w-full p-2.5 border rounded-xl"></div>
                `;
            } else if (type === 'medicine') {
                title.innerText = "Add New Medicine";
                fields.innerHTML = `
                    <div><label class="block font-bold mb-1">Medicine Name *</label><input id="act-mname" required placeholder="e.g. Brufen 400mg" class="w-full p-2.5 border rounded-xl"></div>
                    <div><label class="block font-bold mb-1">Price (PKR) *</label><input id="act-mprice" type="number" required value="50" class="w-full p-2.5 border rounded-xl"></div>
                    <div><label class="block font-bold mb-1">Initial Stock *</label><input id="act-mstock" type="number" required value="100" class="w-full p-2.5 border rounded-xl"></div>
                `;
            }
            document.getElementById('action-modal').classList.remove('hidden');
        }

        function openRestockModal(id) {
            const med = medicines.find(m => m.id === id);
            if (!med) return;
            activeActionType = 'restock';
            activeRestockId = id;
            document.getElementById('action-modal-title').innerText = `Restock: ${med.name}`;
            document.getElementById('action-modal-fields').innerHTML = `
                <p class="text-slate-500">Current stock: <strong>${med.stock} units</strong></p>
                <div><label class="block font-bold mb-1">Add Quantity *</label><input id="act-addstock" type="number" min="1" required value="50" class="w-full p-2.5 border rounded-xl"></div>
            `;
            document.getElementById('action-modal').classList.remove('hidden');
        }

        function closeActionModal() {
            document.getElementById('action-modal').classList.add('hidden');
        }

        function handleActionModalSubmit(e) {
            e.preventDefault();
            if (activeActionType === 'expense') {
                expenses.push({
                    id: Date.now(),
                    desc: document.getElementById('act-desc').value.trim(),
                    cat: "Operational",
                    amount: Number(document.getElementById('act-amt').value)
                });
                saveData();
                showToast("Expense added");
            } else if (activeActionType === 'procedure') {
                const name = document.getElementById('act-pname').value.trim();
                const proc = document.getElementById('act-proc').value.trim();
                const amt = Number(document.getElementById('act-amt').value);
                const newId = `NX-${Math.floor(1000 + Math.random() * 9000)}`;
                appointments.unshift({
                    id: newId, name, phone: "03013815237", age: "30", gender: "male",
                    slot: "08:00 PM", payment: proc, fee: amt, remarks: proc,
                    status: "Completed", history: [], reports: []
                });
                saveData();
                showToast("Procedure billed");
            } else if (activeActionType === 'medicine') {
                medicines.push({
                    id: Date.now(),
                    name: document.getElementById('act-mname').value.trim(),
                    cat: "General",
                    price: Number(document.getElementById('act-mprice').value),
                    stock: Number(document.getElementById('act-mstock').value)
                });
                saveData();
                showToast("Medicine added");
            } else if (activeActionType === 'restock') {
                const med = medicines.find(m => m.id === activeRestockId);
                if (med) {
                    med.stock += Number(document.getElementById('act-addstock').value);
                    saveData();
                    showToast(`${med.name} restocked`);
                }
            }
            closeActionModal();
        }

        function openVipPatientModal(id) {
            const patient = appointments.find(a => a.id === id);
            if (!patient) return;

            document.getElementById('vip-avatar').innerText = patient.name.split(' ').map(n => n[0]).join('').toUpperCase().slice(0, 2);
            document.getElementById('vip-name').innerText = patient.name;
            document.getElementById('vip-id').innerText = `${patient.id} • ${patient.age} yrs • ${patient.gender}`;
            document.getElementById('vip-phone').innerText = patient.phone;
            document.getElementById('vip-next-app').innerText = patient.slot;
            document.getElementById('vip-payment-type').innerText = patient.payment;
            document.getElementById('vip-fee-display').innerText = `Rs. ${patient.fee ?? 500}`;

            const historyEl = document.getElementById('vip-history-list');
            historyEl.innerHTML = (patient.history && patient.history.length)
                ? patient.history.map(h => `<div class="bg-white p-3 rounded-lg border border-slate-200"><div class="flex justify-between font-bold"><span>${h.diagnosis}</span><span class="text-slate-400 text-[10px]">${h.date}</span></div><p class="font-mono text-[11px] text-slate-600 whitespace-pre-line mt-1">${h.medicines}</p></div>`).join('')
                : `<p class="text-slate-400 italic">No past prescriptions recorded.</p>`;

            const repsEl = document.getElementById('lab-reports-list');
            repsEl.innerHTML = (patient.reports && patient.reports.length)
                ? patient.reports.map((r, idx) => `<button type="button" onclick="openReportPreview('${patient.id}', ${idx})" class="bg-emerald-50 border border-emerald-200 hover:bg-emerald-100 text-emerald-800 px-3 py-1.5 rounded-lg flex items-center gap-1.5 font-bold text-[11px]"><i class="fa-solid fa-file-medical text-emerald-600"></i><span>${r.name}</span></button>`).join('')
                : `<span class="text-slate-400 italic">No reports attached during booking.</span>`;

            document.getElementById('vip-patient-modal').classList.remove('hidden');
        }

        function closeVipPatientModal() {
            document.getElementById('vip-patient-modal').classList.add('hidden');
        }

        function trackTokenSelf() {
            const query = document.getElementById('self-track-input').value.trim().toUpperCase();
            const box = document.getElementById('self-track-result');
            const digits = query.replace(/[^0-9]/g, '');
            const found = appointments.find(a => a.id.toUpperCase() === query || (digits.length >= 4 && a.phone.replace(/[^0-9]/g, '').includes(digits)));
            const inChamber = appointments.find(a => a.status === 'In-Consultation');

            box.classList.remove('hidden');
            const chamberHTML = inChamber
                ? `<div class="bg-slate-900 text-white p-3 rounded-xl flex justify-between items-center"><span class="text-[11px] text-emerald-400 font-bold">In Chamber:</span><span class="font-mono font-black text-amber-300 text-xs">${inChamber.id}</span></div>`
                : `<div class="bg-slate-100 text-slate-600 p-2.5 rounded-xl font-bold text-[11px] text-center">Chamber Ready</div>`;

            if (!found) {
                box.innerHTML = `${chamberHTML}<p class="text-red-600 font-bold text-center py-2">Token or Phone not found.</p>`;
                return;
            }

            const ahead = appointments.filter(a => a.status === 'Waiting').findIndex(a => a.id === found.id);
            box.innerHTML = `
                ${chamberHTML}
                <div class="p-4 bg-blue-50/60 rounded-xl border border-blue-200 space-y-2">
                    <div class="flex justify-between items-center">
                        <h4 class="font-extrabold text-slate-900">${found.id} - ${found.name}</h4>
                        <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-amber-100 text-amber-800">${found.status}</span>
                    </div>
                    <p class="text-slate-600 text-[11px]">Slot: <strong>${found.slot}</strong> • Reports: <strong>${(found.reports || []).length}</strong></p>
                    ${found.status === 'Waiting' && ahead >= 0 ? `<p class="text-emerald-700 font-bold text-[11px]">Patients Ahead: ${ahead}</p>` : ''}
                    <button onclick="saveSlipOneClick('${found.id}')" class="w-full mt-2 bg-rose-600 hover:bg-rose-700 text-white font-extrabold py-2.5 rounded-xl text-xs flex items-center justify-center gap-2">
                        <i class="fa-solid fa-download"></i><span>Download OPD Slip (PDF)</span>
                    </button>
                </div>
            `;
        }

        function handleRxFormSubmit(e) {
            e.preventDefault();
            const patientId = document.getElementById('rx-patient-select').value;
            const diagnosis = document.getElementById('rx-diagnosis').value.trim();
            const meds = document.getElementById('rx-medicines').value.trim();
            const patient = appointments.find(a => a.id === patientId);
            if (!patient) return;

            document.getElementById('preview-rx-patient-name').innerText = patient.name;
            document.getElementById('preview-rx-date').innerText = getTodayFormatted();
            document.getElementById('preview-rx-diag-text').innerText = diagnosis;
            document.getElementById('preview-rx-meds-list').innerText = meds;

            patient.history = patient.history || [];
            patient.history.unshift({ date: getTodayFormatted(), diagnosis, medicines: meds });
            saveData();
            showToast(`Rx saved to ${patient.name}'s record`);
        }

        function exportToCSV() {
            let csv = "Token ID,Patient Name,Phone,Slot Time,Payment,Fee (PKR),Status\n";
            appointments.forEach(a => {
                csv += `${a.id},"${a.name}",${a.phone},${a.slot},"${a.payment}",${a.fee ?? 500},${a.status}\n`;
            });
            const link = document.createElement("a");
            link.href = encodeURI("data:text/csv;charset=utf-8," + csv);
            link.download = `Nexora_Report_${getTodayFormatted()}.csv`;
            document.body.appendChild(link);
            link.click();
            link.remove();
        }

        window.onload = function() {
            renderAll();
            switchRole('receptionist');
        };
    </script>
</body>
</html>
"""

components.html(CLINIC_HTML, height=980, scrolling=True)
