# xThr45hx/LFM2.5-8B-A1B-Tensor_G6

## Resumen

LFM2.5-8B-A1B-Tensor_G6 es un empaquetado del modelo LFM2.5-8B-A1B de LiquidAI, adaptado por el usuario xThr45hx para ejecutarse sobre la NPU del SoC Google Tensor G6 (Pixel 11) mediante un backend personalizado de llama.cpp denominado `ggml-g6npu`. No se trata de un modelo nuevo: los pesos derivan del modelo base de LiquidAI, con los expertos del MoE recuantizados a int4 por canal (rotación de Hadamard + GPTQ) y almacenados en formato rotado, mientras que el resto de matrices y el embedding de tokens se conservan en BF16.

El modelo base es un transformer con arquitectura MoE de 8.467.856.832 parametros totales y aproximadamente 1.000 millones de parametros activos por token (de ahi el sufijo A1B), disenado por LiquidAI para generacion de texto conversacional. Esta variante concreta resuelve un problema de despliegue: llevar la inferencia de un MoE de 8B a un dispositivo movil aprovechando la NPU del Tensor G6, manteniendo la atencion, la cache KV, las normas, la convolucion corta y el router en CPU.

Es relevante por su caracter pionero en inferencia on-device con aceleracion NPU sobre hardware de Google, con resultados medidos en un Pixel 11 Pro XL (259,8 t/s en prefill y 17,35 t/s en generacion segun `llama-bench`). Su uso esta restringido al backend NPU: al estar los expertos rotados, llama.cpp estandar en CPU produce salidas incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base LFM2.5 de LiquidAI) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | aproximadamente 1.000 millones (sufijo A1B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base se evalua con 4.136 tokens en la prueba needle-in-a-haystack) |
| Tipos de cuantizacion | Expertos MoE en int4 por canal (Q4_0, rotacion de Hadamard + GPTQ); resto de matrices y embedding en BF16, cuantizados a int8 por canal en carga por el runtime |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (LiquidAI), con umbral de uso comercial; las plantillas de kernel NPU no estan cubiertas por la licencia MIT del runtime |
| Formato de pesos | GGUF (5,8 GB) + directorio `Tensor_G6_kernels/` (5,7 MB) con plantillas de programas NPU |
| Vocabulario | 128.000 tokens (cabecera ejecutada en NPU) |
| Backend requerido | llama.cpp con `ggml-g6npu` (`-DGGML_G6NPU=ON`) |
| Hardware objetivo | NPU del Google Tensor G6 (Pixel 11) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B es un transformer con mezcla de expertos (MoE) de LiquidAI, con 8.467.856.832 parametros totales y aproximadamente 1.000 millones activos por token. La arquitectura combina capas densas, capas de expertos MoE y componentes auxiliares como normas, una convolucion corta y un router, ademas de una cabeza de vocabulario de 128.000 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este empaquetado es el desglose de computo entre NPU y CPU: el backend `ggml-g6npu` ejecuta en la NPU todas las multiplicaciones de matrices de pesos (expertos MoE, capas densas y la cabeza de vocabulario de 128k), mientras que la atencion, la cache KV, las normas, la convolucion corta y el router permanecen en CPU. Los expertos se recuantizaron a int4 por canal con rotacion de Hadamard y GPTQ, y se almacenan rotados; el resto de pesos se mantiene en BF16 desde los safetensors originales y el runtime los cuantiza a int8 por canal al cargar. Las plantillas de programas NPU se compilaron con el Tensor SDK de Google e incluyen `exprot_m16_loop`, un programa de expertos con un bucle DIVE que permite ejecutar los 4 expertos de un token en una sola llamada a la NPU (reduciendo de 88 a 22 llamadas por token).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno heredados del modelo base LFM2.5.
- Ejecucion de todas las matmuls de pesos en la NPU del Tensor G6, incluidos expertos MoE, capas densas y cabeza de vocabulario.
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat en `llama-server`.
- Inferencia on-device en un dispositivo movil (Pixel 11) sin conexion a servidores externos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo thinking: no disponibles en la informacion proporcionada para esta variante.

## Casos de uso

