# zerolith-semantics/ALL-Qwen4-35B-A3B-FP8

## Resumen

ALL-Qwen4-35B-A3B-FP8 es un fine-tune del modelo Qwen4-35B-A3B-FP8 publicado por zerolith-semantics que introduce recurrencia latente adaptativa por token sobre la arquitectura MoE híbrida del modelo base. En lugar de razonar únicamente emitiendo cadenas largas de tokens de pensamiento, el modelo reutiliza sus 16 capas centrales (L12 a L27) hasta 4 pasadas latentes en tokens inciertos, reduciendo la generación de tokens think en un 63,94 % según la evaluación del autor.

El modelo base es un transformer híbrido de 40 capas con 4-stream HyperConnections, 30 capas Gated DeltaNet (linear attention) y 10 capas Sparse Attention, con routing MoE disperso (256 expertos por capa). El fine-tune particiona las capas en tres bloques: Stem (L0-L11), Adaptive Core (L12-L27) y Coda (L28-L39), con mecanismos propios de commit dividido (SCLR) y halting por hiperdivergencia (HDH) para evitar la corrupción de estado recurrente en modelos de atención lineal.

Es relevante porque propone una vía distinta al escalado de cadenas de razonamiento: en vez de generar más tokens think, gasta más cómputo por token en capas recurrentes seleccionadas, manteniendo el presupuesto de tokens de pensamiento bajo control en despliegues agénticos con múltiples herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 4-stream HyperConnections: 30 capas Gated DeltaNet (linear attention) y 10 capas Sparse Attention (full attention); 40 capas totales |
| Parámetros totales | 35B (según el identificador del modelo base; no verificado en la model card) |
| Parámetros activos | A3B (aproximadamente 3B activos; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 nativo (pesos de expertos MoE en FP8); MDD-LoRA y adaptadores SCLR/HDH en BF16 |
| Idiomas soportados | Inglés, japonés, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards `model-00001-of-00033.safetensors` a `model-00033-of-00033.safetensors`), más adaptadores `mdd_lora.safetensors` (121,2 MB) y `sclr_hdh.safetensors` (48,7 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 es un transformer híbrido de 40 capas con `hidden_size = 2048` y 4-stream HyperConnections (`hc_count = 4`). Combina 30 capas Gated DeltaNet (`linear_attention`) con 10 capas Sparse Attention (`full_attention`), y usa routing MoE con 256 expertos por capa. El fine-tune ALL-Qwen4 reorganiza las capas en tres bloques: Stem (L0-L11), que se ejecuta una vez por token dentro de un CUDA graph por piezas; Adaptive Core (L12-L27), con 12 capas Gated DeltaNet y 4 Sparse Attention que puede ejecutarse de 1 a 4 pasadas por token de decodificación (`K_max = 4`); y Coda (L28-L39), que se ejecuta una vez tras el halting del Core.

La innovación técnica principal es el split-commit latent recurrence (SCLR) combinado con hyper-divergence halting (HDH). Antes de la pasada 1 en tokens de decodificación, el runtime toma una instantánea de los buffers `conv_state` y `ssm_state` de las 12 capas Core de atención lineal. Tras cada pasada `k`, la puerta `HyperDivergenceHaltingGate` puntúa la divergencia del stream latente respecto al ancla del Stem en el espacio HyperConnection; si la probabilidad de halting `lambda_k >= tau`, el token se confirma tras la pasada 1 sin pasadas extra. Para los tokens con `lambda_1 < tau`, las pasadas 2 a `K_max` restauran los estados previos y calculan refinamientos contrafactuales sin duplicar escrituras en la KV cache de Sparse Attention; solo la pasada final aceptada confirma su actualización de estado. Cuatro módulos `SCLRCrossPassMixer` (L15, L19, L23, L27, rango 256) mezclan estados latentes entre pasadas preservando identidad exacta `T = 1` cuando el halting ocurre tras la pasada 1.

El fine-tune se compone de MDD-LoRA (actualizaciones de rango 16, `alpha = 32.0`, fusionadas en tensores BF16 `q_proj`, `v_proj`, `o_proj`, `in_proj_qkv` y `out_proj` de L12 a L39, dejando los 256 expertos MoE en FP8 nativo) y los 34 tensores BF16 de SCLR+HDH. El enrutado en tres niveles ajusta `tau` y los presupuestos de tokens think según el escenario: razonamiento de un turno sin herramientas (`tau = 0.640`, presupuesto soft/hard 6500/7200 tokens), harness de CLI y ejecución de código con 1-2 herramientas (bucle restringido a spans think para mantener deterministas los argumentos JSON de tool calls) y flujos agénticos con 3 o más herramientas (`ag_tau = 0.652` en turnos tempranos hasta 8192 tokens de prompt, con presupuestos de seguimiento de 1250/1650 tokens y 460/650 tras 5 turnos con herramientas). No se detalla en la model card el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés, japonés y chino.
- Razonamiento con modo think y presupuestos de convergencia intrínsecos ajustables por escenario.
- Recurrencia latente adaptativa por token: hasta 4 pasadas sobre las capas centrales en tokens inciertos, con halting temprano cuando la divergencia es baja.
- Tool calling y function calling, con bucle restringido a spans think en harness de CLI y ejecución de código para mantener deterministas los argumentos JSON.
- Flujos agénticos multi-turno y multi-herramienta con enrutado de umbrales específico para 3 o más herramientas.
- Razonamiento matemático y científico de frontera (evaluado en AIME 2026, ArXivMath-1126, GPQA Diamond y HLE Diamond).
- Generación y edición de código (evaluado en LiveCodeBench v6, SWE-bench Pro y Terminal-Bench 4.1).
- Despliegue nativo en vLLM con FP8 y CUDA graphs por piezas.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con presupuestos de tokens think reducidos (460/650 tokens tras 5 turnos con herramientas), lo que abarata el coste por turno en diálogos largos con llamadas a herramientas.
- Agentes de CLI y ejecución de código: con 1-2 herramientas, el bucle de recurrencia se restringe a spans think, de modo que los argumentos JSON de las tool calls permanecen deterministas y el agente puede integrarse en harness de terminal o CI/CD sin reintentos por salidas malformadas.
- Razonamiento matemático y científico: el modo adaptativo mejora AIME 2026 (86,67 % frente a 80,00 % del base en xhigh) y GPQA Diamond (85,56 % frente a 82,22 %), adecuado para asistencia en resolución de problemas y verificación de derivaciones.
- Ingeniería de software asistida: SWE-bench Pro al 60,00 % y LiveCodeBench v6 al 54,67 % permiten usarlo en pipelines de revisión de parches y generación de tests, con la ventaja de un tiempo de tarea medio de 169,16 s frente a 302,29 s del base en xhigh.
- Despliegue en servidor con VRAM limitada: al ser FP8 nativo con expertos en FP8 y adaptadores BF16 pequeños (121,2 MB + 48,7 MB), cabe en una GPU de 96 GB como la RTX PRO 6000 Blackwell usada en las evaluaciones, con margen para KV cache y CUDA graphs.
- Evaluación comparativa de técnicas de razonamiento latente: el repositorio publica tanto el checkpoint fusionado como los adaptadores separados, lo que permite a investigadores reproducir el modo `T=1` (bucle desactivado) frente al adaptativo y aislar el efecto de SCLR/HDH.
- Asistentes multilingües en inglés, japonés y chino: cubre los tres idiomas declarados para tareas de generación y razonamiento, aunque no hay evaluación por idioma publicada.

## Benchmarks y rendimiento

Evaluaciones del autor en FP8 nativo sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), con vLLM 0.35.0rc1, `max_tokens = 16384`, `temperature = 1.0`, `top_p = 0.95`, `top_k = 20` y 3 semillas por ítem.

