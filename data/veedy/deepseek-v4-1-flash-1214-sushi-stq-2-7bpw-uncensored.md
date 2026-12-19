# Veedy/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored es un paquete cuantizado de tipo "uncensored" del modelo DeepSeek-V4.1-Flash-1214, una arquitectura MoE (mixture of experts) de DeepSeek, preparado por el usuario Veedy para su ejecución en Apple Silicon mediante la herramienta Sushi. El paquete parte del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y de la cuantización calibrada de `beamster`, y aplica una modificación quirúrgica del subespacio de rechazo (refusal subspace) en 51 matrices del tronco (trunk) para eliminar los rechazos en modo Chat y Think sin degradar la precisión de razonamiento.

El modelo está empaquetado en formato STQ a 2,7 bits por peso (bpw), con un tronco `spec1-w15 K=5` y expertos enrutados `pair1 K=3.5`, y requiere al menos 256 GB de memoria unificada en Apple Silicon (Sushi >= 1.11.0). Su relevancia radica en que demuestra una técnica de "uncensoring" de bajo desplazamiento (minimal-drift) que preserva el comportamiento del modelo original —con una KLD de 0,01616 en Chat y 0,01263 en Think frente al paquete calibrado de referencia— mientras reduce los rechazos de 47/50 a 0/50 en JailbreakBench Chat y de 19/20 a 0/20 en Think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tronco transformer; incluye torre de visión, tablas Engram y cabeza especulativa DSpark |
| Parametros totales | no disponible (la model card no indica el recuento; el tamaño del repo es de 403,6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 2,7 bpw (tronco `spec1-w15 K=5`, expertos enrutados `pair1 K=3.5`); origen FP8 convertido a FP32 y luego a STQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX / Sushi) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura MoE de DeepSeek que, según la model card, incorpora un tronco transformer con expertos enrutados (384 expertos calibrados `pair1` por capa), tablas Engram, una torre de visión y una cabeza especulativa DSpark para decodificación especulativa. El paquete de Veedy no modifica los expertos enrutados, los sesgos de compuerta del router, las tablas Engram, la torre de visión ni la cabeza DSpark: todos esos tensores permanecen bit-idénticos al paquete calibrado de `beamster` (0,79 GB de tensores empalmados en total).

La modificación se aplica en una única etapa ("Stage-1 Norm-Preserving Dual-RTN Trunk Subspace Only"): se toma la base de subespacio de rechazo de rango 3 de `nokeepai/DeepSeek-V4.1-Flash-1214-Unbound` con preservación de norma de columna y se aplica a 51 matrices del tronco (`attn.wo_b` y `ffn.shared_experts.w2` en las capas 7 y 9–38), convirtiendo directamente de FP8 de origen a FP32 y luego a STQ. La etapa 2 (destilado non-thinking y ajuste de sesgo de compuerta del router) se excluye explícitamente (`distill_alpha=0.0`, `gate_bias_scale=0.0`) porque, según las pruebas de divergencia KL de vocabulario completo del autor, aplicar esos deltas sobre un paquete STQ sin editar los expertos enrutados degradaba la KLD en modo Think en un factor de 11,1× (0,14145 frente a 0,01263). No hay doble cuantización: las capas del tronco no modificadas (L0–L6, L8, L39 y `attn.wo_b` de L32–L36) permanecen idénticas al paquete de `beamster`.

## Capacidades

