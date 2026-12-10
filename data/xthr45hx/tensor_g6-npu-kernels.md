# xThr45hx/Tensor_G6-NPU-kernels

## Resumen

Tensor_G6-NPU-kernels es un repositorio de programas compilados para la NPU del Google Tensor G6 (presente en el Pixel 11), desarrollado por el usuario xThr45hx. No contiene pesos de modelo: es un conjunto de kernels de matmul int4 y de atención pensados para que el backend `GGML_G6NPU` de llama.cpp pueda ejecutar las multiplicaciones de pesos de cualquier modelo GGUF directamente sobre la NPU del dispositivo, sin necesidad de compilar un grafo específico por modelo.

El problema que resuelve es concreto: en lugar de recompilar la red para cada arquitectura, cada peso se empaqueta desde el GGUF a tiles int4 en tiempo de carga (y se cachea en disco), de modo que los kernels son agnósticos al modelo. Incluye tiles de 1024x2048 y 1024x3072 con escalas por fila, y programas de atención para head dim 64 y 128.

Es relevante para quienes trabajan en inferencia on-device en Android de gama alta: mide sobre un Pixel 11 Pro XL con Llama-3.2-3B-Instruct y muestra mejoras de throughput en prompt (149 frente a 75 t/s) y en generación sostenida frente a la CPU con Q4_0, aunque la NPU pierde en los primeros 128 tokens. El repositorio ocupa 0.0 GB y no incluye pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels NPU compilados (int4 FMA tiles y atención) para Google Tensor G6 (`santafe_a0`); no es un modelo de lenguaje |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como modelo; los programas de atención cubren 1024–16384 celdas (head dim 64) y 1024–4096 celdas (head dim 128, con segmentación de 4096 en CPU) |
| Tipos de cuantizacion | int4 para pesos (tiles con escalas por fila); atención con K en int8 y V en uint4; acepta cualquier GGUF que llama.cpp pueda dequantizar, con Q8_0/F16 como entrada óptima |
| Idiomas soportados | no disponible |
| Licencia | tensor-g6-npu-programs (other) |
| Formato de pesos | no aplica (no incluye pesos); los programas usan ficheros `.g6i4` como tablas de layout y un `manifest.txt` |

## Arquitectura y entrenamiento

El repositorio contiene programas NPU compilados con el Tensor SDK de Google a partir de grafos escritos para este proyecto: tiles de capa fully-connected int4 (FMA `y = FC(x, w) + acc`, con `w` de 1024x2048 o 1024x3072 int4 y escalas por fila) y chunks de atención. Los tiles llevan un bucle de 212 bytes en su código de control DIVE que recorre toda la rejilla Q x P de un matmul en una sola llamada a la NPU y permite a la NPU acumular las rebanadas de K. Los ficheros `.g6i4` son tablas de layout de pesos que usa el empaquetador en C.

No hay entrenamiento ni ajuste: es infraestructura de ejecución. El empaquetado de pesos desde GGUF a tiles int4 se hace en tiempo de carga y se cachea en `$HOME/.cache/g6npu` (primer carga de un modelo 3B en torno a 20 s, posteriores en torno a 3 s). La atención se ejecuta en la NPU a partir de 2048 tokens en caché (`G6NPU_ATTN_MIN`), con layouts kv de `kv | 8` y hasta 4 x (8 / kv) cabezas de query por cabeza kv (probados 8/32 con LFM2.5 y 8/24 con Llama-3.2-3B). La validación numérica reportada es cos 0.9999999 para los tiles frente a los mismos pesos int4 en float64, y cos >= 0.999995 para atención head dim 128 frente a float64.

## Capacidades

- Ejecución de matmuls de pesos GGUF en la NPU del Tensor G6 sin compilación por modelo.
- Tiles de decodificación (8 tokens por llamada) y de prefill (64 tokens por llamada).
- Dos formas de tile (1024x2048 y 1024x3072), elegidas por peso según el tiempo estimado en NPU.
- Programas de atención para head dim 64 y 128, con soporte de contextos largos mediante segmentos de 4096 celdas unidos en CPU.
- Compatibilidad con cualquier tipo de peso que llama.cpp pueda dequantizar (Q8_0/F16 dan el mejor int4).
- Caché en disco de tiles empaquetados, con control mediante `G6NPU_PACK_CACHE`.
- No incluye capacidades de generación, tool calling, agentes ni multilingüismo por sí mismo: depende del modelo GGUF que se cargue.

## Casos de uso

