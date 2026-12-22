# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX es una build podada (pruned) y cuantizada en 4 bits MXFP4 del modelo Mistral 5 Nano (NemoChonk-95B-A7B), preparada por el usuario sh0wie para ejecutarse en Apple Silicon mediante la libreria MLX. Se trata de un modelo MoE (Mixture of Experts) de tipo Mistral con 512 expertos nativos por capa, de los cuales se conservan de forma uniforme 448 en las 28 capas MoE y en la capa MTP (multi-token prediction), manteniendo 10 expertos activos por token.

El modelo resuelve el problema de memoria en Macs de 64 GB: reduce el tamano de descarga a 43,2 GiB (frente a 49,0 GiB de la build Q4 completa y 16,6 GiB menos que el BF16 original), con un consumo estimado de ~46 GB de RAM incluyendo KV cache. La poda se realizo mediante REAP (Router-weighted Expert Activation Pruning) midiendo el uso real de expertos sobre 768.758 tokens de sesiones de codigo, sin recuantizar los tensores MXFP4 supervivientes y reajustando ligeramente los routers.

Es relevante ahora porque permite ejecutar un modelo MoE de ~95B parametros totales (con ~7B activos) en hardware de consumo Apple Silicon con velocidades de decodificacion superiores a 100 tok/s en M4 Max, manteniendo un 94,78% de acuerdo de tokens con el modelo completo y soporte de contexto largo verificado hasta 512K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Mistral, 28 capas MoE + capa MTP |
| Parametros totales | ~95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~7B (A7B, 10 expertos activos por token) |
| Longitud de contexto | Hasta 512K tokens verificados en pruebas de long-context (contexto nativo no disponible) |
| Tipos de cuantizacion | 4-bit MXFP4 (expertos nativos) + tronco 4-bit affine |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX), 4-bit |
| Tamano del repo | 92,7 GB (descarga de la build: 43,2 GiB) |
| Expertos por capa | 448 de 512 (poda uniforme REAP) |
| Libreria | mlx |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Mistral con 512 expertos por capa en 28 capas MoE mas una capa MTP (multi-token prediction) integrada para decodificacion especulativa. Esta build concreta aplica una poda REAP que elimina 64 expertos por capa de forma uniforme (448/512), conservando intactos los tensores MXFP4 nativos de los expertos supervivientes (sin perdida de precision) y reajustando los pesos de los routers para que los expertos restantes compensen a los eliminados. El tronco (trunk) se mantiene en 4-bit affine.

El proceso de construccion midio el uso real de expertos sobre 768.758 tokens de sesiones multi-turno de codigo (Rust, Python, TypeScript, C++/Metal, shell, diffs y tool calls), podo los menos usados y valido sobre 64 trazas de codigo de 13 repositorios no vistos. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base, ni sobre si hubo RLHF o DPO. La innovacion destacable es la poda selectiva de expertos sin recuantizacion, que reduce el peso en RAM manteniendo el mismo numero de expertos activos por token (10), por lo que la velocidad de computo por token se mantiene igual que en la build completa.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y modo de esfuerzo de razonamiento configurable (`reasoning_effort`).
- Generacion y edicion de codigo en multiples lenguajes (Rust, Python, TypeScript, C++/Metal, shell).
- Tool calling y function calling (mencionado en el perfilado de sesiones con tool calls).
- Soporte de agentes y razonamiento multi-paso (multi-turno, multi-lane).
- Decodificacion especulativa mediante capa MTP integrada (MTP-3, con 2,10x de aceptacion reportada).
- Contexto largo verificado hasta 512K tokens con recall multi-needle exacto 12/12.
- Ejecucion en Apple Silicon via MLX, compatible con oMLX, mlx-lm y chonkmetal.
- Soporte de prefix caching multi-turno (99,4% a 99,7% de aciertos) y fork de prefijo GPU zero-copy (0,32 ms).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y editar codigo en un Mac de 64 GB con velocidades de 122,6 tok/s en modo solo coding y 205,9 tok/s en edicion de codigo (chonkmetal en M4 Max), gracias a sus ~7B parametros activos y a la decodificacion especulativa MTP.
- Analisis de repositorios grandes: con contexto verificado de hasta 512K tokens y recall multi-needle exacto, puede indexar y razonar sobre codebases completos sin dividir en fragmentos, usando el prefix cache multi-turno para mantener coherencia entre consultas.
- Atencion al cliente multilingue: soporta 10 idiomas y conversaciones multi-turno con contexto largo, adecuado para gestionar hilos de soporte extensos en Macs de 48-64 GB con memoria headroom.
- Agentes autonomos con tool calling: el modelo puede ejecutar pipelines de varios pasos con llamadas a herramientas, aprovechando el modo de razonamiento configurable y la ejecucion multi-lane (hasta 8 lanes con 290,4 tok/s agregados en M4 Max).
- Generacion de codigo en pipelines de CI/CD: integrable via mlx-lm u oMLX para tareas de generacion, revision y edicion de codigo en entornos Apple Silicon, con throughput de prefill de 1.038 a 1.087 tok/s (chonkmetal).
- Despliegue en Macs de 48 GB: la variante REAP-448 cabe en 64 GB con ~46 GB de RAM total; para 48 GB existe la build REAP-384-Flex (37,8 GiB) que mantiene el 94,8% de match.
- Prototipado de investigacion en IA local: al ser una build MLX con pesos safetensors y licencia open-weight, permite experimentar con modelos MoE de ~95B en hardware de consumo sin GPU dedicada.

## Benchmarks y rendimiento

Datos de rendimiento medidos en Apple M4 Max (128 GB, 546 GB/s) sobre la build completa de 512 expertos con k=10 expertos activos por token, temperature=0, reasoning_effort=low, cold prefill:

