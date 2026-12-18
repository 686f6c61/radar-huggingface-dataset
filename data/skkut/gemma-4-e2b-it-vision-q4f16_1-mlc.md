# skkut/gemma-4-E2B-it-vision-q4f16_1-MLC

## Resumen

`skkut/gemma-4-E2B-it-vision-q4f16_1-MLC` es una conversion comunitaria del modelo instructivo multimodal Gemma 4 E2B de Google a formato MLC LLM, con cuantizacion `q4f16_1` y el torre de vision habilitado para su uso en el navegador mediante WebGPU a traves de web-llm 0.2.89. El paquete oficial `mlc-ai/gemma-4-E2B-it-q4f16_1-MLC` solo soporta entrada de texto y audio; esta variante anade el codificador de vision y un adaptador `image_embed` al wasm compilado, declarando una entrada `image` en el manifiesto del modelo.

El modelo base, Gemma 4 E2B instruction-tuned, es un modelo multimodal de Google que acepta texto, audio e imagen. Esta conversion mantiene una ventana de contexto de 4096 tokens, un chunk de prefill de 512 y un batch maximo de 1, con un requisito de VRAM de aproximadamente 3,7 GB (2,9 GB para parametros de texto/audio y unos 337 MB para el torre de vision). Es relevante porque permite ejecutar inferencia multimodal (texto, audio e imagen) localmente en el navegador sobre WebGPU, sin servidor, lo que facilita prototipos de aplicaciones web con IA sin costes de infraestructura.

