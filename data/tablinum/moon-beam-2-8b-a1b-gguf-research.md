# tablinum/Moon-Beam-2-8B-A1B-GGUF-Research

## Resumen

Moon-Beam-2-8B-A1B-GGUF-Research es la distribucion en formato GGUF del checkpoint Research Preview de Moon-beam 2, un modelo de lenguaje de tipo Mixture-of-Experts con bucle interno desarrollado por tablinum. Se construye sobre Moon-Beam-8B-A1B (que a su vez parte de inclusionAI/Ling-3.0-tiny) y aplica una innovacion estructural concreta: las capas centrales de la red (12-19) se ejecutan dos veces por token, aportando computo secuencial adicional sin incrementar el numero de pesos.

El modelo totaliza 7.893.392.800 parametros con aproximadamente 1B activos por token, lo que lo situa en la categoria de MoE eficiente en inferencia. Esta version concreta es un retrofit de bucle de ronda 2: un adaptador LoRA (0,29% de los parametros) mas un adaptador de reentrada y routers de banda, entrenado sobre 14M de tokens con una ventana de contexto de 131K. El autor lo publica como Research Preview para fomentar la investigacion abierta sobre arquitecturas con bucles.

La relevancia actual reside en dos frentes: por un lado, la combinacion de atencion hibrida (solo 6 de 24 capas usan MLA con cache creciente, mientras que las otras 18 emplean Kimi Delta Attention con estado de tamano fijo) abre la puerta a contextos de hasta 3M de tokens en una sola GPU de 16 GB; por otro, el autor publica telemetria de routing y resultados negativos, algo poco habitual en lanzamientos de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle interno (capas 12-19 ejecutadas dos veces por token) y atencion hibrida MLA + Kimi Delta Attention |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | ~1B por token |
| Longitud de contexto | 131K tokens (Research Preview); 3M objetivo en la fase Preview |
| Tipos de cuantizacion | Q8_0 a IQ3_XXS, MXFP4_MOE, Lite-Beam v2 de 1-2 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo base con safetensors en tablinum/Moon-Beam-2-8B-A1B-Research) |

## Arquitectura y entrenamiento

Moon-beam 2 es un transformer MoE con una modificacion estructural clave: el bloque central (capas 12-19) se recorre dos veces por token, de modo que cada token recibe mas computo secuencial sin anadir parametros nuevos. La atencion es hibrida: 6 de las 24 capas (mas sus dos pasadas de bucle) usan MLA con cache KV creciente, mientras que las 18 restantes emplean Kimi Delta Attention (KDA) con estado de tamano fijo. Esta combinacion es la que permite plantear contextos de millones de tokens con un coste de cache contenido: a 3M de tokens, el autor estima unos 8 GB de cache KV en q4 mas ~5 GB de pesos Q4, lo que cabria en una GPU de 16 GB.

Esta version Research Preview es un retrofit de bucle de ronda 2 sobre Moon-Beam 1: un adaptador LoRA que representa el 0,29% de los parametros, un adaptador de reentrada y routers de banda, entrenados sobre 14M de tokens. El checkpoint Preview posterior (fase de entrenamiento a peso completo de los 8B parametros con el bucle activo) completo la etapa 1 con 2.278 pasos y ~300M de tokens, seguida de una etapa de contexto largo con YaRN x24 entrenada a 384K mediante paralelismo de contexto en 4 GPU. El autor documenta que, medida de forma justa, la ganancia de modelado de lenguaje del bucle es pequena (0,001-0,005 nats de NLL en dev una vez entrenada tambien la ruta de una sola pasada), y publica ablaciones forward-only sobre que componentes sostiene la segunda pasada.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento y trazas de razonamiento (el modelo se entreno con datos de OpenR1, entre otros).
- Generacion de codigo, con mejora medida en dev sobre MBPP pese a no ser fuente de entrenamiento.
- Matematicas: entrenamiento sobre FineMath y evaluacion en dev de ese dominio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue limitado: la model card declara solo ingles, aunque se reportan mejoras de perplejidad en dev multilingue (de/fr/es/zh) no presente en entrenamiento.
- Modo de bucle de dos pasadas: requiere el script loopmb.py en la version Research Preview; en llama.cpp estandar o mlx-lm se ejecuta como modelo de una sola pasada.
- Compatible con endpoints (tag endpoints_compatible) y con cuantizaciones imatrix.

## Casos de uso

