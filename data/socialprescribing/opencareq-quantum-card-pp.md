# socialprescribing/opencareq-quantum-card-pp

## Resumen

OpenCareQ (`v6.6.0`) es un sistema de compilación cuántica clínica de "sala limpia" orientado a enrutar vías de atención vecinal del NHS (National Health Service británico) sobre bases clásicas exactas y cuatro backends cuánticos verificados. Lo desarrolla Arun Nadarasa (Mid and South Essex NHS Foundation Trust, INALYN CIC, ISPPA y Association for Clinical Quantum), con despliegue previsto en Reino Unido (42 ICB estatutarios de NHS England) y EMEA en cómputo `eu-west` sin datos identificativos de paciente (Zero-PID).

No es un modelo de lenguaje ni una red neuronal: es un paquete de artefactos (tarjetas de modelo cuántico, binarios HUGR compilados con Guppy 1.0, kernels CUDA-Q, taxonomía CycloneDX 1.6 de QBOM y documentación de conformidad) que sintetiza tres estándares: la Quantum Model Card de Everitt y Ji (`arXiv:2412.13151`), el esquema NVIDIA Model Card++ con CycloneDX `v1.0.0` y el marco CSC-QT de Oskrochi y Grimes (2026) enlazado a las normas estatutarias NHS DCB0129 y DCB0160.

