/* Yilga : script du site. Menu sur téléphone. */
(function () {
  const menu = document.querySelector('.entete__menu');
  const liens = document.querySelector('.entete__liens');
  if (!menu || !liens) return;
  const ouvrir = (etat) => {
    menu.setAttribute('aria-expanded', String(etat));
    document.body.classList.toggle('menu-ouvert', etat);
  };
  menu.addEventListener('click', () => ouvrir(menu.getAttribute('aria-expanded') !== 'true'));
  liens.addEventListener('click', (e) => { if (e.target.closest('a')) ouvrir(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') ouvrir(false); });
})();
