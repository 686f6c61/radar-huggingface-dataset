# ryugyosoft/Qwen4-35B-A3B-nf4-onw

## Resumen

Qwen4-35B-A3B-nf4-onw es una conversión del modelo Qwen4-35B-A3B de Alibaba Qwen para ejecutarse íntegramente en la NPU de Intel mediante el motor onw (desarrollado por el mismo autor, ryugyosoft). El modelo original es un transformer de tipo MoE con 35B parámetros totales y aproximadamente 3B activos por token, combinando 30 capas de Gated DeltaNet con 10 capas de atención con compuertas, 256 expertos con 8 activos más un experto compartido, e incorpora innovaciones propias de Qwen4 como las hiperconexiones (cuatro flujos residuales mezclados por capa) y los embeddings n-gram.

Esta versión NF4 aplica cuantización de 4 bits con retícula normal (NF4) ajustada por GPTQ a las matrices de DeltaNet y del experto compartido, mientras que los expertos usan INT4 asimétrico por fila con rotación previa de la entrada. El resultado es un paquete de 33,7 GB (31 GB de descarga) que incluye pesos, grafos compilados para NPU y una tabla n-gram de 11,5 GB, capaz de generar entre 14 y 17 tok/s en una NPU 5010 (Panther Lake) y entre 7,5 y 9,5 tok/s en una NPU 4000 (Lunar Lake).

El modelo es relevante porque demuestra inferencia de un MoE multimodal de 35B en hardware consumer Intel sin GPU dedicada, con soporte de texto e imagen, API compatible con OpenAI y una calidad (KL 0,088 frente a fp32) muy cercana a la del modelo original. Requiere onw 3.13.0 o superior y procesadores Lunar Lake o Panther Lake.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención con compuertas, hiperconexiones, embeddings n-gram, capa MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 de 256 expertos + experto compartido) |
| Longitud de contexto | No disponible de forma explícita; QSA opera más allá de 2.048 tokens con selección de 512 bloques (2.048 tokens) por capa |
| Tipos de cuantizacion | NF4 con GPTQ (DeltaNet y experto compartido), INT4 asimétrico por fila con rotación (expertos), INT8 (atención, hiperconexiones, salida, ViT), IQ4_NL (tabla n-gram), bf16 (indexador QSA) |
| Idiomas soportados | Japonés, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), `.npz`, `.npy`; no incluye safetensors ni GGUF |
| Tamano del repositorio | 33,7 GB |
| Motor de inferencia | onw 3.13.0 o superior |
| Hardware objetivo | Intel NPU 4000 (Lunar Lake) o NPU 5010 (Panther Lake) en adelante |
| Sistema operativo | Windows 11 o Ubuntu |
| Entrada multimodal | Texto e imagen (ViT de 27 capas, 512×512 → 256 tokens) |

## Arquitectura y entrenamiento

La arquitectura replica la del Qwen4-35B-A3B original: un MoE con 40 capas en total, de las cuales 30 son Gated DeltaNet (atención lineal con estado recurrente) y 10 son atención con compuertas. Cada capa enruta hacia 8 de 256 expertos más un experto compartido, lo que da los ~3B parámetros activos. Qwen4 añade dos innovaciones respecto a Qwen3.6: hiperconexiones, que mantienen cuatro flujos residuales paralelos y los mezclan en cada bloque mediante compuertas de bajo rango, y embeddings n-gram en la segunda capa, que consultan una tabla de 160 millones de filas indexada por el hash de los 2-3 tokens anteriores y añaden 16 filas al residual tras compuerta y convolución. La capa MTP (multi-token prediction) permite verificar dos tokens por pasada de NPU con una tasa de acierto de aproximadamente el 85 % en código, 70 % en inglés y 60 % en japonés.

La atención usa QSA (atención dispersa): hasta 2.048 tokens se comporta como atención densa; más allá, un indexador de 4 cabezas × 128 dimensiones puntúa grupos de 4 claves y cada token atiende solo a los 512 mejores grupos (2.048 tokens) más el grupo incompleto final. En generación, las claves y valores seleccionados se copian a un área de trabajo de 2.304 filas por capa, de modo que el coste de atención en NPU no crece con el contexto. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; la calibración de la cuantización GPTQ usó aproximadamente 4.000 tokens de texto (README y código fuente de onwx).

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Generación de código, con tasa de acierto MTP del ~85 % en predicción de siguiente token sobre código.
- Comprensión de imágenes: el ViT integrado procesa 512×512 en 256 tokens visuales.
- Soporte de tool calling y function calling (la model card advierte que los prompts con definiciones de herramientas son ~10 veces más sensibles a la cuantización que el texto plano).
- Razonamiento multi-paso y modo de pensamiento (la model card menciona pruebas con y sin pensamiento).
- API compatible con OpenAI en `http://localhost:8000/v1`, lo que facilita integración con clientes existentes.
- Decodificación especulativa mediante la capa MTP, activable o desactivable con `ONW_MTP`.
- Atención de contexto largo mediante QSA, con conmutador `ONW_QSA`.

