# socialprescribing/opencareq-quantum-card-pp

## Resumen

OpenCareQ (`v6.4.0`) es un artefacto de investigación publicado por Arun Nadarasa (Mid and South Essex NHS Foundation Trust, INALYN CIC, ISPPA y Association for Clinical Quantum) bajo el identificador `socialprescribing/opencareq-quantum-card-pp` en Hugging Face. No se trata de un modelo de lenguaje en el sentido convencional: el repositorio empaqueta una "quantum card" jerárquica que sintetiza tres estándares de documentación (la Quantum Model Card de Everitt y Ji, la Model Card++ de NVIDIA con taxonomía CycloneDX y el marco CSC-QT de Curistica) para describir un compilador clínico cuántico de sala limpia orientado a rutas de atención vecinal del NHS.

El artefacto declara explícitamente su estado operativo como "solo para investigación, simulación en modo sombra y diseño de ensayos pre-registrados", y advierte que no es un dispositivo médico certificado (Non-SaMD). Su ámbito geográfico es el Reino Unido, cubriendo las 42 ICB estatutarias de NHS England, con despliegue de cómputo Zero-PID en `eu-west`. La licencia principal es CC BY-NC-SA 4.0 para documentación y tarjetas, con componentes adicionales bajo PolyForm-Noncommercial-1.0.0, CC BY 4.0, CC0-1.0 y UK OGL v3.0.

El interés actual del artefacto reside en su propuesta de formato: combina subcards de sesgo, explicabilidad, privacidad y seguridad con un QBOM CycloneDX 1.6 y vinculación estatutaria a las normas NHS DCB0129/DCB0160. Los datos declarados incluyen 925 verificaciones de paridad sin ajuste sobre 200 estructuras PDB, 42 trayectorias 4D, 73 recibos ML-DSA-65 de NIST y un ahorro estimado de +155 120 millones de libras anuales en modo sombra sobre las 42 ICB. No se ha publicado información sobre arquitectura de red neuronal, parámetros, contexto ni pesos en el material disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo neuronal; artefacto de documentación cuántica (quantum card jerárquica con entidades ENT-01 a ENT-04) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-NC-SA 4.0 (documentación y tarjetas); componentes bajo PolyForm-Noncommercial-1.0.0, CC BY 4.0, CC0-1.0 y UK OGL v3.0 |
| Formato de pesos | No disponible (no se publican pesos; el artefacto incluye binarios HUGR de 4 536 B y 5 579 B para circuitos de 6q y 8q) |

## Arquitectura y entrenamiento

El artefacto no describe una red neuronal entrenada. Su estructura interna es una "quantum card" jerárquica que documenta cuatro entidades hijo (`ENT-01` a `ENT-04`). `ENT-01` describe un circuito cuántico dinámico basado en compuertas (quantum comb no markoviano) compilado mediante Quantinuum Guppy 1.0 a binarios portables HUGR, con post-selección de paridad GF(2) sobre ancillas y ramificación condicional a mitad de circuito para farmacogenómica hepática. `ENT-02` describe un simulador serverless NVIDIA CUDA-Q 0.17.0 desplegado en Modal `eu-west` sobre 24 vCPU x86_64 con OpenMP y soporte opcional de GPU L4, ejecutando combs de Stinespring de 26 qubits y HUBOs cúbicos NHS de 75 qubits.

El "entrenamiento" declarado no es un entrenamiento de pesos, sino un proceso de verificación y falsación: 925 de 925 comprobaciones de paridad sin ajuste (`100 %`) sobre 200 estructuras RCSB PDB y 42 trayectorias 4D a 310,15 K; convergencia cruzada entre seis plataformas (`SC-OO-TR-SqTTN`, `pyblock2 SU(2) DMRG(M=512)`, kernel `U1-CC-QE4`, `NL-HDQI-FB-DCQO` de 52 qubits, `Haiqu 1.8.2` con Chromobius y Helios-1E-lite con Iceberg, y doble Heron en `ibm_kingston` e `ibm_fez`). Se declaran además 408 casos G1–G204 con 5 712 evaluaciones deterministas y cero daños, y 73 recibos criptográficos ML-DSA-65. La validación farmacocinética fundacional reporta un GMFE de 1,2423 y un GMFE de CKM+PGx de 1,0701, ambos con el 100 % dentro de un factor de 2.

