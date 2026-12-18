# PCIFIC/NemoChunk-Nano-PB6000-NVFP4

## Resumen

NemoChunk-Nano-PB6000-NVFP4 es un checkpoint cuantizado de forma nativa en NVFP4 (coma flotante de 4 bits con escalas FP8 por bloque de 16) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario PCIFIC. El modelo combina una arquitectura Mixture of Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos, un encoder de vision Pixtral de 30 capas en BF16 y una cabeza de lenguaje en FP8 E4M3 exacta. El contexto y los idiomas no estan detallados en la informacion disponible.

El checkpoint esta empaquetado especificamente para inferencia en una unica GPU NVIDIA RTX PRO 6000 Blackwell (96 GiB ECC GDDR7) mediante el runtime NemoChunk-Nano-PB6000, con un arranque en frio estimado de unos 1,5 segundos directamente en VRAM. Su relevancia radica en que demuestra un flujo de cuantizacion NVFP4 de extremo a extremo para hardware Blackwell (sm_120a) con verificacion de la cabeza de lenguaje y pesos MTP nativos para decodificacion especulativa.

La distribucion se realiza como imagen plana de pesos de 53,85 GiB dividida en tres partes de unos 18 GiB por el limite de 50 GiB por archivo de Hugging Face, acompanada del encoder de vision, el tokenizador Tekken v15 de 262.144 tokens y los parametros de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con encoder de vision Pixtral de 30 capas |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits con escalas FP8 por bloque de 16), FP8 E4M3 en la cabeza LM, BF16 en el encoder de vision |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | Imagen plana propietaria `.ncbin` (NVFP4 + FP8 + MTP), `safetensors` para el encoder de vision, `tekken.json`, `params.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de 95B parametros totales con 7B activos por token, derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. La variante publicada por PCIFIC no reentrena el modelo, sino que aplica una cuantizacion NVFP4 nativa dirigida a la arquitectura Blackwell (sm_120a): pesos de 4 bits en coma flotante con escalas FP8 E4M3 compartidas por bloques de 16 elementos, una cabeza de lenguaje en FP8 E4M3 exacta y un encoder de vision Pixtral de 30 capas mantenido en BF16.

El paquete incluye pesos MTP (Multi-Token Prediction) nativos para decodificacion especulativa, un archivo `lm_head_delta_l2.bin` con las normas L2 por fila para verificar de forma sin perdida la cabeza de lenguaje en dos pasadas NVFP4-a-FP8, y el tokenizador oficial Mistral Tekken v15 con un vocabulo de 262.144 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max; por defecto high).
- Procesamiento multimodal de imagenes mediante el encoder de vision Pixtral de 30 capas.
- Razonamiento multi-paso y modos de pensamiento extendido.
- Decodificacion especulativa mediante pesos MTP nativos incluidos en el checkpoint.
- Muestreo con los valores oficiales de Mistral: temperature 1.0, top_p 1.0, min_p 0.005.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en estacion de trabajo con una sola GPU: el checkpoint esta disenado para cargarse completo en los 96 GiB de una RTX PRO 6000 Blackwell, permitiendo analisis de imagenes y texto en un unico equipo sin infraestructura de servidor.
- Despliegue de bajo arranque en frio: la imagen plana `.ncbin` permite un arranque de aproximadamente 1,5 segundos directamente en VRAM, adecuado para servicios que escalan instancias bajo demanda o para entornos de desarrollo con reinicios frecuentes.
- Razonamiento con esfuerzo configurable: los niveles `low`, `high` y `max` permiten ajustar el coste computacional por consulta segun la tarea, desde respuestas rapidas hasta razonamiento extendido.
- Generacion asistida con decodificacion especulativa: los pesos MTP nativos permiten acelerar la generacion autoregresiva en escenarios de alta concurrencia donde el throughput es critico.
- Analisis de documentos con imagenes: el encoder Pixtral de 30 capas en BF16 permite procesar capturas, diagramas o paginas escaneadas junto con texto en una misma peticion.
- Evaluacion e investigacion de cuantizacion NVFP4: el checkpoint incluye artefactos de verificacion (`lm_head_delta_l2.bin`) utiles para estudiar la perdida de precision de NVFP4 frente a FP8 en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 53,85 GiB para la imagen plana de pesos NVFP4 + FP8 + MTP, mas unos 3,2 GiB del encoder de vision BF16, mas el espacio de trabajo de inferencia (KV cache y activaciones). El conjunto encaja en los 96 GiB de la GPU objetivo.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell (96 GiB ECC GDDR7), unica GPU soportada segun la model card (sm_120a).
- Compatibilidad con GPU de consumo: no disponible; el checkpoint esta empaquetado para sm_120a y no se indica soporte para RTX 4090 u otras arquitecturas.
- Opciones de despliegue: runtime propietario NemoChunk-Nano-PB6000; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frio de aproximadamente 1,5 segundos directamente en VRAM; no se proporcionan cifras de latencia por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChunk-Nano-PB6000-NVFP4 (este) | 95B totales / 7B activos | no disponible | NVFP4 + FP8 + BF16 vision | Mistral 5 Ecosystem Open-Weight | Hugging Face, runtime NemoChunk-Nano-PB6000 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | pesos originales del modelo base | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, del que este checkpoint es una derivacion cuantizada. No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware restringido: el checkpoint esta empaquetado exclusivamente para sm_120a (Blackwell) y el runtime NemoChunk-Nano-PB6000; no es portable a otras GPU ni a runtimes estandar como vLLM o llama.cpp.
- Formato propietario: los pesos se distribuyen como imagen plana `.ncbin` dividida en tres partes que deben reensamblarse manualmente con `cat` antes de su uso.
- Licencia: sujeta a la Mistral 5 Ecosystem Open-Weight License, que impone restricciones especificas de uso comercial; deben revisarse sus terminos antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificar el riesgo de alucinacion.
- Sesgos: no disponible.
- Contexto e idiomas: no se especifican la longitud de contexto ni los idiomas soportados, lo que limita la planificacion de casos de uso que dependan de ventanas largas o de cobertura linguistica concreta.
- Cuantizacion NVFP4: aunque se incluye verificacion de la cabeza de lenguaje, no se documenta la perdida de calidad global frente al modelo base en tareas de razonamiento o vision.
- Popularidad y soporte: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PCIFIC/NemoChunk-Nano-PB6000-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
