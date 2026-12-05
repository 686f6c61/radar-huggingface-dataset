# pvelati/Swift-1.5-Qwen3.8-27b-Uncensored-IQ4R-V4

## Resumen

Swift-1.5-Qwen3.8-27b-Uncensored-IQ4R-V4 es un contenedor de pesos en formato Radiance 2.5.0 publicado por el usuario pvelati a partir de la release de cuantizacion W4A16 AutoRound de UkisAI sobre Swift 1.5 Qwen3.8-27B. El modelo subyacente es un derivado de Qwen3.8-27B (Alibaba Cloud) orientado a eficiencia de razonamiento: segun la model card, reduce un 58,5 % los tokens de pensamiento manteniendo una puntuacion un 0,35 % superior, lo que se traduce en una aceleracion de aproximadamente 1,95x en varias tareas. La arquitectura es un transformer denso hibrido con capas gated-delta-net y atencion completa cada cuarta capa, 64 capas y 27 000 millones de parametros.

El contenedor ocupa unos 17,4 GiB y esta disenado para ejecutarse en una sola tarjeta de 32 GB con tensor parallelism 1, lo que lo hace relevante para despliegues de inferencia multimodal (texto e imagen) en hardware de gama profesional. Incluye torre de vision en bf16 y una cabeza MTP (multi-token prediction) embebida para decodificacion especulativa. La licencia es la Swift Open License 1.0, que permite redistribucion no comercial de los pesos y obras derivadas.

