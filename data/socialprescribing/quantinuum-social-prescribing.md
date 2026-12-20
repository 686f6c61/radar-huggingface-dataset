# socialprescribing/quantinuum-social-prescribing

## Resumen

`socialprescribing/quantinuum-social-prescribing` es un repositorio de Hugging Face publicado por el autor Arun Nadarasa (Mid and South Essex NHS Foundation Trust, Reino Unido) que agrupa trece publicaciones tecnicas, un informe ejecutivo y decenas de recibos de procedencia sellados con SHA-256 sobre el uso de computacion cuantica variacional aplicada a social prescribing en el sistema sanitario britanico (NHS). No es un modelo de lenguaje neuronal convencional: el repositorio se etiqueta con `library_name: numpy` y contiene artefactos de clasificadores cuanticos variacionales (VQC), kernels cuanticos y "world models" orientados a la asignacion de recursos sanitarios.

El contenido tecnico gira en torno a circuitos variacionales ejecutados sobre hardware de IBM Quantum (familia Heron r2, con hasta 151-156 qubits) y Quantinuum, con marcos como Qiskit, Guppy y Moth Quantum. Las publicaciones describen experimentos de optimizacion combinatoria (HUBO, 3-XORSAT), simulacion cuantica de clusters metalicos ([2Fe-2S], 4Fe de PDB 3EW0) y tecnicas de tensor networks (Tree-SqTTN, DMRG, PEPS) para problemas de asignacion de recursos en atencion primaria.

El repositorio tiene 304 descargas y 0 likes, un tamano de 0.1 GB y licencia MIT. Su relevancia practica es limitada para desarrolladores que buscan un modelo de IA generativa desplegable: se trata mas bien de un archivo de investigacion con PDFs, recibos de trazabilidad y codigo experimental, sin pesos de red neuronal publicados ni pipeline de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador cuantico variacional (VQC) y kernel cuantico; circuitos parametrizados sobre hardware IBM Heron r2 y Quantinuum. No es un transformer ni una red neuronal convencional |
| Parametros totales | No disponible (no se publican pesos de red neuronal; el modelo se define por circuitos con hasta 151-156 qubits) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un VQC; se menciona un "262k long-context" en un recibo de auditoria, no como ventana de contexto de un LLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo contiene PDFs, JSON de procedencia y codigo; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio describe clasificadores cuanticos variacionales (`variational_quantum_classifier`), kernels cuanticos (`quantum-kernel`) y "world models" (`QSP-WM v0.9`, `SP-SwarmWorld v0.2`) aplicados a problemas de social prescribing. Los experimentos se ejecutan sobre circuitos de hasta 151-156 qubits en IBM Heron r2 (backends `ibm_kingston`, `ibm_fez`, `ibm_marrakesh`) y en Quantinuum, con compilacion mediante Qiskit, Guppy y Moth Quantum, y orquestacion en Modal. Se mencionan tecnicas de tensor networks como Tree-SqTTN, DMRG con simetria SU(2) y PEPS con bond dimension chi=2.

No se documenta un proceso de entrenamiento en el sentido habitual (no hay numero de tokens, composicion de dataset ni fases de RLHF/DPO). El "entrenamiento" corresponde a la optimizacion variacional de parametros de circuito y a la calibracion de modelos estadisticos (se cita una calibracion con Brier 0.07351 y ROC-AUC 1.0000 en un recibo de TypeSafe). Los datos de entrada declarados incluyen 7.814 practicas de medicina general del Reino Unido, 4.298.638 informes agregados de OpenFDA FAERS y estructuras cristalinas del RCSB PDB (3EW0, 3P1M, 4WNU), sin registros identificables de pacientes.

## Capacidades

