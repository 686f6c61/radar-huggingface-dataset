# Pankrazio/embeddinggemma-300m-int8-mobile

## Resumen

EmbeddingGemma 300M int8 mobile es una reexportación optimizada del modelo de embeddings `google/embeddinggemma-300m`, publicada por el usuario Pankrazio como un único fichero ONNX cuantizado a int8 que ejecuta sus productos matriciales en int8 sobre CPU. No se ha reentrenado ni ajustado el modelo base: el repositorio solo modifica cómo se almacenan y ejecutan los pesos int8 ya publicados por onnx-community. Está pensado para inferencia en dispositivos sin GPU, incluidos teléfonos, y es el encoder que utiliza Urdyn, una capa de memoria local-first para asistentes de IA.

El modelo base es un encoder de la familia Gemma 3 (tag `gemma3_text`) con 300 millones de parámetros y salida de embeddings de 768 dimensiones ya normalizados L2. La ventana de contexto efectiva en el uso documentado es de 512 tokens, con truncado activado en el tokenizador. El pipeline declarado es `sentence-similarity` y el repo ocupa 0,3 GB.

La relevancia de esta ficha está en la optimización de despliegue: frente al export int8 de onnx-community, reduce el pico de memoria de una consulta de 1.496 MiB a 752 MiB y el tiempo de una consulta de 445 ms a 114 ms en CPU x86-64 sin AVX con 2 hilos. En un Moto G06, la búsqueda en caliente sobre 10.000 memorias pasa de 796 ms a 154 ms. Es, por tanto, una pieza útil para retrieval embebido en el borde, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 300 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el tokenizador) |
| Tipos de cuantizacion | int8 (pesos y productos matriciales dinamicos int8); caches rotatorias en float32 |
| Idiomas soportados | Multilingue (modelo base); el autor declara `multilingual` e `it` |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | ONNX (`model_int8.onnx`), tokenizador `tokenizer.json`, `config.json` |
| Dimension de embedding | 768 (normalizado L2) |
| Entradas | `input_ids` y `attention_mask` (int64) |
| Salida | `sentence_embedding` (768 valores) |
| Tamano del repo | 0,3 GB |
| Libreria | onnx (ONNX Runtime, `CPUExecutionProvider`) |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder transformer de la familia Gemma 3 con 300 millones de parámetros, especializado en generar embeddings de frases. El autor no ha reentrenado ni ajustado los pesos: parte del export int8 de `onnx-community/embeddinggemma-300m-ONNX` (`onnx/model_quantized.onnx`) y reescribe el grafo con el script `requant.py` incluido en el repo. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) no se documentan en la información disponible.

La innovación técnica está en la reescritura del grafo ONNX. El export original almacena pares `DequantizeLinear -> MatMul/Gather` solo de pesos, que ONNX Runtime en CPU no fusiona, de modo que cada inferencia expande todos los pesos a float32, incluida la tabla de vocabulario de 262.144 x 768 (unos 800 MB). La reescritura hace tres cosas: primero recolecta las filas del tokenizador desde la tabla int8 y solo dequantiza esas filas (de forma exacta); segundo, guarda las caches rotatorias pequeñas en float32; tercero, recuantiza las matrices de pesos para productos matriciales int8 dinámicos (`MatMulInteger`). La cuantización dinámica de activaciones hace que los vectores difieran ligeramente del fichero fuente: coseno mínimo de 0,972 en las frases de referencia del autor, y 0,985 o más entre arquitecturas x86-64 y ARM64.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Codificación de consultas y documentos con prompts específicos de EmbeddingGemma: `task: search result | query: ` para consultas y `title: none | text: ` para documentos.
- Pooling medio y capas de proyección incluidas dentro del grafo ONNX; la salida ya está normalizada L2.
- Soporte multilingüe heredado del modelo base; el autor declara explícitamente `multilingual` e `it`.
- Ejecución en CPU sin GPU mediante ONNX Runtime (`CPUExecutionProvider`), incluidos dispositivos móviles.
- Búsqueda y recuperación sobre memorias locales: el autor reporta búsqueda en caliente sobre 10.000 memorias en un Moto G06.
- No soporta tool calling, function calling, agentes multi-step, visión, audio ni modo de razonamiento: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el modelo permite indexar y consultar memorias o notas del usuario en el propio dispositivo, con un pico de memoria de 584 MiB durante la búsqueda en un Moto G06 y un tiempo de búsqueda en caliente de 154 ms sobre 10.000 memorias.
- Capa de memoria para asistentes de IA: es el encoder de Urdyn, una capa de memoria local-first, de modo que se puede usar para recuperar contexto relevante de conversaciones pasadas sin enviar datos a la nube.
- Deduplicación y agrupación de documentos: los embeddings normalizados permiten calcular similitud coseno para agrupar textos similares en pipelines de limpieza de datos.
- Recuperación aumentada (RAG) en el borde: con contexto de 512 tokens y ejecución en CPU, encaja en escenarios donde no hay GPU disponible y se necesita un retrieval ligero junto al modelo generativo.
- Clasificación y filtrado por similitud: comparar la consulta con un conjunto de descripciones de referencia para enrutar o etiquetar textos.
- Indexación por lotes en servidores sin GPU: el autor mide 145 ms por texto con lote de 8, lo que permite indexar corpus medianos en CPU.
- Búsqueda multilingüe en italiano y otros idiomas: el autor evalúa un conjunto de retrieval en italiano con un 69,8% de aciertos en primera posición, útil para aplicaciones en ese idioma.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento y de calidad de retrieval, no benchmarks estándar (MMLU, HumanEval, etc.).