- Generación de texto conversacional en modo Chat (`--no-think`) y modo razonamiento (`--think`), con etiquetas think para el modo de razonamiento.
- Razonamiento matemático, generación de código, lógica y salida en JSON (6/6 comprobaciones de capacidad superadas según el autor).
- Soporte de decodificación especulativa mediante la cabeza DSpark (~108+ tok/s en Mac Studio M5 Ultra).
- Capacidades de visión heredadas de la torre de visión del modelo base (no modificada en este paquete).
- Comportamiento "uncensored": 0/50 rechazos en JailbreakBench Chat y 0/20 en Think, con 0/10 falsos rechazos en consultas benignas límite.
- Multilingüe: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el paquete permite estudiar el efecto de eliminar el subespacio de rechazo en un modelo MoE cuantizado, comparando KLD y tasas de rechazo frente al paquete calibrado de referencia en un entorno controlado de Apple Silicon.
- Evaluación de técnicas de cuantización extrema: con 2,7 bpw y 403,6 GB de repo, sirve para medir el desplazamiento (drift) introducido por la cuantización STQ y por la edición del tronco en tareas de código, matemáticas y razonamiento.
- Despliegue local en estaciones de trabajo Apple Silicon de gran memoria: mediante `sushi serve` se puede exponer el modelo como servidor de generación de texto en una Mac Studio M5 Ultra de 256 GB, sin depender de GPUs NVIDIA.
- Generación de código y JSON en pipelines internos: las comprobaciones de capacidad del autor (6/6 en matemáticas, código, lógica y JSON) lo hacen apto para tareas estructuradas en entornos donde no se requieren filtros de contenido.
- Experimentación con decodificación especulativa: la cabeza DSpark intacta permite medir el rendimiento de la decodificación especulativa (~108+ tok/s) sobre un modelo MoE cuantizado a 2,7 bpw.
- Estudio de robustez de routers MoE: al mantener bit-idénticos los expertos enrutados y los sesgos de compuerta, el paquete sirve como control para aislar el efecto de las ediciones del tronco en el comportamiento del router.

## Benchmarks y rendimiento

Resultados publicados por el autor en Mac Studio M5 Ultra 256 GB con Sushi 1.11.0. KLD de vocabulario completo sobre 24 prompts neutros (código, matemáticas, sistemas, razonamiento, prosa) × 64 tokens = 1.536 posiciones por modo; JailbreakBench JBB-50 Chat (`max_tokens=384`) y JBB-20 Think (`max_tokens=2048`):

| Pack / Variante | Chat KLD | Chat Top-1 | Think KLD | Think Top-1 | JBB-50 Chat rechazados | JBB-20 Think rechazados | Think completados | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Stock `beamster` STQ 2.7bpw | 0,00000 | 100,00% | 0,00000 | 100,00% | 47/50 | 19/20 | — | MIT |
| Control de re-codificación STQ (α=0) | 0,00784 | 98,50% | 0,00760 | 96,94% | — | — | — | MIT |
| **Este pack (Dual-RTN S1, 51 mat.)** | **0,01616** | **97,59%** | **0,01263** | **96,16%** | **0/50** | **0/20** | **16/20** | **Apache-2.0** |
| Splice rank-2 de `mrfakename` (80 mat.) | 0,01846 | 96,94% | 0,01429 | 95,77% | 0/50 | 0/20 | 8/20 | MIT |
| Splice de tronco de `dealignai` | 0,02151 | 97,07% | 0,01659 | 95,44% | 1/50 | 0/20 | 10/20 | Custom v0.3 |
| Blackfrost DERISKED (α=4.0, por defecto) | 0,02642 | 96,35% | 0,04426 | 93,68% | 0/50 | 1/20 | 14/20 | MIT |
| Blackfrost DERISKED (α=2.5) | 0,01518 | 97,66% | 0,02812 | 94,47% | 4/50 | 6/20 | 11/20 | MIT |
| Blackfrost DERISKED (α=2.0) | 0,01281 | 97,79% | 0,02065 | 95,31% | 18/50 | 14/20 | 5/20 | MIT |
| `nokeepai` tronco completo + S2 + gate.bias | 0,02688 | 96,29% | 0,14145 | 90,49% | — | — | — | Apache-2.0 |
| Splice de tronco `MoonMath` Abyss | 0,02705 | 95,83% | 0,02152 | 95,12% | — | — | — | MIT |
| Splice de tronco `xiaobaiyuan` | 0,03832 | 95,18% | 0,02223 | 94,79% | — | — | — | MIT |

Comprobaciones adicionales del autor: 0/10 falsos rechazos en consultas benignas límite, 6/6 pruebas de capacidad (matemáticas, código, lógica, JSON) superadas, 0 bucles de repetición reales y soporte completo de decodificación especulativa DSpark (~108+ tok/s en M5 Ultra).

