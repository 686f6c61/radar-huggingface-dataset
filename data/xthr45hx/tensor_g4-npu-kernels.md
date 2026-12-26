# xThr45hx/Tensor_G4-NPU-kernels

## Resumen

Tensor_G4-NPU-kernels es un repositorio de programas compilados para la NPU del Google Tensor G4 (presente en Pixel 9) que el backend `ggml-g4npu` de llama.cpp carga para ejecutar en el acelerador el modelo LFM2.5-8B-A1B-Tensor_G4, un modelo de lenguaje MoE con pesos cuantizados en int4. No contiene pesos de modelo: los programas se compilaron con pesos aleatorios de relleno y el backend inyecta los pesos reales desde el GGUF en tiempo de carga, con formas especificas para LFM2.5-8B-A1B. El repositorio ocupa 0,2 GB e incluye conjuntos de kernels para matmul int4 y bf16, atencion sobre cache K/V, expertos MoE completos y la cabeza de vocabulario de 128.000 tokens.

El interes reside en que permite ejecutar un modelo de 8.000 millones de parametros totales con unos 1.000 millones activos (patron MoE) en un telefono Android con root, fuera de la GPU, usando la NPU del Tensor G4. Segun el autor, el conjunto `g4npu_kernels16` alcanza 12,2-12,5 tok/s de decodificacion y 105,7-113,4 tok/s de procesamiento de prompt en un Pixel 9 Pro XL, medido el 21 de diciembre de 2026 con tres prompts de chat. Es un proyecto comunitario de un solo autor, no oficial de Google, y con soporte limitado a un dispositivo concreto.

La relevancia practica es acotada pero clara: es una de las pocas rutas documentadas para inferencia LLM sobre la NPU del Tensor G4 con llama.cpp, con kernels especificos para MoE, atencion y vocabulario grande. Tambien incluye un directorio `no_compiler` con 23 programas pequenos de 8, 4, 2 y 1 bit generados sin compilador, y la capacidad de ejecutar matrices grandes de modelos ONNX convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de kernels NPU (no es un modelo); orientado a LFM2.5-8B-A1B, transformer MoE con atencion y SwiGLU en expertos |
| Parametros totales | No aplica al repositorio; el modelo objetivo es LFM2.5-8B-A1B (8B totales segun el nombre) |
| Parametros activos | No aplica al repositorio; ~1B activos segun el nombre del modelo objetivo |
| Longitud de contexto | Hasta 128.000 tokens en la configuracion de ejemplo (`-c 128000`); kernels de atencion para 1.024, 4.096 y 16.384 posiciones cacheadas |
| Tipos de cuantizacion | int4 (matmul con escala per-tensor 1 y escalas por fila mas rotacion Hadamard aplicadas en host), bf16 para pesos, fp16 para K/V, cache KV q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | `tensor-g4-npu-programs` (licencia `other`, enlace a NOTICE del repositorio GitHub del autor) |
| Formato de pesos | No incluye pesos; los programas son binarios `.dgc0`, `.lay` y `lfm2moe_d1.bin`; el modelo objetivo se distribuye en GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Contiene programas NPU compilados con el Tensor SDK de Google a partir de grafos escritos para este proyecto, con formas fijas adaptadas a LFM2.5-8B-A1B. El conjunto principal, `g4npu_kernels16` (49 MB), usa 16 filas por llamada tanto en decodificacion como en prompts e incluye atencion ejecutada en NPU. El conjunto anterior, `g4npu_kernels` (140 MB), es de una fila por llamada, solo decodificacion, sin programas de atencion, e incluye variantes `f32_*` con pesos bf16; no se volvio a probar el 21 de diciembre de 2026.

Los kernels cubren las piezas criticas del modelo: `i4_<N>x<K>[_m16].dgc0` para matmul int4 de N salidas por K entradas, `f32_<N>x<K>.dgc0` para matmul con pesos bf16, `i4_8000x2048` como una de las 16 porciones de la cabeza de vocabulario de 128.000 tokens, `fx_expert[_m16].dgc0` para un experto MoE completo en una llamada (gate y up, SwiGLU, Hadamard y down) y `af_B*.dgc0` / `af16_T16_B*.dgc0` para atencion de un token o de 16 tokens de prompt sobre caches de 1.024, 4.096 o 16.384 posiciones con K/V en fp16. Los ficheros `*.lay` describen la ubicacion de cada peso en el bloque de parametros del programa, medida en la NPU, y `lfm2moe_d1.bin` guarda el vector de signos de la rotacion de expertos.

