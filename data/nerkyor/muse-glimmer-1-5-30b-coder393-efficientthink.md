# nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink

## Resumen

Muse-Glimmer-1.5-30B-Coder393-EfficientThink es un ajuste (post-training) multimodal y denso de 30B orientado a razonamiento y ingenieria de software, publicado por el usuario de Hugging Face `nerkyor` sobre el backbone `meta-models/Muse-Glimmer-1.5-30B`. El modelo parte de un checkpoint base de 27.854.794.240 parametros con 39 capas de atencion de ventana deslizante (ventana de 2048, RoPE) y 13 capas de atencion global completa (NoPE), GQA 16:1 (32 cabezas Q, 2 KV, 128 de dimension), QK-Norm sin parametros, Logit Softcapping de 20.0 y una torre de vision congelada de 50 capas. El repositorio unificado es de 529,3 GB y consolida nueve paquetes de cuantizacion (BF16, FP8, INT8, NVFP4-W4A16, NVFP4-W4A4, GGUF, MLX y otros formatos propios) junto con borradores especulativos DFlash-2 y el `mmproj` multimodal.

El problema que aborda es la frontera de codigo algoritmo y software engineering en un modelo que ya partia de una base general y cientifica alta. Segun la model card, el entrenamiento en dos etapas con RLOO on-policy en la segunda etapa elevo LiveCodeBench de 93/100 a 96/100 (+3,00 pp) y situo la media macro de tres suites en 92,74% (GPQA Diamond 91,41%, MMLU 90,80%, LCB 96,00%). La segunda mitad de la propuesta, "EfficientThink", reduce el consumo de tokens de razonamiento un 37,5% (de 3.181.216 a 1.988.512 tokens sobre 798 items) con 0 truncamientos de 918.

Es relevante ahora porque combina un modelo denso de 30B con una matriz de cuantizaciones publicada y orientada a hardware de consumo: segun la model card, la variante GGUF Q4_LynnStyle (16,65 GiB, 5,136 bpw) puntua 733/798 (91,84% macro) en 24 GB de VRAM y la Q3_LynnStyle (12,865 GiB, 3,964 bpw) alcanza 736/798 (92,64% macro) en 16 GB, manteniendo la reduccion de tokens de razonamiento (-33,8% y -32,6% respectivamente). La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con atencion hibrida: 39 capas SWA (ventana 2048, RoPE) + 13 capas de atencion global completa (NoPE, theta=0); GQA 16:1 (32 Q / 2 KV x 128); Output Sigmoid Gate; QK-Norm sin parametros; Logit Softcapping 20.0; torre de vision congelada de 50 capas |
| Parametros totales | 27.854.794.240 (27,85B, metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 102.400 tokens en la evaluacion de paridad de la model card (contexto largo declarado; ventana maxima nominal no disponible) |
| Tipos de cuantizacion | BF16, FP8 (block128), INT8 W8A8 (compressed-tensors), NVFP4-W4A16, NVFP4-W4A4, GGUF (incluye Q4_LynnStyle ~5,136 bpw y Q3_LynnStyle ~3,964 bpw), MLX; esquema Cholesky-Hessian e imatrix de 256 chunks para calibracion |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP8/INT8/NVFP4), GGUF (llama.cpp), MLX (Apple Silicon), mas formatos propios NInfer, Strata, Basalt y Radiance |

## Arquitectura y entrenamiento

El backbone es un transformer denso de 27,85B parametros con una distribucion hibrida de atencion: 39 capas de ventana deslizante (window=2048, RoPE) intercaladas con 13 capas de atencion global completa sin posicionalidad (NoPE, theta=0). Emplea GQA con ratio 16:1 (32 cabezas de consulta frente a 2 de clave/valor, dimension 128), una Output Sigmoid Gate, QK-Norm sin parametros y Logit Softcapping con valor 20.0. La parte multimodal la aporta una torre de vision congelada de 50 capas, empaquetada como `mmproj-*-BF16.gguf` de 3,60 GiB en la distribucion GGUF. El pipeline declarado en el Hub es `image-text-to-text`.

