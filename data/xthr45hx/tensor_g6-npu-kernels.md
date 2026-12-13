# xThr45hx/Tensor_G6-NPU-kernels

## Resumen

Tensor_G6-NPU-kernels es un repositorio de programas NPU (kernels) para el acelerador Google Tensor G6 del Pixel 11, publicado por el usuario xThr45hx bajo el paraguas del proyecto pixel-tensor-npu. No contiene pesos de modelo: es un conjunto de kernels y tablas de empaquetado de pesos que permiten al backend GGML_G6NPU de llama.cpp ejecutar las matmuls de cualquier modelo GGUF directamente sobre la NPU, sin un paso de compilación específico por modelo. Cada peso se empaqueta desde el GGUF a tiles int4 en tiempo de carga y se cachea en disco.

El objetivo es acelerar la inferencia on-device en el Pixel 11 aprovechando el EdgeTPU en lugar de la CPU. El repositorio incluye programas de tiles int4 FMA para dimensiones 1024x2048 y 1024x3072, variantes con command list que encadenan operaciones de glue (RMSNorm, SwiGLU, rotación Hadamard) en el core de control RISC-V de la NPU, y programas de atención para head dim 64 y 128 con K en int8 y V en uint4.

La relevancia actual está en que demuestra una vía práctica para inferencia de LLMs en dispositivos móviles con aceleración NPU real y sin recompilación por modelo, con ganancias medidas de hasta un 44 % en generación sobre Llama-3.2-3B y de hasta un 48 % sobre Llama-3.2-1B frente a la ruta sin encadenar, y con mejoras sustanciales en prompt processing frente a llama.cpp en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels NPU para Google Tensor G6 (EdgeTPU); tiles int4 FMA, programas de atención y command lists sobre core de control RISC-V |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como modelo; atención soportada en segmentos de hasta 4096 celdas (head dim 128) y 1024-16384 celdas (head dim 64) |
| Tipos de cuantizacion | int4 para pesos (empaquetado desde cualquier tipo que llama.cpp pueda dequantizar; Q8_0 y F16 dan el mejor int4); K de atención en int8, V en uint4 |
| Idiomas soportados | no disponible |
| Licencia | tensor-g6-npu-programs (other) |
| Formato de pesos | GGUF (entrada); tablas .g6i4 para el layout de tiles; no incluye pesos |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de programas de bajo nivel para la NPU del Tensor G6. Los tiles int4 FMA implementan y = FC(x, w) + acc con w de 1024x2048 o 1024x3072 en int4 con escalas por fila, procesando 8 tokens por llamada en decodificación y 64 en prefill. Un bucle de 212 bytes en el código de control DIVE recorre toda la rejilla Q x P de una matmul en una sola llamada NPU y acumula las rebanadas K. La variante con command list (t4cmd_*, t4cmd2_*) permite encadenar varias rejillas de tiles y operaciones de glue escritas en C que corren en el core de control RISC-V (con float de precisión simple y vectores de 512 bits): RMSNorm por gamma, SwiGLU y la rotación Hadamard que esperan los tiles int4.

El encadenado agrupa por capa las operaciones o, gate|up, down y q|k|v de la capa siguiente en un único buffer, de modo que durante la generación se ejecuta o + residual, RMSNorm, gate|up, SwiGLU, down + residual, RMSNorm y q|k|v como una sola llamada NPU por capa. Los programas de atención cubren head dim 64 (8 lanes KV x 4 filas Q, 1024-16384 celdas) y head dim 128 (1024-4096 celdas, con contextos mayores segmentados y fusionados en CPU), con variantes L1_B1024 y L1_B2048 para atención de un token por debajo del segmento de 4096 celdas y layouts de 8 cabezas KV. No hay datos de entrenamiento ni de dataset porque no es un modelo.

## Capacidades

- Ejecución de matmuls de pesos en int4 sobre la NPU para cualquier modelo GGUF que llama.cpp pueda dequantizar, sin compilación por modelo.
- Empaquetado y caché en disco de los tiles int4 en tiempo de carga (primer arranque de un modelo 3B en torno a 20 s, posteriores en torno a 3 s).
- Encadenado de operaciones de glue (RMSNorm, SwiGLU, rotación Hadamard) en el core de control de la NPU, con una llamada NPU por capa en generación.
- Atención sobre NPU a partir de 1024 tokens cacheados, con soporte de layouts de cabezas KV de 8 y hasta 4 x (8/kv) cabezas Q por cabeza KV (probados 8/32 en LFM2.5 y 8/24 en Llama-3.2-3B).
- Soporte de decodificación (8 tokens por llamada) y prefill (64 tokens por llamada).
- Compatibilidad con llama-server y el backend GGML_G6NPU de llama.cpp.
- No incluye capacidades de generación propias: hereda las del modelo GGUF que se cargue.

## Casos de uso