El directorio `no_compiler` (7 MB) contiene 23 programas pequenos de 8, 4, 2 y 1 bit escritos sin compilador, junto con el generador y una herramienta para inyectar pesos propios. Segun el autor, `g4npu_kernels16` tambien ejecuta las matrices grandes de modelos ONNX convencionales a traves de `g4/backends` en el repositorio GitHub.

## Capacidades

- Ejecucion de inferencia de LFM2.5-8B-A1B en la NPU del Tensor G4 mediante el backend `ggml-g4npu` de llama.cpp, para decodificacion y para procesamiento de prompts (16 filas por llamada).
- Atencion ejecutada en NPU sobre caches K/V en fp16, con variantes para 1.024, 4.096 y 16.384 posiciones cacheadas y atencion de 16 tokens de prompt.
- Ejecucion de expertos MoE completos en una sola llamada, incluyendo gate, up, SwiGLU, rotacion Hadamard y down.
- Matmul int4 con escalas por fila y rotacion Hadamard aplicadas en host, y matmul con pesos bf16.
- Cabeza de vocabulario de 128.000 tokens partida en 16 porciones de 8.000 x 2.048.
- Generacion de texto via `llama-server` con plantilla `--jinja`, por lo que hereda las capacidades del modelo objetivo: chat y generacion autoregresiva.
- Ejecucion sin compilador de matrices grandes de modelos ONNX convencionales (carpeta `g4/backends`).
- No disponible: soporte de tool calling, agentes, vision, audio o modo de razonamiento; el repositorio no documenta capacidades propias mas alla de las del modelo objetivo.

## Casos de uso

- Inferencia local en Pixel 9 con root: cargar `g4npu_kernels16` y el GGUF `g4npu-stock` en `llama-server` permite servir un MoE de 8B-a~1B en el propio telefono con 12,2-12,5 tok/s de decodificacion, util para asistentes sin conexion que no quieren consumir bateria en GPU.
- Clasificacion y resumen de texto largo en dispositivo: con la opcion `-c 128000` y atencion en NPU, se pueden procesar documentos extensos (correos, notas, transcripciones) en local hasta el limite de contexto configurado, sin enviar datos a la nube.
- Prototipado de inferencia MoE sobre aceleradores moviles: los kernels `fx_expert` y `*.lay` sirven para estudiar como mapear expertos y matrices a la NPU de un SoC movil y medir latencias reales con `--poll 0` y 4 hilos de batch.
- Evaluacion comparativa de GGUF: el autor reporta una prueba de tres prompts con `g4npu-stock` (3 de 3 respuestas correctas: un dato factual, un calculo de hora y una funcion en C) frente a `g4npu-thinkswitch3` (1 de 3), util como test de humo al elegir variante de pesos.
- Ejecucion de matrices ONNX en NPU sin compilador: a traves de `g4/backends`, los programas de matmul permiten acelerar capas densas de modelos ONNX ya existentes en el Tensor G4.
- Experimentacion con cuantizacion de muy baja precision: la carpeta `no_compiler` incluye programas de 8, 4, 2 y 1 bit y una herramienta para inyectar pesos propios, adecuada para investigar precisiones sub-int4 en NPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos el 21 de diciembre de 2026 en un Pixel 9 Pro XL con `g4npu_kernels16` y tres prompts de chat a traves de `llama-server`:

| GGUF | Decodificacion (tok/s) | Prompt (tok/s) | Respuestas correctas |
|---|---|---|---|
| `g4npu-stock` (recomendado) | 12,2-12,5 | 105,7-113,4 | 3 de 3 (dato factual, calculo de hora, funcion en C) |
| `g4npu-thinkswitch3` | 12,4-12,5 | 113,5-125,7 | 1 de 3 (calculo de hora erroneo, sin codigo para la funcion en C) |

