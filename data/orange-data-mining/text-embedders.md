# orange-data-mining/text-embedders

## Resumen

`orange-data-mining/text-embedders` no es un modelo entrenado desde cero, sino una colección de modelos de embeddings de texto convertidos y empaquetados para el widget *Document Embedding* de Orange3-Text, el complemento de minería de textos de Orange Data Mining. El repositorio agrupa modelos de terceros (transformers, Model2Vec y vectores estáticos de palabras) en formatos consumibles sin PyTorch: archivos `.npz` con pesos en float16 y cuantizados a 4 bits para cálculo con NumPy, y exportaciones ONNX (opset 20) para ONNX Runtime.

El paquete incluye diez modelos de embeddings de documento (entre ellos `all-MiniLM-L6-v2`, `multilingual-e5-small`, `bge-m3`, `Qwen3-Embedding-0.6B`, `nomic-embed-text-v1.5`, `specter2`, `potion-base-8M` y `harrier-oss-v1-270m`), además de vectores de palabras fastText para 31 idiomas (200.000 palabras más frecuentes de 300 dimensiones) y ConceptNet Numberbatch 19.08 para 27 idiomas. El repositorio ocupa 18,1 GB.

Su relevancia es de tipo práctico más que científico: permite ejecutar inferencia de embeddings en local dentro de una aplicación de escritorio sin dependencias pesadas de aprendizaje profundo, con cuantización a 4 bits cuyos resultados en clasificación y agrupación de documentos son, según el autor, prácticamente idénticos a los de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de arquitecturas: transformers encoder (BERT, XLM-R, Qwen3, etc.), Model2Vec (Potion) y vectores estaticos de palabras (fastText, ConceptNet Numberbatch) |
| Parametros totales | No disponible como cifra unica; el repositorio incluye desde modelos de ~22M (`all-MiniLM-L6-v2`) hasta 0,6B (`Qwen3-Embedding-0.6B`) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (bloques de 32 valores, con escalas float16 y error cuadratico minimizado), float16 y float32 (calculado en runtime para ONNX y NumPy) |
| Idiomas soportados | No disponibles de forma global; fastText cubre 31 idiomas y Numberbatch 27; los modelos multilingues (`multilingual-e5-small`, `paraphrase-multilingual-MiniLM-L12-v2`, `bge-m3`) soportan varios idiomas |
| Licencia | Varias, por submodelo (`license: other`, `license_name: various`): MIT, Apache 2.0 y CC BY-SA (3.0 y 4.0) |
| Formato de pesos | `.npz` sin comprimir (float16 y 4 bits), `.onnx` (opset 20, pesos float16), `.npy`, `.tokenizer.json.gz`, `.vocab.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: redistribuye copias convertidas de modelos publicados, y cada archivo conserva la licencia de su modelo original. Los transformers se empaquetan en dos formatos alternativos: `<name>-f16.npz`, que contiene los pesos originales como arrays float16 con los nombres de PyTorch (sin el pooler no utilizado; `specter2` incluye además `adapter_down` y `adapter_up`), y `<name>-f16.onnx`, exportado a ONNX opset 20 con el pooling de embeddings de token integrado en el grafo. Las entradas son `input_ids` y `attention_mask` (int64, con relleno a la derecha) y la salida `sentence_embedding` es el embedding agregado y sin normalizar. Aunque los pesos se almacenan en float16, se convierten a float32 dentro del grafo, por lo que el cálculo se realiza en float32.

La variante cuantizada a 4 bits (`*-q4.npz`) está pensada para las versiones de Orange3-Text que calculan con NumPy: cada matriz se guarda como dos arrays, con filas divididas en bloques de 32 valores (30 para vectores de palabra y 24 para algunas matrices pequeñas), donde cada byte contiene dos códigos de 4 bits y un array de escalas float16 por bloque. Según el autor, los embeddings de los modelos ONNX coinciden con los de sentence-transformers con similitud coseno de al menos 0,9998, y los `.npz` con los ONNX con al menos 0,99999. Orange antepone los prompts recomendados por los autores para tareas simétricas y normaliza L2 los embeddings. No se documenta información sobre datos de entrenamiento, RLHF o DPO: cada submodelo es una conversión del original.

## Capacidades

- Generación de embeddings de documento (pipeline `feature-extraction`), con pooling específico por modelo: último token (`harrier-oss-v1-270m`, `Qwen3-Embedding-0.6B`), media (`all-MiniLM-L6-v2`, `multilingual-e5-small`, `nomic-embed-text-v1.5`, `paraphrase-multilingual-MiniLM-L12-v2`, `potion-base-8M`) o CLS (`bge-m3`, `specter2`).
- Embeddings para recuperación de literatura científica con `specter2`, que incorpora el adaptador de proximidad de AllenAI.
- Embeddings multilingües con `multilingual-e5-small`, `paraphrase-multilingual-MiniLM-L12-v2` y `bge-m3`.
- Vectores de palabras estáticos: fastText Common Crawl (200.000 palabras más frecuentes, 300 dimensiones) en 31 idiomas y ConceptNet Numberbatch 19.08 (solo palabras individuales, sin frases) en 27 idiomas.
- Ejecución local sin PyTorch, con NumPy o ONNX Runtime, dentro de Orange3-Text.
- No soporta generación de texto, tool calling, agentes, visión ni audio: la tarea se limita a la extracción de características.

## Casos de uso

- Agrupación de documentos en Orange: aplicar el widget Document Embedding con `all-MiniLM-L6-v2` o `bge-m3` y pasar los vectores a K-means o jerárquico para agrupar corpus sin escribir código ni instalar frameworks de deep learning.
- Clasificación de textos en el flujo de trabajo de Orange: usar los embeddings como características de entrada de un clasificador (regresión logística, SVM) para, por ejemplo, categorizar correos o reseñas; la cuantización a 4 bits produce, según el autor, resultados prácticamente equivalentes a los pesos originales.
- Búsqueda semántica sobre corpus literales en varios idiomas: con `multilingual-e5-small` o `bge-m3` se generan vectores normalizados L2 y se recuperan los documentos más cercanos por similitud coseno, sin salir del equipo del usuario.
- Análisis de literatura científica: con `specter2` y su adaptador de proximidad se construyen espacios de embeddings para identificar artículos próximos temáticamente o recomendar citas a partir de resúmenes.
- Prototipado rápido con modelos ligeros: `potion-base-8M` no tiene red neuronal, solo una matriz de embeddings de token, por lo que la inferencia es una media L2 de vectores y resulta adecuada para pruebas sobre corpus grandes en CPU.
- Análisis léxico y de similitud de palabras: los vectores de fastText y Numberbatch permiten explorar analogías y vecinos más cercanos en 31 y 27 idiomas respectivamente, dentro de las herramientas de texto de Orange.
- Entornos sin acceso a internet o con cómputo limitado: la conversión a NumPy/ONNX permite desplegar el widget en equipos de escritorio o aulas, usando ONNX Runtime en lugar de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo de fidelidad que proporciona la model card es la equivalencia de embeddings: similitud coseno ≥ 0,99999 entre los `.npz` float16 y los ONNX, y ≥ 0,9998 entre los ONNX y sentence-transformers. En pruebas propias del autor sobre clasificación y agrupación de documentos, la versión cuantizada a 4 bits obtuvo resultados prácticamente iguales a los de los pesos originales, pero no se publican cifras de MMLU, MTEB ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma concreta; depende del submodelo elegido. Un modelo de 0,6B en float16 ronda los 1,2 GB de pesos (no es un dato publicado en la model card), mientras que los modelos de ~22M-33M ocupan decenas de MB. La versión a 4 bits divide el tamaño de los pesos de los transformers aproximadamente por cuatro.
- GPU recomendadas: no se especifican. Los modelos ONNX pueden ejecutarse en CPU o en GPU con ONNX Runtime; `potion-base-8M` y los vectores estáticos no requieren red neuronal y funcionan sin GPU.
- Cabe en GPU de consumo: sí, la práctica totalidad de los submodelos (el mayor, `Qwen3-Embedding-0.6B`, es de tamaño reducido para estándares actuales), aunque la model card no da requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (archivos `.onnx`), NumPy puro (archivos `.npz`) y la librería `tokenizers` de Hugging Face para la tokenización. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | `orange-data-mining/text-embedders` | `sentence-transformers` (paquete) | MTEB / bibliotecas de embeddings genericas |
|---|---|---|---|
| Naturaleza | Conversión multi-modelo empaquetada para Orange3-Text | Biblioteca original con los modelos fuente | Catálogos de evaluación |
| Modelos incluidos | 10 embedders + fastText (31 idiomas) + Numberbatch (27 idiomas) | Depende del modelo descargado | Evaluación comparativa de cientos de modelos |
| Runtime | NumPy u ONNX Runtime, sin PyTorch | PyTorch | Variable |
| Cuantizacion | 4 bits (`.npz`) y float16 | No integrada por defecto | Variable |
| Licencia | Multiple por submodelo (MIT, Apache 2.0, CC BY-SA) | La del modelo original | No aplica |
| Contexto y rendimiento | No disponibles | Segun modelo original | Publicado por el benchmark |

No se conoce un paquete directamente comparable que agrupe modelos de embeddings convertidos a NumPy/ONNX para una aplicación concreta; la información disponible no permite establecer una comparativa de rendimiento numérica.

## Limitaciones y advertencias

- Licencias heterogéneas: la licencia del repositorio es «other/various». Algunos submodelos son MIT o Apache 2.0, pero fastText es CC BY-SA 3.0 y ConceptNet Numberbatch es CC BY-SA 4.0, con obligaciones de atribución y compartición igual para obras derivadas. Verificar cada submodelo antes de uso comercial.
- Son copias convertidas: la responsabilidad de calidad, sesgos y alucinaciones corresponde a los modelos originales, no al repositorio de conversión.
- La cuantización a 4 bits es agresiva: el autor reporta resultados prácticamente idénticos en sus pruebas, pero no se publican métricas detalladas y puede haber degradación en tareas distintas de las evaluadas.
- Los archivos `.npz` no contienen la arquitectura, solo los pesos: requieren implementaciones externas (`numpy_transformers.py` de Orange3-Text). No son utilizables con transformers o vLLM directamente.
- `potion-base-8M` no tiene versión ONNX y su tokenizador añade manualmente [CLS] y [SEP] con los IDs del vocabulario; los vectores de [UNK], [CLS] y [SEP] se fijan a cero, lo que condiciona el resultado.
- Los vectores de Numberbatch omiten frases; los de fastText se limitan a las 200.000 palabras más frecuentes por idioma.
- La longitud de contexto y los idiomas soportados de cada submodelo no se detallan en la información proporcionada; hay que consultar las model cards originales.
- El repositorio tiene 0 descargas y 0 likes y se creó en diciembre de 2026; su adopción y mantenimiento son inciertos.
- Uso orientado a software de escritorio (Orange): no está pensado como servicio de alta concurrencia y no se documenta rendimiento bajo carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orange-data-mining/text-embedders
- Orange3-Text: https://github.com/biolab/orange3-text
- Orange Data Mining: https://orangedatamining.com
- Modelos originales incluidos:
  - https://huggingface.co/microsoft/harrier-oss-v1-270m
  - https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
  - https://huggingface.co/intfloat/multilingual-e5-small
  - https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
  - https://huggingface.co/BAAI/bge-m3
  - https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
  - https://huggingface.co/allenai/specter2_base
  - https://huggingface.co/allenai/specter2
  - https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
  - https://huggingface.co/minishlab/potion-base-8M
- fastText Common Crawl vectors: https://fasttext.cc/docs/en/crawl-vectors.html
- ConceptNet Numberbatch: https://github.com/commonsense/conceptnet-numberbatch
- Librería tokenizers: https://github.com/huggingface/tokenizers
- Artículos referenciados en los tags: arXiv 2402.05672, 2402.01613, 2402.03216 y 2506.05176
- Licencias: archivo `LICENSE.md` del repositorio
