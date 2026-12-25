# ntc-ai/deloop-inkling-particle-slider-joint2

## Resumen

Adaptador LoRA experimental (PEFT) publicado por ntc-ai sobre el modelo base `nokeepai/Inkling-2-Mini-Unbound` (Inkling-2-Mini-Unbound v3). El objetivo del proyecto, denominado deloop-inkling-mini, es reducir el coste de inferencia de Inkling: un modelo de investigación con profundidad recurrente que ejecuta sus doce capas centrales tres veces por defecto (24, 36 o 48 evaluaciones de capa para 1, 2 o 3 pasadas). El adaptador permite aproximar el comportamiento de tres pasadas en una sola pasada.

La metodología combina un adaptador Particle LoRA (PLoRA) de 12,3 MB entrenado con ParticleGAN, que predice dos señales de feedback ausentes y ajusta atención y feedback en las doce capas que se repiten, con una destilación posterior a un LoRA estándar de 8,26 MB que se carga directamente con PEFT y no requiere código particle ni feedback predicho. El resultado del LoRA destilado es limitado: en ARC-Challenge mantiene el 59,4 % de la mejora a una pasada del PLoRA y el 85,2 % a dos pasadas; el propio autor lo marca como experimental al quedar por debajo del umbral de retención del 75 % fijado de antemano.

Es relevante porque documenta un enfoque poco habitual para modelos de profundidad recurrente: adaptadores que compensan el número de pasadas, con un diagnóstico que separa el efecto de la atención y el del feedback (restaurar solo el feedback del PLoRA sobre el LoRA estándar eleva ARC-Challenge a una pasada de 559/942 a 767/942, frente a 772/942 del PLoRA completo). El artefacto en sí es pequeño y solo sirve con el modelo base de 19,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base de profundidad recurrente con 24 capas de texto; 12 capas centrales repetibles |
| Parametros totales | No disponible para el adaptador (tamaño de archivo: LoRA 8,26 MB; PLoRA 12,3 MB); el repo ocupa 0,1 GB |
| Parametros activos | No aplica (no es MoE); el modelo base no indica datos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en); multilingüe no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT), librería PyTorch |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling, un modelo de 24 capas de texto en el que las seis primeras leen el prompt, las doce centrales pueden repetirse y las seis finales generan la respuesta; cada repetición parte del mismo estado inicial con información de la pasada anterior. El PLoRA predice dos señales de feedback que faltan cuando el modelo ejecuta una sola pasada y modifica la atención y el feedback en las doce capas repetibles. Se entrenó con ParticleGAN tomando como referencia el Inkling original de tres pasadas.

Posteriormente, con el "text fitter" de Particle Sliders, se aproximaron las correcciones de atención del PLoRA mediante matrices LoRA estándar, sin mecanismo para inyectar el feedback predicho. El LoRA destilado no necesita el teacher para responder y se carga con PEFT; el PLoRA usa fuerza 0,5 en cada pasada y el LoRA estándar fuerza 1 porque sus pesos ya incorporan la escala. La evaluación se hizo sobre ARC-Challenge (942 preguntas) y ARC-Easy (256 preguntas, subconjunto) y también se reporta un conjunto de validación separado. No se indica el número de tokens de entrenamiento ni la composición completa del dataset más allá de `allenai/ai2_arc`.

## Capacidades

- Responder preguntas de ciencia de opción múltiple (tarea `multiple-choice`), en inglés.
- Reducir el coste de inferencia de Inkling ejecutando una pasada en lugar de tres (24 en lugar de 48 evaluaciones de capa), con la precisión que indican los benchmarks del autor.
- El LoRA estándar funciona solo con PEFT, sin código particle ni feedback predicho del PLoRA.
- La variante PLoRA añade predicción de feedback y ajustes en las doce capas repetibles.
- No consta soporte de tool calling, agentes, visión, audio, modo thinking ni capacidades multilingües: no disponible.
- El uso de un adaptador y otro está restringido: no deben cargarse simultáneamente.

## Casos de uso

