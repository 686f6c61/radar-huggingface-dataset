# rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit

## Resumen

Qwen4-35B-A3B-Cyber-MLX-4bit es una cuantización en 4 bits para Apple Silicon (formato MLX) del modelo rezraf/Qwen4-35B-A3B-Cyber v4, un ajuste especializado en ciberseguridad defensiva derivado de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos. El autor, rezraf, lo publica bajo licencia MIT con soporte de pipeline image-text-to-text, lo que indica que el modelo base conserva capacidades de visión además de generación de texto.

La particularidad técnica de esta versión es el almacenamiento externo de los embeddings PLE (Per-Layer Embeddings) en un fichero SSD mmap de 11,92 GiB (`ple-q4.rows`) con 160.003.584 filas de ancho 128, cuantizado en `interleaved_q4`. Esto reduce la RAM unificada residente a 28,21 GiB en 6 shards no-PLE, pensado para Macs de 36, 48 o 64 GB o superiores. El modelo está orientado a auditoría de código, remediación de vulnerabilidades, detección Blue Team (YARA, Sigma, triaje SOC) e ingeniería de software seguro, con soporte nativo de inglés y ruso.

Es relevante ahora porque demuestra una técnica de cuantización que separa los embeddings grandes del resto de pesos para hacer viable un MoE de este tamaño en hardware Apple Silicon de gama alta, y porque la familia incluye variantes para prácticamente cualquier hardware (BF16, FP8, GGUF, REAP y un modelo denso de 9B para portátiles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (`qwen4_moe`), con MTP head (patch 1207 de Alibaba) y PLE (Per-Layer Embeddings) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nombre A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 32 (5,089 bpw promedio); PLE en `interleaved_q4` |
| Idiomas soportados | en, ru |
| Licencia | MIT (el modelo base upstream es Apache 2.0) |
| Formato de pesos | MLX safetensors + fichero SSD mmap `ple-q4.rows` |
| Libreria | mlx-vlm (commit fijado 502f350f) |
| Tamano del repo | 73,4 GB |
| Tamano en disco | 40,17 GiB (28,21 GiB RAM residente + 11,92 GiB SSD) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de Qwen4 con 35B de parámetros totales y aproximadamente 3B activos por token. Incorpora PLE (Per-Layer Embeddings), un mecanismo que almacena embeddings por capa en una tabla de 160.003.584 filas de dimensión 128; en esta exportación MLX esa tabla se saca de la RAM residente y se sirve desde SSD mediante `mmap` con cuantización `interleaved_q4`, gestionada con `QuantizedMMapNGramEmbedding`. También incorpora el MTP head de Alibaba (versión "1207") para decodificación especulativa.

El ajuste Cyber se construye sobre `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` y `Qwen/Qwen4-35B-A3B` (Apache 2.0). El autor menciona una metodología de entrenamiento "Frozen-GDN zero-loop", sin detallar el número de tokens ni la composición completa del dataset. Los datasets citados en la model card son `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC BY 4.0), `nuhmanpk/rook-secops-decisions` (Apache 2.0), `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk`, `secbench-hf/SecBench` y `SecLog-Bench-216` (CC BY 4.0). No se especifica si hubo RLHF o DPO; la model card no lo indica.

## Capacidades

- Generación de texto y razonamiento técnico orientado a ciberseguridad defensiva.
- Auditoría de código y análisis de vulnerabilidades (SSRF, AppSec en general).
- Generación de remediaciones y parches de código seguro.
- Detección Blue Team: reglas YARA, Sigma y triaje SOC.
- Soporte de pipeline image-text-to-text (capacidades de visión heredadas de `mlx-vlm`).
- Soporte nativo de inglés y ruso (Zero-Leak en ambos idiomas según la model card).
- Integración con tool calling y function calling (el dataset de entrenamiento incluye `glaive-function-calling-v2-openai-native`).
- Decodificación especulativa mediante MTP head (1207).
- Almacenamiento externo de PLE por SSD con mmap bajo demanda.

## Casos de uso

- Auditoría de código de aplicaciones web: el modelo puede recibir rutas o ficheros (por ejemplo, una ruta Flask) y devolver un análisis de vulnerabilidades (SSRF, inyección, etc.) con una versión endurecida. Su entrenamiento con `fable-5-coding-and-debugging-traces` y `OpenCodeReasoning` lo hace adecuado para este flujo.
- Triaje SOC y generación de reglas de detección: a partir de logs o alertas, el modelo puede clasificar eventos y proponer reglas Sigma o YARA, apoyándose en `rook-secops-decisions` y `SecLog-Bench-216`.
- Ingeniería de software seguro en pipelines de CI/CD: con soporte de tool calling, puede integrarse como paso de revisión estática asistida por LLM en pull requests, sugiriendo parches antes de merge.
- Análisis de incidentes multi-turno: el pipeline conversacional permite mantener diálogos de investigación con contexto prolongado (la longitud exacta de contexto no está disponible).
- Asistencia a desarrolladores en entornos con ruso e inglés: útil en equipos bilingües que necesitan explicaciones técnicas en ambos idiomas sin fugas de idioma.
- Evaluación de configuraciones y código en máquinas Apple Silicon de 36–64 GB: al residir 28,21 GiB en RAM y 11,92 GiB en SSD, es una opción plausible para analistas que trabajan en Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Prototipado de asistentes de seguridad con entrada multimodal (imágenes de capturas, diagramas): el pipeline image-text-to-text permite adjuntar imágenes además de texto.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base BF16 y a la versión GGUF Q4_K_M, no específicamente a esta exportación MLX 4-bit. Se presentan como referencia del ajuste Cyber v4:

| Benchmark | BF16 (base v4) | Q4 (GGUF Q4_K_M) |
|---|---|---|
| SecBench EN | 80,0% | 82,5% |
| Rook-SecOps | 97,4% | 100% |
| SecLog-Bench | 38,9% (7,0× base) | no disponible |
| Bucles reales | 0/18 | 0/12 |
| Python (21/24) | no disponible | 21/24 |
| Throughput conversacional | 745 t/s (BF16, según la card) | no disponible |

No se han publicado resultados de benchmarks específicos de esta cuantización MLX 4-bit en la información disponible.

## Requisitos de hardware

- RAM unificada residente: 28,21 GiB (6 shards no-PLE).
- Almacenamiento SSD adicional: 11,92 GiB para `ple-q4.rows` (mmap bajo demanda).
- Disco total: 40,17 GiB.
- Hardware objetivo: Apple Silicon con 36 GB, 48 GB o 64 GB o más de RAM unificada.
- No cabe en Macs de 24–32 GB; el autor recomienda para ese rango `rezraf/Qwen4-REAP192-Cyber-MLX-4bit` (23,53 GiB RAM) y para 8–16 GB `rezraf/Cyber-Mini-9B-MLX-4bit` (5,57 GiB).
- Despliegue: `mlx-vlm` (commit fijado 502f350f) con `python -m mlx_vlm.generate`; requiere `tiktoken`.
- No está pensado para GPU NVIDIA; para ese caso existen las variantes FP8, GGUF y BF16 de la misma familia.
- Latencia y throughput específicos de esta exportación MLX: no disponibles (la card cita 745 t/s para la versión BF16 en Blackwell).

## Comparativa con modelos similares

| Modelo | Formato | Parametros | RAM/VRAM | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-MLX-4bit (este) | MLX 4-bit + SSD PLE | 35B MoE (~3B activos) | 28,21 GiB RAM + 11,92 GiB SSD | no disponible | MIT | Apple Silicon 36–64 GB |
| Qwen4-35B-A3B-Cyber (BF16) | BF16 / NVFP4 | 35B MoE | 32,02 GiB disco, 21,3 GiB VRAM (NVFP4) | no disponible | MIT | GPU Blackwell 16–24 GB+ |
| Qwen4-35B-A3B-Cyber-FP8 | FP8_DYNAMIC | 35B MoE | 74,77 GiB | no disponible | MIT | H100 / B200 / L40S, vLLM / SGLang |
| Qwen4-35B-A3B-Cyber-GGUF | GGUF Q4_K_M / IQ4_XS / IQ3_XXS | 35B MoE | 20,42 / 18,14 / 13,34 GiB | no disponible | MIT | Cualquier GPU, Mac o CPU con llama.cpp |
| Qwen4-REAP192-Cyber-MLX-4bit | MLX 4-bit, 256→192 expertos | MoE reducido (-25%) | 23,53 GiB RAM | no disponible | MIT | Macs 24–32 GB; 92,25% saliency |
| Cyber-Mini-9B-MLX-4bit | MLX 4-bit denso | 9,4B | 5,57 GiB | no disponible | MIT | MacBook Air 8–16 GB |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo y no está verificado; no se debe inferir VRAM a partir de él.
- La longitud de contexto no está documentada en la información disponible.
- Solo se declaran inglés y ruso; no hay garantía de calidad en otros idiomas.
- El modelo está orientado explícitamente a ciberseguridad defensiva; el uso ofensivo queda fuera de su propósito declarado y podría producir contenido inadecuado.
- Aunque la licencia de esta release es MIT, los pesos base derivan de Qwen4-35B-A3B (Apache 2.0) y de una versión "Uncensored" de terceros; conviene revisar las obligaciones de atribución de Apache 2.0 en uso comercial.
- El modelo está ajustado sobre datasets de terceros con licencias CC BY 4.0 y Apache 2.0; el uso comercial puede requerir atribución adicional.
- La cuantización 4-bit introduce degradación respecto a BF16; los benchmarks publicados son del BF16 y del GGUF Q4_K_M, no de esta exportación MLX.
- El almacenamiento PLE en SSD implica latencia de lectura dependiente del NVMe; el rendimiento puede degradarse si el fichero `ple-q4.rows` no está en un SSD rápido.
- Riesgo de alucinación en análisis de seguridad: las recomendaciones de parches y reglas YARA/Sigma deben revisarse por un humano antes de aplicarse en producción.
- Requiere un commit específico de `mlx-vlm` (502f350f); versiones distintas pueden fallar al cargar el modelo.
- El modelo base se describe como "Uncensored", lo que puede reducir los filtros de seguridad y aumentar el riesgo de salidas no deseadas en entornos expuestos.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base BF16: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante REAP192 MLX: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Cyber-Mini-9B: https://huggingface.co/rezraf/Cyber-Mini-9B
- Cyber-Mini-9B MLX: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Cyber-Mini-9B GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo upstream Uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
