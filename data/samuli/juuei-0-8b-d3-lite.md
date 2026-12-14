# samuli/juuei-0.8B-d3-lite

## Resumen

juuei-0.8B-d3-lite es un modelo de decisión finlandés de 0,85 mil millones de parámetros desarrollado por el autor independiente samuli. No es un modelo generativo al uso: recibe un estado (un caso, un documento, un registro administrativo) y una o varias preguntas tipadas sobre él, y devuelve probabilidades para cada opción sin generar texto. Admite tres tipos de pregunta: `choice` (elegir entre varias opciones), `noul` (sí/no) y `score` (un nivel en una escala ordenada).

Se trata de un ajuste fino de vllm-sr/d3-lite, a su vez construido sobre Qwen3.5-0.8B, entrenado sobre decisiones finlandesas tipadas de disponibilidad pública. Su nicho es la clasificación y decisión sobre documentación de administración pública finlandesa, con un enfoque de "sistema uno": respuestas rápidas, deterministas y con probabilidad calibrada, servibles mediante vLLM y llama.cpp sin un runtime especializado.

Es el hermano ligero de juuei-E2B-gemma4 y juuei-E4B-gemma4: claramente menos preciso que estos, pero mucho más ligero y desplegable en CPU o en GPUs de consumo con alto rendimiento. Resulta relevante para quienes necesitan procesar grandes volúmenes de expedientes administrativos con requisitos de latencia bajos y sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B vía vllm-sr/d3-lite), con cabecera de decisión tipada |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurada en los ejemplos de servicio) |
| Tipos de cuantizacion | bf16 (1,7 GB), GGUF q8_0 (unos 1,1 GB) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de vllm-sr/d3-lite, que a su vez deriva de Qwen3.5-0.8B, y se ajusta mediante fine-tuning sobre decisiones finlandesas tipadas de disponibilidad pública. La innovación principal no está en la arquitectura del transformer subyacente, sino en la interfaz de decisión: el modelo no genera texto libre, sino que produce una distribución de probabilidad sobre las opciones de cada pregunta tipada (`choice`, `noul`, `score`). Esto lo convierte en un clasificador zero-shot con salida probabilística y confianza asociada.

El entrenamiento se realizó exclusivamente en finlandés y sobre tipos de decisión administrativa. La evaluación se hace sobre casos retenidos de los tipos entrenados (25.641 filas en 116 familias) y sobre tipos nunca vistos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el modelo es de clasificación, no generativo, por lo que estos mecanismos no aplican del mismo modo. La model card menciona el uso opcional de flash-linear-attention para kernels rápidos en GPU.

## Capacidades

- Clasificación zero-shot con salida probabilística sobre opciones definidas en tiempo de inferencia (`choice`).
- Respuestas booleanas sí/no con probabilidad asociada (`noul`).
- Puntuación en escalas ordenadas (`score`).
- Procesamiento de estados largos (documentos, expedientes) con contexto de hasta 16.384 tokens.
- Múltiples preguntas sobre el mismo estado en una sola petición, con coste marginal menor por pregunta.
- Servicio mediante vLLM (`POST /v1/systemone`), llama.cpp (`llama-server`) y transformers (`AutoModel` con `trust_remote_code`).
- Ejecución en CPU y en GPU, incluida cuantización de 8 bits.
- No genera texto; no soporta tool calling ni razonamiento multi-paso en el sentido de los modelos generativos.
- Capacidades multimodales del modelo base (imágenes, vídeo) no fueron entrenadas ni evaluadas en finlandés.

## Casos de uso

- Triaje de expedientes administrativos: clasificar automáticamente documentos entrantes por área de competencia (transporte, servicios sociales, educación) usando preguntas `choice` con criterios definidos por el operador. Adecuado por su rapidez y su salida probabilística, que permite derivar casos de baja confianza a revisión humana.
- Detección de procedimientos de contratación pública: responder preguntas `noul` del tipo "¿es esta una contratación pública?" sobre resoluciones municipales. La model card advierte que en este caso concreto el modelo es menos seguro que juuei-E2B-gemma4 (0,475 frente a 0,995), por lo que conviene usar umbrales de confianza conservadores.
- Enrutamiento de solicitudes ciudadanas: asignar cada solicitud al departamento correspondiente mediante preguntas `choice` sobre el estado del texto. El alto throughput (55-61 decisiones/s con vLLM) permite procesar lotes grandes en horarios acotados.
- Etiquetado masivo de corpus para investigación: clasificar decenas de miles de decisiones con preguntas tipadas y obtener probabilidades para análisis estadístico, sin necesidad de GPU dedicada (funciona en CPU con llama.cpp, aunque a menos de 1 decisión/s).
- Verificación de criterios en pipelines de gestión documental: comprobar si un documento cumple condiciones booleanas (por ejemplo, si menciona un plazo, si afecta a un colectivo concreto) integrado en flujos de automatización.
- Moderación y control de calidad de registros: puntuar decisiones en escalas ordenadas (`score`) para priorizar revisiones o detectar anomalías en series documentales.
- Despliegue en entornos con recursos limitados: servir el modelo en un host solo CPU o en una GPU de consumo para prototipos y pruebas de concepto, dado su tamaño de 1,7 GB en bf16 y 1,1 GB en q8_0.

