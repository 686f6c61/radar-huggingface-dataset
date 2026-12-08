# socialprescribing/quantinuum-social-prescribing

## Resumen

`socialprescribing/quantinuum-social-prescribing` es un repositorio de Hugging Face que no contiene un modelo de lenguaje en el sentido habitual, sino un conjunto de artefactos de investigación en computación cuántica aplicada a la sanidad pública británica. Lo publica Arun Nadarasa, del Mid and South Essex NHS Foundation Trust, y agrupa ocho publicaciones (los "Samskrift papers") junto con sus recibos de procedencia sellados con SHA-256, PDFs compilados y ficheros JSON de trazabilidad. El repositorio se etiqueta con `numpy` como librería y ocupa 0,1 GB.

El contenido técnico gira en torno a clasificadores cuánticos variacionales (`variational_quantum_classifier`), kernels cuánticos y modelos de mundo (`world-models`) aplicados a la optimización de la derivación social ("social prescribing") en el NHS. Las publicaciones describen experimentos ejecutados en hardware de Quantinuum (Helios, Heron r2) e IBM Quantum (`ibm_kingston`, `ibm_fez`), con circuitos de hasta 156 qubits y análisis topológicos tipo SUSY-QTDA. No se trata, por tanto, de un modelo generativo entrenado con pesos publicados, sino de un archivo de reproducibilidad científica.

La relevancia actual del repositorio es acotada y específica: sirve como material de auditoría y replicación para investigadores en computación cuántica aplicada a salud, no como modelo desplegable en producción. Sus 312 descargas y la ausencia de pipeline o de pesos en formato estándar (safetensors, GGUF) confirman que no es un artefacto pensado para inferencia convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador cuántico variacional (VQC) y kernels cuánticos sobre circuitos de puertas; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene PDFs, JSON de procedencia y artefactos numpy; no hay pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible describe circuitos cuánticos variacionales ejecutados en hardware real: `Helios-1E-lite` de Quantinuum (18 qubits), `H2-Emulator`, y jobs duales de 156 qubits en `ibm_kingston` e `ibm_fez` bajo el plan abierto de IBM Quantum. Se mencionan codificaciones `[[8,6,2]]` Iceberg, puertas `OpenQASM 3`, compilación `HUGR` y rutinas de transpilación `SABRE` con anchos `tw=4` frente a `tw=8..25`. Los experimentos incluyen `122.880` shots en configuraciones duales y comparaciones con métodos clásicos (`PT-MCMC`, `MPS` con `χ=64`, `HiGHS` MILP).

No se documenta un proceso de entrenamiento en el sentido de preentrenamiento sobre corpus de texto, ni número de tokens, ni composición de dataset, ni fases de RLHF o DPO. El material es de naturaleza experimental y de reproducibilidad: cada publicación va acompañada de un recibo SHA-256 que sella los resultados. Las innovaciones destacadas son la aplicación de análisis topológico de datos cuánticos (SUSY-QTDA) a datos de farmacovigilancia (`OpenFDA` FAERS, 4,3 millones de informes) y la construcción de un "modelo de mundo" (`QSP-WM v0.1–v0.9`) para dinámicas de derivación social.

## Capacidades

- Ejecución de clasificadores cuánticos variacionales sobre hardware de Quantinuum e IBM Quantum.
- Codificación de kernels cuánticos para problemas de clasificación y optimización combinatoria.
- Análisis topológico de datos cuánticos (QTDA) aplicado a conjuntos de datos sanitarios agregados.
- Optimización con `QAOA` (`LP-WS-BF-QAOA`) y resolución MILP con `HiGHS`.
- Generación de recibos de procedencia verificables mediante SHA-256.
- Publicación de material reproducible en PDF y JSON con trazabilidad de ejecución.
- No soporta tool calling, function calling ni razonamiento multi-step en el sentido de un LLM.
- No dispone de capacidades multilingües ni de generación de texto.

## Casos de uso

- Auditoría de resultados cuánticos: investigadores pueden verificar los recibos SHA-256 y los JSON de procedencia para reproducir los experimentos publicados en `ibm_kingston` e `ibm_fez`.
- Estudio de ventaja cuántica en optimización sanitaria: los papers comparan `SABRE` con anchos `tw=4` y `tw=8..25` (factores de 3,31× a 6,22× en coste de puertas `CZ`), útil para evaluar topologías de acoplamiento en problemas de asignación de recursos del NHS.
- Análisis de farmacovigilancia agregada: los experimentos con `OpenFDA` FAERS (4,3 millones de informes) sirven de base para estudiar métodos cuánticos de detección de señales en datos de seguridad de medicamentos.
- Investigación en modelos de mundo aplicados a políticas públicas: `QSP-WM v0.9` documenta la modelización de dinámicas de derivación social en 7.814 consultas de medicina general del Reino Unido, útil como referencia metodológica.
- Docencia en computación cuántica aplicada: los PDFs y el espacio interactivo de 4 qubits en Hugging Face Spaces permiten ilustrar VQC y kernels cuánticos con material real.
- Evaluación de gobernanza de IA sanitaria: las etiquetas `health-ai-governance` y el uso de datos agregados sin registros identificables (0 registros identificables declarados) sirven de ejemplo de diseño de procedencia para proyectos clínicos.

