# WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3 es un artefacto GGUF para el motor NInfer (concretamente la bifurcación NInfer-all, de iamwavecut) basado en Gemma 4 31B it de Google en su variante entrenada con QAT (quantization-aware training) en Q4_0. El paquete integra en un único archivo el modelo denso, un asistente de predicción multitoken (MTP) para decodificación especulativa y la torre de visión que habilita entrada de imagen y vídeo, todo en el mismo formato de bloques ggml que la release original, sin recuantizar.

La relevancia del artefacto es tanto técnica como práctica: mantiene los pesos bit a bit respecto a la publicación de Google, pero añade decodificación especulativa con el asistente MTP y codificación multimodal en el mismo runtime. Según el autor, con borradores activos (`--spec mtp`) decodifica una petición de código a 272 tok/s en una RTX 5090, 270 tok/s en una RTX PRO 6000 y 169 tok/s en una RTX 4090, y todo el modelo cabe en una sola GPU trabajando con 1 a 64 peticiones concurrentes.

El repositorio ocupa 19,1 GB, se publica con licencia apache-2.0 (enlazando a la licencia de Gemma 4 de Google) y está orientado a un pipeline `image-text-to-text`. La dependencia exclusiva de la bifurcación NInfer-all es una restricción importante: las builds estándar de NInfer rechazan el fichero.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (50 bloques de attention de ventana deslizante y 10 de attention completa) con MLP GeGLU denso de anchura 21.504; bloque de anchura 5.376; asistente MTP y torre de visión integrados |
| Parametros totales | 31B (según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso, sin expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (matrices del modelo y del asistente MTP), Q6_K (tabla de tokens y cabeza atada), FP32 (normas y escalares de capa), BF16 (matrices y proyección de parches de la torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (formato de bloques ggml de NInfer v3, con componentes de modelo, asistente MTP y visión en el mismo artefacto) |
| Modelo base | google/gemma-4-31B-it-qat-q4_0-gguf y google/gemma-4-31B-it-qat-q4_0-unquantized-assistant |
| Librería / motor | ninfer (requiere la bifurcación NInfer-all) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 19,1 GB |

Componentes internos según el autor:

| Componente | Detalle |
|---|---|
| Bloques del modelo | 60 bloques de anchura 5.376 (50 de ventana deslizante, 10 de attention completa); Q, K, V y las filas gate/up del MLP comparten matriz padre |
| Tabla de tokens y cabeza | Q6_K |
| Normas y escalares | FP32 |
| Asistente MTP | Cuatro bloques de anchura 1.024 que leen la KV cache del modelo y estados de anchura 5.376; tabla de tokens Q4_0 con función de cabeza |
| Torre de visión | Proyector `gemma4v` (clip de llama.cpp): 27 bloques de anchura 1.152 con matrices BF16 y normas FP32; proyección de parches y tabla de posiciones en BF16; vectores de estandarización y proyección a la anchura del modelo de texto |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B it en versión QAT: un transformer denso de 60 bloques de anchura 5.376, con un MLP GeGLU denso de anchura 21.504 y una mezcla de attention de ventana deslizante (50 bloques) y attention completa (10 bloques). No hay mezcla de expertos, por lo que el autor indica que las opciones `--expert-residency host|disk` y `--tensor-parallel` no son aplicables a este modelo. Los pesos provienen del GGUF Q4_0 publicado por Google (entrenamiento con conciencia de cuantización) y el artefacto preserva los bloques ggml byte a byte, sin recuantización posterior.

Encima del modelo se añaden dos componentes. El primero es un asistente de predicción multitoken (MTP) en Q4_0, tomado del asistente QAT de Google, que lee la KV cache del modelo y estados de anchura 5.376 para proponer borradores que la decodificación especulativa verifica. El segundo es la torre de visión del release original, en BF16 y FP32, que codifica imagen y vídeo hacia la anchura del modelo de texto. El autor no documenta en la ficha datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO, por lo que esa información se considera no disponible. Sí menciona que, desde el 27 de noviembre de 2026, el tokenizador incluye la corrección de tokens defectuosos de Google: al pedirle repetir 30 cadenas afectadas (greedy, sin modo pensamiento), esta versión reproduce 24 frente a 16 de la versión anterior, con los pesos idénticos.

## Capacidades

- Generación de texto y respuesta a instrucciones con el modelo Gemma 4 31B it.
- Razonamiento en canal separado cuando la petición activa el modo pensamiento.
- Visión multimodal: codificación de imágenes mediante el proyector `gemma4v` integrado (`--vision`).
- Procesamiento de vídeo según el autor ("encodes images and video with the tower").
- Decodificación especulativa mediante el asistente MTP (`--spec mtp`).
- Salida estructurada.
- Llamadas a herramientas: el motor traduce las llamadas en el marcado de Gemma a llamadas de herramienta con formato OpenAI.
- Servicio concurrente de 1 a 64 peticiones con reutilización de prefijos de prompt, imágenes incluidas.
- Ejecución íntegra en una sola GPU.

## Casos de uso

- Asistente de programación de baja latencia en local: con `--spec mtp` el autor reporta 272 tok/s en RTX 5090, 270 tok/s en RTX PRO 6000 y 169 tok/s en RTX 4090 decodificando una petición de código; encaja en estaciones de trabajo de un solo acelerador.
- Atención al cliente multimodal: admite conversaciones con imágenes (capturas de error, fotos de producto) y reutilización de prefijos de prompt, útil para agentes que repiten instrucciones de sistema largas en cada turno.
- Automatización de agentes con herramientas: las llamadas a funciones en el marcado de Gemma se devuelven como tool calls de OpenAI, de modo que sirve como sustituto directo en orquestadores compatibles con esa interfaz.
- Extracción de información estructurada de documentos con imagen: la combinación de entrada imagen-texto y salida estructurada permite extraer campos de facturas, formularios o tickets en un pipeline batch con hasta 64 peticiones concurrentes.
- Análisis de vídeo y vigilancia en GPU única: la torre de visión procesa imágenes y vídeo junto al texto en el mismo runtime, sin servidores multimodales separados.
- Asistentes con razonamiento intermedio desacoplado: el canal de pensamiento separado permite registrar las trazas de razonamiento sin mezclarlas con la respuesta final, útil en auditoría de respuestas.
- Evaluación de modelos destilados o cuantizados en investigación: al mantener los bloques Q4_0 originales de Google y añadir decodificación especulativa, es una referencia para medir el efecto del MTP sobre la calidad y la velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de velocidad reportados por el autor (petición de código, con borradores):

| Plataforma | Velocidad |
|---|---|
| NVIDIA RTX 5090 | 272 tok/s |
| NVIDIA RTX PRO 6000 | 270 tok/s |
| NVIDIA RTX 4090 | 169 tok/s |

El autor enlaza además una tabla de rendimiento con filas sin borradores para A100 y L40S, pero sus valores no aparecen en la información proporcionada. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra del autor; el repositorio ocupa 19,1 GB y el modelo cabe íntegro en una sola GPU, por lo que el tamaño de pesos apunta a un perfil de 24 GB de VRAM en adelante.
- GPU verificadas por el autor: RTX 5090 (272 tok/s), RTX PRO 6000 (270 tok/s) y RTX 4090 (169 tok/s) con decodificación especulativa; las filas sin borradores cubren A100 y L40S.
- Etiqueta explícita del repositorio: `rtx-3090`, lo que indica soporte previsto en GPUs consumer de 24 GB.
- Restricción de paralelismo: al ser un modelo denso, `--tensor-parallel` no es aplicable; tampoco `--expert-residency`.
- Despliegue: requiere NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (usar `cuda12.9` en Pascal y Volta). Las builds estándar de NInfer rechazan el archivo.
- Opciones de servicio: 1 a 64 peticiones concurrentes con reutilización de prefijos de prompt, salida estructurada y tool calling.
- Latencia y throughput: throughput reportado arriba; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor / formato | Observaciones |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3 | 31B densos | no disponible | apache-2.0 | NInfer-all, GGUF (NInfer v3) | Incluye asistente MTP y torre de visión en un solo archivo; 169-272 tok/s con borradores |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B densos | no disponible | apache-2.0 (licencia Gemma 4) | GGUF estándar | Release oficial de Google en Q4_0; sin asistente MTP empaquetado |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | Asistente MTP | no disponible | apache-2.0 (licencia Gemma 4) | Pesos sin cuantizar | Progenitor del componente MTP; por separado, no como artefacto de inferencia completo |
| unsloth/gemma-4-31B-it-qat-GGUF | 31B densos | no disponible | no disponible | GGUF (bloques de Unsloth) | Fuente citada por el autor para los bloques Q4_0 del asistente MTP |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estándar de NInfer rechazan este fichero porque la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea a partir del commit `acdad409`; usar el artefacto en otro runtime (llama.cpp, vLLM, Ollama, TGI) no está soportado según el autor.
- El repositorio declara licencia apache-2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos del modelo base antes de uso comercial.
- Modelo denso: no admite paralelismo de tensores ni residencia de expertos en host o disco, lo que limita el escalado a memoria agregada.
- Idiomas soportados no documentados en la información disponible; no se puede asumir cobertura multilingüe a partir del sufijo `it` del nombre.
- Longitud de contexto no disponible; los casos de prompt muy largo no se pueden dimensionar con los datos de la ficha.
- Riesgo de alucinación inherente a modelos generativos de este tamaño: la ficha no reporta evaluaciones de fidelidad ni de benchmarks.
- Corrección de tokens defectuosos incompleta: el autor reporta que reproduce 24 de 30 cadenas afectadas frente a 16 de la versión anterior, es decir, siguen existiendo casos problemáticos en el tokenizador.
- El proyecto depende de financiación de GPU del autor y señala que busca patrocinadores; la continuidad del mantenimiento es un riesgo operativo a considerar en producción.
- Sin resultados de benchmarks publicados en la información disponible; las cifras de velocidad son reportes del autor para una petición de código concreta y no se traducen necesariamente a otros escenarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base GGUF de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- Asistente MTP sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- GGUF de Unsloth citado por el autor: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de anchuras del 31B: https://github.com/iamwavecut/ninfer-all/commit/acdad409f6c32d5634d714767e05f7e1af96d536
- Motor NInfer original: https://github.com/Neroued/ninfer
- Tabla de rendimiento GGUF (A100 y L40S): https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
