# ziphell/embeddinggemma-2-onnx-q4-audio

## Resumen

`ziphell/embeddinggemma-2-onnx-q4-audio` es un repositorio derivado que empaqueta únicamente el codificador de audio cuantizado a q4 del modelo `google/embeddinggemma-2`, exportado a ONNX. Lo publica el usuario ziphell como complemento del repositorio `ziphell/embeddinggemma-2-onnx-q4`, que contiene los codificadores de texto y visión. No es un modelo entrenado desde cero: los pesos son byte a byte idénticos a los del repositorio `onnx-community/embeddinggemma-2-ONNX` (commit `daa72c51243991dfcaf9f9137d2c573d8f7790c0`, del 6 de octubre de 2026), verificado mediante `SHA256SUMS`.

El objetivo es permitir la generación de embeddings de audio en el mismo espacio vectorial de 768 dimensiones que los embeddings de texto e imagen del modelo base, de modo que se puedan hacer búsquedas y comparaciones cruzadas entre modalidades. Está pensado para ejecutarse en CPU con `transformers.js` 4.x u `onnxruntime-node`, con un consumo de unos 189 MB en disco y una velocidad aproximada de 19 veces el tiempo real en CPU.

Su relevancia es acotada: se trata de un componente opcional de respaldo para pipelines de recuperación de contenido hablado, no de un modelo completo. La propia model card documenta con mediciones qué tareas funcionan y cuáles no, lo que lo convierte en un caso útil para evaluar expectativas realistas sobre embeddings de audio cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio exportado a ONNX (arquitectura interna no detallada en la model card) |
| Parametros totales | No disponible (el repositorio pesa aproximadamente 189,3 MB en q4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de audio, equivalentes a unos 327 s por clip a 25 tokens por segundo de audio |
| Tipos de cuantizacion | q4 (ONNX) |
| Idiomas soportados | No disponible (la model card indica recuperacion multilingue y entre idiomas en pruebas, sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`audio_encoder_q4.onnx` y `audio_encoder_q4.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye el codificador de audio del modelo `google/embeddinggemma-2` ya exportado a ONNX y cuantizado a q4 por `onnx-community`. Los dos ficheros que lo componen son `onnx/audio_encoder_q4.onnx` (245.543 bytes) y `onnx/audio_encoder_q4.onnx_data` (189.075.968 bytes), con hashes SHA256 publicados en la model card y verificados contra el upstream.

La integración prevista es añadir estos ficheros en el directorio `onnx/` junto a `model_q4.onnx` y `vision_encoder_q4.*` del repositorio de texto y visión, manteniendo la clave `audio_config` en `config.json` sin anularla. La interfaz de uso es `AutoProcessor` más `AutoModel` de `transformers.js` 4.x: se pasa un `Float32Array` mono a 16 kHz y se obtiene un `sentence_embedding` de 768 dimensiones compartido con texto e imagen. La tasa de compresión es de 25 tokens por segundo de audio.

## Capacidades

- Generación de embeddings de audio en un espacio vectorial de 768 dimensiones compartido con los embeddings de texto e imagen del modelo base.
- Recuperación de contenido hablado multilingüe y consultas entre idiomas (query de texto a audio hablado).
- Similitud aproximada de audio, detección de canto y manejo de voz con ruido.
- Procesamiento por lotes de clips de hasta 327 s; para audio más largo hay que trocear, por ejemplo en ventanas de 30 s.
- Ejecución en CPU con `onnxruntime-node` a aproximadamente 52 ms por segundo de audio (unas 19 veces el tiempo real).
- No ofrece marcas de tiempo ni transcripción.
- No está diseñado para clasificación de emociones, estilo musical, instrumentos ni efectos de sonido, según las mediciones del autor.

## Casos de uso

- Búsqueda de contenido hablado por consulta de texto: se indexan los embeddings de audio de un archivo de podcasts o grabaciones y se consulta con texto; el modelo devuelve el clip más similar en el espacio compartido de 768 dimensiones. El autor reporta 12 aciertos top-1 sobre 14 en una prueba mixta pequeña, cercano pero por debajo de una pipeline de ASR más texto.
- Recuperación entre idiomas en archivos de voz: al compartir espacio con el codificador de texto, una consulta en un idioma puede recuperar fragmentos hablados en otro sin transcripción intermedia, útil cuando no se quiere pagar el coste de un ASR.
- Detección de canto o de voz con ruido: el modelo tolera similitud laxa y permite etiquetar clips como habla, canto o habla ruidosa en un pipeline de preprocesado.
- Filtrado previo en un sistema de ASR: descartar o agrupar segmentos de audio antes de transcribirlos, reduciendo el volumen que llega al modelo de reconocimiento.
- Deduplicación de grabaciones: comparar embeddings de clips para detectar audios repetidos o casi idénticos en un corpus, con la advertencia de que las similitudes en audio son poco discriminativas (el autor mide colapsos de coseno entre 0,82 y 0,95 en estilos instrumentales).
- Prototipado en el navegador: al ser ONNX q4 de 189 MB y ejecutarse con `transformers.js` 4.x, permite demos de búsqueda de audio en cliente sin GPU.
- Indexación multimodal unificada: combinar los embeddings de audio con los de texto e imagen del repositorio hermano para construir un único índice vectorial de 768 dimensiones sobre contenido mixto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card incluye mediciones propias del autor sobre pruebas pequeñas, que se recogen a continuacion tal cual:

| Tarea | Resultado reportado |
|---|---|
| Recuperacion de contenido hablado (prueba mixta, top-1) | 12/14 |
| Emocion (misma frase en 6 emociones, coseno por pares) | 0,95 a 0,98; texto a emocion 1/7 |
| Estilo musical o instrumento (13 estilos generados) | 7/28 top-1; embeddings colapsados entre 0,82 y 0,95 |
| Efectos de sonido (aplausos, lluvia, trueno; 3 muestras) | Debil; lluvia y trueno indistinguibles |
| Velocidad en CPU q4 (`onnxruntime-node`) | Aproximadamente 52 ms por segundo de audio (unas 19 veces el tiempo real) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, que es ejecución en CPU con `onnxruntime-node`; el peso en disco es de 189,3 MB.
- GPU recomendadas: no disponible; el autor no documenta ejecución en GPU.
- Cabe en GPU de consumo: no disponible como dato medido, aunque por tamano (menos de 200 MB en q4) es compatible con cualquier GPU de consumo si se ejecuta con un runtime ONNX con soporte CUDA o DirectML.
- Opciones de despliegue: `transformers.js` 4.x (`AutoProcessor` y `AutoModel`), `onnxruntime-node` en CPU; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 52 ms por segundo de audio en CPU q4, es decir, unas 19 veces el tiempo real; 25 tokens por segundo de audio.
- Límite de clip: 8.192 tokens, unos 327 s; trocear en ventanas de 30 s para audio más largo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ziphell/embeddinggemma-2-onnx-q4-audio` | Encoder de audio ONNX q4, 768 d | 8.192 tokens de audio (unos 327 s) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Solo audio; requiere el repositorio hermano de texto y visión |
| `onnx-community/embeddinggemma-2-ONNX` | Exportacion ONNX completa del modelo base | No disponible | Apache-2.0 | Hugging Face | Origen upstream de estos ficheros; incluye texto, vision y audio |
| `google/embeddinggemma-2` | Modelo base original | No disponible | Apache-2.0 segun la model card de Google | Hugging Face | Referencia de pesos originales; la card enlaza la pagina de licencia de Gemma 4 |

## Limitaciones y advertencias

- No sirve para clasificacion de emociones: la misma frase en seis emociones produce cosenos entre 0,95 y 0,98 y la consulta texto a emocion acierta 1 de cada 7.
- No sirve para estilo musical ni instrumentos: 7 aciertos top-1 sobre 28 y embeddings colapsados entre 0,82 y 0,95.
- Efectos de sonido muy debiles: con tres muestras, lluvia y trueno son indistinguibles.
- No genera marcas de tiempo ni transcripcion; para eso hay que combinar con un ASR.
- El limite de 8.192 tokens de audio obliga a trocear clips largos, lo que puede degradar la coherencia entre fragmentos.
- La licencia declarada es Apache-2.0, pero la model card advierte de que la card de Google enlaza la pagina de licencia de Gemma 4; conviene confirmar los terminos aplicables antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no hay informacion sobre idiomas soportados ni sobre sesgos; el mantenimiento depende de un unico autor.
- Las mediciones de calidad provienen de pruebas pequenas del propio autor (14, 7, 28 y 3 muestras), por lo que no son extrapolables a produccion sin una evaluacion propia.
- Requiere mantener `audio_config` en `config.json` y colocar los ficheros en `onnx/` junto a los del repositorio hermano; si se anula esa clave, el codificador de audio no se carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ziphell/embeddinggemma-2-onnx-q4-audio
- Repositorio hermano de texto y vision: https://huggingface.co/ziphell/embeddinggemma-2-onnx-q4
- Exportacion ONNX upstream: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2
