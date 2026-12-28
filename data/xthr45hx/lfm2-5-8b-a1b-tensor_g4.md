# xThr45hx/LFM2.5-8B-A1B-Tensor_G4

## Resumen

LFM2.5-8B-A1B-Tensor_G4 es una distribucion cuantizada y adaptada del modelo LiquidAI/LFM2.5-8B-A1B, un transformer de mezcla de expertos (MoE) de 8.467.856.832 parametros totales con aproximadamente 1.000 millones de parametros activos (A1B), empaquetada en formato GGUF por el autor xThr45hx para ejecutarse en la NPU Google Tensor G4 de los Pixel 9 mediante el backend ggml-g4npu y el runtime libnpu_g4.

El problema que resuelve es ejecutar inferencia local completamente en el telefono: con el conjunto de kernels g4npu_kernels16, todas las operaciones de matmul se delegan a la NPU (/dev/edgetpu), mientras que la CPU solo ejecuta normas, convoluciones cortas, el router y logica de enlace en un unico hilo fijado. El repositorio incluye tres variantes de cuantizacion (g4npu-stock, g4npu-thinkswitch3 y g4npu-q8) con distintos compromisos de calidad y velocidad.

Es relevante porque demuestra inferencia de un modelo MoE de 8.000 millones de parametros con ventana de contexto de hasta 128.000 tokens en hardware movil sin librerias de proveedor, con una velocidad sostenida medida de 11,2 tok/s durante 4.000 tokens y una temperatura del chip inferior a 40 grados centigrados, frente a los 91 grados y el throttling del camino de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de LiquidAI/LFM2.5-8B-A1B |
| Parametros totales | 8.467.856.832 (segun metadatos del Hub) |
| Parametros activos | ~1.000 millones (sufijo A1B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | Hasta 128.000 tokens (configurado con -c 128000 en el comando de ejecucion) |
| Tipos de cuantizacion | Q4_0 en capas densas (variante stock), Q8_0 en capas densas y embeddings (variante q8), expertos rotados por canal Q4_0 con GPTQ, Q6_K en embedding/head, BF16 en capas densas empaquetadas a int4 + Hadamard en NPU (variante thinkswitch3); cache KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (shards de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de LiquidAI con 8.467.856.832 parametros totales y aproximadamente 1.000 millones activos por token, con un vocabulario de 128.000 entradas. Esta distribucion no reentrena el modelo: lo cuantiza y modifica sus pesos para que sea ejecutable en la NPU Tensor G4. Las capas densas se empaquetan a int4 con transformada de Hadamard en tiempo de carga (variante stock y thinkswitch3), los expertos MoE se compilan cada uno como un programa fusionado distinto, el head de 128.000 entradas se divide en 16 porciones y la atencion se ejecuta con copia KV en fp16 y programas por bloques. La variante thinkswitch3 aplica ademas ediciones de pesos "no-think" del propio LFM2.5.

El runtime libnpu_g4 es un runtime en C sin librerias de proveedor que emite ioctls a /dev/edgetpu y comandos VII. Las capas densas usan int4 + Hadamard, los expertos rotados por canal con GPTQ, y la cache KV debe ser q8_0 sin rotar, obligando a usar --no-repack. Los datos de entrenamiento del modelo base (composicion del dataset, numero de tokens, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuestas de chat de varios turnos, validado con Prompts cortos en Pixel 9 Pro XL (3 de 3 correctos con g4npu-stock).
- Contexto largo de hasta 128.000 tokens, soportado por el servidor llama.cpp.
- Ejecucion local en dispositivo (on-device) en la NPU del Pixel 9, sin conexion a servicios en la nube.
- Servidor compatible con endpoints (tag endpoints_compatible) mediante llama-server con plantilla Jinja (--jinja).
- Variante thinkswitch3 con ediciones de pesos para desactivar el modo de razonamiento explicito ("no-think"), mencionado en la model card.
- Capacidades de tool calling, agentes, vision, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en el propio telefono: el modelo corre por completo en la NPU del Pixel 9 con llama-server, permitiendo chat multi-turno sin salida a red y con un consumo termico medido de BIG inferior a 40 grados en flujos sostenidos.
- Procesamiento de documentos largos en movil: con 128.000 tokens de contexto y cache KV en q8_0, se puede resumir o consultar correos, notas o actas extensas directamente en el dispositivo.
- Automatizacion de tareas de texto sin conexion: usar la variante stock (4,8 GB en 5 shards) para dictado, reescritura o clasificacion en escenarios aeronauticos, zonas rurales o entornos con privacidad elevada.
- Desarrollo y evaluacion de backends alternativos para NPU: el repositorio sirve como banco de pruebas para integrar ggml-g4npu en llama.cpp y comparar el camino NPU (12,9 tok/s de decode) con el camino CPU (22,7 tok/s en rafagas, throttling a los 11 minutos).
- Investigacion sobre cuantizacion de MoE en dispositivos: comparar variantes g4npu-stock (Q4_0 denso), g4npu-q8 (Q8_0 denso y embedding) y g4npu-thinkswitch3 (expertos GPTQ rotados, densas BF16 empaquetadas a int4 + Hadamard) midiendo winrate de respuestas y similitud coseno frente a CPU (cos >= 0,998 en la verificacion del 2026-11-21).
- Servidor de inferencia local con latencia predecible: el flujo sostenido de 4.000 tokens a 11,2 tok/s planos y 97,5 tok/s de prompt (con NPU) permite prototipar APIs locales con --jinja y contexto de 128.000 tokens.
- Prototipado de agentes en movil: la compatibilidad con endpoints y el servidor de llama.cpp permiten conectar el modelo a clientes tipo ChatGPT-compatible en la misma red local del telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos de rendimiento disponibles son mediciones del runtime en Pixel 9 Pro XL:

| Metrica | NPU (build + g4npu_kernels16) | CPU solo (stock Q4_0, 4 hilos) |
|---|---|---|
| Decode | 12,9 tok/s (77 ms/token) | 22,7 tok/s en rafagas |
| Prompt | 97,5 tok/s | 80 tok/s |
| Flujo sostenido de 4.000 tokens | 360 s a 11,2 tok/s planos, BIG <= 40 grados | 899 s, throttling a los ~11 min, BIG 91 grados |
| Con root (sin especificar variante) | 14,0-15,5 tok/s | no disponible |
| Sin root (experimental) | 6,3-8,4 tok/s | no disponible |

La variante g4npu-stock obtuvo 3 de 3 respuestas correctas en Prompts de chat cortos (2026-12-21) con 12,2-12,5 tok/s de decode; g4npu-thinkswitch3 obtuvo 1 de 3 en la misma prueba (2026-12-21), con una ejecucion sostenida previa de 4.000 tokens a 11,2 tok/s y cos vs CPU >= 0,998. g4npu-q8 no tiene ejecuciones registradas en Pixel 9.

## Requisitos de hardware

- Hardware objetivo: NPU Google Tensor G4 (Pixel 9, Pixel 9 Pro XL) mediante /dev/edgetpu; compilacion armv8.6-a+dotprod+i8mm+fp16, sin SME.
- Memoria: la variante sin root requiere aproximadamente 6,5 GB de memoria libre, porque el servicio de Google mantiene su propia copia de los pesos de expertos.
- Tamano en disco de las variantes GGUF: g4npu-stock 4,8 GB (5 shards), g4npu-thinkswitch3 5,5 GB (6 shards), g4npu-q8 5,1 GB (6 shards); el repositorio completo ocupa 15,5 GB.
- Kerns: conjunto g4npu_kernels16 del repositorio xThr45hx/Tensor_G4-NPU-kernels.
- Despliegue: llama.cpp compilado con el backend ggml-g4npu, ejecutando llama-server con -c 128000 -fa on --no-repack -ctk q8_0 -ctv q8_0 -t 1 -tb 4 --poll 0 --jinja y las variables G4NPU_KERNELS, G4NPU_EXPERTS=rot, G4_WL_TPU=6 y G4_WL_MEM=6.
- GPU de escritorio (A100, H100, RTX 4090) y VRAM para inferencia en GPU: no disponibles; este build esta pensado exclusivamente para la NPU Tensor G4 y no se documenta su ejecucion en GPU.
- Latencia y throughput: 77 ms/token de decode en NPU, 97,5 tok/s de prompt, 11,2 tok/s sostenidos; el build para Tensor G6 (Pixel 11) esta en LFM2.5-8B-A1B-Tensor_G6 y no puede ejecutar programas G4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G4 (esta ficha) | 8.467.856.832 totales, ~1.000 M activos | 128.000 tokens | 11,2 tok/s sostenidos en NPU Pixel 9 Pro XL | LFM Open License v1.0 | Hugging Face, GGUF |
| LiquidAI/LFM2.5-8B-A1B (modelo base) | 8.467.856.832 | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| LFM2.5-8B-A1B-Tensor_G6 (Pixel 11) | derivado del mismo modelo base | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Modelos MoE de tamano similar cuantizados en GGUF (p. ej. familia Qwen MoE) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras familias MoE de tamano equivalente no se puede completar con los datos disponibles: no se han proporcionado benchmarks del modelo base ni de sus alternativas.

## Limitaciones y advertencias

- Calidad de la variante g4npu-thinkswitch3: la propia model card advierte de "problemas de calidad" y recomienda usar g4npu-stock; en la verificacion del 2026-12-21 solo acerto 1 de 3 Prompts de chat cortos.
- Verificacion incompleta: los archivos se subieron desde el espacio de trabajo del Pixel 11, que no puede ejecutar programas G4; la identidad byte a byte entre los shards publicados y la copia ejecutada en el telefono no se ha comprobado.
- Variante g4npu-q8 sin probar: no hay ninguna ejecucion registrada en Pixel 9.
- Ejecucion sin root en estado experimental: 6,3-8,4 tok/s, con un requisito aproximado de 6,5 GB de memoria libre por la copia de pesos que mantiene el servicio de Google.
- Dependencia de un backend no estandar: hay que compilar llama.cpp con ggml-g4npu y usar obligatoriamente --no-repack y cache KV q8_0 sin rotar.
- Licencia LFM Open License v1.0: es una licencia "other" con condiciones especificas; conviene revisar el archivo LICENSE antes de uso comercial, ya que no se detallan aqui las restricciones.
- Se trata de un derivado modificado (expertos rotados y cuantizados, ediciones de pesos no-think), por lo que los resultados del modelo base no son extrapolables.
- Riesgo de alucinacion, sesgos conocidos y limitaciones por idioma: no se documentan en la informacion proporcionada, pero al ser un modelo generativo de 8B activado en 1B, la fiabilidad en tareas de razonamiento largo puede ser limitada.
- Solo funciona en hardware Tensor G4: no es portable a GPU de escritorio ni a otras NPU sin recompilar kernels.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Kernels NPU Tensor G4: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels
- Build para Tensor G6 (Pixel 11): https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Runtime pixel-tensor-npu: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Instrucciones sin root para Tensor G3/G4: https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/g4/README.md#without-root-android-tensor-g3-and-g4
