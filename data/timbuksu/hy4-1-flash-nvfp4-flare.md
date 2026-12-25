# timbuksu/Hy4.1-flash-NVFP4-FLARE

## Resumen

Hy4.1-flash-NVFP4-FLARE es un paquete de pesos cuantizados y "runtime core" firmado para el modelo multimodal `tencent/Hy4.1-flash`, exportado por el usuario timbuksu a partir de su propio repositorio fuente `Hy4.1-flash-NVFP4-FLARE-src`. No es un modelo entrenado desde cero: es una receta de cuantizacion y despliegue (politica densa `compact-1m`) calibrada sobre 528.759 tokens descontaminados de codigo en seis lenguajes, chat en ingles, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino.

Su interes practico esta en el empaquetado extremo para una sola GPU Blackwell de 96 GiB: mezcla proyecciones en BF16 exacto, proyecciones densas en MXFP8, expertos MoE enrutados en NVFP4 con compresion de escalas CSF, `lm_head` en BF12, tabla de n-gramas Engram en 4 bits alojada en RAM y un encoder de vision SigLIP2 en BF16. Sobre una RTX PRO 6000 Blackwell Max-Q mide alrededor de 10.000 tok/s de prefill y entre 145 y 331 tok/s en decodificacion de un solo flujo con decodificacion especulativa DFly2.1 de 7 tokens.

Es relevante ahora porque demuestra que un MoE multimodal de contexto largo puede caber integro en VRAM (sin volcar KV a RAM del host) en hardware de estacion de trabajo con SM120, con 1,14 millones de tokens de capacidad KV en cache y arranque en ~33 segundos. La contrapartida es una dependencia fuerte de un runtime propietario (Flare) y de una arquitectura de GPU muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion de ventana deslizante (window 511), LatentMoE enrutado, modulo Engram de n-gramas y decodificacion especulativa DFly2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (solo se indica que es MoE con expertos enrutados) |
| Longitud de contexto | no disponible como valor nominal; en ejecucion soporta 1.143.808 tokens KV en VRAM (8 paginas concurrentes) y se han medido prefill de hasta 131.072 tokens y pruebas de recuperacion ("needle") con 7.842 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, W4A16 en decode), MXFP8 (proyecciones densas y cuerpo del draft), BF16 (proyecciones de alta sensibilidad y encoder de vision), BF12 + CSR (lm_head), Engram en 4 bits NVFP4_E4M3_GLOBAL |
| Idiomas soportados | no disponible en la model card (la calibracion cubre seis lenguajes de programacion, ingles, chino y prosa legal) |
| Licencia | tencent-hy-license (`other`, enlazada a tencent/Hy4.1-flash) |
| Formato de pesos | runtime core propietario de Flare, exportado desde safetensors de `Hy4.1-flash-NVFP4-FLARE-src`; tamano del repo 212,8 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent. El paquete FLARE no documenta el entrenamiento original (tokens, composicion del dataset, RLHF/DPO o preferencias), solo la receta de cuantizacion: una politica densa `compact-1m` calibrada sobre 528.759 tokens descontaminados procedentes de codigo en seis lenguajes, chat en ingles, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino.

Las innovaciones tecnicas descritas son de inferencia y compresion, no de entrenamiento: (1) proyecciones BF16 exactas para `q_a_proj`, `kv_a_proj_with_mqa`, 12 `kv_b_proj` y `o_proj` indexados de forma dispersa y `routed_expert_{down,up}_proj`; (2) proyecciones densas MXFP8 que ejecutan W8A8 selectivo solo en prefill cuando la forma supera 14.000.000 de pesos, manteniendo W8A16 en decode y verificacion; (3) prefill de atencion con ventana deslizante 512 sin absorber (`b12x.attention.varlen`), KV de SWA en MXFP8 y attention sink en FP32 fusionado, que recupera unos 413 MiB de VRAM; (4) expertos LatentMoE en NVFP4 con compresion de escalas CSF y un solo termino calibrado de activacion en prefill sobre SM120; (5) `lm_head` BF12 + CSR, bit-exacto frente a BF16 y con ahorro de unos 176 MiB; (6) decodificacion especulativa DFly2.1 de 7 tokens con verificacion exacta que preserva la distribucion del modelo objetivo; (7) tabla Engram de n-gramas en 4 bits residente en RAM (33,19 GiB) o servida desde NVMe; (8) encoder de vision BF16 SigLIP2 con concurrencia de imagen 2 y disposicion `RowNewline`; (9) prefill iHC fusionado sin spill y graficos separados de prefijo no terminal/terminal en bloques de 4.096 tokens, mas parseo de tool calling `HY_ARGUMENT_TAGS` y parseo de razonamiento parametrizado mediante etiquetas think.

