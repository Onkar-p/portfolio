
document.addEventListener("DOMContentLoaded", () => {
  // NAVBAR SCROLL EFFECT
  const navbar = document.getElementById("navbar");
  const backToTop = document.getElementById("backToTop");

  function handleScroll() {
    const scrolled = window.scrollY > 40;

    navbar.classList.toggle("scrolled", scrolled);
    backToTop.classList.toggle("visible", window.scrollY > 400);
  }

  window.addEventListener("scroll", handleScroll);
  handleScroll();

  // MOBILE NAVIGATION
  const hamburger = document.getElementById("hamburger");
  const navLinks = document.getElementById("navLinks");

  hamburger.addEventListener("click", () => {
    const isOpen = navLinks.classList.toggle("open");

    hamburger.setAttribute("aria-expanded", String(isOpen));
  });

  navLinks.querySelectorAll("a").forEach(link => {
    link.addEventListener("click", () => {
      navLinks.classList.remove("open");
      hamburger.setAttribute("aria-expanded", "false");
    });
  });

  // TYPEWRITER EFFECT
  const typewriter = document.getElementById("typewriter");

  const roles = [
    "Machine Learning Engineer",
    "Data Analyst",
    "Data Scientist",

  ];

  let roleIndex = 0;
  let characterIndex = 0;
  let deleting = false;

  function typeEffect() {
    const currentRole = roles[roleIndex];

    if (!deleting) {
      typewriter.textContent =
        currentRole.substring(0, characterIndex + 1);

      characterIndex++;

      if (characterIndex === currentRole.length) {
        deleting = true;
        setTimeout(typeEffect, 1400);
        return;
      }
    } else {
      typewriter.textContent =
        currentRole.substring(0, characterIndex - 1);

      characterIndex--;

      if (characterIndex === 0) {
        deleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
      }
    }

    setTimeout(typeEffect, deleting ? 45 : 85);
  }

  typeEffect();

  // ACTIVE NAVIGATION LINK
  const sections = document.querySelectorAll("main section[id]");
  const navigationLinks = document.querySelectorAll(".nav-link");

  const sectionObserver = new IntersectionObserver(
    entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          navigationLinks.forEach(link => {
            link.classList.toggle(
              "active",
              link.getAttribute("href") === `#${entry.target.id}`
            );
          });
        }
      });
    },
    {
      rootMargin: "-35% 0px -55% 0px"
    }
  );

  sections.forEach(section => sectionObserver.observe(section));

  // CERTIFICATE MODAL
  const modal = document.getElementById("certificateModal");
  const certificateImage = document.getElementById("certificateImage");
  const certificateTitle = document.getElementById("certificateTitle");
  const openFullCertificate =
    document.getElementById("openFullCertificate");
  const closeCertificate =
    document.getElementById("closeCertificate");

  document.querySelectorAll("[data-certificate]").forEach(button => {
    button.addEventListener("click", () => {
      const imagePath = button.dataset.certificate;
      const title = button.dataset.title;

      certificateImage.src = imagePath;
      certificateTitle.textContent = title;
      openFullCertificate.href = imagePath;

      modal.classList.add("show");
      modal.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
    });
  });

  function closeModal() {
    modal.classList.remove("show");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";

    certificateImage.src = "";
    openFullCertificate.href = "#";
  }

  closeCertificate.addEventListener("click", closeModal);

  modal.addEventListener("click", event => {
    if (event.target === modal) {
      closeModal();
    }
  });

  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && modal.classList.contains("show")) {
      closeModal();
    }
  });

  // BACK TO TOP
  backToTop.addEventListener("click", () => {
    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  });

  // CONTACT FORM
  // Uses the visitor's email application to send the message.
  // Replace this with a backend or form service if you want
  // messages submitted directly from the website.
  const contactForm = document.getElementById("contactForm");
  const formNote = document.getElementById("formNote");

  contactForm.addEventListener("submit", event => {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const message = document.getElementById("message").value.trim();

    if (!name || !email || !message) {
      formNote.textContent = "Please complete all fields.";
      return;
    }

    const subject = encodeURIComponent(
      `Portfolio message from ${name}`
    );

    const body = encodeURIComponent(
      `Name: ${name}\nEmail: ${email}\n\nMessage:\n${message}`
    );

    const mailtoLink =
      `mailto:onkarpurjalkar90.40@gmail.com?subject=${subject}&body=${body}`;

    window.location.href = mailtoLink;

    formNote.textContent =
      "Your email application should open with your message ready to send.";
  });
});
