# shiwano/videoprism-gguf

## Resumen

VideoPrism-LvT-B en formato GGUF es una conversion independiente del checkpoint `google/videoprism-lvt-base-f16r288`, realizada por el usuario shiwano para su uso con el motor de inferencia `imaging.cpp`. El modelo original, desarrollado por Google DeepMind y presentado en el articulo "VideoPrism: A Foundational Visual Encoder for Video Understanding" (ICML 2024), es un codificador visual y de texto disenado para generar representaciones vectoriales de video y de texto en un espacio comun.

Con 247.672.576 parametros de pesos completos, el paquete GGUF (480,2 MiB, ~0,5 GB de repositorio) contiene el codificador de video, el codificador de texto y el tokenizador SentencePiece `c4_en`. Cada inferencia produce un vector normalizado de 768 dimensiones en float32 (`embedding.npy`), util para recuperacion y ranking de clips de video mediante producto escalar con consultas de texto.

Su relevancia radica en habilitar la extraccion de embeddings de video en un runtime ligero basado en GGUF/GGML, sin depender del stack de Flax/PyTorch original. La conversion fija internamente la resolucion de entrada a 288 x 288 sobre 16 fotogramas muestreados uniformemente, y trunca las consultas de texto a 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual de video y codificador de texto (VideoPrism, arquitectura `videoprism-lvt-base` en imaging.cpp) |
| Parametros totales | 247.672.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como ventana de contexto generativa; 16 fotogramas por video y 64 tokens de texto como maximo |
| Tipos de cuantizacion | F16 (matrices lineales y embeddings de token) y F32 (sesgos, parametros de normalizacion, embeddings posicionales y query de pooling) |
| Idiomas soportados | no disponible (tokenizador `c4_en`, orientado a ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `videoprism-lvt-base-f16.gguf`, 480,2 MiB) |

## Arquitectura y entrenamiento

VideoPrism es un codificador visual fundacional para comprension de video que combina un codificador de video y un codificador de texto alineados en un espacio de embeddings de 768 dimensiones. La variante LvT-B (lightweight Vision Transformer, base) procesa 16 fotogramas muestreados de forma uniforme a 288 x 288 pixeles; los clips cortos repiten fotogramas para completar la ventana. El texto se canonicaliza y se trunca a 64 tokens mediante un tokenizador SentencePiece `c4_en` con 32.000 entradas de vocabulario.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste como RLHF o DPO para esta variante. La conversion a GGUF, realizada por shiwano, separa las capas Flax apiladas, reordena las matrices de proyeccion, pliega escalas de normalizacion y pooling, genera posiciones de texto y exporta las reglas del tokenizador. Las matrices lineales y los embeddings de token se almacenan en F16, mientras que sesgos, parametros de normalizacion, embeddings posicionales y la query de pooling se conservan en F32.

## Capacidades

- Generacion de embeddings de video normalizados de 768 dimensiones a partir de 16 fotogramas a 288 x 288.
- Generacion de embeddings de texto normalizados de 768 dimensiones en el mismo espacio vectorial, lo que permite comparar ambos dominios con producto escalar.
- Recuperacion y ranking de clips de video frente a consultas de texto (por ejemplo, "A man drumming on bottles").
- Procesado de lotes de clips mediante linea de comandos (`imaging-cli`), escribiendo `embedding.npy` por cada entrada.
- Decodificacion de video mediante FFmpeg y ffprobe (requeridos en el PATH).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente; es un modelo puramente de representacion.
- No se reportan capacidades multilingues; el tokenizador es `c4_en`.

## Casos de uso