- Investigacion sobre arquitecturas con bucles: el modelo sirve como banco de pruebas reproducible para medir el efecto de ejecutar un bloque de capas dos veces por token, con telemetria de routing y ablaciones publicadas por el autor.
- Experimentos de contexto largo en hardware consumer: gracias a la atencion hibrida KDA, se puede probar recuperacion multi-aguja y tareas de contexto extendido en una unica GPU de 16 GB usando las cuantizaciones Q4 y el checkpoint de contexto largo.
- Generacion de codigo asistida en local: las cuantizaciones GGUF (Q8_0 a IQ3_XXS) permiten desplegar el modelo en llama.cpp u Ollama para autocompletado y explicacion de codigo en estaciones de trabajo sin GPU de datacenter.
- Fine-tuning de adaptadores sobre una base MoE eficiente: con ~1B parametros activos y licencia MIT, es un punto de partida economico para experimentos de ajuste con LoRA en dominios concretos.
- Evaluacion de tecnicas de cuantizacion extrema: las variantes Lite-Beam v2 de 1-2 bits y MXFP4_MOE permiten estudiar la degradacion de calidad en regimenes de muy baja precision.
- Reproduccion de resultados de investigacion: el repositorio se mantiene sin cambios para reproducibilidad, lo que facilita replicar las mediciones de NLL y perplejidad reportadas por el autor.
- Prototipado de asistentes conversacionales en ingles con presupuesto de VRAM ajustado, apoyandose en la ventana de 131K del checkpoint Research Preview.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de NLL en dev y perplejidad frente a Moon-Beam 1 sobre conjuntos limpios (Preview en el paso 1.611):

| Conjunto dev (filas limpias) | Moon-Beam 1 | Preview, bucle on | Preview, bucle off | Perplejidad vs Moon-Beam 1 (bucle on) |
|---|---:|---:|---:|---:|
| Chat (smoltalk test) | 0,833 | 0,698 | 0,701 | -12,6% |
| Web general (FineWeb-Edu) | 2,422 | 2,293 | 2,298 | -12,1% |
| Matematicas (FineMath) | 1,463 | 1,337 | 1,340 | -11,9% |
| Trazas de razonamiento (OpenR1) | 0,451 | 0,345 | 0,347 | -10,0% |
| Codigo (MBPP, no entrenado) | 1,504 | 1,265 | 1,254 | -21,2% |
| Multilingue de/fr/es/zh (no entrenado) | 2,987 | 2,890 | 2,888 | -9,2% |
| Chat escrito por humanos (no_robots) | 1,971 | 1,899 | 1,900 | -6,9% |

## Requisitos de hardware

- VRAM estimada: con pesos Q4 (~5 GB) mas cache KV q4, el autor estima que un contexto de 3M tokens cabria en una GPU de 16 GB (objetivo de la fase Preview, no del checkpoint Research Preview de 131K).
- Para el checkpoint Research Preview con contexto de 131K, la VRAM dependera de la cuantizacion elegida; las variantes de 1-2 bits (Lite-Beam v2) reducen el peso de forma agresiva, mientras que Q8_0 se acerca al tamano del repo (46,9 GB en total para todas las variantes).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o superior permite ejecutar las cuantizaciones Q4-Q8 con contexto amplio; A100/H100 para despliegues multi-usuario.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp y mlx-lm en modo de una sola pasada; el bucle de dos pasadas requiere loopmb.py en la version Research Preview (el runtime nativo con bucle llegara con la Preview). El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B (Research Preview) | ~7,9B | ~1B | 131K (3M objetivo) | MIT | MoE con bucle interno y atencion hibrida MLA+KDA |
| Moon-Beam-8B-A1B | ~8B | ~1B | no disponible | no disponible | Predecesor directo, base sobre Ling-3.0-tiny |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Modelo base sobre el que se construye la familia Moon-Beam |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado Research Preview: es un retrofit de bucle con un adaptador pequeno (0,29% de parametros) entrenado sobre solo 14M de tokens; no equivale al modelo final.
- El bucle de dos pasadas no funciona en llama.cpp estandar: requiere loopmb.py, y los archivos se ejecutan como modelo de una sola pasada en runtimes convencionales.
- La ganancia del bucle medida de forma justa es pequena (0,001-0,005 nats de NLL en dev); el autor lo reconoce explicitamente.
- Solo ingles declarado; el multilingue es emergente y no esta garantizado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo pequeno con ~1B activos, es esperable en tareas de conocimiento factual.
- Sesgos: no documentados en la informacion proporcionada.
- La ventana de 3M tokens es un objetivo de la fase Preview, no una capacidad del checkpoint Research Preview (131K); el autor indica que no reclamara nada antes de medirlo con resultados estilo RULER.
- Licencia MIT: permite uso comercial, pero al ser un research preview conviene validar calidad antes de produccion.
- El autor detecto solapamiento entre conjuntos dev y datos de entrenamiento en mediciones previas y reconstruyo los dev sets; las cifras antiguas no deben usarse.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Modelo base (pesos completos + codigo del bucle): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Release oficial con pesos completos: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Release GGUF oficial (contexto 3M): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Checkpoint 1 de la Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Checkpoint 2 de la Preview (contexto largo): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Predecesor Moon-Beam-8B-A1B: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Modelo base original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
