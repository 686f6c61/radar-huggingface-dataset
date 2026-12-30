# NeuralNotwerk/SenseNova-Decision-4B-Glint-d1q

## Resumen

SenseNova-Decision-4B-Glint-d1q es una conversión cuantizada del modelo sensenova/SenseNova-Decision-4B publicada por NeuralNotwerk el 27 de diciembre de 2026. No es un modelo de generación de texto al uso: es un modelo de decisión tipada que responde preguntas estructuradas (`noul`, elección, puntuación, cajas delimitadoras y intervalos temporales) sobre un estado, imágenes o vídeo. El autor lo empaqueta en el formato entero `d1q` para su servidor de decisión Glint (`gds`), que ejecuta la inferencia sobre hardware de matrices enteras de Intel, AMD y NVIDIA, o bien en CPU.

Los pesos derivan del modelo base SenseNova-Decision-4B (unos 4.000 millones de parámetros) y se han re-codificado 200 matrices del tronco en códigos de 8 y 4 bits, enteros o flotantes, almacenados como 208 lineales enteras. Todos los formatos están calibrados con GPTQ sobre estadísticas de activaciones de peticiones reales; ningún peso se ha redondeado de forma ingenua. El repositorio ocupa 54,3 GB y contiene seis variantes de cuantización, además de la torre de visión sin cuantizar en un archivo aparte.

La relevancia es doble: por un lado demuestra un pipeline de calibración y empaquetado para formatos enteros de baja precisión con métricas explícitas de deriva frente al modelo en float32; por otro, ofrece una alternativa de despliegue economico (6,13 GB en w8a8) para tareas de clasificación y localización con modelo de 4B, con soporte declarado para SYCL, HIP, CUDA, Vulkan, Metal y NPU Rockchip RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; el modelo base es de tipo transformer con tronco con secciones `gdn` y atención, más torre de visión y cuatro cabezas de localización (cajas y tramos temporales) |
| Parametros totales | ~4B (según el nombre del modelo base, no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8), int4 x int8 (w4a8), int4 x int4 mixto con secciones críticas en int8 (`int4`), int4 x int4 completo (`int4-all`), FP8 (E4M3) x FP8; todas calibradas con GPTQ |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | `.d1q.safetensors` (formato propio de Glint Decision Server), más `sensenova-decision-4b.vision.safetensors` sin cuantizar para la torre de visión |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). Lo que sí detalla es el proceso de conversión: 200 matrices del tronco se re-codifican en 8 y 4 bits, enteras o flotantes, empaquetadas como 208 lineales enteras. GPTQ resuelve cada código de peso contra estadísticas de activación de peticiones reales y los escalares de peso salen de una búsqueda sobre esas mismas estadísticas. En los archivos enteros, el factor de paso de entrada se calibra por matriz; en los de coma flotante, el paso se toma en tiempo de ejecución del mayor valor de cada fila, y los pesos se resuelven contando el ruido que añade ese esquema.

La variante `int4` reparte la precisión de forma asimétrica: las matrices int4 x int4 cubren el 44 % del trabajo de multiplicación y el 15 % del archivo (salidas de feed-forward en capas L8-L30 y entradas de feed-forward en L9-L30), mientras que el 56 % restante del cómputo y el 37 % del archivo permanecen en int8 x int8 (capas `gdn_out` y `gdn_in` pares, entradas y salidas de feed-forward de borde y proyecciones de atención en L3, L7, L11... L31). La torre de visión, su proyector y las cuatro cabezas de localización se distribuyen aparte, sin cuantizar, con los bytes originales del modelo base (682 MB); solo son necesarias para imágenes y vídeo.

## Capacidades

