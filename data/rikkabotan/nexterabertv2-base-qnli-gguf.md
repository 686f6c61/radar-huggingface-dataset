# RikkaBotan/NexteraBERTv2-base-qnli-gguf

## Resumen

NexteraBERTv2-base-qnli-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-base-qnli, un modelo encoder de la familia NexteraBERTv2 ajustado para clasificacion de secuencias (QNLI, Question Natural Language Inference). Lo publica el investigador independiente RikkaBotan y esta pensado para inferencia en CPU sin dependencias de PyTorch, mediante el runtime C++ propio NexteraBERTv2.cpp.

El modelo cuenta con unos 128,75 millones de parametros y seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M), con tamanos que van de 494,6 MiB a 90,6 MiB. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. Un detalle importante es que estos archivos no cargan en llama.cpp, porque esa herramienta no reconoce esta arquitectura; se ejecutan con `nexterabertv2-cli` o con su binding de Python.

Su relevancia practica reside en la eficiencia: segun el autor, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que la version PyTorch fp32 en CPU, con una degradacion de precision muy pequena (93,00 frente a 93,20 de exactitud en 500 ejemplos de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (familia NexteraBERTv2), tarea de clasificacion de secuencias (QNLI) |
| Parametros totales | 128.751.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (ggml, con esquemas de cuantizacion tipo K de llama.cpp) |

Variantes publicadas:

| Archivo | Tipo | Precision | Tamano |
|---|---|---:|---:|
| `NexteraBERTv2-base-qnli-F32.gguf` | F32 | sin cuantizar | 494,6 MiB |
| `NexteraBERTv2-base-qnli-F16.gguf` | F16 | media precision | 250,1 MiB |
| `NexteraBERTv2-base-qnli-Q8_0.gguf` | Q8_0 | 8 bits | 135,4 MiB |
| `NexteraBERTv2-base-qnli-Q6_K.gguf` | Q6_K | 6 bits | 111,9 MiB |
| `NexteraBERTv2-base-qnli-Q5_K_M.gguf` | Q5_K_M | 5 bits (proyecciones de salida a 6 bits) | 101,0 MiB |
| `NexteraBERTv2-base-qnli-Q4_K_M.gguf` | Q4_K_M | 4 bits (proyecciones de salida a 6 bits) | 90,6 MiB |

## Arquitectura y entrenamiento

El modelo base es un encoder de la familia NexteraBERTv2 con 128,75 millones de parametros, ajustado para clasificacion de secuencias en la tarea QNLI (inferencia de implicacion natural en ingles). La version publicada aqui es exclusivamente una cuantizacion GGUF del modelo `RikkaBotan/NexteraBERTv2-base-qnli`, generada con NexteraBERTv2.cpp.

El proceso de cuantizacion solo afecta a los pesos bidimensionales de las capas lineales y a la matriz de embeddings; las normalizaciones, kernels de convolucion, sesgos y tensores pequenos se mantienen en flotante de 32 bits. Las cuantizaciones de tipo K requieren filas con un multiplo de 256 pesos, y las filas restantes usan el tipo uniforme mas cercano (regla heredada de llama.cpp). El runtime C++ ademas cuantiza las activaciones a 8 bits para los tipos cuantizados. No se han proporcionado datos sobre el corpus de entrenamiento, el numero de tokens ni el uso de tecnicas como RLHF o DPO en la informacion disponible.

## Capacidades

- Clasificacion de secuencias y puntuacion de pares de oraciones (logits para una o dos frases de entrada).
- Inferencia de relacion textual en ingles (QNLI: implicacion, contradiccion, neutralidad segun el esquema de la tarea).
- Ejecucion en CPU sin PyTorch ni GPU, a traves del runtime C++ y de su binding de Python.
- Inferencia sobre kernel int8: todos los tipos cuantizados se ejecutan a la misma velocidad, cambiando solo el tamano y la precision.
- Soporte de entrada de una sola frase o de pares de frases (argumentos `first sentence` y `second sentence` en la API de Python).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo exclusivamente de encoder y clasificacion.

## Casos de uso

- Deteccion de implicacion textual en pipelines de recuperacion de informacion: el modelo evalua si una frase dada implica a otra, util para filtrar candidatos antes de un reordenador generativo.
- Sistemas de preguntas y respuestas extractivas: clasificar si un pasaje recuperado responde a la pregunta del usuario antes de pasar a una etapa de generacion.
- Moderacion y verificacion de contenidos en ingles: puntuar pares de afirmaciones para detectar contradicciones entre una fuente y una declaracion.
- Servicios de baja latencia en CPU: al no requerir GPU ni PyTorch y ejecutarse con un kernel int8, es adecuado para clasificacion online en servidores con CPU dedicada (Core Ultra o equivalentes).
- Despliegue en entornos embebidos o contenedores ligeros: los archivos Q4_K_M (90,6 MiB) caben en imagenes Docker pequenas y se cargan con el runtime C++.
- Clasificacion por lotes en investigacion: la variante Q8_0 mantiene un margen de 0,4 puntos frente a fp32, adecuada para anotacion masiva de datasets de NLI.
- Prototipado rapido sin entorno PyTorch: el API `NexteraBERTv2(...).logits(...)` permite obtener puntuaciones con una sola dependencia y un archivo GGUF.

## Benchmarks y rendimiento

Exactitud sobre 500 ejemplos de validacion (puntuaciones multiplicadas por 100; coseno frente a los pesos fp32):

| Tipo | Exactitud | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 93,20 | - | - |
| F32 | 93,20 | 100,00 | 1,0000 |
| F16 | 93,20 | 100,00 | 1,0000 |
| Q8_0 | 93,00 | 99,80 | 0,9999 |
| Q6_K | 93,40 | 99,80 | 0,9994 |
| Q5_K_M | 93,20 | 99,60 | 0,9986 |
| Q4_K_M | 93,00 | 99,00 | 0,9952 |

Segun el autor, en los modelos comprobados Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3 puntos (esta ultima cifra incluye la cuantizacion de activaciones del runtime C++).

Velocidad declarada: latencia de una secuencia en CPU (Core Ultra 7 265K, 18 hilos) sobre los encoders base/small/extratiny en ingles. Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32, y entre 2,0 y 3,5 veces para lotes de 8. Todos los tipos cuantizados rinden a la misma velocidad al compartir el kernel int8.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 (inferencia en CPU); en GPU solo si se deasoriza hacia un modelo PyTorch, en cuyo caso un archivo F32 de 494,6 MiB cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no aplica para el despliegue principal; el runtime es CPU. No se documenta soporte GPU en la informacion disponible.
- Cabida en hardware de consumo: si, en cualquier CPU moderna; la ejecucion es con `nexterabertv2-cli` o el binding de Python, sin `llama-server` ni `llama-embedding`.
- Opciones de despliegue: NexteraBERTv2.cpp (binario C++ o modulo Python `nexterabertv2_cpp`). No es compatible con vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no se publican cifras absolutas de milisegundos; solo ratios relativos de 2,3 a 5,0 veces frente a PyTorch fp32 en CPU (Core Ultra 7 265K, 18 hilos).
- Extraccion a PyTorch: `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp descuanta los pesos y los carga en el modelo PyTorch, lo que reduce el tamano en disco pero no acelera la inferencia.

## Comparativa con modelos similares

No se han publicado modelos comparables en la informacion disponible. El modelo pertenece a la familia NexteraBERTv2 de RikkaBotan, que incluye variantes extratiny, small y base en ingles; la model card menciona esos tamanos como referencia para los experimentos de velocidad, pero no aporta datos comparativos de exactitud con alternativas externas.

## Limitaciones y advertencias

- Idioma: soporta exclusivamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea pobre.
- Tarea especifica: es un modelo de clasificacion QNLI, no un modelo generativo; no debe usarse para generacion libre de texto ni como modelo de chat.
- Compatibilidad: los archivos GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`) ni en herramientas del ecosistema llama.cpp; requieren el runtime NexteraBERTv2.cpp.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir derivados bajo la misma licencia; conviene revisar obligaciones antes de integrarlo en productos propietarios.
- La cuantizacion no cambia los terminos de la licencia del modelo base: los archivos derivados siguen sujetos a CC-BY-SA-4.0.
- Riesgo de alucinacion: aunque es un clasificador, las salidas son probabilisticas y pueden ser erroneas en entradas fuera de distribucion, parafrasis complejas o negaciones.
- Sesgos: no se documenta analisis de sesgos ni de la composicion del dataset de entrenamiento; el modelo puede heredar sesgos del corpus de NLI usado.
- Longitud de contexto: no se especifica la ventana maxima de la arquitectura en la informacion disponible, lo que supone un riesgo en entradas largas.
- Advertencia de despliegue: el repositorio pesa 1,2 GB; conviene descargar solo el archivo de cuantizacion requerido en lugar del repositorio completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-qnli
- Runtime C++ (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