- Clasificacion y optimizacion combinatoria mediante circuitos cuanticos variacionales (formulaciones HUBO y 3-XORSAT).
- Simulacion cuantica de clusters metalicos ([2Fe-2S] y 4Fe de PDB 3EW0) con tensor networks (Tree-SqTTN, DMRG, PEPS).
- Ejecucion en hardware cuantico real de IBM Quantum (Heron r2) y Quantinuum, con planes gratuitos y coste declarado de 0.00 HQC.
- Orquestacion de flujos hibridos clasico-cuanticos con Modal, Qiskit, Guppy y Moth Quantum.
- Trazabilidad y gobernanza: recibos SHA-256 sellados, auditoria de 33 recibos y descubrimiento de caracteristicas con LOO-CV.
- Herramienta web de asignacion de equidad `Core20PLUS5` para 1.296 PCN y 42 ICB del NHS.
- No se declaran capacidades de generacion de texto, razonamiento general, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Asignacion de recursos sanitarios en atencion primaria: el repositorio incluye una herramienta de asignacion de equidad `Core20PLUS5` para 1.296 PCN y 42 ICB del NHS, util para priorizar intervenciones de social prescribing con criterios de equidad.
- Optimizacion combinatoria de carteras de intervenciones: los experimentos HUBO y 3-XORSAT con hasta 52 variables y profundidad tw=25 permiten formular problemas de seleccion de programas sociales como problemas de optimizacion cuantica.
- Simulacion de clusters metalicos para farmacologia: los circuitos sobre PDB 3EW0 (4Fe) y [2Fe-2S] sirven para estudiar estructuras de proteinas relevantes en investigacion biomedica, con tecnicas de Tree-SqTTN y DMRG.
- Auditoria y gobernanza de IA sanitaria: los 34 recibos SHA-256 sellados y la auditoria de 33 recibos con LOO-CV permiten trazar procedencia y validar modelos en entornos regulados del NHS.
- Investigacion reproducible en computacion cuantica aplicada: el repositorio actua como archivo de trece publicaciones con PDFs, recibos y codigo para replicar experimentos en IBM Heron r2 y Quantinuum.
- Evaluacion comparativa de motores cuanticos: los experimentos "Three Engine Shootout" comparan Tessa, Tessa-PQC y Tree-SqTTN en terminos de RMSE, compresion y energia, utiles para decidir que motor usar en cada problema.
- Formacion y divulgacion: el portal interactivo de GitHub Pages con lector de 13 articulos y espacio interactivo de 4 qubits en Hugging Face Spaces sirve para explicar computacion cuantica aplicada a salud a audiencias no tecnicas.

## Benchmarks y rendimiento

Los resultados publicados en la model card son especificos de los experimentos cuanticos, no de benchmarks de LLM:

| Experimento | Metrica | Resultado |
|---|---|---|
| Engine A: Tessa x Oracle Sketch (151q) | RMSE de streaming | 0.002576 frente a 0.012075 (4.69x menor), R2 = 0.9682 |
| Engine A | Compresion de bits persistentes | 320.0x (48.320 bits para paridad) |
| Engine B: Tessa-PQC (151q) | Metrica comparada | 0.6027 frente a PPS-4096 (0.2988), BP-TNS-32 (0.2798), CAMPS-512 (0.0031) |
| Engine C: 2D 19-cluster [2Fe-2S] (152q/76o) | Energia | -290.0873 Ha, +1.7630 Ha por encima de SCI-512 (-291.8503 Ha) |
| Tree-SqTTN 8-SuperFrag | Detectores | 2.56B detectores, -220.6204 Ha (-7.804 Ha frente a SQD plano) |
| TLPT-UR-GHZ | Reduccion de profundidad | 309.244 -> 2.366 (133x) |
| HUBO 52 variables tw=25 | Tiempo frente a HiGHS | 28.85 s, 520.8x |
| TypeSafe System One | Calibracion | Brier 0.07351, ROC-AUC 1.0000, IoU 0.9792 en QA de figuras |