- Inferencia local en Pixel 11: cargar un GGUF de 3B con el backend `GGML_G6NPU` para ejecutar matmuls en NPU y reducir carga de CPU (40 % de CPU ocupada frente a 68 % con CPU pura en la medición reportada).
- Asistentes on-device con contexto largo: con atención en NPU a partir de 2048 tokens, un prompt tipo needle de ~5k tokens pasa de 25.8 a 69.7 t/s de prompt y de 2.9 a 5.6 t/s de generación frente a atención en CPU.
- Prototipado de backends NPU: sirve como referencia para integrar kernels int4 genéricos en llama.cpp sin recompilar por arquitectura.
- Evaluación de rendimiento térmico: el uso de `OMP_WAIT_POLICY=passive` evita que los hilos CPU inactivos consuman ciclos durante las llamadas a NPU y calienten el terminal.
- Despliegue de modelos pequeños en producción móvil: Llama-3.2-3B-Instruct en Q8_0 con generación media de 8.1 t/s y ejecución completa de 199 s frente a 307 s en CPU Q4_0.
- Investigación de cuantización int4 en hardware: comparación directa de tiles int4 con escalas por fila frente a referencia float64 (cos 0.9999999).

## Benchmarks y rendimiento

Mediciones del autor en Pixel 11 Pro XL con Llama-3.2-3B-Instruct (GGUF Q8_0 de entrada) frente a llama.cpp CPU Q4_0, una ejecución continua de prompt needle de 822 tokens más 1536 tokens generados:

| Metrica | NPU | CPU Q4_0 |
|---|---|---|
| Prompt | 149 t/s | 75 t/s |
| Generacion, tokens 1–128 | 10.8 t/s | 12.4 t/s |
| Generacion, tokens 129–1536 | 6.5–8.7 t/s | 4.3–6.6 t/s |
| Generacion, media | 8.1 t/s | 5.3 t/s |
| Ejecucion completa | 199 s | 307 s |
| CPU ocupada (media) | 40 % | 68 % |

Ráfagas en frío de 64 tokens: CPU Q4_0 18.0 t/s, NPU 12.5–13.2 t/s; prompt 184 frente a 97 t/s. Needle de ~5k tokens con atención en NPU frente a CPU: prompt 69.7 frente a 25.8 t/s, generación 5.6 frente a 2.9 t/s. Todas las needles respondidas correctamente.

## Requisitos de hardware

- Hardware objetivo: Google Tensor G6 (Pixel 11); probado únicamente en Pixel 11 Pro XL.
- No requiere VRAM de GPU de escritorio: la ejecución es en la NPU del SoC móvil.
- Acceso al dispositivo: root o un uid de aplicación en la allowlist de EdgeTPU.
- Compilación: llama.cpp con el backend `backends/ggml` (`GGML_G6NPU`) del repositorio de GitHub.
- Variables de entorno relevantes: `G6NPU_KERNELS`, `G6NPU_ATTN`, `G6NPU_ATTN_MIN`, `G6NPU_PACK_CACHE`, `OMP_WAIT_POLICY=passive`.
- Latencia: en torno a 0.3 ms fijos por llamada a NPU; 113 llamadas por token con Llama-3.2-3B, lo que limita la velocidad de generación.
- No aplica a GPU de escritorio (A100, H100, RTX 4090) ni a despliegues vLLM, TGI u Ollama.

## Comparativa con modelos similares

| Alternativa | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor_G6-NPU-kernels | Kernels NPU int4 para Tensor G6 | Atención hasta 16384 celdas (head dim 64) | 8.1 t/s media con Llama-3.2-3B en Pixel 11 Pro XL | tensor-g6-npu-programs | Hugging Face, 0 descargas |
| llama.cpp CPU (Q4_0) | Backend CPU genérico | Limitado por RAM del dispositivo | 5.3 t/s media en la misma prueba | MIT | Amplia |
| LFM2.5-8B-A1B-Tensor_G6 | Programas NPU específicos por forma para LFM2.5-8B-A1B | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- No contiene pesos de modelo: es infraestructura de ejecución y no un modelo utilizable por sí mismo.
- Solo probado en Pixel 11 Pro XL; no hay validación en otros dispositivos con Tensor G6.
- Requiere root o pertenencia a la allowlist de EdgeTPU, lo que restringe el despliegue en aplicaciones de usuario final.
- La licencia `tensor-g6-npu-programs` es de tipo "other"; debe revisarse el NOTICE antes de cualquier uso comercial.
- El Tensor SDK de Google no se redistribuye y es necesario para recompilar los programas.
- La velocidad de generación está acotada por el coste fijo de ~0.3 ms por llamada a NPU y por el número de llamadas por token.
- En los primeros 128 tokens generados la NPU es más lenta que la CPU (10.8 frente a 12.4 t/s) y en ráfagas en frío también (12.5–13.2 frente a 18.0 t/s).
- Los contextos largos con head dim 128 se segmentan en bloques de 4096 celdas y se unen en CPU, con la penalización correspondiente.
- Sin datos de sesgos, alucinación o cobertura idiomática propios, ya que dependen del modelo GGUF cargado.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario no demostrados.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
- Repositorio GitHub del backend: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Licencia (NOTICE): https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
- Programas específicos para LFM2.5-8B-A1B: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