## Capacidades

- Generacion de texto y razonamiento en modo explicito (parametro `reasoning_effort` con valores como `no_think` y `high`).
- Entrada multimodal imagen-texto mediante encoder SigLIP2 en BF16, con concurrencia de dos imagenes.
- Razonamiento matematico y demostraciones formales (se reporta una prueba matematica generada con `reasoning_effort="high"`).
- Generacion de codigo, medida en tareas como buffers de anillo lock-free en Rust.
- Recuperacion en contexto largo: pruebas tipo needle con 7.842 tokens; prefill medido hasta 131.072 tokens.
- Uso de herramientas y parseo de llamadas a herramienta mediante `HY_ARGUMENT_TAGS`.
- Modulo Engram de n-gramas con hashing de orden 3 para memoria externa de tokens.
- Decodificacion especulativa de 7 tokens integrada en el runtime.
- Capacidad de streaming concurrente hasta 8 peticiones (`--max-concurrency 8`).
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Analisis de contratos y documentos legales extensos: el modelo mantiene 1,14 millones de tokens KV en VRAM sin volcar a RAM, lo que permite procesar expedientes completos de cientos de miles de tokens con un solo arranque y respuestas sobre pasajes concretos.
- Revision de codigo en repositorios grandes: con prefill de ~10.000 tok/s y ventana practica de 131.000 tokens medidos, cabe un monorepo de tamano medio en una unica peticion para tareas de auditoria o refactorizacion.
- Asistente de desarrollo con uso de herramientas: el parseo `HY_ARGUMENT_TAGS` permite invocar funciones de forma estructurada dentro de agentes que ejecutan pasos multiples.
- Atencion a usuarios con concurrencia moderada: con 8 peticiones simultaneas y 421 tok/s agregados en pruebas B=8, es viable atender un servicio interno de soporte sobre una sola GPU.
- Extraccion de informacion de documentos escaneados: la combinacion de encoder SigLIP2 y contexto largo permite pasar un PDF renderizado junto a su texto y pedir campos estructurados.
- Demostraciones y tutoria STEM: el modo `reasoning_effort="high"` produce cadenas de razonamiento mas largas con una tasa de 167-178 tok/s, adecuada para problemas matematicos con explicacion intermedia.
- Generacion de codigo en pipelines de CI/CD: la verificacion especulativa exacta mantiene la calidad del modelo objetivo mientras acelera la generacion de fragmentos cortos (TTFT de ~46-74 ms en las pruebas de 768 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son mediciones de runtime sobre una NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (SM120, 97.887 MiB de VRAM, limite de 300 W, 62 GiB de RAM del host):

| Metrica | Resultado |
|---|---|
| VRAM residente (modo RAM, concurrencia 8) | 85,42 GiB cargados (83,9 GiB pesos, 55 grafos CUDA, 4.681 kernels) |
| Cache KV puro en VRAM | 8,98 GiB -> 4.468 paginas -> 1.143.808 tokens (modo disco: 1.144.320) |
| Arranque | 33,4 s (modo RAM) / 26,6 s (modo disco) |
| RAM del host (modo RAM) | 33,2 GiB tablas Engram + 3,5 GiB cache de prefijo + 0,5 GiB cache de entrada |
| Prefill frio 4.096 tokens | 10.388,4 tok/s (394,3 ms) |
| Prefill frio 16.384 tokens | 10.269,4 tok/s (1,595 s) |
| Prefill frio 32.768 tokens | 10.173,7 tok/s (3,221 s) |
| Prefill frio 65.536 tokens | 10.130,6 tok/s (6,469 s) |
| Prefill frio 131.072 tokens | 10.059,7 tok/s (13,030 s) |
| Decode B=1, needle legal 7.842 tokens, `no_think` | 330,9 tok/s (TTFT 791,2 ms) |
| Decode B=1, needle legal 7.842 tokens, `high` | 167,2 tok/s (TTFT 795,7 ms) |
| Decode B=1, prueba matematica 768 tokens, `high` | 178,1 tok/s (TTFT 45,7 ms) |
| Decode B=1, Rust ring buffer 768 tokens, `no_think` | 145,7 tok/s (TTFT 73,8 ms) |
| Decode B=8, 8 x 384 tokens, `no_think` | 421,3 tok/s (dato truncado en la model card) |

## Requisitos de hardware

- VRAM: el autor indica que requiere una unica GPU NVIDIA Blackwell de 96 GiB (SM120 / `gb202`); el consumo medido con concurrencia 8 es de 85,42 GiB cargados y 97.229 de 97.887 MiB activos.
- GPU compatibles: arquitectura `gb202` / SM120; la medicion de referencia es una RTX PRO 6000 Blackwell Max-Q Workstation Edition. No se documentan pruebas en A100, H100 ni RTX 4090, y por cuantizacion NVFP4/MXFP8 no cabe en GPUs de consumo de <24 GiB.
- RAM del host: 64 GiB o mas para el modo de tablas Engram residentes; con menos de 64 GiB debe usarse `--embedding-table-storage disk --embedding-table-cache-size 4G`.
- Almacenamiento: el repo ocupa 212,8 GB; el modo disco de Engram necesita NVMe con espacio libre y el arranque sube de 33,4 a 26,6 s (el modo disco es incluso mas rapido de arrancar, pero con I/O en caliente).
- Despliegue: exclusivamente mediante `flare run` (o `ignition export` para generar el runtime core). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: segun la tabla de benchmarks anterior.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos cuantizados comparables en la informacion disponible. A partir de la model card, la comparativa directa natural es contra el modelo base sin cuantizar `tencent/Hy4.1-flash` y contra su variante intermedia `Hy4.1-flash-NVFP4-FLARE-src`:

| Modelo | Formato | Requisito de hardware | Throughput documentado | Licencia |
|---|---|---|---|---|
| Hy4.1-flash-NVFP4-FLARE | Runtime core Flare (NVFP4/MXFP8/BF16/BF12) | 1 GPU Blackwell SM120 de 96 GiB, 64 GiB RAM | ~10.000 tok/s prefill, 145-331 tok/s decode B=1 | tencent-hy-license |
| Hy4.1-flash-NVFP4-FLARE-src | Pesos fuente de exportacion | No disponible | No disponible (es la entrada de `ignition export`) | tencent-hy-license |
| tencent/Hy4.1-flash (base) | Pesos sin cuantizar del autor original | No disponible; el repo cuantizado ocupa 212,8 GB, luego el original es mayor | No disponible | tencent-hy-license |

No hay datos de MMLU, HumanEval ni GSM8K para ninguno de ellos que permitan comparar rendimiento en calidad.

## Limitaciones y advertencias

- Dependencia total del runtime Flare: se exige una build que soporte `RowNewline`, `HyArgumentTags` y hashing Engram de orden 3; no es ejecutable en pilas estandar.
- Hardware de nicho: requiere SM120/`gb202` y una GPU de 96 GiB; no hay ruta de despliegue en A100/H100 ni en GPU de consumo.
- Repositorio de autor individual (timbuksu) con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion independiente ni de reproducibilidad de las cifras reportadas.
- Riesgo de alucinacion: no documentado; el modelo es un MoE cuantizado en 4-bit con verificacion especulativa exacta, pero no se han publicado evaluaciones de fidelidad.
- Idiomas y sesgos: no disponibles; la calibracion solo cubre seis lenguajes de programacion, ingles, chino y prosa legal, por lo que el rendimiento en castellano no esta verificado.
- Licencia `tencent-hy-license`: hay que revisar las condiciones del enlace de licencia antes de cualquier uso comercial; no se puede asumir permisividad.
- Consumo de RAM del host: 33,2 GiB solo para las tablas Engram en modo RAM; por debajo de 64 GiB hay que servir desde disco, con impacto en latencia de acceso.
- Contexto: la longitud nominal del modelo no figura en la model card; la cifra de 1.143.808 tokens corresponde a la capacidad KV en VRAM con las opciones y cuantizaciones concretas de esta exportacion.
- Los datos del benchmark B=8 aparecen truncados en la model card ("421.3 tok" sin segundos correctos ni cierre de frase), por lo que esa cifra no es fiable.

## Enlaces

- [Hugging Face: timbuksu/Hy4.1-flash-NVFP4-FLARE](https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE)
- [Repositorio fuente de exportacion: timbuksu/Hy4.1-flash-NVFP4-FLARE-src](https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE-src)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Licencia tencent-hy-license](https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
