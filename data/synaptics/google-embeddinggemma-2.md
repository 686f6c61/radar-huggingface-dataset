# Synaptics/Google-EmbeddingGemma-2

## Resumen

EmbeddingGemma-2 es un modelo de embeddings multimodal desarrollado originalmente por Google que proyecta texto, imágenes, vídeo y audio en un unico espacio vectorial de 768 dimensiones, con soporte de truncamiento Matryoshka a 512, 256 o 128 dimensiones. La version publicada por Synaptics es una compilacion cuantizada del modelo base, optimizada especificamente para los procesadores de la serie Astra SL2610 con acelerador NPU Torq, y distribuida en formato de grafos compilados (`.vmfb`) mas pesos auxiliares en `.npy` y `.json`.

Esta ficha cubre la build de 8 bits (int8 con bloques de 32 y activaciones bf16), que es la recomendada por el autor y ocupa 2,3 GB en disco. Existen tambien ramas `q4` (1,1 GB, coseno 0,976 frente a fp32) y `bf16` (3,6 GB, la mas fiel al original). El modelo base subyacente es `google/embeddinggemma-2`, convertido a ONNX por `onnx-community` y posteriormente compilado por Torq para ejecutarse en la NPU del chip.

La relevancia de esta publicacion es practica: demuestra que un modelo de embeddings multimodal puede ejecutarse en hardware de borde con latencias de 389 ms para una consulta de texto de 128 tokens y 2,7 s para una imagen de 384x384, con aceleraciones de entre 6,8x y 19,2x frente a la misma build en CPU. No es un modelo generativo ni un LLM: es un encoder de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal (texto + vision + audio) con cuerpo de texto transformer y encoders separados que proyectan a tokens suaves; compilado a grafos NPU Torq |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 o 512 tokens segun el cuerpo de texto empleado (`text_body_s128` / `text_body_s512`) |
| Tipos de cuantizacion | int8 con bloque 32 y activaciones bf16 (build principal); q4 (rama `q4`); bf16 (rama `bf16`) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vmfb` (grafos compilados para NPU), `.npy` (tabla de embeddings y front-end mel), `.json` (tokenizer, config, manifiesto); ONNX de origen en `onnx/` |
| Dimension del embedding | 768 (Matryoshka: 768, 512, 256, 128) |
| Modalidades de entrada | Texto, imagen, video (fotogramas), audio |
| Tamano del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un esquema de tres torres que converge en un unico espacio de embeddings. Los encoders de vision y audio convierten una imagen, un fotograma de video o un clip de sonido en tokens suaves dentro del espacio de embeddings del modelo de texto; el host los inserta en las posiciones reservadas de la secuencia de tokens y el cuerpo de texto procesa la secuencia completa para producir el vector final. El cuerpo de texto opera con ventanas de 128 tokens (consultas e imagenes) o 512 tokens (documentos, video y audios largos). El encoder de vision acepta entradas de 384x384 y las reduce a 64 tokens suaves; el encoder de audio trabaja sobre ventanas de 1,4, 2,8, 5,6 u 11,2 segundos.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO, objetivos de contraste) no estan disponibles en la informacion proporcionada. Lo que si documenta el autor es el proceso de conversion: los grafos ONNX de `onnx-community/embeddinggemma-2-ONNX` se compilan con torq-tools a redes estaticas con formas fijas y memoria NPU reservada por red, y la tabla de embeddings de tokens se mantiene en CPU con mapeo de memoria para no consumir RAM de la NPU. La innovacion tecnica destacable no esta en el modelo sino en el despliegue: cuantizacion int8 por bloques con activaciones bf16 que conserva un coseno de 0,997 frente a fp32 sobre una biblioteca multimedia, y un pipeline de inferencia que reparte front-end (tokenizador, mel) en CPU y cuerpos neuronales en NPU.

## Capacidades

- Generacion de embeddings de texto con dimensiones truncables (768, 512, 256, 128) para ajustar coste de almacenamiento y busqueda.
- Embeddings de imagen: una imagen de 384x384 se convierte en 64 tokens suaves y se proyecta al mismo espacio que el texto.
- Embeddings de video: procesamiento fotograma a fotograma mediante el encoder de vision, con el cuerpo de texto de 512 tokens para secuencias mas largas.
- Embeddings de audio: ventanas de 1,4 a 11,2 segundos con front-end log-mel en CPU.
- Recuperacion multimodal cruzada: una consulta de texto puede compararse directamente contra fotos, fotogramas o clips de sonido.
- Busqueda sobre bibliotecas multimedia locales mediante similitud coseno.
- No soporta tool calling ni function calling: es un encoder, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en bibliotecas multimedia locales: indexar fotos, videos y audios con sus descripciones y consultar con texto, imagen o sonido; el demo `media_search.py` de torq-examples implementa exactamente este flujo sobre NPU.
- Deduplicacion y agrupamiento de activos visuales en dispositivos de borde: comparar embeddings de imagenes de 384x384 (2,7 s por imagen en SL2619) para detectar duplicados sin enviar contenido a la nube.
- Clasificacion y etiquetado automatico de audio corto: ventanas de 1,4 s procesadas en 302 ms permiten etiquetar clips de voz o sonido ambiente en tiempo casi real.
- Recuperacion aumentada en asistentes embebidos: usar el cuerpo de texto de 128 tokens (389 ms) para recuperar pasajes relevantes de un corpus local antes de pasarlos a un LLM pequeno en el mismo dispositivo.
- Moderacion y filtrado de contenido en el borde: precalcular embeddings de referencia y comparar entradas nuevas por similitud coseno para marcar contenido proximo a categorias conocidas.
- Indexacion de archivos personales en dispositivos de almacenamiento domestico: el modelo cabe en 2,3 GB y consume entre 198 MB y 381 MB de RAM por red, lo que permite ejecutarlo en un procesador Astra SL2610 sin GPU dedicada.
- Analisis de video por fotogramas: extraer fotogramas, proyectarlos con el encoder de vision y agrupar escenas por similitud usando el cuerpo de 512 tokens para los descriptores agregados.

## Benchmarks y rendimiento

Rendimiento de la build de 8 bits en un Synaptics SL2619, tiempo por llamada tras un calentamiento, una red por proceso, comparado con ONNX Runtime 1.27 sobre los 2 nucleos de CPU de la placa con los mismos pesos:

| Red | NPU | CPU (ONNX Runtime) | Aceleracion NPU | RAM | Tamano de fichero |
|---|---|---|---|---|---|
| text S=128 | 389 ms | 4774 ms | 12,3x | 198 MB | 165 MB |
| text S=512 | 2185 ms | 17546 ms | 8,0x | 220 MB | 186 MB |
| vision 384x384 | 2734 ms | 18612 ms | 6,8x | 330 MB | 303 MB |
| audio 1,4 s | 302 ms | 5793 ms | 19,2x | 352 MB | 328 MB |
| audio 2,8 s | 463 ms | 7859 ms | 17,0x | 355 MB | 331 MB |
| audio 5,6 s | 935 ms | 12067 ms | 12,9x | 361 MB | 337 MB |
| audio 11,2 s | 2041 ms | 20613 ms | 10,1x | 381 MB | 357 MB |

Extremo a extremo: una consulta de texto tarda 0,39 s, una imagen 3,1 s (vision mas texto), un sonido de 0,7 a 1,3 s y un sonido de 11 s unos 4,2 s. Calidad de la cuantizacion: coseno de 0,997 frente a fp32 para la build de 8 bits y 0,976 para la de 4 bits, medidas sobre una biblioteca multimedia. No se han publicado resultados de benchmarks de recuperacion (MTEB, ImageNet, AudioCaps u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores Synaptics Astra SL2610 con NPU Torq; el modelo esta compilado para esa NPU y no se distribuye en un formato portable estandar como GGUF o safetensors.
- VRAM: no aplica; el modelo consume RAM del sistema. Por red, entre 198 MB (texto S=128) y 381 MB (audio 11,2 s); los ficheros en disco van de 165 MB a 357 MB, con un total de 2,3 GB para la build de 8 bits.
- GPU: no se documenta soporte de GPU. La comparativa oficial es NPU frente a CPU (ONNX Runtime 1.27 sobre 2 nucleos).
- Cabe en hardware de borde, no en el sentido habitual de GPU de consumo: no hay builds para RTX 4090, A100 o H100 en la informacion proporcionada.
- Opciones de despliegue: torq-tools y el runtime Torq sobre la NPU; los grafos ONNX de origen en `onnx/` pueden ejecutarse con ONNX Runtime en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la NPU multiplica por 6,8 a 19,2 la velocidad de la CPU en el mismo chip. No se documenta throughput agregado en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/Google-EmbeddingGemma-2 (esta ficha) | no disponible | 128 / 512 tokens | Texto, imagen, video, audio | Apache 2.0 | Hugging Face, compilado para NPU Astra SL2610 |
| google/embeddinggemma-2 | no disponible | no disponible | Texto, imagen, video, audio | no disponible en la informacion proporcionada | Modelo base de Google |
| onnx-community/embeddinggemma-2-ONNX | no disponible | no disponible | Texto, imagen, video, audio | no disponible en la informacion proporcionada | ONNX portable, ejecutable con ONNX Runtime |

La comparacion con modelos de embeddings de terceros (por ejemplo familias tipo CLIP, SigLIP o E5) no esta disponible en la informacion proporcionada, por lo que no se incluyen cifras que no puedan contrastarse.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling; cualquier caso de uso que requiera generacion necesita un LLM adicional.
- Dependencia fuerte del hardware: los ficheros `.vmfb` son especificos de la NPU Torq de los procesadores Astra SL2610; fuera de esa plataforma solo sirven los grafos ONNX de origen, con el coste de CPU asociado.
- La ventana de contexto efectiva es de 128 o 512 tokens; documentos o secuencias mas largas deben trocearse antes de embeddear.
- La build de 4 bits pierde calidad de forma medible (coseno 0,976 frente a 0,997 de la de 8 bits); en recuperacion sensible conviene validar el impacto antes de adoptarla.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar cobertura multilingue sin verificacion previa.
- Riesgo de sesgo y de falsos positivos en recuperacion heredado del modelo base de Google, cuyos detalles de entrenamiento y evaluacion no se incluyen en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/embeddinggemma-2` antes de desplegar en produccion.
- El repositorio ocupa 12,3 GB por incluir todas las ramas y los grafos ONNX de origen; la descarga del demo selecciona solo la build correspondiente a la etiqueta de version.
- No hay benchmarks publicados de calidad de recuperacion (MTEB u otros) en la informacion disponible; las unicas metricas son de latencia y de fidelidad de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptics/Google-EmbeddingGemma-2
- Rama q4: https://huggingface.co/Synaptics/Google-EmbeddingGemma-2/tree/q4
- Rama bf16: https://huggingface.co/Synaptics/Google-EmbeddingGemma-2/tree/bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Conversion ONNX: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Repositorio de ejemplos y demos: https://github.com/synaptics-torq/torq-examples
- Synaptics AI Developer Zone: https://developer.synaptics.com
- Portal de soporte Astra: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Synaptics (sitio corporativo): https://www.synaptics.com/
