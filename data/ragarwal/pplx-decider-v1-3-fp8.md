# ragarwal/pplx-decider-v1.3-fp8

## Resumen

pplx-decider-v1.3-fp8 es una cuantización en FP8 del clasificador `perplexity-ai/pplx-decider-v1.3`, un modelo de 27B parámetros construido sobre una base Qwen3.5 que no genera texto libre, sino que responde a preguntas de clasificación estructuradas (elección entre categorías, puntuaciones, sí/no y localización de fragmentos de texto). Lo publica el usuario `ragarwal` como checkpoint derivado, no Perplexity, y está pensado específicamente para servirse con SGLang sobre GPUs Hopper (H100, H200).

El interés de esta versión es puramente operativo: reduce el peso de 54 GB a 28 GB y multiplica por aproximadamente 1,7 el throughput respecto al release BF16, manteniendo una concordancia del 99,44-99,65 % en la respuesta principal frente a la implementación de referencia. Emplea cuantización FP8 (float8_e4m3fn) con escalas por bloque de 128x128 en las capas lineales de los 64 bloques del decoder, dejando en BF16 embeddings, normas, torre de visión, cabeza de lectura y el adaptador Locate.

La relevancia actual es que demuestra un patrón de despliegue especializado: un modelo "decider" que recibe un estado (por ejemplo, un mensaje de cliente) y devuelve varias decisiones tipadas con probabilidades y confianza en una sola pasada, con contexto de hasta 200.000 tokens. Eso lo hace útil para enrutado, triaje y anotación a gran escala, no para generación conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con 64 capas, atención y Gated DeltaNet (base Qwen3.5), torre de visión y cabeza de clasificación; cuantización FP8 de capas lineales |
| Parametros totales | 26.085.330.160 (~26,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 200.000 tokens (servidor configurado con `--context-length 200000`) |
| Tipos de cuantizacion | FP8 `float8_e4m3fn` con escala FP32 por bloque 128x128 (GPTQ rounding); entradas FP8 en runtime por token en grupos de 128 canales (DeepGEMM, acumulación FP32); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 29,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un clasificador de 27B sobre Qwen3.5 con 64 capas de decoder. La arquitectura combina atención clásica (q/k/v/o) con capas Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y un MLP con proyecciones gate/up/down. Incluye además una torre de visión, una cabeza de lectura (readout head) y un adaptador y cabeza "Locate" para localizar spans dentro del texto de entrada. Esta versión FP8 cuantiza únicamente las capas lineales de los 64 bloques del decoder; embeddings, normas, `in_proj_a`/`in_proj_b`, torre de visión, cabeza de lectura y el adaptador Locate permanecen en BF16 tal como se publicaron.

El proceso de cuantización usa redondeo GPTQ con escalas de bloque fijas: cada columna se redondea para preservar la salida de la capa sobre datos de calibración, en lugar de redondeo al vecino más cercano. La calibración emplea 1.200 peticiones de decisión de texto del dataset `ragarwal/classifier-calibration` (partición `mix/`), ninguna de ellas en el conjunto de evaluación. El autor advierte que esa mezcla contiene algunas fuentes no comerciales (ANLI, Seahorse). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición completa del dataset ni si hubo RLHF/DPO.

## Capacidades

- Clasificación estructurada multi-pregunta: responde en una sola pasada a varias preguntas tipadas sobre un mismo estado de entrada.
- Preguntas de tipo `choice`: selección entre categorías con distribución de probabilidades y confianza (por ejemplo, enrutado a equipo de billing, support o sales).
- Preguntas de tipo `noul` (sí/no probabilístico): devuelve la probabilidad de que la condición se cumpla, útil para flags como "¿está bloqueado el cliente?".
- Preguntas de tipo `score`: puntuación ordinal con leyenda y probabilidades por nivel (por ejemplo, escala de frustración de calm a angry).
- Preguntas de tipo `locate`: extracción de spans concretos del texto de entrada (por ejemplo, códigos de error), con concordancia del 98,5-98,8 % respecto a la referencia BF16.
- Procesamiento de contexto largo: prompts de hasta 200.000 tokens, con atención FP8 por chunks de 4.096 claves a partir de 16k tokens.
- Capacidad de visión: la torre de visión se mantiene en BF16, aunque la información disponible no detalla tareas de visión concretas.
- No es un modelo generativo conversacional: su salida es un objeto JSON de respuestas tipadas, no texto libre.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: enviar el mensaje del cliente como `state` y definir preguntas `choice` para el equipo destinatario, `noul` para urgencia y `score` para frustración; el modelo devuelve todo en una sola llamada con probabilidades, lo que permite umbrales y escalado automático.
- Enrutado de solicitudes a gran escala: con 20.704 tokens/s de entrada en una H200 y decisiones de 0,43 s sobre 8k tokens, es viable clasificar decenas de miles de peticiones por hora en un único dispositivo.
- Extracción de entidades y códigos: el tipo `locate` permite recuperar códigos de error, identificadores o importes citados en el texto sin un pipeline NER separado.
- Moderación y priorización de colas: combinar preguntas `noul` (¿es abusivo?, ¿requiere intervención humana?) con `score` de severidad para ordenar la cola de revisión.
- Anotación de datasets: usar las probabilidades y la confianza por pregunta para preetiquetar corpus grandes y derivar solo los casos de baja confianza a revisión humana.
- Análisis de conversaciones largas: con contexto de hasta 200k tokens, clasificar hilos completos o documentos extensos sin truncar, algo relevante en soporte con historiales largos o en revisión de contratos.
- Despliegue multi-GPU en producción: el servidor admite varias copias del modelo detrás del mismo puerto con `--dp-size` y balanceo por `total_tokens`, lo que facilita escalado horizontal en clústeres Hopper.

## Benchmarks y rendimiento

Los datos publicados comparan esta cuantización con la referencia BF16 en el conjunto de evaluación de `ragarwal/classifier-calibration`:

| Metrica | BF16 (SGLang) | Este checkpoint FP8 |
|---|---|---|
| Misma respuesta principal | 99,80 % | 99,44-99,65 % |
| Diferencia media de probabilidad | 0,0025 | 0,0068-0,0072 |
| Diferencia p99 de probabilidad | 0,023 | 0,063-0,071 |
| Locate: mismos spans | no disponible | 98,5-98,8 % |
| Throughput de entrada (1x H200) | 12.066 tokens/s | 20.704 tokens/s |
| Latencia por decisión (8k / 30k / 150k tokens) | no disponible | 0,43 / 1,64 / 13,92 s |

El autor indica que la concordancia con etiquetas gold y las métricas de calibración (ECE, Brier, NLL) se mantienen sin cambios dentro del ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el modelo ocupa 28 GB en FP8; el servidor reserva aproximadamente 140 GB en total para memoria de trabajo con prompts de hasta 200k tokens (6 GiB libres para librerías CUDA y 50 GiB retenidos para el forward pass mediante `SGLANG_PPLX_FILL_VRAM*`).
- GPU recomendadas: exclusivamente Hopper, es decir, H100 y H200. El autor no menciona soporte para otras arquitecturas.
- GPU de consumo: no cabe en GPUs consumer según la información disponible; el despliegue requiere unos 140 GB de memoria de GPU y driver 580 o superior con CUDA 13.
- Despliegue: SGLang v0.5.23 con un parche incluido en `serving/` (el SGLang upstream solo sirve decider v1 y v1.1), sobre Docker con runtime NVIDIA. Se puede escalar con `--dp-size` y balanceo `total_tokens`.
- Latencia y throughput: 20.704 tokens/s de entrada en una H200; 0,43 s por decisión con 8k tokens, 1,64 s con 30k y 13,92 s con 150k. El arranque del servidor tarda unos 2 minutos.
- Ajustes relevantes: `SGLANG_PPLX_FP8_ATTENTION=16384:4096` activa atención FP8 para prompts largos (se puede quitar para usar BF16, más lento pero más fiel); `--skip-server-warmup` evita que el servidor muera si llegan prompts largos durante el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ragarwal/pplx-decider-v1.3-fp8 | ~26,1B | 200k | FP8 safetensors | Apache 2.0 | 28 GB, 20.704 tok/s en H200 |
| perplexity-ai/pplx-decider-v1.3 (BF16) | ~26,1B (no confirmado en la información) | no disponible | BF16 | Apache 2.0 (según base) | 54 GB, 12.066 tok/s en H200 |
| Modelos de clasificación encoder pequeños (tipo BERT/RoBERTa) | <1B | típicamente 512-8k | safetensors/GGUF | variable | No soportan preguntas tipadas ni contexto de 200k; comparación cualitativa, sin datos en la información |

No se dispone de datos de benchmarks comparativos con otros clasificadores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde al esquema de preguntas tipadas (`choice`, `noul`, `score`, `locate`).
- Dependencia fuerte de hardware: solo Hopper (H100/H200) y driver 580+/CUDA 13; no hay soporte documentado para GPUs consumer ni para otras familias.
- Requiere un parche de SGLang: el servidor upstream no soporta v1.3, Locate ni prompts de 200k; hay que construir la imagen desde `serving/`.
- La cuantización introduce variabilidad entre ejecuciones por el redondeo FP8 (99,44-99,65 % de concordancia), por lo que no es determinista bit a bit frente a BF16.
- Datos de calibración con fuentes no comerciales (ANLI, Seahorse): conviene revisar la ficha del dataset antes de un uso comercial, aunque la licencia del modelo sea Apache 2.0.
- Riesgo de alucinación en `locate`: los spans pueden diferir de la referencia en un 1,2-1,5 % de los casos.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento fuera del inglés sin evaluación propia.
- Sesgos: no disponibles en la información proporcionada.
- La memoria de trabajo reservada (~140 GB) implica que no se puede compartir la GPU con otras cargas sin ajustar `SGLANG_PPLX_FILL_VRAM*`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragarwal/pplx-decider-v1.3-fp8
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Dataset de calibración: https://huggingface.co/datasets/ragarwal/classifier-calibration
- Imagen de SGLang usada: `lmsysorg/sglang:v0.5.23-cu130-runtime`
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
