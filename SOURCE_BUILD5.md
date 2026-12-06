# Safety First Teleassistenza — sorgenti Build 5

Software derivato da RustDesk 1.5.3, GNU AGPL v3. Licenza: [LICENCE](LICENCE). Il software è fornito senza garanzia nei termini della licenza. Gli utenti possono copiare, modificare e ridistribuire il software secondo tali termini.

## Identificazione

- Commit compilato: `f548c8a2583cd19149fc2f903bb2c18794e21aeb`
- [Sorgenti esatti](https://github.com/areali82/SafetyFirstAssistenza/tree/f548c8a2583cd19149fc2f903bb2c18794e21aeb)
- [Workflow di compilazione](https://github.com/areali82/SafetyFirstAssistenza/blob/f548c8a2583cd19149fc2f903bb2c18794e21aeb/.github/workflows/safetyfirst-baseline.yml)
- [Esecuzione GitHub Actions](https://github.com/areali82/SafetyFirstAssistenza/actions/runs/47660645149)
- Windows x64, 6 dicembre 2026; eseguibile originale non firmato: 29086208 byte; SHA256 A6E9097928AD496B730FC4101A32B79E11D1C664F6B2A7DB3AFAF973E533E53C.

## Recupero sorgenti

```sh
git clone https://github.com/areali82/SafetyFirstAssistenza.git
cd SafetyFirstAssistenza
git checkout f548c8a2583cd19149fc2f903bb2c18794e21aeb
git submodule update --init --recursive
```

Consultare il workflow sopra per toolchain, dipendenze, patch, branding e packaging portatile. Il workflow Windows x64 è la procedura utilizzata per la build; la riproducibilità indipendente e la disponibilità completa dei sorgenti delle dipendenze sono ancora da verificare. La firma digitale non è necessaria per compilare una propria copia.

## Attribuzione

Progetto originale: https://github.com/rustdesk/rustdesk — copyright originali conservati. Modifiche Safety First S.r.l., 2026. Vedere [registro modifiche](CHANGES_SAFETYFIRST.md).