- Clasificación de texto con `pipeline_tag: text-classification` sobre preguntas tipadas.
- Preguntas de tipo `noul` (sí/no o nulo), elección entre opciones y puntuación (`score`).
- Localización espacial mediante cajas delimitadoras y localización temporal mediante intervalos (tramos temporales).
- Respuesta sobre estados, imágenes y vídeo, siempre que se cargue el archivo de visión con `--vision`.
- Modelo de decisión, no de chat: no se documenta generación libre de texto ni razonamiento multi-paso.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta tool calling, function calling ni modo de razonamiento explícito.
- Ejecución nativa en matriz entera en SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada) y Vulkan; en CUDA para Blackwell la w8a8 es nativa pero no se ha probado; NVFP4 solo sería nativo en Blackwell y el autor declara no haberlo ejecutado nunca allí.

## Casos de uso

- Moderación y clasificación de contenido: el modelo responde preguntas tipadas de elección y puntuación sobre un estado de texto, de modo que se pueden integrar umbrales de decisión en un pipeline de moderación en tiempo real con la variante w8a8 de 6,13 GB.
- Detección espacial en imágenes industriales: cargando la torre de visión (`--vision`), el modelo devuelve cajas delimitadoras sobre una imagen; encaja en inspección visual de línea de producción donde solo se requiere localizar, no describir.
- Segmentación temporal de vídeo: las cabezas de intervalos permiten marcar tramos de interés en un vídeo, por ejemplo para resaltar eventos en grabaciones de vigilancia o de partidos con inferencia sobre GPU de gama media.
- Enrutado y triaje de tickets: el modelo emite una elección entre categorías cerradas sobre el estado del ticket, lo que permite construir un clasificador de enrutado de bajo coste (4,35 GB en `int4`) en hardware AMD o Intel sin numpy.
- Despliegue en CPU y aceleradores embebidos: la model card cita ejecución en Vulkan y un NPU Rockchip RK3588; sirve para clasificadores locales en dispositivos de borde donde no hay GPU discreta, aceptando la latencia de 76-80 s por 106 peticiones (219.395 tokens) medida en Vulkan Intel/AMD.
- Evaluación de cuantización en entornos de investigación: el repositorio publica, para cada archivo, la tasa de respuestas cambiadas sobre 399 peticiones (2,5 % en w8a8 hasta 12,0 % en `int4-all`), lo que lo convierte en un banco de pruebas reproducible para estudiar el efecto de la precisión entera en modelos de decisión.
- Servicio de decisión unificado en producción: el servidor Glint expone un único endpoint que responde preguntas tipadas de clasificación, cajas y tiempos; esto simplifica la arquitectura frente a mantener modelos separados de visión, detección y clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí ofrece métricas de deriva respecto al modelo float32 sobre 399 peticiones:

| Archivo | Tamaño | Media / p99 / máximo | Respuestas cambiadas | Nota del autor |
|---|---|---|---|---|
| w8a8 | 6,13 GB | 0,0108 / 0,075 / 0,113 | 10 de 399 (2,5 %) | dentro de sus límites |
| w4a8 | 4,35 GB | 0,0319 / 0,198 / 0,646 | 18 de 399 (4,5 %) | fuera de sus límites |
| int4 (mixto) | 5,34 GB | 0,0473 / 0,288 / 0,333 | 23 de 399 (5,8 %) | fuera de sus límites |
| int4-all | 4,35 GB | 0,1119 / 0,557 / 0,624 | 48 de 399 (12,0 %) | fuera de sus límites, no recomendado |
| fp8 (E4M3) | 6,13 GB | 0,0163 / 0,103 / 0,119 | 10 de 399 (2,5 %) | disponible en la tabla |

Tiempos medidos con w8a8 sobre 106 peticiones (219.395 tokens): 39,0 s en SYCL (Intel), 32,4 s en HIP (AMD), 27,3 s en CUDA (NVIDIA hasta Ada), 71,6 s en Metal (Apple), 76,6 s en Vulkan (Intel) y 80,0 s en Vulkan (AMD). En CPU figura como "runs, slow".

## Requisitos de hardware