- Busqueda semantica de video por texto: indexar una biblioteca de clips generando un vector de 768 dimensiones por video y responder consultas en lenguaje natural calculando el producto escalar con el embedding de la consulta. Es adecuado porque el modelo alinea texto y video en el mismo espacio.
- Moderacion y clasificacion de contenido audiovisual: extraer embeddings de fragmentos y entrenar clasificadores ligeros (regresion logistica, k-NN) sobre ellos para detectar categorias de contenido sin reentrenar el codificador.
- Deteccion de duplicados y near-duplicates en archivos de video: comparar embeddings normalizados entre clips para agrupar contenido repetido o casi identico en pipelines de gestion de medios.
- Recomendacion de contenido: usar la similitud coseno entre embeddings de clips vistos y candidatos para construir un sistema de recomendacion basado en contenido con bajo coste computacional.
- Anotacion automatica de archivos de archivo audiovisual: generar embeddings para bibliotecas de footage y recuperar clips relevantes por consulta textual en tareas de postproduccion o documentacion.
- Analisis de comportamiento en video (deporte, vigilancia, interaccion con objetos): los embeddings sirven como caracteristicas de entrada a modelos descendentes de reconocimiento de acciones o eventos, al estilo de las evaluaciones del paper de VideoPrism.
- Prototipado local en equipos sin GPU de gran capacidad: al empaquetarse en GGUF con un motor ligero, permite experimentar con recuperacion de video en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 480,2 MiB; con buffers intermedios y decodificacion de 16 fotogramas a 288 x 288, cabe holgadamente en menos de 2 GB de VRAM en F16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para el modelo; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada moderna son igualmente validas dado el tamano reducido.
- Cabe en GPU de consumo (gama entrada, portatiles, incluso CPU); no se dispone de mediciones concretas de latencia ni throughput.
- Opciones de despliegue: el modelo esta preparado exclusivamente para `imaging.cpp` (rama con soporte de `videoprism-lvt-base`), mediante el binario `imaging-cli`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos adicionales: FFmpeg y ffprobe en el PATH para decodificar video.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto / entrada | Licencia | Formato |
|---|---|---|---|---|---|
| shiwano/videoprism-gguf (este) | 247,7 M | Video + texto (embeddings) | 16 fotogramas 288x288; 64 tokens de texto | Apache-2.0 | GGUF (F16/F32) |
| google/videoprism-lvt-base-f16r288 | 247,7 M | Video + texto (embeddings) | 16 fotogramas 288x288; texto truncado | Apache-2.0 | Flax (npz) |
| google/siglip-base-patch16-224 (fuente del tokenizador) | no disponible | Imagen + texto (embeddings) | Imagen 224x224; texto | Apache-2.0 | PyTorch/Flax |

La alternativa mas directa es el checkpoint original de Google en Flax, del que esta version GGUF es una conversion cuantizada a F16/F32 con motor propio. No se dispone de comparativas de rendimiento numericas entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto ni responde preguntas; solo produce embeddings, por lo que no debe emplearse como un LLM.
- El tokenizador es `c4_en` (ingles); el rendimiento con consultas en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- La ventana de video esta fijada a 16 fotogramas a 288 x 288; los clips largos se muestrean de forma uniforme y los cortos repiten fotogramas, lo que puede perder detalles temporales finos.
- Las consultas de texto se truncan a 64 tokens, limitacion relevante para descripciones largas.
- La conversion es independiente y no esta respaldada oficialmente por Google DeepMind; el comportamiento puede diferir del checkpoint original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperaciones erroneas por similitud espuria de embeddings.
- La licencia Apache-2.0 permite uso comercial; no obstante, el material no software del repositorio upstream de Google se publica bajo CC BY 4.0, por lo que conviene revisar la atribucion.
- Requiere `imaging.cpp` con soporte especifico de la arquitectura `videoprism-lvt-base`; no es portable a otros runtimes GGUF estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/videoprism-gguf
- Checkpoint base: https://huggingface.co/google/videoprism-lvt-base-f16r288
- Tokenizador de origen: https://huggingface.co/google/siglip-base-patch16-224
- Motor de inferencia imaging.cpp: https://github.com/shiwano/imaging.cpp
- Paper VideoPrism: https://arxiv.org/abs/2402.13217
- Implementacion upstream: https://github.com/google-deepmind/videoprism
- Tokenizador upstream c4_en: https://storage.googleapis.com/t5-data/vocabs/cc_en.32000/sentencepiece.model
