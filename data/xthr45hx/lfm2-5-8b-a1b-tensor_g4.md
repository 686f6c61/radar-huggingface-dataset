# xThr45hx/LFM2.5-8B-A1B-Tensor_G4

## Resumen

LFM2.5-8B-A1B-Tensor_G4 es una cuantización y empaquetado específico del modelo LFM2.5-8B-A1B de LiquidAI, publicado por el usuario xThr45hx, orientado a ejecutar inferencia sobre la NPU del Google Tensor G4 (Pixel 9) mediante el backend `ggml-g4npu` de llama.cpp. El modelo base es un transformer de tipo MoE (mixture of experts) con 8.467.856.832 parámetros totales y aproximadamente 1.000 millones de parámetros activos, según la nomenclatura "8B-A1B".

El paquete redistribuye los pesos en formato GGUF divididos en shards, con los expertos MoE cuantizados en Q4_0 con rotación por canal (estilo GPTQ), pesos densos en Q4_0 o BF16 según la variante, y la cabeza de salida y el embedding en Q6_K. El objetivo declarado es que todas las multiplicaciones de matrices se ejecuten en la NPU del Tensor G4 (operaciones int4 más transformada de Hadamard, expertos fusionados, cabeza de 128k de vocabulario en 16 slices y atención en fp16), dejando en CPU únicamente normas, convolución corta, router y glue.

Es relevante porque demuestra inferencia de un modelo MoE de 8B en un SoC móvil sin bibliotecas de proveedor, usando ioctls directos sobre `/dev/edgetpu`. El autor reporta 12,2–12,5 tok/s de decodificación en Pixel 9 Pro XL con la variante `g4npu-stock` y 11,2 tok/s sostenidos durante 4.000 tokens con temperatura del bloque BIG por debajo de 40 °C, frente a un rendimiento en CPU que se estrangula térmicamente a los ~11 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base LFM2.5-8B-A1B) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | ~1B (según nomenclatura A1B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 128.000 tokens en la configuración de ejemplo (`-c 128000`) |
| Tipos de cuantizacion | Q4_0 rotado por canal (GPTQ) en expertos; Q4_0 stock o BF16 en densos; Q8_0 en variante `g4npu-q8`; Q6_K en embedding/head; KV cache q8_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `other`) |
| Formato de pesos | GGUF (shards de 5–6 ficheros) |
| Tamano del repo | 15,5 GB |
| Variantes incluidas | `g4npu-thinkswitch3` (5,5 GB, 6 shards), `g4npu-stock` (4,8 GB, 5 shards, recomendada), `g4npu-q8` (5,1 GB, 6 shards, sin probar) |
| Backend de ejecucion | llama.cpp con backend `ggml-g4npu` sobre `libnpu_g4` |
| Hardware objetivo | Google Tensor G4 (Pixel 9 / Pixel 9 Pro XL), `/dev/edgetpu` |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM2.5-8B-A1B, es un transformer de tipo mixture of experts con 8,47B parámetros totales y aproximadamente 1B activos por token. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la model card proporcionada.

