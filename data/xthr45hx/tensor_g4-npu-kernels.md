# xThr45hx/Tensor_G4-NPU-kernels

## Resumen

Tensor_G4-NPU-kernels es un repositorio de programas NPU compilados por xThr45hx para ejecutar el modelo LFM2.5-8B-A1B sobre la NPU del Google Tensor G4, el SoC presente en los Pixel 9. No contiene pesos de modelo: incluye los kernels compilados (matmul int4, expertos MoE completos, atención con caché K/V en fp16 y la cabeza de vocabulario) que el backend `ggml-g4npu` de llama.cpp carga en tiempo de ejecución, empaquetando los pesos reales desde un GGUF.

El objetivo es habilitar inferencia on-device en un smartphone con aceleración NPU, algo poco habitual en el ecosistema llama.cpp. El conjunto recomendado, `g4npu_kernels16/` (49 MB), procesa 16 filas por llamada tanto en decodificación como en prompt e incluye programas de atención NPU; el conjunto anterior `g4npu_kernels/` (140 MB) es de una fila y solo cubre decodificación.

El repositorio es de nicho (18 descargas, 0 likes) y está verificado únicamente en un Pixel 9 Pro XL el 2026-12-21. Su relevancia radica en demostrar un pipeline funcional de llama.cpp con backend NPU propietario para un modelo MoE cuantizado a int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels NPU compilados para Google Tensor G4; modelo destino LFM2.5-8B-A1B (MoE) |
| Parametros totales | No disponible en este repositorio (corresponde al modelo LFM2.5-8B-A1B) |
| Parametros activos | No disponible en este repositorio (el nombre del modelo sugiere A1B, no confirmado aquí) |
| Longitud de contexto | Hasta 128.000 tokens (configuración de ejemplo con `-c 128000`; programas de atención para 1.024, 4.096 y 16.384 posiciones cacheadas) |
| Tipos de cuantizacion | int4 para matmul (escalas por fila y rotación Hadamard aplicadas en host); pesos bf16 en programas `f32_*`; caché K/V q8_0 requerida para atención NPU |
| Idiomas soportados | No disponible |
| Licencia | tensor-g4-npu-programs (licencia `other`, enlace en NOTICE del repositorio) |
| Formato de pesos | Programas `.dgc0` compilados (no contienen pesos); el modelo se carga desde GGUF |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado, sino artefactos de compilación. Los programas se generaron con el SDK de Tensor de Google a partir de grafos escritos para el proyecto y se compilaron con pesos placeholder aleatorios; el backend `ggml-g4npu` inyecta los pesos reales desde el GGUF al cargar. Las formas están especializadas para LFM2.5-8B-A1B.

Los componentes incluyen kernels `i4_<N>x<K>[_m16].dgc0` de matmul int4 (N salidas x K entradas, con escala por tensor igual a 1 y escalas por fila más rotación Hadamard aplicadas en el host), `f32_<N>x<K>.dgc0` con pesos bf16, `i4_8000x2048` como una de las 16 porciones de la cabeza de vocabulario de 128.000 tokens, `fx_expert[_m16].dgc0` que ejecuta un experto MoE completo en una llamada (gate y up, SwiGLU, Hadamard, down), y programas `af_B*.dgc0` y `af16_T16_B*.dgc0` de atención para uno y 16 tokens respectivamente sobre 1.024, 4.096 o 16.384 posiciones cacheadas con K/V en fp16. Los ficheros `*.lay` describen la ubicación de cada peso en el bloque de parámetros, medidos en la NPU, y `lfm2moe_d1.bin` contiene el vector de signos de la rotación de expertos. No hay datos de entrenamiento porque no es un modelo entrenado.

## Capacidades

- Ejecución de inferencia de texto de LFM2.5-8B-A1B sobre la NPU del Tensor G4 mediante llama.cpp.
- Decodificación y procesamiento de prompt acelerados por NPU (16 filas por llamada en el conjunto `g4npu_kernels16`).
- Atención en NPU con caché K/V cuantizada a q8_0, para hasta 16.384 posiciones cacheadas en los programas incluidos.
- Ejecución de expertos MoE completos en una sola llamada NPU, con fusión de gate/up, SwiGLU, Hadamard y down.
- Cabeza de vocabulario de 128.000 tokens dividida en 16 porciones ejecutables en NPU.
- Integración con `llama-server` y plantillas Jinja (`--jinja`).
- No incluye capacidades de visión, audio ni tool calling propias; dependen del modelo LFM2.5-8B-A1B y del backend.

## Casos de uso