## Casos de uso

- Asistente conversacional local en portátiles con Lunar Lake o Panther Lake: el modelo corre íntegramente en NPU con 6-26 GB de memoria de trabajo, sin GPU dedicada, adecuado para entornos con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Análisis de documentos e imágenes en el escritorio: gracias al ViT integrado, se pueden pegar capturas o fotos en el chat y obtener descripciones o extracción de información sin conexión.
- Automatización de tareas con tool calling: la API compatible con OpenAI permite conectar el modelo a frameworks de agentes existentes que ya hablan el protocolo de OpenAI, útil para prototipos de automatización en local.
- Generación de código asistida en el IDE: con ~85 % de acierto en la predicción MTP sobre código y licencia Apache 2.0, es viable integrarlo en asistentes de programación autoalojados.
- Procesamiento por lotes de texto en inglés y japonés: la ventana de contexto efectiva con QSA y la velocidad de prefill (hasta ~880 tok/s en NPU 5010) permiten clasificar o resumir lotes de documentos en equipos sin GPU.
- Evaluación de modelos cuantizados en NPU: sirve como referencia práctica para investigadores que quieran medir el impacto de NF4/INT4 en un MoE multimodal sobre hardware Intel, con métricas KL publicadas frente a fp32.
- Despliegue en entornos educativos o de laboratorio con hardware Intel Core Ultra: el proceso de instalación de una línea y la interfaz gráfica de onw reducen la barrera de entrada para experimentar con un MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de fidelidad y velocidad:

| Metrica | NPU 5010 (Panther Lake, 64 GB) | NPU 4000 (Lunar Lake, 16 GB) |
|---|---|---|
| Generacion (chat) | ~14-17 tok/s (MTP activo) | ~7,5-9,5 tok/s (expertos desde SSD) |
| Prefill 2.000 tokens | ~2,3 s (~880 tok/s) | ~76 s (~26 tok/s) |
| KL frente a fp32 | 0,088 (INT4: 0,090) | 0,089 (INT4: 0,091) |
| Memoria de trabajo | ~23-26 GB | ~6 GB (4 GB de expertos en RAM) |
| Compilacion inicial para NPU | ~25 min | ~8-13 min |

Datos adicionales: el consumo de memoria crece ~10 MB por cada 1.000 tokens de contexto; la atención QSA acelera la generación a 32K tokens un ~19 % en NPU 3720 y un ~8 % en Panther Lake, pero la ralentiza un ~27 % en Lunar Lake. La tasa de acierto de MTP es ~85 % en código, ~70 % en inglés y ~60 % en japonés.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-nf4-onw | 35B (3B activos) | QSA mas alla de 2.048 tokens | Apache 2.0 | NPU Intel Lunar Lake / Panther Lake | OpenVINO IR |
| Qwen4-35B-A3B-onw (INT4) | 35B (3B activos) | Igual | Apache 2.0 | NPU Intel desde Meteor Lake (NPU 3720) | OpenVINO IR |
| Qwen/Qwen4-35B-A3B (original) | 35B (3B activos) | No disponible | Apache 2.0 | GPU (fp32/bf16) | safetensors |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (3B activos) | No disponible | Apache 2.0 | CPU/GPU con llama.cpp | GGUF (IQ4_NL, etc.) |

La versión NF4 mejora ligeramente la fidelidad frente a la INT4 (KL 0,088-0,089 frente a 0,090-0,091) y el rendimiento en Panther Lake, pero exige NPU 4000 o superior; la INT4 es la opción para Meteor Lake y Arrow Lake. Frente al modelo original y a los GGUF, la ventaja es la ejecución en NPU sin GPU; la desventaja es la dependencia del motor onw y de hardware Intel reciente.

## Limitaciones y advertencias

- Solo funciona en procesadores Intel Core Ultra Lunar Lake (NPU 4000) o Panther Lake (NPU 5010) en adelante; en Meteor Lake y Arrow Lake hay que usar la versión INT4.
- Requiere onw 3.13.0 o superior; versiones 3.11 o anteriores no pueden cargar el repositorio por el cambio de grafos de prompt de 512 filas.
- La primera compilación para NPU tarda entre 8 y 25 minutos según el chip; las arrancadas posteriores reutilizan la caché.
- Idiomas limitados a japonés e inglés según la model card; el rendimiento en castellano no está documentado.
- La cuantización de 4 bits degrada especialmente los prompts con definiciones de herramientas (~10 veces más sensibles que el texto), lo que puede afectar al tool calling en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- El rendimiento depende del almacenamiento: en equipos con menos de 24 GB de RAM los expertos se leen desde SSD, con caída de velocidad y prefill en pasos de 16 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue está atado al motor onw y al hardware Intel compatible.
- La tabla n-gram de 11,5 GB y el resto de artefactos elevan la descarga a ~31 GB, lo que puede ser problemático en discos pequeños.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version INT4 para NPU 3720: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- GGUF del modelo base (origen de la tabla n-gram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
