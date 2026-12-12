# QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF

## Resumen

Gemma 4 E4B it QUASAR Q4_0 GGUF es una cuantización de 4 bits del modelo multimodal instructivo google/gemma-4-E4B-it, publicada por QUASAR-QAT. A diferencia de las cuantizaciones convencionales de posentrenamiento, esta versión conserva directamente los códigos INT4 y las escalas obtenidos durante el entrenamiento con reconocimiento de cuantización (QAT) propietario de QUASAR, sin recuantizar los pesos. El resultado es un fichero GGUF estándar Q4_0, ejecutable en llama.cpp, Ollama y LM Studio, con una divergencia KL frente a BF16 de 0,044, aproximadamente la mitad que la del Q4_0 QAT oficial de Google (0,088).

El modelo base es un transformer multimodal de Google con 7.463.013.674 parámetros totales, capacidad de procesamiento de imagen y texto, ventana de contexto de 131.072 tokens y modo de razonamiento con etiquetas think activado por defecto en la plantilla de chat. La cuantización mantiene el proyector visual en BF16 sin modificar, de modo que las capacidades de visión se preservan íntegras.

La relevancia de esta ficha radica en que demuestra que una QAT bien diseñada puede superar a las cuantizaciones de posentrenamiento y a la QAT del propio fabricante en el mismo formato de despliegue, sin necesidad de runtimes especializados ni kernels personalizados. El repositorio acumula 1.463 descargas y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), modelo base google/gemma-4-E4B-it |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_0 nativo (lineales INT4 con escalas de grupo 64 entrenadas, embeddings de tokens en Q6_K); proyector visual en BF16; existe un gemelo W4A16 G64 para vLLM |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (gemma-4-E4B-it-QUASAR-Q4_0.gguf de 5,23 GB y mmproj-gemma-4-E4B-it-BF16.gguf de 992 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google que acepta entradas de texto e imagen (pipeline image-text-to-text) y que incorpora un modo de razonamiento explicito mediante etiquetas think. La ventana de contexto alcanza los 131.072 tokens. El repositorio no detalla la composicion del dataset de entrenamiento del modelo base ni el volumen de tokens utilizados, por lo que esos datos deben considerarse no disponibles en esta ficha.

La innovacion principal reside en el proceso QUASAR, descrito en el articulo arXiv:2608.13966. Se trata de un entrenamiento con reconocimiento de cuantizacion sensible a la perdida que mejora la reconstruccion en baja precision durante el propio entrenamiento y despues exporta a formatos de despliegue estandar sin inferencia adicional. En esta publicacion, el GGUF almacena directamente los codigos INT4 y las escalas entrenadas, sin recuantizacion posterior; los 258 tensores cuantizados se verifican bit a bit contra el gemelo W4A16, y el repositorio incluye un verificador (scripts/export_gemma4_gguf_q4_0.py --verify) y un recibo de verificacion (native_q4_0_receipt.json). El proyector visual se mantiene en BF16 sin modificaciones respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas, con plantilla de chat integrada en el GGUF.
- Razonamiento explicito con etiquetas think, activado por defecto y desactivable mediante el parametro enable_thinking.
- Procesamiento de imagenes y texto (VLM): descripcion de imagenes, respuesta a preguntas visuales y tareas image-text-to-text.
- Capacidades de audio segun las etiquetas del repositorio.
- Function calling y tool calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso como agente.
- Contexto largo de hasta 131.072 tokens.
- Matematicas y resolucion de problemas (resultados en GSM8K y MATH-hard).
- Cumplimiento de instrucciones (IFEval).

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con hasta 131.072 tokens de contexto, lo que permite cargar documentacion extensa o historiales largos en una sola sesion sin truncamientos, todo ello en un fichero de 5,23 GB ejecutable en Ollama.
- Analisis de documentos con imagenes: gracias al proyector visual en BF16, se pueden enviar capturas, diagramas o fotografias junto con preguntas de texto mediante llama-mtmd-cli, lo que resulta util para extraccion de datos de facturas, informes escaneados o interfaces de usuario.
- Agente con herramientas en local: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten busquedas o manipulen ficheros, con la ventaja de que el modelo corre en hardware de consumo sin depender de servicios en la nube.
- Generacion y revision de codigo asistida: el modelo puede integrarse en flujos de desarrollo para explicar fragmentos, proponer parches o responder preguntas tecnicas, con la ventaja de que la cuantizacion Q4_0 nativa mantiene una divergencia KL baja frente a BF16 (0,044), lo que reduce la degradacion en tareas sensibles a la precision.
- Razonamiento matematico y educativo: con resultados de 82,0 en GSM8K y 60,7 en MATH-hard, es adecuado para tutoria automatica, resolucion guiada de problemas y generacion de ejercicios con explicaciones paso a paso.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser un GGUF Q4_0 estandar, puede ejecutarse en CPU mediante llama.cpp o en GPU de consumo, lo que facilita prototipos y demos en equipos portatiles.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version como referencia de QAT nativa frente a cuantizaciones de posentrenamiento, ya que el repositorio incluye verificacion bit a bit y scripts de exportacion.

## Benchmarks y rendimiento

Los resultados downstream se midieron sobre el gemelo W4A16, que comparte los mismos codigos entrenados, frente al modelo QAT oficial de Google. La comparacion de divergencia KL se realizo a traves de llama.cpp con el mismo build, backend y prompts para todas las filas.

| Metrica | QUASAR | Google QAT | Unsloth Q4_0 (imatrix) | Q4_0 estandar |
|---|---:|---:|---:|---:|
| KL a BF16 (menor es mejor) | 0,044 | 0,088 | 0,067 | 0,193 |
| Acuerdo Top-1 | 92,8% | 90,6% | 91,1% | 85,7% |

| Benchmark | QUASAR | Google QAT |
|---|---:|---:|
| TriviaQA | 23,8 | 20,1 |
| NQ-open | 4,7 | 2,4 |
| TruthfulQA | 58,2 | 55,4 |
| ARC-Easy | 79,8 | 78,3 |
| ARC-Challenge | 56,2 | 56,0 |
| GSM8K | 82,0 | 81,5 |
| IFEval | 82,6 | 81,9 |
| MATH-hard | 60,7 | 59,4 |
| Media | 56,0 | 54,4 |

El gemelo W4A16 presenta una KL de 0,022 frente a BF16, frente a 0,064 del W4A16 QAT de Google. El repositorio indica tambien que la KL de QUASAR Q4_0 es inferior a la del repack Q4_0 de Unsloth sobre la QAT de Google (0,071) y a la Q4_K_M de LM Studio (0,114), pese a que este ultimo es un formato mas expresivo.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_0 ocupa 5,23 GB y el proyector visual 992 MB, por lo que se requieren aproximadamente 6,2 GB de memoria para cargar ambos componentes.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090, A100 y H100. En estas ultimas el modelo cabe holgadamente y permite contextos largos.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 8 GB de VRAM; con 6 GB seria necesario reducir el contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server y llama-mtmd-cli para vision), Ollama (ollama run hf.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF) y LM Studio (busqueda en Discover). El gemelo W4A16 esta pensado para vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | KL a BF16 | Licencia |
|---|---|---|---|---|---|
| QUASAR gemma-4-E4B Q4_0 | 7,46 B | 131.072 | GGUF Q4_0 nativo | 0,044 | Apache 2.0 |
| Google gemma-4-E4B QAT Q4_0 | 7,46 B | 131.072 | GGUF Q4_0 | 0,088 | Apache 2.0 |
| Unsloth gemma-4-E4B Q4_0 (imatrix) | 7,46 B | 131.072 | GGUF Q4_0 | 0,067 | Apache 2.0 |
| LM Studio gemma-4-E4B Q4_K_M | 7,46 B | 131.072 | GGUF Q4_K_M | 0,114 | Apache 2.0 |

