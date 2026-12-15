# roman220220/LFM3-VL-2B-gptq-mlx-jang

## Resumen

LFM3-VL-2B-gptq-mlx-jang es una cuantizacion GPTQ en formato MLX del modelo vision-lenguaje LFM3-VL-2B de Liquid AI, publicada por el usuario roman220220. El modelo base combina un decodificador de la familia LFM3 (clase 1.7B) con un codificador de vision de 14 capas basado en convoluciones 3x3 con compuertas y atencion, que fusiona parches 2x2 en un unico token. Esta version cuantizada reduce el peso de 3,84 GB en bf16 a 1,56 GB manteniendo la entrada de imagen operativa.

La relevancia de esta ficha radica en que aplica una receta de bits por componente (GPTQ calibrado con compensacion de error de Hessian, grupo 32) en lugar de una cuantizacion uniforme: atencion a 8 bits, convoluciones cortas con compuertas a 6 bits, MLP a 4 bits, embeddings y codificador de vision a 8 bits, y patchifier y proyector en bf16. El resultado es un modelo de 1,56 GB con un incremento de perplejidad de solo +0,7 % en texto y +3,1 % en codigo respecto al original en bf16, y caracteristicas de imagen con coseno 0,998-0,999.

Esta pensado para ejecucion local en Apple Silicon mediante MLX y la aplicacion LLMTray, con una API compatible con OpenAI. No es un modelo nuevo: es un artefacto de cuantizacion derivado de LiquidAI/LFM3-VL-2B, por lo que su alcance y limitaciones son los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador LFM3 (clase 1.7B) con atencion, convolucion corta con compuertas y MLP; codificador de vision de 14 capas con convoluciones 3x3 con compuertas y atencion, parches 2x2 fusionados en un token |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repo no esta verificado. El desglose por componente suma aproximadamente 1,92 B (0,12 B atencion + 0,22 B convolucion + 1,13 B MLP + 0,26 B embeddings + 0,16 B vision + 0,03 B patchifier/proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ MLX con receta por componente: atencion 8 bits (grupo 32), convolucion corta con compuertas 6 bits (grupo 32), MLP 4 bits (grupo 32), embeddings 8 bits (grupo 32, round-to-nearest), capas del codificador de vision 8 bits (grupo 32, round-to-nearest), patchifier y proyector en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B de Liquid AI es un modelo vision-lenguaje que empareja un decodificador LFM3 de clase 1.7B con un codificador de vision de 14 capas compuesto por convoluciones 3x3 con compuertas y atencion. El codificador fusiona parches 2x2 en un unico token, y el patchifier y el proyector (un MLP de 2 capas) conectan la salida visual con el decodificador. La cuantizacion se aplica de forma diferenciada: 11 de las 24 capas tienen atencion cuantizada a 8 bits, 13 capas tienen convolucion corta con compuertas a 6 bits y las 24 capas tienen MLP a 4 bits.

El proceso de cuantizacion usa GPTQ con compensacion de error de Hessian capa por capa, calibrado sobre las salidas de las capas ya cuantizadas, con la rejilla afin exacta de MLX y grupo 32. Los codigos enteros elegidos por GPTQ se escriben directamente en los ficheros MLX sin re-redondeo por `mlx_lm.convert`. La calibracion empleo 128 x 512 tokens de wikitext-2 de entrenamiento mezclado con codigo fuente Python, ejecutada en una GPU L40S. El codificador de vision, los embeddings y el patchifier/proyector se cuantizaron con round-to-nearest, y el patchifier y el proyector se mantuvieron en bf16 porque cuantizarlos a 8 bits degradaba el coseno de tokens de imagen individuales a 0,25-0,47.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional con entrada de imagen (pipeline image-text-to-text).
- Descripcion de imagenes y respuesta a preguntas sobre contenido visual; el autor muestra respuestas codiciosas correctas a "Describe this image in two sentences.".
- Procesamiento de imagenes redimensionadas a multiplos de 32 pixeles, con tope de 1 megapixel en la implementacion de referencia (el checkpoint admite hasta 16,7 MP).
- Entrada de imagenes mediante partes `image_url` en formato de chat compatible con OpenAI (data URLs).
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Tool calling, function calling, modo thinking, audio y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar descripciones en dos frases de fotos y objetos, ejecutandose integramente en un Mac con Apple Silicon sin enviar datos a la nube, gracias a su peso de 1,56 GB y a la integracion con LLMTray.
- Asistente visual conversacional de escritorio: mediante `mlx_lm.server` y la API compatible con OpenAI, se puede integrar en aplicaciones de chat que reciben imagenes como partes `image_url` y mantienen conversaciones multi-turno sobre el contenido visual.
- Clasificacion y etiquetado de imagenes en pipelines locales: el codificador de vision conserva caracteristicas con coseno 0,998-0,999 respecto al original en bf16, lo que permite usarlo como extractor visual en tareas de etiquetado o recuperacion sin depender de servicios externos.
- Prototipado de agentes visuales en macOS: la pila LLMTray e IPSupport Code permite conectar el modelo a flujos de agentes que analizan capturas o imagenes de repositorios y generan informes, con la ventaja de que nada sale del equipo.
- Evaluacion de cuantizaciones en investigacion: el repositorio `rromenskyi/quant-ternary` incluye scripts y mediciones reproducibles (`poc/lfm2_mlx_pipeline.sh`, `poc/gptq_lfm2.py`, `results/LFM3-VL-2B.json`) que sirven como referencia para estudiar el impacto de recetas de bits por componente en modelos vision-lenguaje.
- Despliegue de bajo consumo en Apple Silicon: al ocupar 1,56 GB frente a 3,84 GB en bf16, el modelo cabe en equipos con memoria unificada limitada y permite ejecutar inferencia local en portatiles Mac sin GPU dedicada.
- Generacion asistida sobre codigo con contexto visual: aunque la perplejidad en codigo sube un +3,1 % respecto a bf16, el modelo mantiene capacidad de continuacion de codigo Python y puede usarse en tareas de asistencia a programacion que combinen capturas de pantalla o diagramas con texto.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad en texto (wikitext-2 test) y en codigo Python retenido (biblioteca estandar), con 40 x 512 tokens cada una, todas ejecutadas en MLX:

| Modelo | Tamano | PPL texto | vs bf16 | PPL codigo | vs bf16 |
|---|---|---|---|---|---|
| bf16 (original) | 3,84 GB | 148,30 | — | 14,726 | — |
| Este modelo (GPTQ JANG 8/6/4) | 1,56 GB | 149,39 | +0,7 % | 15,175 | +3,1 % |
| Misma receta, grupo 64, vision completa a 8 bits (no publicado) | 1,42 GB | 152,22 | +2,6 % | 15,178 | +3,1 % |
| LiquidAI/LFM3-VL-2B-MLX-4bit (grupo 32, vision bf16) | 1,59 GB | 150,30 | +1,4 % | 15,119 | +2,7 % |

El autor advierte que la perplejidad en wikitext de un modelo de vision es alta porque el decodificador esta ajustado para responder sobre imagenes, no para continuar prosa. Frente a la build oficial de 4 bits de Liquid AI, esta version es mas pequena, mejor en texto y ligeramente peor en codigo.

Para imagenes, se comparan las caracteristicas proyectadas contra HF transformers en fp32 sobre tres imagenes de prueba (dos fotos y una imagen pequena), con rejillas de parches estilo Qwen limitadas a 1 MP. Los tokens de imagen expandidos y las rejillas de parches son identicos a los de HF en las tres imagenes. El coseno medio por token de imagen es:

| Modelo | Foto 1 | Foto 2 | Imagen pequena |
|---|---|---|---|
| bf16 en MLX | 0,9993 | 0,9993 | 0,9998 |
| Este modelo | 0,9982 | 0,9986 | 0,9989 |
| Vision completa a 8 bits (no publicado) | 0,978 | 0,981 | 0,984 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 1,6 GB y el autor indica un peso de 1,56 GB para esta cuantizacion, frente a 3,84 GB en bf16. La memoria total necesaria depende ademas de la longitud de contexto y del tamano de imagen procesada, datos no disponibles.
- GPU recomendadas: el autor no especifica GPU de inferencia; la calibracion se realizo en una NVIDIA L40S. El formato MLX esta orientado a Apple Silicon (memoria unificada de los chips M).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para 1,56 GB de pesos mas el contexto y las activaciones; no se proporcionan cifras de VRAM para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx_lm.server` del fork `ipsupport-llc/mlx-lm` (el `mlx-lm` estandar no carga checkpoints `lfm3_vl`), y la aplicacion LLMTray para macOS. El autor menciona una build GGUF para Ollama/llama.cpp con mmproj, pero no se incluye en esta ficha.
- Latencia y throughput: no se midieron en un Mac para esta publicacion; el autor lo indica explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL texto / codigo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-gptq-mlx-jang (este) | ~1,92 B (desglose por componente) | No disponible | 149,39 / 15,175 | lfm1.0 | MLX, 1,56 GB |
| LiquidAI/LFM3-VL-2B (bf16) | ~1,92 B (desglose por componente) | No disponible | 148,30 / 14,726 | lfm1.0 | MLX/HF, 3,84 GB |
| LiquidAI/LFM3-VL-2B-MLX-4bit | No disponible | No disponible | 150,30 / 15,119 | lfm1.0 | MLX, 1,59 GB |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos vision-lenguaje comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; se remite a la model card del modelo base, cuyas limitaciones aplican sin cambios.
- Riesgo de alucinacion: no se documenta de forma especifica; el autor senala que el decodificador esta ajustado para responder sobre imagenes y no para continuar prosa, lo que se refleja en la alta perplejidad en wikitext.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"); deben revisarse los terminos de la licencia del modelo base antes de cualquier uso comercial.
- Dependencia de un fork no estandar: el modelo requiere el fork `ipsupport-llc/mlx-lm`; el `mlx-lm` oficial no carga checkpoints `lfm3_vl`.
- Degradacion en codigo: la perplejidad en codigo aumenta un +3,1 % respecto a bf16, ligeramente peor que la build oficial de 4 bits (+2,7 %).
- Cuantizacion de vision sensible: cuantizar el patchifier y el proyector a 8 bits degrada el coseno de tokens de imagen individuales a 0,25-0,47; por eso se mantienen en bf16.
- Tope de resolucion en la implementacion de referencia: las imagenes se redimensionan a multiplos de 32 pixeles y se limitan a 1 MP, aunque el checkpoint admite hasta 16,7 MP.
- Sin mediciones de velocidad: no se midio latencia ni throughput en Mac para esta publicacion.
- Generacion de referencia: la generacion codiciosa en fp32 con el codigo remoto de HF degenero en lineas vacias en el entorno del autor, por lo que las caracteristicas, no las respuestas, son la referencia de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/LFM3-VL-2B-gptq-mlx-jang
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Build oficial MLX 4 bits: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-4bit
- Fork mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Repositorio de cuantizacion (scripts y mediciones): https://github.com/rromenskyi/quant-ternary
- LLMTray (aplicacion macOS): https://www.ipsupport.us/llmtray/
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Repositorio LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Sitio de IPSupport: https://www.ipsupport.us