La licencia del paquete se declara como Apache-2.0, pero los pesos base derivan de Google Gemma 4 y estan sujetos a los Gemma Terms of Use, por lo que las condiciones finales de uso comercial dependen de esos terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con torre de vision y adaptador de audio; compilado con MLC LLM/TVM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | q4f16_1 (pesos de texto/audio en 4 bits; torre de vision y proyector en float16 sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en el empaquetado; pesos base bajo Gemma Terms of Use |
| Formato de pesos | MLC LLM (`params_shard_0-94.bin`, `tensor-cache.json`, wasm compilado para WebGPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el modelo Gemma 4 E2B de Google en su variante instruction-tuned, que integra un backbone de lenguaje con un torre de vision y soporte de audio. La conversion a MLC LLM compila el modelo a un wasm para WebGPU (`gemma-4-E2B-it-vision-q4f16_1_cs512-webgpu.wasm`) y anade un parche de vision que incorpora el codificador de vision, un adaptador `image_embed` y una tarea `image` en el manifiesto, ademas de una tabla de posiciones plegada.

La entrada de imagen se procesa con un redimensionado fijo a 768x768 (estirado, no recortado), que se divide en parches de 48x48, se agrupa con un pooling 3x3 y produce 256 tokens suaves. El adaptador genera embeddings float16 de forma `[256, 1536]` que web-llm inserta entre los tokens de inicio y fin de imagen (`255999` y `258882`) en lugar de 256 tokens placeholder (`258880`). El redimensionado con antialiasing lo realiza el navegador mediante `createImageBitmap` y OffscreenCanvas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo instructivo.
- Comprension de imagen: descripcion, respuesta a preguntas visuales y conversaciones con imagenes (entrada de 768x768 estirada).
- Entrada de audio, heredada del paquete oficial de MLC.
- Conversaciones multimodales con contenido mixto (imagen + texto) en el mismo mensaje.
- Ejecucion local en navegador via WebGPU con web-llm 0.2.89.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en aplicaciones web sin backend: el modelo acepta imagenes en base64 o URL HTTP y devuelve descripciones en el navegador, adecuado para prototipos de accesibilidad o etiquetado rapido sin infraestructura servidor.
- Asistentes conversacionales multimodales en el cliente: con 4096 tokens de contexto y entrada de imagen y audio, permite construir chatbots que responden sobre capturas, fotos o notas de voz directamente en la pagina.
- Clasificacion y verificacion visual en formularios: el modelo puede recibir una imagen (por ejemplo, un documento o producto) y responder preguntas concretas, util para validaciones ligeras en el navegador.
- Demos educativas de IA multimodal: al ejecutarse en WebGPU sin servidor, sirve para ensenar conceptos de cuantizacion, tokenizacion de imagen y despliegue de LLM en el navegador.
- Procesamiento de audio en el cliente: hereda el soporte de audio del paquete oficial, util para transcripcion o resumen de notas de voz en aplicaciones web ligeras.
- Prototipado rapido de agentes visuales: con batch maximo 1 y contexto 4096, es adecuado para pruebas de concepto de interaccion imagen-texto antes de migrar a un despliegue con GPU dedicada.
- Evaluacion de cuantizacion q4f16_1 en vision: permite comparar la calidad de embeddings de imagen frente a la referencia en float16 en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de calidad reportada es la similitud coseno del adaptador de imagen frente a la referencia de `transformers` 5.15 (`Gemma4VisionModel` + `Gemma4MultimodalEmbedder`, float16) en dos imagenes de prueba de 768x768:

| Prueba | Similitud coseno del adaptador | Referencia fp16 vs fp32 |
|---|---|---|
| Formas sinteticas | 0.999998 | 0.999999 |
| Fotografia | 0.999905 | 0.999938 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,7 GB (3728 MB declarados en el registro de web-llm); 2,9 GB para parametros de texto/audio y unos 337 MB para el torre de vision.
- Requisito de WebGPU: `shader-f16` obligatorio; `buffer_size_required_bytes` de 201.326.592 bytes (192 MiB).
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta pensado para GPUs con soporte WebGPU y `shader-f16` en el navegador.
- Cabe en GPU de consumo: no disponible de forma explicita; el requisito de 3,7 GB de VRAM es compatible con GPUs de consumo modernas con WebGPU, pero no se detallan modelos concretos.
- Opciones de despliegue: web-llm 0.2.89 (WebGPU) con `@mlc-ai/web-runtime` 0.28.0-dev2; el paquete es especifico de MLC LLM y no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skkut/gemma-4-E2B-it-vision-q4f16_1-MLC | no disponible | 4096 | texto, audio, imagen | Apache-2.0 (empaquetado); Gemma Terms of Use (pesos) | Hugging Face, MLC LLM/WebLLM |
| mlc-ai/gemma-4-E2B-it-q4f16_1-MLC | no disponible | no disponible | texto, audio | Gemma Terms of Use | Hugging Face, MLC LLM/WebLLM |
| google/gemma-4-E2B-it | no disponible | no disponible | texto, audio, imagen | Gemma Terms of Use | Hugging Face |

La diferencia principal frente al paquete oficial de MLC es la inclusion del torre de vision y el adaptador de imagen; frente al modelo base de Google, esta version esta cuantizada a q4f16_1 y compilada para WebGPU.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada gravemente los embeddings de imagen, por lo que el torre de vision y el proyector se mantienen en float16 sin cuantizar; no debe asumirse que una cuantizacion completa a 4 bits preserve la calidad visual.
- La entrada de imagen es fija a 768x768 y las imagenes no cuadradas se estiran, no se recortan, lo que puede distorsionar contenido.
- El contexto maximo es de 4096 tokens y el batch maximo es 1, lo que limita conversaciones largas y el procesamiento por lotes.
- Requiere WebGPU con `shader-f16`; navegadores o GPUs sin ese soporte no pueden ejecutar el modelo.
- La licencia declarada como Apache-2.0 aplica al empaquetado y a los scripts de conversion; los pesos base estan sujetos a los Gemma Terms of Use, que deben revisarse para uso comercial.
- No hay datos publicados sobre sesgos, idiomas soportados ni riesgo de alucinacion especificos de esta conversion.
- Es una conversion comunitaria con 24 descargas y 0 likes; no cuenta con el respaldo oficial de Google ni de MLC AI.
- El modelo esta vinculado a versiones concretas de web-llm (0.2.89) y web-runtime (0.28.0-dev2); cambios de version pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/skkut/gemma-4-E2B-it-vision-q4f16_1-MLC
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de build y parches: https://github.com/skkut/Gemma4-WebLLM
- Parche de vision: https://github.com/skkut/Gemma4-WebLLM/blob/master/patches/v087/gemma4-vision.patch
- web-llm: https://github.com/mlc-ai/web-llm
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