El post-training se organiza en dos etapas segun la model card. La etapa 1 usa un shaping con triple-gate `--traj-mean-loss`; la etapa 2 aplica RLOO on-policy con la referencia reanclada al checkpoint `s1_r08`, produciendo el checkpoint campeon `s2_r04`. La evaluacion de paridad se realizo en BF16 puro, con `seed=20260519`, `reasoning_effort=xhigh`, ventana de 102.400 tokens, tope de generacion de 94.208 y sandbox aislado SafeProc. Como innovaciones destacadas, el modelo incorpora etiquetas think para cadenas de razonamiento, decodificacion especulativa con borradores DFlash-2 (BF16 en cada subdirectorio de SGLang y Q8_0/Q4_K_M en GGUF) y una politica de compresion de cadena de pensamiento ("EfficientThink") que reduce el numero de tokens de razonamiento sin degradar los benchmarks. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento de varios pasos con etiquetas think y `reasoning_effort` configurable (hasta `xhigh` en la evaluacion publicada).
- Programacion avanzada: generacion de codigo algoritmo y software engineering, con LiveCodeBench de 96/100 en la evaluacion de la model card.
- Matematicas de competicion: AIME 2026 Avg@4 de 119/120 (99,17%) y 850/918 (92,59%) en cuatro suites.
- Razonamiento cientifico y conocimiento general: GPQA Diamond 181/198 (91,41%) y MMLU 454/500 (90,80%).
- Multimodal imagen-texto: torre de vision congelada de 50 capas y entrada `image-text-to-text`.
- Contexto largo: evaluacion realizada con ventana de 102.400 tokens.
- Multi idioma limitado a ingles y chino.
- Descodificacion especulativa con DFlash-2 (BF16, Q8_0 y Q4_K_M) para acelerar inferencia.
- No se indica en la informacion proporcionada si soporta tool calling, function calling o uso en agentes; no disponible.

## Casos de uso

- Asistencia en programacion dentro de IDE: el modelo esta optimizado para generacion de codigo y algoritmos, con 96/100 en LiveCodeBench, por lo que resulta adecuado para autocompletado y generacion de funciones en editores, siempre que se use una cuantizacion que quepa en la GPU del puesto de trabajo (Q4_LynnStyle en 24 GB o Q3_LynnStyle en 16 GB).
- Generacion de tests y refactorizacion automatizada en CI/CD: con ventana de contexto de 102.400 tokens puede recibir varios ficheros y su historial de cambios, y la reduccion de tokens de razonamiento (-37,5%) baja el coste por invocacion en pipelines masivos.
- Analisis de imagen con texto (capturas, diagramas, maquetas): la torre de vision de 50 capas permite tareas image-text-to-text, como describir un diagrama de arquitectura y generar el esqueleto de codigo correspondiente.
- Revision de codigo y deteccion de errores en repositorios medianos: el contexto largo permite cargar varios modulos a la vez y el modo de razonamiento explicito con etiquetas think facilita auditar la justificacion de cada hallazgo.
- Razonamiento cientifico y resolucion de problemas matematicos: con 91,41% en GPQA Diamond y 99,17% en AIME 2026 Avg@4, es util como tutor o asistente de resolucion paso a paso, con la cadena de razonamiento visible para el usuario.
- Despliegue en hardware de consumo: con las variantes GGUF Q3_LynnStyle (12,865 GiB) y Q4_LynnStyle (16,65 GiB) cabe en GPUs de 16 GB y 24 GB, lo que permite ejecutar inferencia local con llama.cpp y los borradores DFlash-2 incluidos.
- Aceleracion de inferencia en servidores: con los pesos FP8/INT8/NVFP4 y la decodificacion especulativa DFlash-2 se puede montar un servicio con SGLang o vLLM y reducir latencia en generacion interactiva.
- Ejecucion en Apple Silicon: el empaquetado MLX permite desplegar el modelo en equipos Mac sin GPU dedicada (rendimiento concreto no disponible).

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint `s2_r04` en BF16 puro (`seed=20260519`, `reasoning_effort=xhigh`, contexto 102.400, tope 94.208):

| Benchmark | Resultado | Notas |
|---|---|---|
| LiveCodeBench | 96/100 (96,00%) | +3,00 pp sobre 93/100 del modelo base |
| GPQA Diamond | 181/198 (91,41%) | — |
| MMLU | 454/500 (90,80%) | — |
| Media macro de 3 suites | 731/798 (91,60%) | (GPQA + MMLU + LCB) / 3 |
| Media macro ponderada declarada | 92,74% | (91,41 + 90,80 + 96,00) / 3 |
| AIME 2026 Avg@4 | 119/120 (99,17%) | 850/918 (92,59%) en 4 suites |
| Truncamientos a 94K | 0/918 (0,00%) | — |

Comparacion de cuantizaciones declarada en la model card:

| Variante | Tamano | Score | Reduccion de tokens think |
|---|---|---|---|
| GGUF Q4_LynnStyle (5,136 bpw) | 16,65 GiB | 733/798 (91,84%) | -33,8% (133,8 tok/s) |
| GGUF Q3_LynnStyle (3,964 bpw) | 12,865 GiB | 736/798 (92,64%) | -32,6% (24 GB Q4: 733/798) |
| FP8 (referencia) | no disponible | no disponible | -37,5% en BF16 de referencia |

Datos de eficiencia de la cadena de pensamiento (798 items): de 3.181.216 a 1.988.512 tokens (-37,5%, 1.192.704 tokens ahorrados); MMLU P50 de 896 a 354 tokens (-60,5%); GPQA P90 de 17.797 a 10.192 tokens (-42,7%); LCB P50 de 3.486 a 2.338 tokens (-32,9%).