La innovación técnica de este paquete no reside en el entrenamiento sino en el despliegue: el autor ha diseñado un conjunto de kernels (`g4npu_kernels16`) que ejecutan en la NPU del Tensor G4 todas las multiplicaciones de matrices. Los pesos densos se empaquetan a int4 con transformada de Hadamard en tiempo de carga, los expertos MoE se ejecutan como un programa fusionado cada uno, la cabeza de 128k de vocabulario se parte en 16 slices y la atención usa copia de KV en fp16 con programas por chunks. La CPU, en un único hilo fijado, solo ejecuta normas, convolución corta, el router y el glue. Además, la variante `g4npu-thinkswitch3` incorpora ediciones de pesos "no-think" sobre LFM2.5. El runtime requiere `--no-repack` y caché KV en q8_0 sin rotar.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, etiqueta `conversational`, plantilla Jinja con `--jinja`).
- Razonamiento y respuesta multi-turno con ventana de contexto de hasta 128.000 tokens.
- Ejecución completamente en dispositivo (on-device) sobre la NPU del Tensor G4, sin dependencias de bibliotecas de proveedor.
- Modo "no-think" mediante edición de pesos en la variante `g4npu-thinkswitch3` (el autor advierte que esa variante tiene problemas de calidad y recomienda `g4npu-stock`).
- Soporte de cuantización mixta por tipo de capa (expertos Q4_0 rotado, densos Q4_0/BF16/Q8_0, embedding y head Q6_K).
- Compatibilidad con `llama-server` de llama.cpp para servir la API HTTP local.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Pixel 9: el modelo se sirve con `llama-server` sobre la NPU con contexto de 128k tokens, lo que permite mantener conversaciones largas sin salir del dispositivo y sin conexión a la nube, con 12,2–12,5 tok/s de decodificación.
- Procesamiento de documentos largos en el móvil: la ventana de 128.000 tokens permite resumir, extraer entidades o responder preguntas sobre contratos, correos o informes almacenados localmente, manteniendo los datos en el terminal.
- Inferencia sostenida sin estrangulamiento térmico: el autor mide 4.000 tokens continuos a 11,2 tok/s con el bloque BIG por debajo de 40 °C, frente al throttling de la ruta CPU a los ~11 minutos, lo que lo hace adecuado para tareas de generación prolongada en segundo plano.
- Prototipado de aplicaciones de IA on-device: desarrolladores que quieran validar pipelines de agentes o chat local en Android con un MoE de 8B antes de portar a producción, usando el runtime abierto `pixel-tensor-npu`.
- Investigación en ejecución de MoE sobre NPUs móviles: el paquete y sus kernels sirven como referencia reproducible para estudiar cuantización int4 con Hadamard, fusión de expertos y particionado de cabezas de vocabulario grande en aceleradores de bajo consumo.
- Evaluación comparativa de rutas de ejecución (NPU frente a CPU): la model card incluye medidas de decode, prompt y sostenido para ambas rutas, útil para decidir la estrategia de despliegue en flotas de dispositivos Pixel 9.
- Servidor local de API compatible con endpoints: la etiqueta `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo a aplicaciones Android o herramientas de escritorio en la misma red local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son medidas de velocidad y temperatura del autor:

| Metrica | NPU (`g4npu-thinkswitch3` + `g4npu_kernels16`) | CPU solo (Q4_0 stock, 4 hilos) |
|---|---|---|
| Decode | 12,9 tok/s (77 ms/token) | 22,7 tok/s en ráfaga |
| Prompt | 97,5 tok/s | 80 tok/s |
| Stream sostenido de 4.000 tokens | 360 s, 11,2 tok/s constante, BIG ≤ 40 °C | 899 s, throttling a ~11 min, BIG 91 °C |
| Similitud coseno frente a CPU | ≥ 0,998 | referencia |

Con la variante `g4npu-stock` (recomendada) el autor reporta 12,2–12,5 tok/s de decode y 3 de 3 prompts cortos de chat respondidos correctamente el 2026-12-21 en Pixel 9 Pro XL. Con `g4npu-thinkswitch3` solo 1 de 3 prompts cortos se respondió correctamente en la misma fecha. La variante `g4npu-q8` no tiene ejecuciones registradas en Pixel 9.

## Requisitos de hardware

- VRAM/RAM: no es un modelo para GPU; está empaquetado para la NPU del Tensor G4. El tamaño en disco de los shards es de 4,8 GB (`g4npu-stock`), 5,1 GB (`g4npu-q8`) y 5,5 GB (`g4npu-thinkswitch3`).
- Hardware objetivo: Google Tensor G4, presente en Pixel 9 y Pixel 9 Pro XL, con acceso root a `/dev/edgetpu`.
- GPU de escritorio: no aplica; el paquete está construido para el backend `ggml-g4npu` con instrucciones armv8.6-a+dotprod+i8mm+fp16 y sin SME.
- Cabe en GPU de consumo: no disponible para este paquete; el modelo base LFM2.5-8B-A1B podría ejecutarse en llama.cpp con cuantizaciones GGUF estándar, pero esos artefactos no forman parte de este repositorio.
- Opciones de despliegue: llama.cpp con backend `ggml-g4npu` y kernels `g4npu_kernels16`; `llama-server` con `--no-repack`, `-ctk q8_0`, `-ctv q8_0`, `-t 1`, `-tb 4`, `--poll 0`, `--jinja`, y variables `G4NPU_EXPERTS=rot`, `G4_WL_TPU=6`, `G4_WL_MEM=6`.
- Latencia y throughput: 77 ms/token en decode (12,9 tok/s) y 97,5 tok/s de prompt en Pixel 9 Pro XL con la ruta NPU; 11,2 tok/s sostenidos durante 4.000 tokens.
- Nota de verificación: los ficheros se subieron desde un espacio de trabajo de Pixel 11 y no se ha comprobado la identidad byte a byte entre los shards publicados y las copias ejecutadas en el Pixel 9.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G4 (este) | 8,47B totales, ~1B activos | 128k | 12,2–12,9 tok/s decode en NPU Tensor G4; 11,2 tok/s sostenidos | LFM Open License v1.0 | GGUF para llama.cpp + `ggml-g4npu`, Pixel 9 |
| LiquidAI/LFM2.5-8B-A1B (base) | 8,47B totales, ~1B activos | No disponible en la información proporcionada | No disponible | LFM Open License v1.0 | Pesos originales en Hugging Face; ejecutable en llama.cpp estándar |
| LFM2.5-8B-A1B-Tensor_G6 | No disponible | No disponible | No disponible | LFM Open License v1.0 | GGUF para Tensor G6 (Pixel 11) |
| Tensor_G4-NPU-kernels (`g4npu_kernels16`) | No aplica (kernels) | No aplica | Componente del runtime anterior | No disponible | Hugging Face, xThr45hx |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La variante `g4npu-thinkswitch3` tiene problemas de calidad reconocidos por el autor: solo 1 de 3 prompts cortos respondidos correctamente el 2026-12-21. Se recomienda usar `g4npu-stock`.
- La variante `g4npu-q8` está sin probar: no hay ejecuciones registradas en Pixel 9.
- No se ha verificado la identidad byte a byte entre los shards publicados y las copias ejecutadas en el dispositivo; los ficheros se subieron desde un espacio de trabajo de Pixel 11, que no puede ejecutar programas G4.
- Requiere root en el dispositivo y acceso directo a `/dev/edgetpu` mediante ioctls y comandos VII; no usa bibliotecas de proveedor, lo que implica riesgo de incompatibilidad con actualizaciones de firmware.
- Requiere `--no-repack` y caché KV en q8_0 sin rotar; otras configuraciones no están soportadas por la ruta de atención en NPU.
- El modelo es un derivado modificado del base (expertos rotados y cuantizados, ediciones de pesos "no-think"), por lo que el comportamiento puede diferir del LFM2.5-8B-A1B original.
- Licencia LFM Open License v1.0: es una licencia "other" con posibles restricciones de uso comercial; conviene revisar el fichero `LICENSE` antes de desplegar en producción.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- No hay datos de benchmarks de calidad ni de sesgos conocidos; el riesgo de alucinación no está cuantificado.
- El rendimiento en CPU es superior en ráfaga (22,7 tok/s) pero se estrangula térmicamente a los ~11 minutos (BIG a 91 °C), por lo que la ruta NPU es la adecuada para uso sostenido.
- El contexto de 128k requiere memoria suficiente en el dispositivo; el KV cache en q8_0 reduce el consumo pero no se detalla el uso de RAM exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Variante para Tensor G6 (Pixel 11): https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Kernels NPU: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels
- Runtime fuente: https://github.com/xThr45hx-npu/pixel-tensor-npu
