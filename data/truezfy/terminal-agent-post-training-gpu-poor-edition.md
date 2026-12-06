# truezfy/terminal-agent-post-training-gpu-poor-edition

## Resumen

Terminal Agent Post-Training — GPU-Poor Edition es un paquete de siete checkpoints derivados de Qwen/Qwen3.5-0.8B, publicados por el usuario truezfy. No es un modelo único, sino el resultado de un experimento educativo de post-entrenamiento para agentes de terminal: cada subdirectorio contiene una exportación fusionada de un modelo de 0,8B tras aplicar una técnica distinta (SFT, GRPO, Dr. GRPO, DAPO, OPD, autodestilación y una combinación OPD + DAPO).

El objetivo declarado es servir de proyecto práctico para estudiantes y desarrolladores con recursos de GPU limitados que quieran reproducir un pipeline completo de limpieza de trayectorias, SFT, aprendizaje por refuerzo, destilación online y evaluación consistente, usando un alumno de 0,8B y un profesor congelado de 9B (no incluido en el repositorio). El modelo base aporta la arquitectura y el conocimiento general; el post-entrenamiento especializa la salida hacia comandos de shell.

La relevancia es metodológica más que de rendimiento: documenta con curvas de pérdida y tablas de evaluación un flujo de trabajo de RL para agentes con verl sobre dos RTX A6000 de 48 GB, y publica los checkpoints intermedios para inspección. El autor advierte explícitamente de que los resultados proceden de un split de desarrollo de 48 tareas generadas por plantillas y no constituyen evidencia de fiabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); el autor no detalla variantes |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (se aplican además los términos del modelo base) |
| Formato de pesos | safetensors (exportaciones fusionadas de LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y conserva su arquitectura transformer. El post-entrenamiento se realizó con LoRA y los checkpoints publicados son exportaciones de modelo completo con los adaptadores fusionados. El pipeline incluye limpieza de trayectorias de agente, SFT, aprendizaje por refuerzo con verl (GRPO, Dr. GRPO y DAPO), destilación online (OPD) desde un profesor congelado de 9B y una variante secuencial OPD seguida de DAPO. Los siete subdirectorios corresponden a: `sft_verl_2gpu_v1`, `grpo_2gpu_v1`, `dr_grpo_2gpu_v1`, `dapo_2gpu_v1`, `opd_2gpu_v1`, `self_distill_2gpu_v1` y `opd_then_dapo_2gpu_v1`.

Los experimentos registrados usaron dos RTX A6000 de 48 GB; el autor indica que la reproducción en una sola GPU o con menos memoria no se ha validado para esta release. La carga se documenta con `AutoModelForImageTextToText` y `AutoTokenizer` de Transformers, seleccionando el subdirectorio del checkpoint. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO clásico; el énfasis está en el RL con recompensas verificables sobre tareas de terminal.

## Capacidades

- Generación de comandos de shell como tarea principal, orientada a un agente de terminal.
- Razonamiento de múltiples pasos dentro de un bucle de agente (observación, acción, nueva observación).
- Uso de herramientas (tool use) en el contexto de ejecución de comandos y entorno de terminal.
- Post-entrenamiento con aprendizaje por refuerzo para mejorar la tasa de éxito en tareas compuestas.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito, aunque la clase de carga sugerida (`AutoModelForImageTextToText`) apunta a que el modelo base podría tener componentes multimodales no descritos por el autor.

## Casos de uso

- Proyecto educativo de post-entrenamiento: reproducir el pipeline completo (limpieza de trayectorias, SFT, GRPO/DAPO, destilación) con un alumno de 0,8B y comparar los siete checkpoints publicados.
- Investigación en RL para agentes: usar los checkpoints intermedios para estudiar cómo evoluciona la política entre SFT, GRPO y DAPO en tareas de terminal.
- Destilación online desde un profesor mayor: emplear la variante OPD como referencia para experimentos de destilación con profesor de 9B.
- Evaluación de agentes en entornos aislados: ejecutar el modelo en contenedores o máquinas virtuales desechables para medir tasas de éxito en tareas de shell.
- Generación asistida de comandos en entornos de desarrollo controlados, siempre con revisión humana antes de la ejecución.
- Estudio de metodología de benchmarks: analizar las advertencias del autor sobre solapamiento de instrucciones, presupuestos de cómputo distintos y una sola ejecución por método.
- Base para experimentos de ajuste con LoRA en GPUs de gama alta para consumo, dado el tamaño reducido del modelo.

## Benchmarks y rendimiento

| Metodo | Exitos (split de desarrollo, 4 intentos por tarea) | Pass@4 |
|---|---|---|
| SFT | 139/192 (72,40 %) | 46/48 |
| OPD seguido de DAPO | 183/192 (95,31 %) | 48/48 |

Estos resultados corresponden a un split de desarrollo compuesto de 48 tareas, no a un test independiente retenido. El autor advierte de que las categorías de desarrollo influyeron en el muestreo de datos, de que 37 instrucciones de entrenamiento y desarrollo se solapan en texto, de que las ejecuciones usan presupuestos de cómputo distintos y de que cada método tiene una sola ejecución. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entrenamiento registrado: dos RTX A6000 de 48 GB cada una; no validado en una sola GPU ni con menos memoria.
- Inferencia: al tratarse de un modelo de 0,8B, la VRAM estimada es de aproximadamente 1,6 GB en fp16 y en torno a 0,5-0,8 GB en cuantizaciones de 4 bits, aunque el autor no publica cifras ni pesos cuantizados.
- GPU recomendadas para inferencia: cualquier GPU consumer con 4 GB o más de VRAM debería bastar en fp16; no hay datos oficiales de latencia ni throughput.
- Despliegue: Transformers con soporte para Qwen3.5, seleccionando el subdirectorio del checkpoint. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- El profesor de 9B necesario para reproducir la destilación no está incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| truezfy/terminal-agent-post-training-gpu-poor-edition | 0,8B | no disponible | Agente de terminal post-entrenado con RL | apache-2.0 | Hugging Face y GitHub |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo generalista | según modelo base | Hugging Face |
| Alternativas de agente de terminal de 0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de agente de terminal en la información proporcionada.

## Limitaciones y advertencias

- Los resultados proceden de un split de desarrollo de 48 tareas generadas por plantillas, con solapamiento de texto entre entrenamiento y desarrollo y una sola ejecución por método; no son evidencia de fiabilidad general ni de seguridad en entornos reales.
- El modelo produce comandos de shell: debe evaluarse únicamente en entornos aislados y con revisión humana antes de ejecutar nada.
- Idiomas: solo inglés según la model card.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 0,8B especializado en comandos, la probabilidad de generar comandos incorrectos o destructivos es relevante.
- Licencia apache-2.0 para los pesos publicados, pero se aplican además los términos y la licencia del modelo base Qwen3.5-0.8B; el código de investigación y el harness de benchmark tienen licencias separadas o términos upstream propios.
- La reproducción en una sola GPU o con menos de 48 GB no está validada para esta release.

## Enlaces

- Hugging Face: https://huggingface.co/truezfy/terminal-agent-post-training-gpu-poor-edition
- GitHub (código, configuraciones, curvas de pérdida y tablas de evaluación): https://github.com/truezfy/terminal-agent-post-training-gpu-poor-edition
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