## Requisitos de hardware

- VRAM estimada: Q3_LynnStyle en GGUF ocupa 12,865 GiB de pesos (apto para 16 GB con margen justo, considerando el KV cache); Q4_LynnStyle ocupa 16,65 GiB (apto para 24 GB). Los pesos BF16 completos ocupan aproximadamente 55,7 GB (27,85B parametros en BF16), por lo que requieren 80 GB o reparto multi-GPU. FP8 e INT8 rondan los 28 GB de pesos.
- Componentes auxiliares: el `mmproj` BF16 de vision ocupa 3,60 GiB; los borradores DFlash-2 en GGUF ocupan 2,76 GiB (Q8_0) y 1,53 GiB (Q4_K_M), y hay uno en BF16 por cada subdirectorio de SGLang.
- GPU recomendadas: segun la model card se cubre la franja de 12G-32G+ y se menciona una guia especifica para SM120; para BF16 se necesitarian A100/H100 de 80 GB o nodos multi-GPU. Para las cuantizaciones Q3/Q4 bastan GPUs de consumo de 16 GB y 24 GB. No se enumeran modelos concretos como RTX 4090, A100 o H100 en la informacion disponible.
- Cabe en GPU de consumo: si, segun la model card, con Q3_LynnStyle en 16 GB y Q4_LynnStyle en 24 GB, incluyendo casos de contexto de 256K-500K en GPU mainstream de 16 GB (guia citada en la model card; datos concretos de latencia por configuracion no disponibles).
- Opciones de despliegue: transformers (libreria declarada), llama.cpp (formato GGUF), SGLang (subdirectorios BF16/FP8/INT8/NVFP4 con DFlash-2), MLX para Apple Silicon, y los motores propios citados NInfer, Strata, Basalt y Radiance; se mencionan ROCm y compresion compressed-tensors.
- Latencia y throughput: se cita 133,8 tok/s para Q4_LynnStyle en la model card; el resto de cifras de rendimiento por motor y GPU no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-EfficientThink | 27,85B denso | hasta 102.400 en evaluacion | Apache 2.0 | Hugging Face y ModelScope | LCB 96/100, GPQA 91,41%, MMLU 90,80% |
| Muse-Glimmer-1.5-30B (base) | 27,85B denso | no disponible | no disponible | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B`) | Punto de partida; segun la model card tenia LCB 93/100 y GPQA 91,92% |
| Qwen3.8-27B-Coder390-EfficientThink | no disponible | no disponible | no disponible | Hugging Face (`nerkyor/...Coder390...`) | Misma familia de ajustes del autor; la model card indica que Coder393 supera su FP8 en las variantes Q4/Q3 |
| Qwen4-35B-A3B-Agentic387 | no disponible | no disponible | no disponible | Hugging Face (`nerkyor/Qwen4-35B-A3B-Agentic387`) | Referencia de la familia de nomenclatura del autor; arquitectura MoE segun el nombre |

No se dispone de comparativas con modelos externos (por ejemplo, otros 30B multilingues) en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Multimodalidad con torre de vision congelada: la torre no se ha ajustado en este post-training, por lo que la calidad en tareas visuales dependera del backbone base.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad; en tareas de codigo y matematicas hay que validar siempre las salidas, especialmente fuera de los benchmarks publicados.
- Benchmarks autoinformados: las cifras provienen de la model card del autor y de un protocolo propio (`seed=20260519`, `reasoning_effort=xhigh`), sin replicacion independiente; conviene tratarlas como referencia orientativa.
- Modo de razonamiento: las etiquetas think pueden aumentar la longitud de salida si no se controla el presupuesto de tokens; la model card justifica el diseno EfficientThink precisamente para evitar cadenas excesivas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar la licencia y las condiciones del backbone `meta-models/Muse-Glimmer-1.5-30B` antes de produccion.
- Tamano del repositorio: 529,3 GB en un unico repositorio con nueve paquetes de cuantizacion y borradores; la descarga parcial (por ejemplo, solo `GGUF/`) requiere descarga selectiva de ficheros.
- Cuantizaciones agresivas: Q3_LynnStyle comienza en 3,964 bpw; aunque la model card reporta 736/798, la perdida de calidad en contextos largos o tareas fuera de los benchmarks evaluados no esta medida.
- Tool calling y agentes: no se documenta soporte; no debe asumirse en produccion sin pruebas propias.
- Hardware: las cifras de 16 GB y 256K-500K de contexto se presentan como guia del autor; con KV cache y `mmproj` el margen real puede ser menor del esperado.

## Enlaces

- Hugging Face: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- ModelScope: https://modelscope.cn/models/Merkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo relacionado de la misma familia: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Modelo relacionado de la misma familia: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