Las cuatro alternativas comparten el mismo modelo base y contexto; la diferencia principal es el metodo de cuantizacion y la fidelidad resultante frente a BF16.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al tratarse de un modelo de Google, cabe esperar los sesgos habituales de los corpus web multilingues, aunque no se cuantifican en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; los resultados de TruthfulQA (58,2) indican que una parte relevante de las respuestas factuales puede ser incorrecta.
- El soporte de idiomas se declara como ingles y multilingue sin detalle por idioma; el rendimiento en castellano no esta medido en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base remite a la licencia de google/gemma-4-E4B-it, por lo que conviene revisar los terminos de uso de Gemma antes de un despliegue en produccion.
- La cuantizacion Q4_0 es un formato de baja expresividad; aunque la KL es baja, tareas de alta precision pueden degradarse respecto a BF16.
- El modo de razonamiento con etiquetas think esta activado por defecto, lo que incrementa el numero de tokens generados y la latencia si no se desactiva.
- Los benchmarks downstream se midieron sobre el gemelo W4A16 y no directamente sobre el GGUF Q4_0, aunque el autor afirma que comparten los mismos codigos entrenados.
- No se proporcionan datos de latencia ni throughput, por lo que el rendimiento en produccion debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Articulo QUASAR: https://arxiv.org/abs/2608.13966
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo en GitHub: https://github.com/vincentcounathe/quasar-qat
- Coleccion QUASAR 4-bit QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Gemelo W4A16: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-W4A16-G64
- QAT oficial de Google (Q4_0): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- QAT oficial de Google (W4A16): https://huggingface.co/google/gemma-4-E4B-it-qat-w4a16-ct
- Cuantizacion Unsloth Q4_0: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Repack Unsloth de la QAT de Google: https://huggingface.co/unsloth/gemma-4-E4B-it-qat-GGUF
- Cuantizacion LM Studio Q4_K_M: https://huggingface.co/lmstudio-community/gemma-4-E4B-it-GGUF
- Documento de evaluacion: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF/blob/main/EVAL.md
- Recibo de verificacion nativa: https://huggingface.co/QUASAR-QAT/gemma-4-E4B-it-QUASAR-Q4_0-GGUF/blob/main/native_q4_0_receipt.json
- Otros modelos del autor: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF y https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