- VRAM estimada: 6,13 GB para w8a8 y fp8; 5,34 GB para `int4` mixto; 4,35 GB para `w4a8` y `int4-all`. Dos únicos 4,35-6,13 GB, por lo que cabe en consumer GPU de 8 GB o más de NVIDIA, AMD o Intel.
- GPU recomendadas: NVIDIA con CUDA (hasta Ada, donde w8a8 corre nativa), AMD vía HIP, Intel vía SYCL; también Vulkan en Intel, AMD y NVIDIA. Blackwell solo soporta w8a8 de forma nativa y está sin probar. El formato `int4-all` e `int4` requieren instrucciones int4 nativas, ausentes en varios drivers.
- Cabe en consumer GPU: sí, en cualquier tarjeta con 8 GB o más; para NVFP4 el autor advierte de que no lo ha ejecutado en Blackwell.
- Despliegue: únicamente en Glint Decision Server (`gds`) del repositorio de NeuralNotwerk; los archivos `.d1q` no se cargan en vLLM, llama.cpp, Ollama ni TGI. La torre de visión se añade con `--vision`.
- Latencia y throughput: 27,3 s (CUDA), 32,4 s (HIP) y 39,0 s (SYCL) para 106 peticiones y 219.395 tokens en w8a8; en Vulkan Intel 76,6 s y en Vulkan AMD 80,0 s; en CPU está marcado como lento. No hay más datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| SenseNova-Decision-4B-Glint-d1q | ~4B | `d1q` (int8/int4/FP8, safetensors) | en, zh | apache-2.0 | Publicado, 0 descargas y 0 likes en el momento de la consulta |
| sensenova/SenseNova-Decision-4B | ~4B | safetensors original en coma flotante | no disponible en la ficha | no disponible en la ficha | Modelo base sin cuantizar |
| NVFP4 u otras conversiones int4 de modelos de 4B (p. ej. Gemma, Qwen) | ~4B | GGUF / safetensors cuántico | varios | variables | No disponible información de rendimiento comparable en esta ficha |

Nota: la comparación de rendimiento con alternativas está limitada porque la model card solo publica la deriva respecto a su propio modelo float32, no benchmarks estandarizados.

## Limitaciones y advertencias

- El modelo solo funciona en Glint Decision Server: los pesos `.d1q` no son compatibles con otros runtimes y no se pueden reconvertir a GGUF sin pasar por el formato original en coma flotante.
- Rustiquez de resultado: `int4-all` cambia el 12 % de las respuestas en la peor ejecución (48 de 399), y el propio autor lo desaconseja. `w4a8` e `int4` están declarados "fuera de nuestros límites" (hasta 4,5 % y 5,8 % de respuestas cambiadas) y solo se ofrecen para quien acepte esa deriva.
- Varias combinaciones de hardware están explícitamente sin probar: CUDA en Blackwell (w8a8 nativa sin testear, NVFP4 nunca ejecutada), HIP y CUDA para `int4` y `int4-all`, Vulkan para formatos de 4 bits, y Roadchip NPU solo como opción para `int4`.
- Idiomas limitados a inglés y chino; no hay soporte de español documentado.
- Es un modelo de decisión, no un generador: no expresa texto, no hace razonamiento abierto ni soporta conversaciones multi-turno.
- La torre de visión y las cabezas de localización son necesarias para imagenes y vídeo; sin `--vision` no hay localización, y no están cuantizadas.
- Al ser un modelo de decisión sobre estados, existe riesgo de alucinación/clasificación incorrecta en entradas ambiguas; no se publican análisis de sesgo.
- Licencia apache-2.0 permite uso comercial, pero no se ha verificado la licencia del modelo base (no disponible en la ficha).
- El modelo tiene 0 descargas y 0 likes y fue creado dos días antes de la consulta: no hay evidencia de uso en producción.
- La arquitectura y el entrenamiento del modelo base no están documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/SenseNova-Decision-4B-Glint-d1q
- Modelo base: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Archivo de receta de conversión: `RECIPE.md` dentro del repositorio de Hugging Face
- Configuración de la release: `release/sensenova_decision/config.json` y `release/native/tokenizer.json` dentro del repositorio