| Metrica | onnx-community int8 | Este fichero |
|---|---|---|
| Pico de memoria, una consulta (x86-64 sin AVX, 2 hilos) | 1.496 MiB | 752 MiB |
| Una consulta | 445 ms | 114 ms |
| Codificacion por lote, por texto (lote 8) | 235 ms | 145 ms |
| Movil (Moto G06), busqueda en caliente sobre 10.000 memorias | 796 ms | 154 ms |
| Movil, pico de memoria durante la busqueda | 1.472 MiB | 584 MiB |
| Movil, indexacion de 10.000 memorias | 59 min 36 s | 21 min 57 s |
| Retrieval en italiano, acierto en primera posicion | 70,8% | 69,8% |

En un benchmark privado de trabajo de 140 preguntas, ambos ficheros entregaron exactamente los mismos 123 registros. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, el modelo está diseñado para CPU; el pico de memoria RAM medido es de 752 MiB por consulta en x86-64 y 584 MiB durante la búsqueda en móvil.
- GPU recomendadas: no disponibles; el autor no documenta ejecución en GPU. El proveedor declarado es `CPUExecutionProvider`.
- Cabe en cualquier CPU de consumo moderna y en teléfonos; el autor lo prueba en un Moto G06.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`; el ejemplo del autor usa `onnxruntime` y `tokenizers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114 ms por consulta en x86-64 sin AVX con 2 hilos; 145 ms por texto con lote de 8; 154 ms por búsqueda en caliente sobre 10.000 memorias en Moto G06.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Pankrazio/embeddinggemma-300m-int8-mobile) | 300 M | 512 tokens | ONNX int8 | Gemma | Optimizado para CPU y movil; 114 ms por consulta en x86-64 |
| onnx-community/embeddinggemma-300m-ONNX | 300 M | 512 tokens | ONNX int8 | Gemma | Export de referencia; 445 ms por consulta y 1.496 MiB de pico en la misma prueba |
| google/embeddinggemma-300m | 300 M | no disponible en la informacion | safetensors (modelo original) | Gemma | Modelo base sin cuantizar; requiere framework de inferencia distinto |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización dinámica de activaciones introduce desviaciones: coseno mínimo de 0,972 respecto al fichero fuente en las frases de referencia del autor, y 0,985 o más entre x86-64 y ARM64.
- El contexto está limitado a 512 tokens con truncado; textos más largos se recortan.
- Es un encoder de embeddings: no genera texto, no razona de forma multi-step y no soporta tool calling, agentes, visión ni audio.
- El autor solo evalúa retrieval en italiano y un benchmark privado de trabajo; no hay evaluación pública en otros idiomas.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy imponen restricciones de uso comercial y de uso aceptable; es necesario revisarlas antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y está publicado por un usuario individual, no por Google; conviene validar el fichero y su hash sha256 antes de desplegarlo.
- No se documentan sesgos específicos del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pankrazio/embeddinggemma-300m-int8-mobile
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Export de referencia de onnx-community: https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX
- Proyecto Urdyn: https://github.com/Pankrazio/urdyn-memory
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