## Benchmarks y rendimiento

La model card reporta métricas experimentales internas, no benchmarks estándar de LLM. Se recogen aquí tal como aparecen, sin interpretación adicional:

| Metrica reportada | Valor |
|---|---|
| Job dual 156q `ibm_kingston` × `ibm_fez` (paper 1) | 8,00 s, plan abierto, 0,00 USD |
| Comparación `OpenQASM 3` 24q vs `SABRE` 1.053 CZ | 0,0105/0,0108 frente a 0,0156/0,0138 |
| `Helios-1E-lite` 18q (paper 1) | 0,0067 → 0,8978 |
| `H2-Emulator` (paper 1) | 0,0069 |
| `[[8,6,2]]` Iceberg (paper 1) | 0,0087 |
| SUSY-QTDA 60q pre-SMR vs `PT-MCMC` (paper 2) | 0,5060/0,5906 frente a 7,2756 |
| `MPS` con `χ=64` (paper 2) | 0,4130 |
| Witten 100q (paper 2) | 0,6372 frente a 0,6522 |
| Dual 156q QYG (paper 3) | 0,5522 frente a 0,5541 |
| Dual 156q Sussex 156:156 (paper 3) | 0,5894 frente a 0,5809 |
| `HiGHS` MILP (paper 4) | 19,19 ms |
| `LP-WS-BF-QAOA` 12q/16q (paper 5) | 83,40 % Top-5 % |
| Core20 Pareto 1.296 PCN (paper 4) | +12,69 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No aplica VRAM en el sentido de inferencia de un LLM: el repositorio no contiene pesos desplegables.
- Para reproducir los experimentos se requiere acceso a hardware cuántico: Quantinuum Nexus (`Helios-1E-lite`, 18 qubits) e IBM Quantum (`ibm_kingston`, `ibm_fez`, 156 qubits).
- Los emuladores (`H2-Emulator`, `MPS` con `χ=64`) pueden ejecutarse en CPU/GPU convencionales, aunque no se especifican requisitos concretos.
- El espacio interactivo de 4 qubits en Hugging Face Spaces funciona en navegador.
- Opciones de despliegue clásico (vLLM, llama.cpp, Ollama, TGI): no aplicables.
- Latencia y throughput: los jobs cuánticos reportados se completan en 8,00 s en el plan abierto de IBM; no se documentan métricas de inferencia clásica.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (VQC aplicados a derivación social en el NHS) con parámetros, contexto o licencia equiparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no admite inferencia convencional.
- El repositorio contiene documentación y artefactos de procedencia, no pesos entrenados; no puede desplegarse como servicio.
- Los resultados reportados son experimentos puntuales sobre hardware cuántico con ruido y no han sido validados de forma independiente en la información disponible.
- Las métricas internas (por ejemplo, `jev 4,07/5,0` o `0,8978`) carecen de definición pública en la información proporcionada y no son comparables con benchmarks estándar.
- El uso clínico real requiere validación regulatoria adicional; el material se presenta como investigación, no como dispositivo médico.
- La licencia MIT permite uso comercial del código y documentación, pero no cubre el acceso al hardware cuántico de terceros ni los datos originales del NHS, sujetos a sus propias condiciones.
- Riesgo de sobreinterpretación: la etiqueta "world-models" y el vocabulario de "ventaja cuántica" en la model card no implican superioridad demostrada frente a métodos clásicos en producción.
- No se documentan sesgos lingüísticos ni de otro tipo porque el artefacto no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/socialprescribing/quantinuum-social-prescribing
- Espacio interactivo de 4 qubits: https://huggingface.co/spaces/socialprescribing/quantinuum-social-prescribing
- Portal GitHub Pages: https://arunnadarasa.github.io/quantum-social-prescribing/
- Repositorio GitHub: https://github.com/arunnadarasa/quantum-social-prescribing
- Herramienta PCN Core20PLUS5: https://arunnadarasa.github.io/quantum-social-prescribing/#pcn-tool
- Referencias arXiv citadas en etiquetas: arxiv:2611.41696, arxiv:2608.26081, arxiv:2610.24077, arxiv:2611.18440 (no verificables en la información disponible)