- Inferencia local en smartphone: ejecutar un modelo MoE de 8B en un Pixel 9 sin conexión, aprovechando la NPU para reducir consumo y latencia frente a CPU/GPU.
- Asistentes personales on-device: servir un chat con contexto largo (hasta 128.000 tokens configurados) mediante `llama-server` en el propio dispositivo, manteniendo los datos en local.
- Investigación en backends NPU para llama.cpp: usar los kernels y el backend `ggml-g4npu` como referencia para portar otros modelos MoE a Tensor G4.
- Prototipado de aplicaciones móviles con LLM: integrar el endpoint HTTP de `llama-server` en apps Android con root para pruebas de concepto.
- Evaluación de cuantización int4 con rotación Hadamard: los kernels aplican escalas por fila y rotación en host, útil para estudiar el impacto de la cuantización en calidad y velocidad.
- Benchmarking de decodificación y prompt en NPU: el autor reporta 12,2-12,5 tok/s de decodificación y 105,7-113,4 tok/s de prompt con el GGUF `g4npu-stock`, útil como línea base reproducible.
- Desarrollo de kernels de atención con caché K/V fp16/q8_0: los programas `af_*` sirven de ejemplo para atención acelerada en NPU con ventanas de 1.024 a 16.384 posiciones.

## Benchmarks y rendimiento

El autor publica una prueba cualitativa con tres prompts de chat (un dato factual, un cálculo de hora y una función en C) ejecutada el 2026-12-21 en un Pixel 9 Pro XL:

| GGUF | Decodificación | Prompt | Respuestas correctas |
|---|---|---|---|
| `g4npu-stock` (recomendado) | 12,2-12,5 tok/s | 105,7-113,4 tok/s | 3 de 3 |
| `g4npu-thinkswitch3` | 12,4-12,5 tok/s | 113,5-125,7 tok/s | 1 de 3 |

El propio autor indica que es una comprobación pequeña y no un benchmark. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Google Tensor G4 (Pixel 9). Los programas no funcionan en Tensor G6; existe un repositorio separado `Tensor_G6-NPU-kernels`.
- Dispositivo verificado: Pixel 9 Pro XL, con root y acceso a la NPU.
- Almacenamiento: 49 MB para `g4npu_kernels16/` (recomendado) o 140 MB para `g4npu_kernels/`; el GGUF del modelo se descarga aparte (repositorio `LFM2.5-8B-A1B-Tensor_G4`, ficheros `g4npu-stock-00001-of-00005.gguf` y siguientes).
- No aplica a GPU de escritorio (A100, H100, RTX 4090): el backend es específico de la NPU del Tensor G4.
- Despliegue: llama.cpp compilado con el backend `ggml-g4npu` (`g4/backends/ggml/wire_g4npu.sh`), ejecutando `llama-server` con `--no-repack`, `-ctk q8_0 -ctv q8_0`, `-fa on`, `-t 1 -tb 4 --poll 0 --jinja` y variables `G4NPU_KERNELS`, `G4NPU_EXPERTS=rot`, `G4_WL_TPU=6`, `G4_WL_MEM=6`.
- Throughput reportado: 12,2-12,5 tok/s en decodificación y 105,7-113,4 tok/s en prompt con `g4npu-stock`.
- No se dispone de datos de VRAM ni de latencia por token más allá de las cifras anteriores.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada alternativas comparables de kernels NPU para Tensor G4. El único elemento relacionado mencionado es `Tensor_G6-NPU-kernels` del mismo autor, dirigido a otro SoC (Tensor G6) y no compatible con Tensor G4.

## Limitaciones y advertencias

- No contiene pesos de modelo: requiere descargar por separado el GGUF de `LFM2.5-8B-A1B-Tensor_G4`.
- Los programas están compilados con pesos placeholder; las formas son específicas de LFM2.5-8B-A1B y no sirven para otros modelos.
- Solo probado en Pixel 9 Pro XL; no hay verificación en otros dispositivos con Tensor G4.
- Requiere root en el dispositivo y compilación manual de llama.cpp con el backend.
- `--no-repack` es obligatorio y la atención NPU exige caché K/V en q8_0.
- El context shift debe permanecer desactivado porque no se replica en la copia K/V de la NPU.
- El conjunto `g4npu_kernels/` (1 fila, 140 MB) no se volvió a ejecutar el 2026-12-21 y no incluye programas de atención.
- La licencia `tensor-g4-npu-programs` es de tipo `other`; las condiciones de uso comercial deben consultarse en el NOTICE enlazado.
- El SDK de Tensor de Google no se redistribuye.
- No hay información sobre sesgos, alucinación o idiomas soportados en este repositorio; dependen del modelo subyacente.
- El autor advierte que la prueba de tres prompts no constituye un benchmark.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels
- Modelo asociado (GGUF): https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G4
- Código del backend y runtime: https://github.com/xThr45hx-npu/pixel-tensor-npu
- Licencia (NOTICE): https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
- Kernels para Tensor G6: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