Es importante senalar que el autor no etiqueta formalmente el modelo como "uncensored" pese al nombre del repositorio; la descripcion correcta es la de un modelo eficiente en razonamiento con baja sobrerrespuesta ante contenido licito y benigno. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: gated-delta-net + atencion completa cada 4 capas (arquitectura `qwen35`, RAD2) |
| Parametros totales | 27 000 millones (aproximado, segun denominacion del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (segun configuracion de serving `max-model-len`) |
| Tipos de cuantizacion | W4A16 grupo 128 simetrico en capas lineales (u4 codes, u4 zero points, f16 scales); cabeza en int8; proyecciones a/b del delta-net, normas, embedding y torre de vision en bf16; cabeza draft MTP a 2 bits |
| Idiomas soportados | en (ingles) |
| Licencia | Swift Open License 1.0 (redistribucion no comercial); modelo base Qwen3.8-27B bajo Apache 2.0 |
| Formato de pesos | Radiance 2.5.0 (`.rad`), contenedor de 17,4 GiB; origen W4A16 AutoRound en safetensors |
| Capas | 64 |
| Hidden size | 5120 |
| Head dim | 256 |
| Cabezas de query / KV | 24 / 4 |
| Intermediate size | 17 408 |
| Vocabulario | 248 320 |
| Torre de vision | 27 capas, hidden 1152, 16 cabezas, head_dim 72, bf16 |
| Cabeza MTP | 1 capa embebida, draft head a 2 bits |
| Pesos totales del contenedor | 1039 |
| SHA-256 | `2d166c4f475743267b165f04c0ea0d014f4d6518a3f69a2b1ef31b3b0baa8fc6` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas que combina capas gated-delta-net (un mecanismo de estado lineal) con atencion completa intercalada cada cuarta capa. Emplea 24 cabezas de query y 4 cabezas KV con head_dim 256, hidden size 5120 e intermediate size 17 408, sobre un vocabulario de 248 320 tokens. La torre de vision consta de 27 capas con hidden 1152, 16 cabezas y head_dim 72, y se mantiene en bf16 en este contenedor. Se incluye una capa MTP embebida cuya cabeza draft se almacena a 2 bits y se re-puntua contra la cabeza int8, lo que habilita decodificacion especulativa sin un drafter externo fijado.

La cuantizacion procede de la release W4A16 AutoRound de UkisAI: grupo 128, simetrica, sobre 400 capas lineales empaquetadas, calibrada con 256 muestras de `ultrachat_200k` a longitud 2048. El conversor de Radiance importa los codigos, puntos cero y escalas de la release en lugar de recuantizar. Del plan de 1039 pesos, 288 se importan de los codigos empaquetados, 749 se conservan tal cual y 2 se cuantizan segun la receta. No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion completa del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), con un 58,5 % menos de tokens de razonamiento segun la model card.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de vision integrada.
- Razonamiento multi-paso y tareas de varios turnos gracias a la ventana de contexto de 262 144 tokens.
- Decodificacion especulativa mediante la cabeza MTP embebida.
- Capacidades multilingues limitadas al ingles segun el campo `language`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagen: el modelo puede procesar capturas, diagramas o PDFs renderizados junto a texto largo gracias a la ventana de 262 144 tokens y a la torre de vision en bf16, adecuado para extraccion de datos de informes tecnicos.
- Razonamiento eficiente en produccion: al reducir un 58,5 % los tokens de pensamiento, disminuye el coste por consulta en tareas de clasificacion, resumen y respuesta a preguntas donde el razonamiento extendido no aporta precision adicional.
- Despliegue en una sola GPU de 32 GB: el contenedor de 17,4 GiB con tp=1 permite servir el modelo en una unica tarjeta profesional, lo que simplifica la infraestructura frente a la version bf16 de 51 GiB que requiere dos tarjetas.
- Asistencia multimodal en entornos controlados: descripcion de imagenes, respuesta a preguntas visuales y conversion de graficos a texto en flujos internos donde la licencia no comercial es aceptable.
- Investigacion sobre eficiencia de razonamiento: la cabeza MTP y el perfil de cuantizacion W4A16 lo convierten en un banco de pruebas para estudiar decodificacion especulativa y calidad tras cuantizacion de 4 bits.
- Prototipado de pipelines image-text-to-text: la integracion con la libreria Radiance y la configuracion de serving documentada (`max-num-seqs: 4`, `kv-cache-dtype: i8`) facilitan la validacion rapida de casos de uso multimodales antes de escalar a modelos mayores.
- Evaluacion de derivados con baja sobrerrespuesta: util para estudiar el comportamiento del modelo ante contenido licito y benigno en tareas de moderacion o generacion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta la comparacion interna frente a Qwen3.8-27B: 58,5 % menos de tokens de pensamiento, 0,35 % mas de puntuacion y una aceleracion de 1,95x en varias tareas. No se especifican los conjuntos de evaluacion empleados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,4 GiB de pesos en el contenedor Radiance; con cache KV en int8 y `max-num-seqs: 4` el consumo total debe caber en una tarjeta de 32 GB, aunque el autor no realizo una medicion real de VRAM en la R9700.
- GPU recomendadas: tarjetas de 32 GB como la Radeon R9700 mencionada por el autor; tambien encaja en A100 40 GB, H100 80 GB o RTX 5090 por capacidad, aunque no se documenta compatibilidad verificada.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24-32 GB de VRAM (RTX 3090/4090 de 24 GB quedan justas y no estan validadas; RTX 5090 de 32 GB es la opcion mas realista).
- Opciones de despliegue: la libreria Radiance 2.5.0 es el unico runtime documentado; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI, y de hecho la release Quark FP8 del mismo modelo no carga en Radiance 2.5.0.
- Latencia y throughput: no disponibles; el autor no ejecuto serving en la R9700 en esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b (este contenedor) | 27B denso | 262 144 | W4A16 + int8 + bf16 mixto | Swift Open License 1.0 (no comercial) | Radiance 2.5.0, 17,4 GiB |
| Swift-1.5-Qwen3.8-27b bf16 | 27B denso | no disponible | bf16 | Swift Open License 1.0 | Requiere dos tarjetas, ~51 GiB |
| Swift-1.5-Qwen3.8-27b Quark FP8 | 27B denso | no disponible | FP8 | Swift Open License 1.0 | No carga en Radiance 2.5.0 |
| Qwen3.8-27B (base) | 27B denso | no disponible | bf16 | Apache 2.0 | Pesos originales de Alibaba Cloud |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un derivado de Qwen3.8-27B hereda los sesgos del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; la reduccion de tokens de pensamiento puede afectar a la fiabilidad en tareas de razonamiento complejo y no se aportan metricas de exactitud por tarea.
- Limitaciones de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: la Swift Open License 1.0 permite redistribucion no comercial de pesos y obras derivadas; el uso comercial requiere revisar los terminos, y debe conservarse `LICENSE-APACHE-2.0` por la herencia de Qwen3.8-27B.
- El nombre del repositorio incluye "Uncensored", pero el autor indica que el modelo no esta etiquetado formalmente como tal; debe tratarse como un modelo con baja sobrerrespuesta ante contenido licito, no como un modelo sin filtros.
- Serving no validado: el autor no ejecuto el modelo en la R9700, por lo que la afirmacion de "una sola tarjeta" se basa en el tamano del contenedor y no en una medicion real de VRAM.
- Compatibilidad limitada: la release Quark FP8 del mismo modelo no carga en Radiance 2.5.0, lo que restringe las alternativas de cuantizacion dentro del mismo runtime.
- Ecosistema reducido: la libreria Radiance y el formato `.rad` tienen soporte limitado frente a safetensors/GGUF, lo que complica la integracion con herramientas habituales.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pvelati/Swift-1.5-Qwen3.8-27b-Uncensored-IQ4R-V4
- Release de origen (W4A16 AutoRound): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b-W4A16-AutoRound
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Swift Open License v1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Imagen de build Radiance 2.5.0: docker.io/stilldeadcode/radiance:2.5.0 (digest `sha256:25cdef937223b303d6c8657c902da018179a4af2bc97e3ad2c20450027cb82d1`)