## Benchmarks y rendimiento

| Metrica | juuei-0.8B-d3-lite | Base (vllm-sr/d3-lite) |
|---|---:|---:|
| Exactitud macro en tipos entrenados (test, 25.641 filas, 116 familias) | 0,551 | 0,476 |
| Exactitud macro en tipos nunca entrenados | 0,469 | 0,450 |

Rendimiento medido en una versión anterior con la misma arquitectura, sobre una NVIDIA RTX 3090, con prompts de unos 450 tokens y una pregunta por petición:

| Servidor | Una petición (mediana) | Throughput con 16-64 peticiones en vuelo |
|---|---:|---:|
| vLLM | 0,043 s | 55-61 decisiones/s |
| llama.cpp, GPU, 8 bits | 0,023 s | unas 37 decisiones/s |
| llama.cpp, CPU (16 hilos), 8 bits | 1,1 s | menos de 1 decisión/s |

Con cinco preguntas por petición, vLLM respondió unas 150 preguntas por segundo. La model card indica que vLLM, llama.cpp (bf16 y 8 bits, CPU y GPU) y transformers coincidieron en la respuesta principal en el 97-99 % de las filas de benchmark, con diferencias en empates cercanos.

## Requisitos de hardware

- VRAM estimada: unos 1,7 GB en bf16 y 1,1 GB en GGUF q8_0; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 3090 (medido), RTX 4090, A100, H100; cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 16384`), llama.cpp (`llama-server` con `-b` y `-ub` ajustados al prompt más largo, y `-ngl 99` en GPU), transformers con `AutoModel` y `trust_remote_code=True`.
- Latencia y throughput: 0,023-0,043 s por petición en GPU; 55-61 decisiones/s con vLLM; unas 150 preguntas/s con cinco preguntas por petición; en CPU de 16 hilos, 1,1 s por petición.
- En llama.cpp, cada prompt debe caber en un lote físico; con el valor por defecto de 512 tokens las peticiones largas fallan, por lo que hay que subir `-b` y `-ub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud macro (entrenados) | Licencia | Despliegue |
|---|---:|---|---:|---|---|
| juuei-0.8B-d3-lite | 0,85B | 16.384 | 0,551 | Apache 2.0 | vLLM, llama.cpp, transformers, CPU |
| juuei-E2B-gemma4 | no disponible | no disponible | no disponible en esta ficha (superior según la model card) | no disponible | requiere runtime específico |
| juuei-E4B-gemma4 | no disponible | no disponible | no disponible en esta ficha (el más preciso de la familia según la model card) | no disponible | requiere runtime específico |
| vllm-sr/d3-lite (base) | 0,85B | no disponible | 0,476 | no disponible | no disponible |

La model card sitúa a juuei-E4B-gemma4 como la opción cuando prima la precisión, a juuei-E2B-gemma4 como equilibrio y a este modelo cuando se necesita vLLM, llama.cpp, un host solo CPU o alto throughput. No se dispone de cifras detalladas de los hermanos en la información proporcionada.

## Limitaciones y advertencias

- Precisión claramente inferior a la de sus hermanos mayores: 0,551 de exactitud macro en tipos entrenados y 0,469 en tipos no vistos, frente a modelos que la model card describe como claramente más seguros.
- Solo finlandés: las preguntas y opciones deben escribirse en finlandés; el rendimiento en otros idiomas no está medido.
- No genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- Riesgo de calibración: en el ejemplo de contratación pública la probabilidad de "sí" fue 0,475, lo que puede inducir errores si se usa un umbral de 0,5 sin revisión; conviene calibrar umbrales por caso de uso.
- Capacidades multimodales del modelo base no entrenadas ni evaluadas en finlandés; no deben asumirse.
- En llama.cpp, prompts más largos que el lote físico configurado fallan; hay que ajustar `-b` y `-ub`.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que limita la auditoría de posibles sesgos en decisiones administrativas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación independiente y la baja precisión desaconsejan usarla como único criterio en decisiones con impacto legal.
- El modelo se creó en diciembre de 2026 según los metadatos del Hub; verificar la vigencia de la información y de las versiones de transformers (la model card fija `transformers==5.17.0`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/juuei-0.8B-d3-lite
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Hermano mayor juuei-E2B-gemma4: https://huggingface.co/samuli/juuei-E2B-gemma4
- Hermano mayor juuei-E4B-gemma4: https://huggingface.co/samuli/juuei-E4B-gemma4