Suite de desarrollo de 5 pilares (8 benchmarks, 591 rollouts puntuados por modelo):

| Métrica | Qwen4 base (xhigh) | Qwen4 base (low) | Swift-Qwen4 (xhigh) | ALL-Qwen4 (T=1) | ALL-Qwen4 (adaptativo) |
|---|---:|---:|---:|---:|---:|
| Precisión macro 5 pilares | 39,04 % | 41,18 % | 40,10 % | 40,31 % | **41,60 %** |
| Tokens think medios | 12.202,5 | 8.443,2 | 10.098,5 | 4.457,0 | **4.399,7** (-63,94 %) |
| Tokens think medianos | 10.769,0 | 3.073,0 | 6.238,0 | 4.636,0 | **4.724,0** (-56,13 %) |
| Capped dentro de think | 33,84 % | 25,55 % | 28,26 % | 0,00 % | **0,00 %** |
| Tiempo medio de tarea | 302,29 s | 238,66 s | 271,83 s | 166,91 s | **169,16 s** (1,787x) |
| Pasadas medias por token E[T_t] | 1,0000 | 1,0000 | 1,0000 | 1,0000 | **1,0003** |

Desglose por benchmark (media de 3 semillas):

| Benchmark | Pilar | Rollouts | Qwen4 (xhigh) | Qwen4 (low) | Swift-Qwen4 (xhigh) | ALL-Qwen4 (T=1) | ALL-Qwen4 (adaptativo) |
|---|---|---:|---:|---:|---:|---:|---:|
| AIME 2026 | Math 2026 | 45 | 80,00 % | 82,22 % | 82,22 % | 73,33 % | **86,67 %** |
| ArXivMath-1126 | Math 2026 | 75 | 0,00 % | 0,00 % | 0,00 % | **4,00 %** | 1,33 % |
| GPQA Diamond | Frontier Science | 90 | 82,22 % | 83,33 % | 80,00 % | 80,00 % | **85,56 %** |
| HLE Diamond | Frontier Science | 90 | 7,78 % | 8,89 % | 7,78 % | 7,78 % | **11,11 %** |
| LiveCodeBench v6 | SWE & Code | 75 | 46,67 % | 50,67 % | **56,00 %** | 54,67 % | 54,67 % |
| SWE-bench Pro | SWE & Code | 60 | 45,00 % | **60,00 %** | 58,33 % | **60,00 %** | **60,00 %** |
| tau2-Bench | Multi-turn Tool | 60 | **63,33 %** | **63,33 %** | 58,33 % | 61,67 % | 58,33 % (61,67 % con enrutado por niveles) |
| Terminal-Bench 4.1 | Ter... | — | — | — | — | — | — |

