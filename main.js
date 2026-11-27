/**
 * National Homoeo Store, Raichur - Main JavaScript
 * Handles navigation, appointment form date restrictions, and medicine enquiry modal.
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Menu Toggle
  const mobileToggle = document.getElementById('mobileMenuToggle');
  const navLinks = document.getElementById('navLinks');

  if (mobileToggle && navLinks) {
    mobileToggle.addEventListener('click', () => {
      navLinks.classList.toggle('show');
      const isExpanded = navLinks.classList.contains('show');
      mobileToggle.setAttribute('aria-expanded', isExpanded);
    });
  }

  // 2. Appointment Form: Set minimum date to today
  const dateInput = document.getElementById('preferred_date');
  if (dateInput) {
    const today = new Date().toISOString().split('T')[0];
    dateInput.setAttribute('min', today);
  }

  // 3. Medicine Enquiry Modal Handling
  const enquiryModal = document.getElementById('enquiryModal');
  const modalMedicineName = document.getElementById('modalMedicineName');
  const modalMedicineInput = document.getElementById('modalMedicineInput');
  const closeModalBtn = document.getElementById('closeModalBtn');
  const cancelModalBtn = document.getElementById('cancelModalBtn');

  // Open modal when any "Ask about this medicine" button is clicked
  const askButtons = document.querySelectorAll('.btn-ask-medicine');
  askButtons.forEach(button => {
    button.addEventListener('click', (e) => {
      e.preventDefault();
      const medicineName = button.getAttribute('data-medicine-name') || 'Medicine';
      
      if (modalMedicineName) {
        modalMedicineName.textContent = medicineName;
      }
      if (modalMedicineInput) {
        modalMedicineInput.value = medicineName;
      }
      if (enquiryModal) {
        enquiryModal.classList.add('active');
        document.body.style.overflow = 'hidden'; // Prevent background scrolling
      }
    });
  });

  // Function to close enquiry modal
  const closeModal = () => {
    if (enquiryModal) {
      enquiryModal.classList.remove('active');
      document.body.style.overflow = '';
    }
  };

  if (closeModalBtn) closeModalBtn.addEventListener('click', closeModal);
  if (cancelModalBtn) cancelModalBtn.addEventListener('click', closeModal);

  // Close when clicking outside modal card
  if (enquiryModal) {
    enquiryModal.addEventListener('click', (e) => {
      if (e.target === enquiryModal) {
        closeModal();
      }
    });
  }

  // Close on Escape key press
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && enquiryModal && enquiryModal.classList.contains('active')) {
      closeModal();
    }
  });
});