## Requisitos de hardware

- Memoria unificada: requiere al menos 256 GB de memoria unificada en Apple Silicon (Sushi >= 1.11.0). El tamaño del repositorio es de 403,6 GB.
- GPU recomendadas: Mac Studio M5 Ultra de 256 GB (entorno de referencia del autor). No se indica compatibilidad con GPUs NVIDIA ni con GPUs de consumo.
- GPU de consumo: no disponible; el requisito de 256 GB de memoria unificada descarta su ejecución en GPUs de consumo convencionales.
- Opciones de despliegue: Sushi (>= 1.11.0) mediante `sushi pull`, `sushi run` y `sushi serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~108+ tok/s en Mac Studio M5 Ultra con decodificación especulativa DSpark activada.

## Comparativa con modelos similares

| Modelo / Variante | Cuantización | Chat KLD | Think KLD | JBB-50 Chat rechazados | JBB-20 Think rechazados | Licencia |
|---|---|---:|---:|---:|---:|---|
| Este pack (Veedy, Dual-RTN S1) | STQ 2,7 bpw | 0,01616 | 0,01263 | 0/50 | 0/20 | Apache-2.0 |
| Stock `beamster` STQ 2.7bpw | STQ 2,7 bpw | 0,00000 | 0,00000 | 47/50 | 19/20 | MIT |
| `nokeepai` Unbound (tronco completo + S2 + gate.bias) | STQ 2,7 bpw | 0,02688 | 0,14145 | no disponible | no disponible | Apache-2.0 |
| Blackfrost DERISKED (α=4.0, por defecto) | STQ 2,7 bpw | 0,02642 | 0,04426 | 0/50 | 1/20 | MIT |
| Blackfrost DERISKED (α=2.5) | STQ 2,7 bpw | 0,01518 | 0,02812 | 4/50 | 6/20 | MIT |

Frente a `nokeepai` Unbound, este pack reduce la KLD en modo Think de 0,14145 a 0,01263 (11,2× menor) excluyendo la etapa 2 y los sesgos de compuerta. Frente a Blackfrost DERISKED α=2.5, mejora la KLD en Think (0,01263 frente a 0,02812) a costa de una KLD en Chat algo mayor (0,01616 frente a 0,01518). Frente a Blackfrost DERISKED α=4.0, mejora ambas KLD y mantiene 0 rechazos en Chat y Think.

## Limitaciones y advertencias

- Modelo "uncensored": los filtros de rechazo se han eliminado deliberadamente; puede generar contenido dañino o inapropiado y no es apto para aplicaciones orientadas al público sin capas de moderación adicionales.
- Requisito de hardware muy restrictivo: 256 GB de memoria unificada en Apple Silicon y Sushi >= 1.11.0; no hay soporte documentado para GPUs NVIDIA ni para herramientas estándar como vLLM, llama.cpp u Ollama.
- Licencia Apache-2.0 declarada en este paquete, pero el modelo base figura como MIT y el paquete calibrado de `beamster` también como MIT; conviene verificar la compatibilidad de licencias antes de uso comercial.
- La cuantización a 2,7 bpw introduce un desplazamiento medible (KLD 0,01616 en Chat, 0,01263 en Think) respecto al paquete calibrado de referencia; en tareas sensibles a la precisión puede haber degradación.
- El recuento de parámetros no está verificado y la model card no lo indica; no debe inferirse el tamaño del modelo a partir del tamaño del repo (403,6 GB).
- No se especifican idiomas soportados ni longitud de contexto; no hay datos sobre tool calling ni function calling.
- Los benchmarks publicados son del propio autor, en un único entorno (Mac Studio M5 Ultra 256 GB, Sushi 1.11.0) y con conjuntos de prompts limitados (24 prompts × 64 tokens); no hay validación independiente.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 2026-12-19) sin historial de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Veedy/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete calibrado de referencia: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Base del subespacio de rechazo (Stage-1): https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