| Runtime | Formato | Solo coding (med 4 probes) | Code edit | 4 lanes | 8 lanes | Cold prefill (3.6K a 28K) |
|---|---|---|---|---|---|---|
| chonkmetal (lossless, Metal 3.2 + ANE) | Q4 MLX + MTP-3 | 122,6 tok/s (pico 135,6) | 205,9 tok/s (8,86x AL) | 259,3 tok/s (65,8/lane) | 290,4 tok/s (36,3/lane) | 1.038 a 1.087 tok/s |
| chonkmetal (--turbo opt-in) | Q4 MLX + SafeHighK | 138,8 tok/s (pico 153,8) | 210,9 tok/s (8,46x AL) | 246,7 tok/s (62,4/lane) | 308,4 tok/s (38,6/lane) | 1.038 a 1.087 tok/s |
| oMLX v0.8.8 | Q4 MLX + Lightning MTP | 100,7 tok/s (med5 104,0) | 129,7 tok/s (9,46s) | 118,6 tok/s (32,1/lane) | 171,2 tok/s (23,5/lane) | 622 a 683 tok/s |
| llama.cpp | Q8_0 GGUF + MTP-3 | 57,4 tok/s (2,60x AL) | n/a | 76,8 tok/s | 100,4 tok/s | ~310 tok/s |

Metricas de calidad de la poda REAP-448 frente al modelo completo de 512 expertos:

| Metrica | Valor |
|---|---|
| Acuerdo de tokens (Match vs Stock) | 94,78% |
| Divergencia KL | 0,0152 |
| Pruebas de coding | 4/4 |
| Aceptacion MTP-3 | 2,10x |
| Long-context recall (64K a 512K) | 12/12 exacto (523.321 tokens, 63,0 GB RAM) |
| Prefix cache multi-turno | 99,4% a 99,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~46 GB de RAM total con KV cache para la build REAP-448 (43,2 GiB de pesos). Cabe en Macs de 64 GB con headroom para contexto largo y lanes paralelas.
- GPU recomendadas: Apple Silicon; referencia medida en Apple M4 Max (128 GB, 546 GB/s). No hay datos para GPU NVIDIA/AMD.
- Cabe en consumer GPU: si, en Macs de 64 GB (M4 Max y superiores). Para Macs de 48 GB existe la variante REAP-384-Flex (37,8 GiB).
- Opciones de despliegue: chonkmetal (hmlx), oMLX, mlx-lm, y llama.cpp (via GGUF Q8_0).
- Latencia y throughput estimados: 122,6 tok/s solo coding y 205,9 tok/s en code edit con chonkmetal en M4 Max; prefill de 1.038 a 1.087 tok/s; 259,3 tok/s en 4 lanes y 290,4 tok/s en 8 lanes. Con llama.cpp Q8_0 GGUF: 57,4 tok/s solo coding.
- Almacenamiento: 43,2 GiB de descarga (repo de 92,7 GB por incluir multiples formatos/variantes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Match vs Stock | Tamano | RAM minima | Licencia | Runtimes |
|---|---|---|---|---|---|---|---|
| REAP-448 (esta build) | ~95B totales / ~7B activos | Hasta 512K verificado | 94,8% | 43,2 GiB | 64 GB | mistral-5-ecosystem-open-weight | oMLX, mlx-lm, chonkmetal |
| Full 512 (sin podar) | ~95B totales / ~7B activos | Hasta 512K verificado | 100,0% | 49,0 GiB | 64 GB | mistral-5-ecosystem-open-weight | oMLX, mlx-lm, chonkmetal |
| REAP-384 | ~95B totales / ~7B activos | No disponible | 92,3% | 37,4 GiB | 48 GB | mistral-5-ecosystem-open-weight | oMLX, mlx-lm, chonkmetal |
| REAP-384-Flex | ~95B totales / ~7B activos | No disponible | 94,8% | 37,8 GiB | 48 GB | mistral-5-ecosystem-open-weight | chonkmetal |

Todas las variantes derivan del mismo modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La REAP-448 es la opcion intermedia: mantiene el 94,8% de match con 5,8 GiB menos que la build completa, mientras que REAP-384-Flex logra el mismo match (94,8%) con 37,8 GiB pero solo es compatible con chonkmetal. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP-448 introduce una divergencia del 5,22% en acuerdo de tokens respecto al modelo completo (KL 0,0152), lo que puede afectar a tareas sensibles a precision exacta.
- El recuento de parametros (~95B totales, ~7B activos) no esta verificado; no debe inferirse VRAM ni tamano de pesos a partir de el.
- La build esta optimizada exclusivamente para Apple Silicon (MLX); no es directamente ejecutable en GPU NVIDIA/AMD sin conversion.
- La licencia mistral-5-ecosystem-open-weight-license ("other") impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de produccion.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de otros fabricantes.
- Los datos de rendimiento provienen de un unico hardware de referencia (Apple M4 Max, 128 GB); el rendimiento en Macs menores puede variar.
- El modelo puede alucinar; no se dispone de informacion especifica sobre sesgos conocidos en la documentacion proporcionada.
- La poda se valido sobre trazas de codigo; el impacto en otras tareas (razonamiento general, matematicas, idiomas distintos del ingles) no esta cuantificado.
- El modo `--turbo` de chonkmetal sacrifica exactitud en el draft (aproximacion) a cambio de mayor velocidad; el modo por defecto es lossless.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build completa 512: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Build REAP-384: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Build REAP-384-Flex: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Repositorio chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Licencia: LICENSE.md en el repositorio de Hugging Face