- Evaluación de investigación de profundidad recurrente: comparar, con los scripts `deloop.py`, la precisión de Inkling original con 1, 2 y 3 pasadas frente a PLoRA, LoRA destilado y PLoRA solo de atención sobre ARC-Challenge y ARC-Easy, para cuantificar cuánto de la mejora depende de la atención y cuánto del feedback.
- Reducción de coste de inferencia en tareas de opción múltiple: para preguntas de ciencia en inglés, el PLoRA sube la precisión a una pasada del 26,2 % al 82,0 % en ARC-Challenge, lo que permite ejecutar una pasada (24 evaluaciones de capa) en lugar de tres (48) cuando la latencia importa más que la precisión máxima (94,9 % del original a tres pasadas).
- Docencia y reproducción de resultados: el repositorio incluye un entorno fijado (Python 3.12, Linux, CUDA, NVIDIA, `huggingface_hub==2.8.0`) y cuatro comandos de demostración (`--original`, `--plora`, `--lora`, `--attention-only`) para reproducir la tabla de comparación con una pregunta de ejemplo sobre qué instrumento mide la temperatura del agua.
- Validación de adaptadores sin cargar el modelo base: `verify_lora.py` descarga ambos adaptadores y compara el contenido de sus matrices sin cargar Inkling, útil para comprobaciones de integridad en pipelines de CI antes de reservar VRAM.
- Experimentos de destilación de adaptadores: sirve como ejemplo reproducible de cómo aproximar un adaptador no estándar (PLoRA con feedback predicho) mediante matrices LoRA estándar con el text fitter de Particle Sliders, para quienes investiguen la conversión de adaptadores exóticos a PEFT.
- Análisis de errores por ítem: los datos publicados (PLoRA y LoRA destilado discrepan en 323 preguntas de ARC-Challenge a una pasada; 248 acierta PLoRA, 35 el LoRA y 40 fallan ambos) permiten usar el adaptador como caso de estudio de qué preguntas requieren feedback explícito.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Todos los porcentajes son precisión. En negrita, el mejor resultado de cada fila.

ARC-Challenge (942 preguntas):

| Pasadas | Original | PLoRA | Distillado | PLoRA solo atención |
|---|---:|---:|---:|---:|
| 1 | 26,2 % | **82,0 %** | 59,3 % | 62,1 % |
| 2 | 59,2 % | **88,0 %** | 83,8 % | 86,4 % |
| 3 | **94,9 %** | 94,1 % | 94,3 % | 94,6 % |

ARC-Easy (256 preguntas):

| Pasadas | Original | PLoRA | Distillado | PLoRA solo atención |
|---|---:|---:|---:|---:|
| 1 | 30,1 % | **86,7 %** | 62,9 % | 68,8 % |
| 2 | 68,8 % | **93,0 %** | 90,2 % | 89,5 % |
| 3 | 96,5 % | 97,7 % | **98,0 %** | **98,0 %** |

Métricas derivadas reportadas por el autor:

| Metrica | Valor |
|---|---|
| Retencion del LoRA destilado en ARC-Challenge, 1 pasada | 59,4 % de la ganancia del PLoRA (312 de 525 respuestas correctas netas adicionales) |
| Retencion del LoRA destilado en ARC-Challenge, 2 pasadas | 85,2 % |
| Aciertos ARC-Challenge, 1 pasada | PLoRA 772/942; LoRA destilado 559/942; LoRA + feedback del PLoRA 767/942 |
| Concordancias PLoRA vs. LoRA destilado | Discrepan en 323 de 942 preguntas a 1 pasada: PLoRA acierta 248, LoRA acierta 35, ambos fallan 40 |
| Retencion en conjunto de validacion, 1 pasada | 60,1 % de la ganancia del PLoRA (umbral fijado: 75 %, no alcanzado) |