No se han publicado resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos de red neuronal que cargar; el "modelo" son circuitos cuanticos y scripts de numpy).
- GPU recomendadas: no aplica para la ejecucion cuantica; para los scripts de simulacion y tensor networks se requiere CPU con memoria suficiente para tensores de gran dimension (los experimentos manejan hasta 2.56B detectores, lo que exige nodos de memoria alta).
- Cabe en GPU consumer: no aplica al componente cuantico; los scripts de numpy podrian ejecutarse en CPU, pero los experimentos de tensor networks de gran escala no caben en GPU consumer.
- Opciones de despliegue: ejecucion en IBM Quantum (Heron r2), Quantinuum, Modal (eu-west) y entornos locales con Qiskit, Guppy y Moth Quantum. No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput: se reportan 8.192 shots en 8.00 s facturados (2.67 s de ejecucion) en IBM Heron r2 con plan gratuito; el resto de latencias no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| socialprescribing/quantinuum-social-prescribing | VQC / kernel cuantico | No disponible (151-156 qubits) | No disponible | MIT | Hugging Face, 304 descargas |
| Modelos de QML en Qiskit (p. ej. qiskit-machine-learning) | Libreria de algoritmos cuanticos | No aplica | No aplica | Apache 2.0 | GitHub, PyPI |
| PennyLane (Xanadu) | Framework de QML | No aplica | No aplica | Apache 2.0 | GitHub, PyPI |
| Modelos LLM open source (p. ej. Llama, Mistral) | Transformer | 7B-70B+ | 8k-128k | Licencias variables | Hugging Face |

La comparativa con LLM no es homogenea: este repositorio no compite en la categoria de modelos generativos, sino en la de investigacion cuantica aplicada a salud. Frente a librerias como Qiskit Machine Learning o PennyLane, el repositorio aporta publicaciones y recibos de trazabilidad, pero no una API de inferencia ni pesos reutilizables.

## Limitaciones y advertencias

- No es un modelo de IA generativa: no genera texto, codigo ni respuestas; no debe evaluarse con benchmarks de LLM.
- No se publican pesos ni pipeline de inferencia; el repositorio contiene PDFs, JSON de procedencia y codigo experimental.
- Los resultados reportados (ROC-AUC 1.0000, Brier 0.07351) provienen de conjuntos de datos y configuraciones especificas y no son extrapolables sin validacion externa.
- Riesgo de sobreajuste y de sesgo en los datos sanitarios del NHS y OpenFDA; no se documentan analisis de sesgo por subgrupos.
- El uso de hardware cuantico real depende de la disponibilidad y cuotas de IBM Quantum y Quantinuum; los costes declarados (0.00 HQC) corresponden a planes gratuitos y pueden no ser reproducibles.
- La licencia MIT permite uso comercial del codigo, pero los datos sanitarios y las publicaciones pueden tener restricciones adicionales no detalladas.
- La documentacion mezcla afirmaciones tecnicas con material divulgativo; conviene verificar los resultados en las publicaciones originales antes de usarlos en produccion.
- No hay soporte multilingue declarado ni documentacion en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/socialprescribing/quantinuum-social-prescribing
- Hugging Face Spaces (demo 4 qubits): https://huggingface.co/spaces/socialprescribing/quantinuum-social-prescribing
- GitHub (repositorio showcase): https://github.com/arunnadarasa/quantum-social-prescribing
- Portal GitHub Pages (lector de 13 articulos y herramienta PCN): https://arunnadarasa.github.io/quantum-social-prescribing/
- Herramienta PCN/ICB: https://arunnadarasa.github.io/quantum-social-prescribing/#pcn-tool
- Informe ejecutivo (PDF en el repo): `./Social_Prescribing_Quantum_Advantage_Executive_Brief_1Pager.pdf`
- Samskrift View del informe ejecutivo: https://samskrift.com/view/095e879d-1bfd-4311-9b1f-166bb0c8a180/c35329b6-a6a8-42f2-8c3e-24317c90f98c
- Samskrift View publicacion 0000: https://samskrift.com/view/52c679a9-092c-45dc-824f-0bb195f5601a/8e974809-7329-4460-adfe-96c741c6a65f
- Samskrift View publicacion 000: https://samskrift.com/view/38320aa3-f60a-4755-a080-48549a12e8ec/35e61400-1c97-474b-974e-c27f7bc48c70
- Referencias arXiv citadas en tags: arxiv:2611.41696, arxiv:2608.26081, arxiv:2610.24077, arxiv:2611.18440