Nota: la información proporcionada se corta en la fila de Terminal-Bench 4.1, por lo que sus resultados no están disponibles. Los resultados de ArXivMath-1126 son muy bajos en todos los modelos (0-4 %), lo que sugiere que la tarea está fuera de su alcance en esta configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamaño del repositorio es de 60,4 GB (33 shards safetensors en FP8 más adaptadores), pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU usada en las evaluaciones: NVIDIA RTX PRO 6000 Blackwell Server Edition con 96 GB de VRAM en FP8 nativo, con `max_tokens = 16384` y CUDA graphs por piezas.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, 5090) ni sobre cuantizaciones adicionales (GGUF, AWQ, GPTQ).
- Opciones de despliegue: vLLM (versión 0.35.0rc1 en las evaluaciones, librería declarada `vllm`); no se mencionan llama.cpp, Ollama ni TGI, y el formato FP8 nativo con adaptadores BF16 sugiere que el camino soportado es vLLM.
- Latencia y throughput: el autor reporta tiempo medio de tarea de 169,16 s en la suite de 5 pilares (frente a 302,29 s del base en xhigh), con E[T_t] = 1,0003 pasadas medias por token, lo que indica que el bucle latente rara vez añade pasadas extra en promedio. No hay cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro 5 pilares | Tokens think medios | Licencia |
|---|---|---|---|---|---|
| ALL-Qwen4-35B-A3B-FP8 (adaptativo) | 35B totales / 3B activos (no verificado) | No disponible | 41,60 % | 4.399,7 | Apache 2.0 |
| Qwen4-35B-A3B-FP8 (xhigh) | 35B totales / 3B activos (no verificado) | No disponible | 39,04 % | 12.202,5 | Apache 2.0 (según base) |
| Qwen4-35B-A3B-FP8 (low) | 35B totales / 3B activos (no verificado) | No disponible | 41,18 % | 8.443,2 | Apache 2.0 (según base) |
| Swift-Qwen4-35B-A3B-FP8 (xhigh) | 35B totales / 3B activos (no verificado) | No disponible | 40,10 % | 10.098,5 | No disponible |

No se dispone de datos de contexto ni de otros modelos comparables fuera de la familia Qwen4 en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir del identificador 35B-A3B.
- Los benchmarks son autoinformados por el autor (3 semillas, 591 rollouts) y no hay evaluación independiente; algunos resultados de ArXivMath-1126 son muy bajos (0-4 %) en todos los modelos.
- En tau2-Bench el modo adaptativo rinde peor que el base (58,33 % frente a 63,33 %) salvo con el enrutado por niveles (61,67 %), lo que indica sensibilidad al umbral `tau` en flujos multi-turno con herramientas.
- El bucle latente solo está soportado en vLLM con CUDA graphs por piezas; no hay evidencia de funcionamiento en otros motores de inferencia.
- Solo se declaran inglés, japonés y chino; no hay evaluación por idioma publicada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un fine-tune de Qwen4-35B-A3B-FP8 y conviene verificar las condiciones del modelo base en su repositorio.
- Riesgo de alucinación no cuantificado en la model card; los resultados de HLE Diamond (11,11 %) y ArXivMath-1126 (1,33 %) muestran límites claros en tareas de razonamiento científico y matemático de frontera.
- La información de la model card se corta en la fila de Terminal-Bench 4.1, por lo que faltan resultados de ese benchmark y de los pilares restantes.
- El repositorio tiene solo 20 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zerolith-semantics/ALL-Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