No hay más benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El ejemplo oficial se ejecutó con Python 3.12 sobre Linux, GPU NVIDIA CUDA, en una RTX A6000 de 48 GB.
- El modelo base Inkling se descarga y verifica en el primer arranque: unos 19,6 GB. El adaptador suma 8,26 MB (LoRA) o 12,3 MB (PLoRA), por lo que la VRAM necesaria la determina el modelo base, no el adaptador.
- No se indica si cabe en GPU de consumo ni cuantizaciones compatibles: no disponible.
- Opciones de despliegue: PEFT sobre PyTorch con los scripts del repo (`deloop.py`, `verify_lora.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documentan costes de evaluaciones de capa (24, 36 y 48 para 1, 2 y 3 pasadas) y los resultados correspondientes.

## Comparativa con modelos similares

| Variante | Tipo | Tamaño | 1 pasada (ARC-C) | 2 pasadas (ARC-C) | 3 pasadas (ARC-C) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Inkling-2-Mini-Unbound v3 (original) | Base sin adaptador | repo base ~19,6 GB | 26,2 % | 59,2 % | 94,9 % | No disponible en la información |
| PLoRA (deloop-inkling-mini) | Particle LoRA | 12,3 MB | 82,0 % | 88,0 % | 94,1 % | MIT |
| LoRA destilado (este adaptador) | LoRA PEFT estándar | 8,26 MB | 59,3 % | 83,8 % | 94,3 % | MIT |
| PLoRA solo atención | PLoRA sin feedback aprendido | 12,3 MB | 62,1 % | 86,4 % | 94,6 % | MIT |

No se dispone de comparación con modelos de opción múltiple no basados en Inkling (como otros modelos de ARC-Challenge) en la información proporcionada.

## Limitaciones y advertencias

- El LoRA estándar es experimental según el propio autor: en el conjunto de validación retuvo el 60,1 % de la mejora a una pasada del PLoRA, por debajo del mínimo del 75 % fijado antes de evaluar.
- El LoRA no puede inyectar el feedback predicho del PLoRA; esa es la causa documentada de la brecha a una pasada (559/942 frente a 772/942 en ARC-Challenge).
- No se deben cargar PLoRA y LoRA simultáneamente; el diagnóstico mixto (LoRA + feedback del PLoRA) requiere ambos adaptadores y scripts específicos.
- El adaptador solo funciona con `nokeepai/Inkling-2-Mini-Unbound`; no es reutilizable con otros modelos.
- El modelo es pequeño en tamaño de archivo pero requiere descargar un modelo base de ~19,6 GB y un entorno Python 3.12, Linux y CUDA.
- Solo se ha evaluado inglés y preguntas de opción múltiple de ciencia (ARC-Challenge y ARC-Easy); el comportamiento en otros dominios o idiomas no está documentado.
- Riesgo de alucinación, sesgos y restricciones de contexto: no disponibles en la información proporcionada.
- La precisión a una pasada es limitada (59,3 % en ARC-Challenge con el LoRA destilado): para tareas donde la precisión a tres pasadas es viable (94,3 %) no conviene usar el adaptador como sustituto.
- Licencia MIT: permite uso comercial del adaptador, pero debe verificarse la licencia del modelo base y de los pesos de Inkling antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ntc-ai/deloop-inkling-particle-slider-join2 (ID de la ficha: `ntc-ai/deloop-inkling-particle-slider-joint2`; la model card referencia el proyecto `ntc-ai/deloop-inkling-mini`)
- Archivo PLoRA: https://huggingface.co/ntc-ai/deloop-inkling-mini/resolve/main/deloop-inkling-mini.safetensors
- Archivos del LoRA estándar: https://huggingface.co/ntc-ai/deloop-inkling-mini/tree/main/standard-lora
- Explicación de la conversión a LoRA: https://huggingface.co/ntc-ai/deloop-inkling-mini/blob/main/LORA.md
- Resultados y tiempos: https://huggingface.co/ntc-ai/deloop-inkling-mini/blob/main/RESULTS.md
- GitHub del proyecto: https://github.com/HyperGAN/deloop-inkling-particle-slider
- Text fitter de Particle Sliders: https://github.com/HyperGAN/particle-sliders/blob/d1fa0e279c994fff4e25a474d5ebd49af0eff2a6/packages/particle-sliders-vibe/src/particle_sliders_vibe/text_distill.py
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Revisión del modelo base usada: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/14d5c3e1ced6140d2f150feb74e4c60f65be7bf5
- Dataset: https://huggingface.co/datasets/allenai/ai2_arc