- Inferencia de LLM en el Pixel 11 sin conexión: cargar un GGUF (por ejemplo Llama-3.2-1B o 3B) y ejecutarlo con llama-server sobre la NPU para asistentes locales con latencias de 10-32 t/s en generación y 212-229 t/s en prompt.
- Prototipado de modelos pequeños en móvil: probar distintos GGUF y cuantizaciones (Q8_0, F16) sin recompilar kernels, gracias al empaquetado int4 en tiempo de carga y a la caché en disco.
- Investigación en aceleración NPU: usar los programas de tiles y de atención como base para estudiar el rendimiento del EdgeTPU en matmuls int4 y atención, con métricas de llamadas NPU y consumo.
- Evaluación de encadenado de operadores: comparar rutas con y sin command list (G6NPU_CHAIN=0) para medir el impacto del glue en el core de control sobre la generación.
- Desarrollo de backends GGML: integrar o extender el backend GGML_G6NPU en llama.cpp usando manifest.txt y las tablas .g6i4 como referencia de layout.
- Benchmarking de dispositivos: reproducir las mediciones de t/s y de llamadas NPU por token para caracterizar el Tensor G6 en escenarios de batería y de carga.

## Benchmarks y rendimiento

| Escenario | NPU encadenado | CPU Q4_0 |
|---|---|---|
| Prompt (822 tokens), t/s | 212-229 | 96-100 |
| Generación, tokens 1-128, t/s | 12,6-13,3 | 12,1-12,5 |
| Generación, tokens 1.409-1.536, t/s | 8,1-11,6 | 5,2-5,4 |

Otras mediciones reportadas en la model card (Pixel 11 Pro XL):

| Modelo y prueba | Sin encadenar | Encadenado |
|---|---|---|
| Llama-3.2-3B, 822 prompt + 256 generados, t/s | 7,07 / 7,09 | 10,18 / 10,22 (+44 %) |
| Llama-3.2-1B Q8_0, 822 prompt + 1.024 generados, t/s | 21,57 / 22,10 | 27,48 / 32,04 |
| Llamadas NPU por ejecución (1B) | 83.817 | 34.713 |

El texto generado con encadenado es byte-idéntico al no encadenado con los mismos tiles de 3072 y 2048 de ancho. Las operaciones de glue en el core de control coinciden con la CPU a cos 1.0000000 (RMSNorm + rotación en torno a 0,014 ms; SwiGLU + rotación de 8192 valores en torno a 0,064 ms). No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Dispositivo: Google Pixel 11 con Tensor G6 y acceso a la NPU (root o uid de app en la allowlist de EdgeTPU).
- VRAM: no aplica; la memoria es la del dispositivo. El consumo medido con un worker OpenMP inactivo es de en torno a 2 W adicionales si no se usa -t 1.
- GPU recomendadas: no aplica; el acelerador es la NPU del Tensor G6.
- Cabe en GPU consumer: no aplica; el objetivo es on-device en el Pixel 11.
- Despliegue: llama.cpp con el backend GGML_G6NPU y llama-server; variables G6NPU_KERNELS, G6NPU_ATTN, G6NPU_CHAIN, G6NPU_PACK_CACHE, G6NPU_ATTN_MIN, G6NPU_UCLAMP_MIN.
- Ajustes recomendados: -t 1 para generación, -tb 4 para el prompt, -fa on, --no-repack; suelo de frecuencia uclamp.min 850 en el hilo de decodificación (mejora de 10,0-10,4 t/s a 7,7-8,4 t/s sin él en Llama-3.2-3B -t 1).
- Latencia y throughput: los indicados en la tabla de benchmarks; el primer empaquetado de un modelo 3B tarda en torno a 20 s y los posteriores en torno a 3 s.

## Comparativa con modelos similares

| Alternativa | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tensor_G6-NPU-kernels (este repo) | Kernels NPU para Tensor G6 | Segmentos de atención de hasta 4096 celdas (head dim 128) | 10,2 t/s gen (3B), 212-229 t/s prompt | tensor-g6-npu-programs | Hugging Face, 58 descargas |
| llama.cpp en CPU (Q4_0) | Backend CPU | Limitado por el modelo GGUF | 12,1-12,5 t/s gen (primeros tokens), 96-100 t/s prompt | MIT (llama.cpp) | Amplia |
| Backend GGML_G6NPU sin encadenar | Kernels NPU sin command list | Igual que este repo | 7,07 t/s gen (3B), hasta 48 % menos en 1B | tensor-g6-npu-programs | Incluido en el proyecto |

No se dispone de datos de otros backends NPU comparables en la información proporcionada.

## Limitaciones y advertencias

- No contiene pesos de modelo: es infraestructura; el rendimiento depende del GGUF cargado.
- Requiere acceso root o pertenecer a la allowlist de EdgeTPU; no es desplegable en cualquier app sin permisos.
- La atención en NPU solo se activa a partir de 1024 tokens cacheados (G6NPU_ATTN_MIN) y los contextos largos en head dim 128 se segmentan en bloques de 4096 celdas fusionados en CPU.
- El encadenado está pensado para modelos de ancho 3072 (t4cmd_*) y 2048 (t4cmd2_*); otros anchos no se benefician de la ruta encadenada.
- Con más de un hilo en generación, un worker OpenMP inactivo consume en torno a 2 W y calienta el dispositivo; se recomienda -t 1.
- Sin el suelo de frecuencia uclamp.min, los cores medios caen a en torno a 0,5 GHz durante las esperas de NPU y baja el throughput.
- Licencia "other" (tensor-g6-npu-programs): es necesario revisar el NOTICE del repositorio antes de uso comercial o redistribución.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje.
- No se han publicado benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
- Repositorio del proyecto: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Licencia (NOTICE): https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