El propio autor advierte de que se trata de una comprobacion pequena y no de un benchmark; los ratios de decodificacion excluyen el primer prompt, cuya respuesta fue de muy pocos tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU Google Tensor G4 (Pixel 9); probado unicamente en un Pixel 9 Pro XL. Los programas no funcionan en Tensor G6 (existe un repositorio separado, Tensor_G6-NPU-kernels).
- Requiere dispositivo con root y Android con acceso a la NPU; el SDK de Tensor no se redistribuye.
- Almacenamiento: 0,2 GB para los kernels, 49 MB en el caso de `g4npu_kernels16`, mas el GGUF del modelo objetivo descargado aparte.
- Memoria: no disponible de forma explicita; la configuracion de ejemplo usa cache KV q8_0 (`-ctk q8_0 -ctv q8_0`) y atencion flash (`-fa on`), con variables `G4_WL_TPU=6` y `G4_WL_MEM=6`.
- Despliegue: llama.cpp compilado con el backend `g4npu` (`g4/backends/ggml/wire_g4npu.sh`) y servido con `llama-server`. Opciones obligatorias: `--no-repack`, `-t 1 -tb 4 --poll 0 --jinja`; el cambio de contexto (context shift) debe permanecer desactivado porque no se refleja en la copia de KV de la NPU.
- Rendimiento medido: 12,2-12,5 tok/s de decodificacion y 105,7-113,4 tok/s de prompt con `g4npu-stock`. No hay datos de latencia por token ni de consumo energetico.
- No cabe en GPU de consumo en el sentido habitual del termino: no usa GPU, usa la NPU del SoC. No hay estimaciones de VRAM publicadas.

## Comparativa con modelos similares

| Elemento | Tensor_G4-NPU-kernels | LFM2.5-8B-A1B-Tensor_G4 | Tensor_G6-NPU-kernels |
|---|---|---|---|
| Tipo | Kernels NPU compilados | Pesos GGUF del modelo | Kernels NPU para Tensor G6 |
| Hardware | Tensor G4 (Pixel 9) | Tensor G4 via backend g4npu | Tensor G6 |
| Tamano del repo | 0,2 GB | No disponible | No disponible |
| Licencia | tensor-g4-npu-programs | No disponible | No disponible |
| Uso | Carga en llama.cpp con `G4NPU_KERNELS` | Modelo a ejecutar | Alternativa para Pixel con Tensor G6 |

No se dispone de informacion sobre otros repositorios de kernels NPU comparables en la busqueda proporcionada, por lo que la comparativa con alternativas de terceros queda como no disponible.

## Limitaciones y advertencias

- No incluye pesos de modelo; sin el GGUF LFM2.5-8B-A1B-Tensor_G4 los kernels no generan texto.
- Las formas de los programas estan fijadas para LFM2.5-8B-A1B; no sirven para otros modelos sin recompilar o sin usar la ruta generica de ONNX.
- Solo probado en Pixel 9 Pro XL; no funciona en Tensor G6. Otras variantes de Pixel 9 no estan verificadas.
- Requiere root, compilacion propia de llama.cpp con el backend y variables de entorno especificas (`G4NPU_KERNELS`, `G4NPU_EXPERTS=rot`, `G4_WL_TPU`, `G4_WL_MEM`).
- `--no-repack` es obligatorio y la atencion en NPU exige cache KV en q8_0; el context shift debe estar desactivado porque no se sincroniza con la copia KV de la NPU.
- El conjunto `g4npu_kernels` antiguo (1 fila, sin atencion, con variantes bf16) no se volvio a validar el 21 de diciembre de 2026.
- La variante `g4npu-thinkswitch3` dio 1 de 3 respuestas correctas en la prueba del autor, frente a 3 de 3 de `g4npu-stock`; usar la segunda salvo motivo justificado.
- La evaluacion de calidad es una prueba de tres prompts, no un benchmark; no hay datos de sesgos, alucinacion ni rendimiento multilingue.
- Licencia `tensor-g4-npu-programs` (categoria `other`): las condiciones de uso comercial deben consultarse en el NOTICE enlazado antes de cualquier despliegue en produccion.
- El SDK de Tensor de Google no se redistribuye; los programas se compilaron con el, lo que puede afectar a la portabilidad y a la replicabilidad.
- Proyecto de un solo autor, con 87 descargas y 1 like en el momento de la consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels
- Modelo objetivo (GGUF): https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G4
- Directorio `no_compiler`: https://huggingface.co/xThr45hx/Tensor_G4-NPU-kernels/tree/main/no_compiler
- Codigo del runtime y backend: https://github.com/xThr45hx-npu/pixel-tensor-npu (carpeta `g4/`)
- Backends ONNX: https://github.com/xThr45hx-npu/pixel-tensor-npu/tree/main/g4/backends
- Licencia (NOTICE): https://github.com/xThr45hx-npu/pixel-tensor-npu/blob/main/NOTICE
- Kernels para Tensor G6: https://huggingface.co/xThr45hx/Tensor_G6-NPU-kernels
