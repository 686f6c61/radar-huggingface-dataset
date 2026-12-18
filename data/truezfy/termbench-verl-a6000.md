# truezfy/termbench-verl-a6000

## Resumen

`termbench-verl-a6000` es un repositorio de checkpoints derivados de Qwen3.5-0.8B publicados por el usuario truezfy como parte de un proyecto de post-entrenamiento de agentes de terminal orientado a recursos GPU limitados ("GPU-Poor Edition"). El objetivo es documentar y reproducir un pipeline completo de post-entrenamiento de un agente que emite comandos de shell: limpieza de trayectorias, SFT, aprendizaje por refuerzo con verl (GRPO, Dr.GRPO, DAPO), destilación online (OPD) y destilación propia, usando un estudiante de 0,8B y un profesor congelado de 9B.

El repositorio contiene siete checkpoints fusionados (LoRA fusionado en pesos completos) en subdirectorios: `sft_verl_2gpu_v1`, `grpo_2gpu_v1`, `dr_grpo_2gpu_v1`, `dapo_2gpu_v1`, `opd_2gpu_v1`, `self_distill_2gpu_v1` y `opd_then_dapo_2gpu_v1`. Los experimentos registrados se ejecutaron con dos RTX A6000 de 48 GB; la reproducción con una sola GPU o con menos memoria no está validada en esta release.

Su relevancia es metodológica: sirve como referencia reproducible de post-entrenamiento de agentes con presupuesto reducido y como comparativa entre técnicas de RL, aunque sus resultados se obtienen sobre un conjunto de desarrollo pequeño y generado por plantillas, no sobre un test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); no disponible el detalle interno |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints fusionados completos, sin LoRA separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y se ajusta mediante LoRA, exportando posteriormente los pesos fusionados. El pipeline documentado combina limpieza de trayectorias de agente, SFT supervisado y varias variantes de RL con verl: GRPO, Dr.GRPO y DAPO, además de destilación online (OPD) con un profesor congelado de 9B y destilación propia (`self_distill`). El checkpoint `opd_then_dapo_2gpu_v1` encadena destilación online seguida de DAPO.

El entrenamiento se realizó con dos RTX A6000 (48 GB cada una). El profesor de 9B no se incluye en el repositorio. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de la arquitectura interna más allá de la del modelo base.

## Capacidades

- Generación de comandos de shell para tareas de terminal (capacidad principal del ajuste).
- Razonamiento de varios pasos orientado a agentes, con trayectorias de acciones.
- Uso de herramientas (tool-use) y flujos de agente, según los tags del repositorio.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generación de texto, código y matemáticas básicas), aunque no se detallan en la información disponible.
- Capacidad multilingüe limitada al inglés según la metadata (`language: en`).
- No se documentan modos de pensamiento explícitos, visión ni audio en esta ficha.

## Casos de uso

- Evaluación de técnicas de RL para agentes: el repositorio permite comparar SFT, GRPO, Dr.GRPO, DAPO, OPD y destilación propia sobre el mismo estudiante de 0,8B, útil para investigación académica con presupuesto reducido.
- Automatización de tareas de administración en entornos aislados: el modelo emite comandos de shell que pueden ejecutarse en contenedores o sandboxes para tareas repetitivas (listado de ficheros, comprobación de estado, limpieza de directorios).
- Generación de scripts de terminal en pipelines de CI/CD: integrado como componente que propone comandos, siempre con validación humana o ejecución en entorno restringido.
- Docencia y formación en post-entrenamiento: el proyecto incluye código, configuraciones, curvas de pérdida y tablas de evaluación, lo que lo hace adecuado para cursos prácticos de LLM/agentes.
- Investigación en destilación online: el checkpoint `opd_2gpu_v1` sirve como referencia de destilación de un profesor de 9B a un estudiante de 0,8B.
- Benchmarking de agentes de terminal: el arnés de evaluación incluido permite medir pass@k en tareas compuestas de terminal, útil como línea base para nuevos métodos.
- Prototipado de asistentes de línea de comandos en local: al ser un modelo de 0,8B, puede ejecutarse en GPU de consumo para pruebas de concepto de agentes de shell.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al split de desarrollo compuesto de 48 tareas, con cuatro intentos muestreados por tarea:

| Metodo | Exitos (de 192) | Tasa | Pass@4 |
|---|---|---|---|
| SFT (`sft_verl_2gpu_v1`) | 139 | 72,40% | 46/48 |
| OPD + DAPO (`opd_then_dapo_2gpu_v1`) | 183 | 95,31% | 48/48 |

Advertencias del propio autor: no es un test independiente retenido; las categorías de desarrollo informaron el muestreo de datos; 37 instrucciones de entrenamiento/desarrollo se solapan en texto; los runs usan presupuestos de cómputo distintos; cada método tiene un único run; el conjunto es pequeño y generado por plantillas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (0,8B) cabe holgadamente en GPU de consumo en fp16 (aproximadamente 2 GB de pesos) y en cuantizaciones de 4 bits (menos de 1 GB), aunque el autor no publica cuantizaciones.
- GPU recomendadas para entrenamiento: dos RTX A6000 de 48 GB según los experimentos registrados; no validado en una sola GPU ni con menos memoria.
- GPU de consumo: el modelo de 0,8B es apto para inferencia en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que la versión de Transformers soporte Qwen3.5.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoTokenizer` seleccionando el subdirectorio del checkpoint; no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `truezfy/termbench-verl-a6000` | 0,8B | No disponible | Agente de terminal post-entrenado (SFT + RL + destilación) | Apache 2.0 | Hugging Face, 7 checkpoints |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | Apache 2.0 (según metadata) | Hugging Face |
| Profesor 9B del proyecto | 9B | No disponible | Profesor congelado para destilación | No disponible | No incluido en el repositorio |

No se dispone de datos de benchmarks comparativos con otros agentes de terminal en la información proporcionada.

## Limitaciones y advertencias

- Los modelos emiten comandos de shell: deben evaluarse únicamente en entornos aislados y con supervisión; no hay evidencia de seguridad o fiabilidad en producción.
- Los resultados de evaluación provienen de un conjunto de desarrollo pequeño, generado por plantillas, con solapamiento de 37 instrucciones entre entrenamiento y desarrollo, y un único run por método; no son evidencia de generalización.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo puede proponer comandos incorrectos o destructivos.
- Limitación de idioma: solo inglés según metadata.
- Restricciones de licencia: Apache 2.0 para el modelo, pero se aplican los términos del modelo base Qwen3.5-0.8B; el código de investigación y el arnés de benchmark tienen licencias propias o términos upstream independientes.
- El profesor de 9B no se distribuye, por lo que no es posible reproducir la destilación completa solo con este repositorio.
- La reproducción con una sola GPU o con menos de 48 GB no está validada para esta release.

## Enlaces

- Hugging Face: https://huggingface.co/truezfy/termbench-verl-a6000
- Repositorio GitHub del proyecto: https://github.com/truezfy/terminal-agent-post-training-gpu-poor-edition
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
