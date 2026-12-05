# socialprescribing/quantinuum-social-prescribing

## Resumen

El repositorio `socialprescribing/quantinuum-social-prescribing` no contiene un modelo de lenguaje en el sentido habitual, sino un paquete de artefactos de investigación sobre computación cuántica aplicada a la sanidad pública británica. Lo firma Arun Nadarasa, Innovation Fellow del Mid and South Essex NHS Foundation Trust, y agrupa seis publicaciones compiladas (PDF), 26 recibos de procedencia sellados con SHA-256, un clasificador cuántico variacional, un modelo de mundo denominado QSP-WM v0.8 y un entorno multiagente llamado SP-SwarmWorld v0.2. El repositorio se distribuye como código y datos con `library_name: numpy`, no como pesos de red neuronal.

El objeto técnico central es un clasificador cuántico variacional (variational quantum classifier) con kernel cuántico, ejecutado sobre hardware IBM Quantum (procesadores Heron r2, concretamente `ibm_kingston` e `ibm_fez`) y sobre simuladores Quantinuum. El trabajo aplica modelos de mundo y optimización cuántica a la asignación de recursos de "social prescribing" en el NHS, con datos agregados de 7.814 consultorios de medicina general y 68 organismos de comisionado en las cuatro naciones del Reino Unido.

Su relevancia es metodológica más que de producto: documenta un flujo completo de gobernanza de IA sanitaria (recibos criptográficos, cero registros identificables de pacientes, coste declarado de 0,00 en créditos Quantinuum) y explora marcos teóricos recientes como Platonic Reasoning de Balestriero y LeCun. No es un modelo generativo desplegable para tareas de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador cuántico variacional (VQC) con kernel cuántico; modelo de mundo QSP-WM v0.8; entorno multiagente SP-SwarmWorld v0.2 |
| Parámetros totales | No disponible (no es un modelo de parámetros neuronales; se ejecuta sobre circuitos de 4, 12, 16, 18 y 156 qubits) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio con PDF, JSON de recibos y código Python; `library_name: numpy`) |

## Arquitectura y entrenamiento

El componente principal es un clasificador cuántico variacional con kernel cuántico, implementado con Qiskit y ejecutado sobre circuitos de 4 qubits (espacio interactivo en Hugging Face Spaces) y de 156 qubits en los procesadores IBM Heron r2 `ibm_kingston` e `ibm_fez`. El trabajo reporta 122.880 disparos (shots) sin SWAPs, con métricas de fidelidad de 0,5522 frente a 0,5541 en el conjunto QYG y de 0,5894 frente a 0,5809 en el conjunto Sussex 156:156. Se emplean además técnicas de optimización clásica-cuántica híbrida: MILP con HiGHS (19,19 ms), QAOA con `LP-WS-BF-QAOA` sobre `Helios-1E-lite` de 12 y 16 qubits (83,40 % en Top-5 %) y estados matriciales de producto (MPS) de 12 y 18 qubits.

El modelo de mundo QSP-WM v0.1–v0.8 incorpora falsificación de órdenes NHS en tres oleadas con ANCOVA (+10,05 pp) y análisis de sensibilidad de Rosenbaum (Γ* = 2,6304), imaginación tipo Dyna con regret de 0,57 pp, y un puente de razonamiento abierto basado en Platonic Reasoning (arXiv:2611.41696v1) con alineamiento Wasserstein-Procrustes y CSLS que reporta una mejora del 111,1 % (de 0,0744 a 0,1570) usando solo n = 10 muestras. El entrenamiento no sigue el paradigma de preentrenamiento con tokens: no se declara número de tokens ni composición de dataset lingüístico.

## Capacidades