## Capacidades

- Compilación de rutas de atención clínica (`CarePathway`) combinando suelos clásicos exactos con cuatro backends cuánticos verificados.
- Simulación de circuitos cuánticos de compuertas mediante CUDA-Q (`target='qpp-cpu'`, statevector FP64) y ejecución de HUBOs cúbicos NHS de 75 qubits.
- Compilación de combs cuánticos dinámicos a binarios HUGR portables con ramificación condicional a mitad de circuito y post-selección de paridad GF(2).
- Modelado farmacocinético de hepatocitos mediante ODE PBPK RK4 de 9 estados y MPO de tensor de proceso canónico derecho (`chi = 16`, TVD = 2,7e-5 a kappa = 0).
- Generación de recibos criptográficos ML-DSA-65 (NIST FIPS 204) para trazabilidad de verificaciones.
- Documentación estructurada conforme a DCB0129/DCB0160 con indicadores CSC-QT (siete indicadores `H-OCQ-01..07` abiertos, sin puntuación numérica CSC-QT calculada).
- Emisión de QBOM CycloneDX 1.6 y subcards de sesgo, explicabilidad, privacidad y seguridad.
- No se declaran capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Diseño de ensayos clínicos pre-registrados: el artefacto documenta un diseño stepped-wedge (`OPENCAREQ-SW-MSE`) con ENBS de +2,449 millones de libras sobre 25 PCN y resolución en las 42 ICB, utilizable como plantilla de justificación económica y estadística.
- Evaluación económica sanitaria en modo sombra: el stack determinista NICE PMG36 NHS/PSS sobre las 42 ICB permite estimar impacto presupuestario (+155 120 millones de libras anuales declarados) sin exponer datos de pacientes (`phi_present = False`).
- Auditoría de seguridad clínica de software sanitario: la vinculación a DCB0129/DCB0160 y los análisis FMEA de dos niveles (RPN 48 y 54, banda residual tolerable) sirven como modelo de expediente de gestión de riesgos.
- Verificación de estructuras moleculares: las 200 estructuras PDB y 42 trayectorias 4D con paridad sub-Ångström (hasta 0,80 Å) pueden reproducirse como banco de pruebas de kernels cuánticos y clásicos.
- Simulación cuántica serverless en la nube: el despliegue Modal `eu-west` con CUDA-Q permite ejecutar combs de Stinespring de 26 qubits y HUBOs de 75 qubits sin infraestructura propia.
- Trazabilidad y cadena de custodia documental: los 73 recibos ML-DSA-65 y los prefijos sellados (por ejemplo `50a5e60176d71060`) permiten verificar la integridad de artefactos en auditorías regulatorias.
- Formación y transferencia de formato: el artefacto puede usarse como referencia para redactar quantum cards que sinteticen Everitt y Ji, Model Card++ y CSC-QT en un único documento.

## Benchmarks y rendimiento