Es relevante porque propone una metodología de documentación y verificación reproducible para sistemas cuánticos de uso clínico, con afirmaciones verificables (paridad determinista, reducción de inversiones de ranking mediante post-selección de síndrome GF(2), diagramas de fallos FMEA) y una declaración explícita de estado: solo para investigación, simulación en modo sombra y diseño de ensayos pre-registrados, no como producto sanitario certificado (Non-SaMD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto: modelos cuánticos de puertas dinámicas (Quantum Comb de Chiribella-Pollock con post-selección de síndrome GF(2)) compilados a HUGR mediante Guppy 1.0, más simulación clásica con CUDA-Q 0.17.0 sobre estado vectorial FP64 (`target='qpp-cpu'`) |
| Parametros totales | no disponible (no es un modelo de parametros neuronales; los artefactos cuantitativos son 6 q y 8 q en ENT-01 y simulacion de 26 q y 75 q en ENT-02) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | CC BY-NC-SA 4.0 (documentacion, tarjetas y figuras); PolyForm-Noncommercial-1.0.0 (software y configuraciones originales); CC BY 4.0 (indicadores CSC-QT); CC0-1.0 (esquema NVIDIA Model Card++ y PDB de RCSB); UK OGL v3.0 (datos PCN) |
| Formato de pesos | no disponible (artefactos en HUGR, 4.536 B para 6 q y 5.579 B para 8 q; recibos ML-DSA-65 NIST FIPS 204) |

## Arquitectura y entrenamiento

OpenCareQ no se entrena con datasets convencionales; el entrenamiento del sistema corresponde a la verificacion contra 200 estructuras experimentales RCSB PDB y 42 trayectorias 4D de 16 fotogramas a 310,15 K, con paridad sin ajuste de 925/925 (100%) y 42 por debajo del angstrom. La componente cuantica principal (`ENT-01`) es un circuito de puertas dinamico con ramificacion condicional mid-circuit (`measure(q_pgx).read()`, `project_z`, `reset`) y ancilla de paridad GF(2) para post-seleccion (ASPS). Se compila con Guppy 1.0 a binarios HUGR portables de 6 y 8 qubits logicos/fisicos dirigidos a iones atrapados de tipo `171Yb+` o `137Ba+` con conectividad total (`Helios-1E-lite` / `H2`).

La componente de simulacion (`ENT-02`) es un contenedor serverless de Modal en `eu-west` con 24 vCPU x86_64 OpenMP (con opcion `--gpu L4`), que ejecuta combs de Stinespring de 26 qubits y HUBOs cubicos NHS de 75 qubits usando CUDA-Q 0.17.0 (`cuda-quantum-cu12`). El sistema incluye ademas comparativas clasicas de referencia: alternativa clasica de 9 estados RK4 hepatocito PBPK (`GMFE = 1.2423`) y MPO de tensor de proceso canonico a la derecha (`chi = 16`, `TVD = 2,7e-5` con kappa=0, superando el umbral `TVD > 0,01` con `kappa_crit = 0,30`). Se documentan 73 recibos de firma ML-DSA-65 y 42 ICB resueltos sobre Modal `eu-west`; no se mencionan fases de RLHF ni DPO.

## Capacidades

- Compilacion cuantica dinamica mid-circuit con ramificacion condicional basada en mediciones intermedias.
- Post-seleccion de sindrome GF(2) para reducir inversiones de ranking (`-44,57%`, con supervivencia de paridad del `96,82%` a `p2 = 2,5e-3`).
- Simulacion de combs de Stinespring de hasta 26 qubits y HUBOs cubicos de 75 qubits en contenedor serverless.
- Emision de recibos criptograficos firmados con ML-DSA-65 (NIST FIPS 204).
- Documentacion conforme a tres estandares de tarjeta de modelo cuantico y QBOM CycloneDX 1.6.
- Enrutado de vias de atencion vecinal del NHS sobre 42 ICB con pila NICE PMG36 en modo sombra.
- Analisis farmacogenetico simulado (CYP2C19, valore de informacion `evaluate_nice_dg59_cyp2c19_voi`) y combinacion CKM+PGx.
- Diseno de ensayos escalonados (stepped-wedge) mediante analisis EVSI (`OPENCAREQ-SW-MSE`, 25 PCN, `ENBS = +£2,449M`).
- FMEA de dos niveles para riesgos cuanticos (`FMEA-Q1 RPN=48`, `FMEA-Q2 RPN=54`).
- No soporta tool calling ni es un modelo de lenguaje; no tiene capacidades de vision o audio.

## Casos de uso

- Simulacion en modo sombra de vias de atencion NHS: el sistema ejecuta en paralelo las rutas clínicas reales y las alternativas cuantizadas, permitiendo medir el efecto contrafactual sobre las 42 ICB sin intervenir en la atencion real ni exponer datos PII (entorno Zero-PID).
- Diseno y valoracion de ensayos escalonados: el modulo EVSI (`OPENCAREQ-SW-MSE`) calcula el valor esperado de informacion para 25 PRIMARY CARE NETWORKS y decide el orden de despliegue, util para comites de investigacion que deben justificar priorizacion.
- Documentacion regulatoria de sistemas cuanticos sanitarios: el paquete entrega tarjetas conformes a `arXiv:2412.13151`, NVIDIA Model Card++ y CSC-QT con enlace a DCB0129/DCB0160, reduciendo el trabajo manual de preparacion de expedientes para conformidad.
- Evaluacion de farmacogenetica CYP2C19 en entorno experimental: el comb cuantico simula ramificacion condicional por alelo `*2/*3` y compara con un PBPK clasico RK4 (GMFE 1.2423), como protocolo de falsificacion antes de pasar a hardware cuantico real.
- Investigacion en optimizacion HUBO de planificacion sanitaria: ENT-02 resuelve HUBOs cubicos de hasta 75 qubits sobre `qpp-cpu` o L4 GPU, util para estudiar formulaciones QUBO/HUBO de asignacion de recursos en un entorno reproducible.
- Verificacion de restricciones de seguridad clínica: los FMEA con RPN bajo umbrales NHS (48 y 54 vs. bandas de tolerancia) permiten auditar riesgos del pipeline cuantico antes de incorporarlo a un protocolo de investigacion.
- Benchmarking reproducible de compiladores cuanticos: los binarios HUGR de 4.536 y 5.579 bytes y las metricas de determinismo de compilacion sirven para comparar compiladores Guppy contra alternativas (Qiskit, Cirq, tket).

## Benchmarks y rendimiento

| Metrica | OpenCareQ | Referencia clasica / limite | Comentario |
|---|---|---|---|
| Tamano de binario HUGR | 4.536 B (6 q PGx+CKM) / 5.579 B (8 q Depot Comb) | PT-MPO chi=16: TVD = 0,0171 (> 0,01 a kappa = 0,34) | Determinismo de compilacion verificado |
| TVD con kappa = 0 (MPO) | 2,7e-5 | Limite CPTP = 0,0000 | Umbral `TVD > 0,01` se supera en `kappa_crit = 0,30` |
| Reduccion de inversiones de ranking (ASPS) | -44,57% | Sin correccion de sindrome GF(2) | Supervivencia de paridad 96,82% a `p2 = 2,5e-3` |
| Punto critico de ruido de paridad | `p2_crit = 0,02` | Umbral fault-tolerant | FMEA-Q2 RPN=54, banda residual NHS tolerable |
| Paridad experimental | 925/925 (100%) | 200 estructuras RCSB PDB + 42 trayectorias 4D | 42 por debajo del angstrom |
| GMFE farmacocinetica (4 cohortes) | 1,2423 | 100% dentro de factor 2 | Zero-fit |
| GMFE CKM+PGx | 1,0701 | 100% dentro de factor 2 | Zero-fit |
| Impacto economico 42 ICB | +£155,12 mil millones/ano | Pila NICE PMG36 en modo sombra | Modelo deterministico |
| INMB CKM+PGx anual | +£299,23 M/ano | Umbral NICE £20.000/QALY | DCEA 10 anos KDIGO ESKD |
| Anos-paciente de dialisis evitados | 18.741,7 | - | Con 91,5% de CEAC PSA |
| EVSI stepped-wedge | ENBS = +£2,449 M (25 PCN) | 42/42 ICB resueltos en Modal `eu-west` | `OPENCAREQ-SW-MSE` |

No se han publicado resultados de benchmarks en la informacion disponible en el sentido convencional (MMLU, HumanEval, GSM8K) porque OpenCareQ no es un modelo de lenguaje. Los datos anteriores son las metricas verificables que el autor reporta en la tarjeta.

## Requisitos de hardware

- ENT-01 (circuitos cuanticos de 6 y 8 qubits): requiere hardware de iones atrapados de conectividad total (`Helios-1E-lite`, `H2`, `171Yb+` o `137Ba+`) o simulacion exacta en CPU; no aplica VRAM de GPU para el circuito cuantico real.
- ENT-01 simulacion clasica: puede ejecutarse en CPU de portatil para 6-8 qubits (estado vectorial de 8 y 256 amplitudes complejas); el MPO de `chi = 16` requiere memoria del orden de kilobytes.
- ENT-02 simulador Modal: 24 vCPU x86_64 con OpenMP por defecto; modo alternativo `--gpu L4` (NVIDIA L4) para aceleracion de simulacion de 26 y 75 qubits. La memoria de 75 qubits en estado vectorial FP64 (2^75 amplitudes) no cabe en una sola maquina; el sistema se presenta como simulacion dividida/condensada.
- GPU recomendadas para ENT-02 en modo GPU: NVIDIA L4 (expresamente mencionada); no se especifican A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo (RTX 3090/4090): no aplica a los artefactos cuanticos; solo servirian como hardware generico para ejecutar los scripts de Modal.
- Despliegue: Modal serverless (`eu-west`), paquetes Python (Guppy 1.0, `cuda-quantum-cu12==0.17.0`), recibos firmados ML-DSA-65. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la tarjeta solo reporta velocidades agregadas de simulacion en el entorno Modal sin cifras por inferencia individual.

## Comparativa con modelos similares

No es un modelo de lenguaje, por lo que la comparacion natural es con otros sistemas de documentacion o compilacion cuantica clinica.

| Sistema | Tipo | Ambito | Estandares | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenCareQ v6.6.0 | Compilador y tarjetas cuanticas | NHS 42 ICB, farmacogenetica, HUBO | Everitt-Ji + NVIDIA Model Card++ + CSC-QT | CC BY-NC-SA 4.0 / PolyForm Noncommercial 1.0.0 | Hugging Face (`socialprescribing/opencareq-quantum-card-pp`) |
| Quantum Model Card (Everitt & Ji, arXiv:2412.13151) | Metodologia de tarjeta | Generico hardware cuantico | Secciones A-J, 18 palabras | no disponible en la informacion | Paper |
| NVIDIA Model Card++ + CycloneDX 1.6 QBOM | Esquema de documentacion | Generico IA/quantum | Subcards Bias, Explainability, Privacy, Safety | CC0-1.0 (esquema) | Publico |
| CSC-QT (Oskrochi & Grimes 2026) | Framework regulatorio cuantico clinico | Sanidad | NHS DCB0129/DCB0160 | CC BY 4.0 | Paper |

Nota: OpenCareQ se distingue de estas alternativas porque las combina en un unico paquete operativo con artefactos ejecutables (binarios HUGR, kernels CUDA-Q, recibos firmados) en lugar de ser solo una plantilla o un marco metodologico.

## Limitaciones y advertencias

- Estado formal: marcado como "Non-SaMD", no es producto sanitario certificado y solo debe usarse para investigacion, simulacion en modo sombra y diseno de ensayos pre-registrados.
- Afirmaciones extraordinarias sin replicacion independiente: +£155,12 mil millones/ano, 925/925 paridad, 42 ICB resueltos, recibos ML-DSA-65. Todas provienen del propio autor; no consta validacion por terceros.
- Licencias no comerciales: PolyForm-Noncommercial-1.0.0 y CC BY-NC-SA 4.0 impiden uso comercial directo; el despliegue en una organizacion sanitaria con fines operativos requeriria autorizacion expresa.
- Idiomas: solo ingles (`en`), sin garantias de comportamiento en castellano u otras lenguas.
- Documentacion interna incoherente o pendiente: la propia tarjeta declara `H-OCQ-01..07 OPEN` y `0` puntuaciones numericas CSC-QT calculadas, lo que indica que parte del marco regulatorio cuantitativo esta todavia sin cerrar.
- Riesgo de sobreajuste a hardware especifico: ENT-01 esta atado a conectividad total de iones atrapados (`171Yb+`, `137Ba+`); trasladarlo a superconductores con conectividad limitada puede degradar la post-seleccion de paridad y romper los supuestos de FMEA.
- Limites fisicos documentados: la ventaja cae cuando el ruido supera `p2_crit = 0,02` o `kappa_crit = 0,30`, lo que restringe la utilidad practica a regimenes de bajo ruido.
- No es un modelo generativo: no debe esperarse texto, codigo ni razonamiento general; cualquier uso como LLM fallaria.
- Sesgos y datos: la tarjeta no documenta analisis de sesgos demograficos sobre los 42 ICB, pero al usar datos PCN britanicos existe riesgo de sesgo geografico y de representacion etnica en salud.
- Caveat de produccion: la denominacion "Zero-PID Compute" se afirma pero no se acompana de auditoria externa independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/socialprescribing/opencareq-quantum-card-pp
- Paper Quantum Model Card de Everitt y Ji: https://arxiv.org/abs/2412.13151
- Paper referenciado adicional: https://arxiv.org/abs/2611.18440
- Dataset: https://huggingface.co/datasets/socialprescribing/opencareq-nhs-42icb-atlas
- Repositorio de Guppy/HUGR: no disponible en la informacion proporcionada
- Documentacion de CUDA-Q: no disponible en la informacion proporcionada
- Esquema NVIDIA Model Card++ y CycloneDX: no disponibles como URL directa en la informacion proporcionada