- Clasificación cuántica variacional sobre datos tabulares de salud pública (indicadores Core20PLUS5, asignación de recursos por PCN e ICB).
- Optimización combinatoria híbrida (MILP, QAOA) para asignación equitativa de presupuesto.
- Modelado de mundo con planificación por imaginación (Dyna) y evaluación contrafactual de intervenciones de social prescribing.
- Simulación multiagente con deconfounding (SP-SwarmWorld, M = 24 agentes, p = 0,0462) y transferencia zero-shot entre 4 ICB y 115 PCN.
- Razonamiento multimodal abierto sin pares de datos entrenados (Platonic Reasoning), con alineamiento entre modalidades.
- Ejecución en hardware cuántico real (IBM Heron r2, 156 qubits) y en simuladores Quantinuum.
- Trazabilidad criptográfica: 26 recibos JSON sellados con SHA-256 y firmas ML-DSA-65.
- No soporta tool calling, function calling ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Asignación de presupuesto de social prescribing por PCN: el optimizador MILP con HiGHS (19,19 ms) y el clasificador cuántico permiten priorizar las 1.296 PCN según criterios Core20PLUS5, con una mejora reportada de +12,69 pp en equidad.
- Evaluación contrafactual de políticas sanitarias: QSP-WM v0.8 modela el efecto de intervenciones de derivación social mediante falsificación de órdenes NHS en tres oleadas y análisis de sensibilidad de Rosenbaum, útil para equipos de salud pública que necesitan estimar impacto antes de desplegar un programa.
- Planificación multi-ICB con agentes: SP-SwarmWorld v0.2 simula 24 agentes con deconfounding y transferencia zero-shot a 115 PCN de 4 ICB, adecuado para explorar escenarios de coordinación regional sin datos identificables.
- Investigación en computación cuántica aplicada: los circuitos de 156 qubits con 122.880 shots y las comparativas MPS frente a Helios-1E-lite sirven como referencia reproducible para grupos que evalúan ventaja cuántica en optimización con restricciones.
- Auditoría y gobernanza de IA sanitaria: los 26 recibos SHA-256 y las firmas ML-DSA-65 proporcionan un modelo de trazabilidad reproducible para comités de ética e innovación del NHS.
- Docencia y divulgación: el espacio interactivo de 4 qubits en Hugging Face Spaces y el lector de 6 publicaciones en GitHub Pages permiten explicar conceptos de kernel cuántico y QAOA a audiencias no técnicas.
- Prototipado de marcos teóricos: la implementación del puente Platonic Reasoning sobre 165 documentos no emparejados y 68 organismos de comisionado sirve para validar técnicas de alineamiento multimodal sin datos pareados.

## Benchmarks y rendimiento

| Métrica | Resultado reportado |
|---|---|
| Fidelidad QYG (`ibm_kingston` vs `ibm_fez`) | 0,5522 vs 0,5541 |
| Fidelidad Sussex 156:156 | 0,5894 vs 0,5809 |
| Group-MV + SUTURE (14 geodésicas) | +0,4402 |
| Certificación de entropía H | 0,0615 |
| QAOA `LP-WS-BF-QAOA` (12q/16q) | 83,40 % Top-5 % |
| MILP HiGHS | 19,19 ms |
| ANCOVA falsificación de órdenes NHS | +10,05 pp |
| Sensibilidad de Rosenbaum | Γ* = 2,6304 |
| Regret Dyna | 0,57 pp |
| Reducción de compuertas CX (ZX pictórico) | −55,6 % |
| Alineamiento Platonic Reasoning (CSLS) | 0,0744 → 0,1570 (+111,1 %) |
| Mejora LOO-CV Ridge | +65,4 % |
| Deconfounding SP-SwarmWorld | p = 0,0462 vs 0,4657 omnisciente |
| Equidad Core20 Pareto (1.296 PCN) | +12,69 pp |