| Métrica | Valor medido | Referencia clásica | Límite fundamental |
|---|---|---|---|
| Paridad sin ajuste (v6.4.0) | 925/925 (100 %) | No disponible | No disponible |
| GMFE farmacocinético 4 cohortes | 1,2423 | No disponible | 100 % dentro de factor 2 |
| GMFE CKM+PGx | 1,0701 | No disponible | 100 % dentro de factor 2 |
| Reducción de inversión de ranking ASPS | −44,57 % (96,82 % supervivencia de paridad a p2 = 2,5e-3) | Circuito ruidoso sin síndrome GF(2) | Cero inversiones bajo umbral tolerante a fallos |
| TVD del MPO de tensor de proceso | 2,7e-5 a kappa = 0 | — | Suelo CPTP exacto = 0,0000 |
| Umbral de cruce TVD > 0,01 | kappa_crit = 0,30 | — | — |
| INMB basal CKM+PGx (42 ICB) | +299,23 M £/año | — | — |
| Diálisis evitada (10 años, KDIGO ESKD) | 18 741,7 pacientes-año | — | — |
| PSA CEAC | 91,5 % | — | — |
| ENBS ensayo stepped-wedge | +2,449 M £ (25 PCN, 42/42 ICB) | — | — |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- No aplica VRAM para inferencia de un modelo neuronal: no se publican pesos ni parámetros.
- `ENT-01` declara como objetivo físico un sistema de iones atrapados con 6 a 8 qubits lógicos/físicos (modelo de hiperfina `171Yb+` / `137Ba+`, backends `Helios-1E-lite` / `H2`), con acoplamiento all-to-all.
- `ENT-02` declara ejecución serverless en Modal `eu-west` sobre 24 vCPU x86_64 con OpenMP, con soporte opcional de GPU NVIDIA L4 mediante `--gpu L4`.
- El simulador CUDA-Q 0.17.0 (`cuda-quantum-cu12==0.17.0`) requiere CUDA 12 para el target GPU; el target `qpp-cpu` funciona en CPU con statevector FP64.
- Cabe en GPU de consumo únicamente en la medida en que el backend L4 de Modal lo permita; no se especifican requisitos para RTX 4090, A100 o H100.
- Opciones de despliegue documentadas: Modal (serverless), CUDA-Q, Quantinuum Guppy/HUGR, IBM Heron (`ibm_kingston`, `ibm_fez`), Haiqu 1.8.2 y Tierkreis 3.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Ámbito | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenCareQ v6.4.0 (`socialprescribing/opencareq-quantum-card-pp`) | Quantum card jerárquica + compilador clínico cuántico | NHS England, 42 ICB | CC BY-NC-SA 4.0 + componentes | Hugging Face, 0 descargas |
| Quantum Model Card (Everitt y Ji, arXiv:2412.13151) | Estándar de documentación de modelos cuánticos | Genérico | No disponible | Paper |
| NVIDIA Model Card++ | Estándar de documentación de modelos | Genérico | CC0-1.0 (esquema) | Público |
| Curistica CSC-QT (Oskrochi y Grimes 2026) | Marco de indicadores de seguridad clínica | NHS (DCB0129/DCB0160) | CC BY 4.0 | Paper |

No se dispone de modelos comparables de la misma categoría con parámetros, contexto y rendimiento medibles en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico certificado (Non-SaMD); su uso está restringido a investigación, simulación en modo sombra y diseño de ensayos pre-registrados.
- No se publican pesos, parámetros, contexto ni arquitectura de red neuronal; no puede evaluarse como modelo de lenguaje.
- La licencia CC BY-NC-SA 4.0 y PolyForm-Noncommercial-1.0.0 prohíben el uso comercial de los componentes originales sin licencia adicional.
- El artefacto declara `0` puntuación numérica CSC-QT calculada y siete indicadores `H-OCQ-01..07` abiertos, por lo que la evaluación de seguridad clínica está incompleta.
- Las cifras económicas (+155 120 M £/año, +299,23 M £/año, +2,449 M £ ENBS) provienen de un stack determinista en modo sombra y no de resultados observados en producción.
- El alcance geográfico y regulatorio se limita al Reino Unido (NHS England, 42 ICB); su aplicabilidad fuera de ese marco no está documentada.
- El idioma declarado es únicamente inglés.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validación independiente por terceros.
- Riesgo de alucinación y sesgos: no evaluables al no tratarse de un modelo generativo; no se declaran subcards de sesgo con métricas cuantitativas.
- Algunas referencias del material (por ejemplo `arXiv:2611.18440` y autores con año 2026) no son verificables de forma independiente con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/socialprescribing/opencareq-quantum-card-pp
- Dataset asociado: https://huggingface.co/datasets/socialprescribing/opencareq-nhs-42icb-atlas
- Paper Quantum Model Card (Everitt y Ji): https://arxiv.org/abs/2412.13151
- Paper referenciado arXiv:2611.18440: https://arxiv.org/abs/2611.18440
- NVIDIA Model Card++: no disponible en la información proporcionada
- CycloneDX Property Taxonomy v1.0.0: no disponible en la información proporcionada
- Curistica CSC-QT (Oskrochi y Grimes 2026): no disponible en la información proporcionada
- Quantinuum Guppy / HUGR: no disponible en la información proporcionada
- NVIDIA CUDA-Q 0.17.0: no disponible en la información proporcionada
- Modal: no disponible en la información proporcionada