- Asistente conversacional on-device: el modelo puede ejecutarse en un Pixel 11 con `llama-server` y atender conversaciones multi-turno sin salir del dispositivo, aprovechando la NPU para las matmuls y la CPU para atencion y cache KV.
- Procesamiento de documentos largos en movil: con la prueba needle-in-a-haystack de 4.136 tokens como referencia (211,5 t/s de prefill en NPU), es adecuado para resumir o consultar documentos extensos localmente sin enviar datos a la nube.
- Aplicaciones con requisitos de privacidad: al ejecutarse integramente en el dispositivo, permite tratar datos sensibles (notas, correo, historial) sin transmision externa.
- Prototipado de inferencia en el borde: util para investigadores que quieran medir el rendimiento de un MoE de 8B sobre la NPU del Tensor G6 y comparar con la ejecucion en CPU (83,8 t/s de prefill y 0,6 t/s de generacion en la misma prueba).
- Generacion de texto en segundo plano: con 17,35 t/s en decodificacion (`llama-bench`), es viable para tareas de redaccion asistida o autocompletado en aplicaciones Android.
- Evaluacion de backends NPU: sirve como banco de pruebas para el runtime `Tensor-G6-NPU-Runtime` y para validar la correccion de la recuantizacion con rotacion de Hadamard frente a la salida del modelo original.

## Benchmarks y rendimiento

Resultados medidos en un Pixel 11 Pro XL segun la model card (detalles en `docs/RESULTS.md` del repositorio del runtime):

| Prueba | NPU (Tensor G6) | CPU estandar (llama.cpp) |
|---|---|---|
| `llama-bench` pp512 | 259,8 t/s | no disponible |
| `llama-bench` tg32 | 17,35 t/s | no disponible |
| Needle-in-a-haystack 4.136 tokens, prefill | 211,5 t/s | 83,8 t/s |
| Needle-in-a-haystack 4.136 tokens, generacion | 13,7 t/s | 0,6 t/s |

Mejora del programa de expertos con bucle (`exprot_m16_loop`, 2026-12-08): reduce de 88 a 22 llamadas a la NPU por token, con una disminucion del tiempo de MoE del 13 al 16 % en decodificacion y del 13 al 36 % en prefill, manteniendo texto greedy identico a la ejecucion con una llamada por experto. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU del Google Tensor G6 (Pixel 11); el modelo no esta pensado para otros aceleradores.
- Almacenamiento: 5,8 GB para el GGUF mas 5,7 MB de plantillas de kernel.
- Memoria: no se especifica el consumo de RAM; el runtime cuantiza a int8 por canal los pesos no expertos al cargar.
- GPU: no aplica; el diseno usa NPU para matmuls y CPU para atencion, cache KV, normas, convolucion corta y router.
- Acceso al dispositivo: requiere root o un uid de aplicacion en la lista de permitidos de EdgeTPU (sin root en tiempo de ejecucion).
- Despliegue: llama.cpp compilado con `-DGGML_G6NPU=ON` mediante `llama/wire_g6npu.sh`, ejecutado con `llama-server` y variables de entorno `G6NPU_EXPERTS=rot`, `G6NPU_KERNELS`, `G6_MPS=6`, `G6_WL_TPU=6`, `G6_WL_MEM=6`, `LLAMA_MMAP_NO_PREFETCH=1`.
- No es compatible con vLLM, TGI, Ollama ni llama.cpp estandar en CPU: los expertos estan rotados y la salida seria incorrecta.
- Throughput medido: 259,8 t/s en prefill y 17,35 t/s en generacion (Pixel 11 Pro XL, `llama-bench`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G6 (esta ficha) | 8,47B totales, ~1B activos | no disponible | LFM Open License v1.0 | GGUF + kernel NPU, Tensor G6 |
| LiquidAI/LFM2.5-8B-A1B | 8,47B totales, ~1B activos | no disponible | LFM Open License v1.0 | safetensors, GPU/CPU |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8,47B totales, ~1B activos | no disponible | LFM Open License v1.0 | GGUF, CPU llama.cpp |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de calidad ni de modelos alternativos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El GGUF es exclusivo del backend NPU: con llama.cpp estandar en CPU produce salidas incorrectas porque los expertos estan rotados. Para CPU debe usarse `LiquidAI/LFM2.5-8B-A1B-GGUF`.
- Requiere hardware concreto (NPU del Tensor G6) y acceso privilegiado (root o uid en la lista de permitidos de EdgeTPU).
- Las plantillas de kernel NPU se compilaron con el Tensor SDK de Google y no estan cubiertas por la licencia MIT del runtime.
- La licencia LFM Open License v1.0 incluye un umbral de uso comercial que debe revisarse antes de desplegar en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de calidad para esta variante.
- Idiomas soportados no documentados en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un empaquetado de terceros, no oficial de LiquidAI.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial para CPU: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Runtime NPU: https://github.com/xThr45hx-npu/Tensor-G6-NPU-Runtime