No se han publicado resultados en benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU para el clasificador de 4 qubits del espacio interactivo: se ejecuta en CPU con NumPy y Qiskit.
- Los circuitos de 156 qubits requieren acceso a IBM Quantum (procesadores Heron r2 `ibm_kingston` e `ibm_fez`); el autor declara uso del plan Open gratuito con coste de 0,00 USD.
- Los circuitos de 12 y 16 qubits (`Helios-1E-lite`) y las simulaciones MPS de 12 y 18 qubits pueden ejecutarse en simuladores Quantinuum o locales.
- El repositorio ocupa 0,1 GB; el almacenamiento necesario para reproducir los PDF y recibos es mínimo.
- Opciones de despliegue: Qiskit, Guppy (lenguaje de Quantinuum), Modal para ejecución serverless, y el Hugging Face Space oficial.
- No se dispone de datos de latencia o throughput de inferencia en el sentido convencional; el único dato temporal es el MILP HiGHS de 19,19 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Qubits / escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| quantinuum-social-prescribing (este) | VQC + modelo de mundo + multiagente | 4 a 156 qubits | MIT | Hugging Face, GitHub, Space |
| PennyLane QML demos | Framework de QML | Variable | Apache 2.0 | GitHub |
| Qiskit Machine Learning | Librería de clasificadores cuánticos | Variable | Apache 2.0 | GitHub, PyPI |
| Helios-1E-lite (referencia interna) | Simulador QAOA | 12 y 16 qubits | No disponible | Uso interno del autor |

La comparación directa con modelos de lenguaje no procede: no comparte categoría con LLM de texto. Frente a frameworks de QML como PennyLane o Qiskit Machine Learning, este repositorio aporta un caso de aplicación vertical (salud pública del NHS) con trazabilidad criptográfica, pero carece de la generalidad y el mantenimiento de esas librerías.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes conversacionales.
- Los resultados de fidelidad cuántica (0,55–0,59) son modestos y dependen de las condiciones de calibración del hardware IBM en el momento de la ejecución; no se reporta intervalo de confianza en la información disponible.
- El uso de `AlphaGenome 2 v2.0.0` se restringe a investigación (Research-Use-Only), lo que puede limitar la reutilización comercial de parte del pipeline aunque la licencia global sea MIT.
- El autor declara cero registros identificables de pacientes, pero los datos agregados de 7.814 consultorios y 68 organismos de comisionado requieren verificación independiente de gobernanza antes de cualquier uso en producción.
- No se han publicado evaluaciones por pares de los seis documentos en la información disponible; los identificadores arXiv citados (2611.41696, 2608.26081, 2611.18440) deben verificarse de forma independiente.
- La reproducibilidad depende de acceso a IBM Quantum y Quantinuum; el plan gratuito puede cambiar sus condiciones.
- No hay datos de sesgo, alucinación ni cobertura idiomática porque el artefacto no procesa lenguaje natural.
- La licencia MIT cubre el código del repositorio, pero los PDF y datos subyacentes del NHS pueden estar sujetos a la Open Government Licence v3.0 y a restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/socialprescribing/quantinuum-social-prescribing
- Space interactivo de 4 qubits: https://huggingface.co/spaces/socialprescribing/quantinuum-social-prescribing
- Portal GitHub Pages (lector de 6 publicaciones, brief ejecutivo, herramienta PCN, grafo de conocimiento): https://arunnadarasa.github.io/quantum-social-prescribing/
- Herramienta gratuita Core20PLUS5 para PCN e ICB: https://arunnadarasa.github.io/quantum-social-prescribing/#pcn-tool
- Repositorio GitHub: https://github.com/arunnadarasa/quantum-social-prescribing
- Paper Platonic Reasoning (Balestriero y LeCun): https://arxiv.org/abs/2611.41696
- Paper SP-SwarmWorld: https://arxiv.org/abs/2608.26081
- Paper adicional citado: https://arxiv.org/abs/2611.18440
- Vista Samskrift del brief ejecutivo: https://samskrift.com/view/095e879d-1bfd-4311-9b1f-166bb0c8a180/c35329b6-a6a8-42f2-8c3e-24317c90f98c
