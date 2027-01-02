# probablyfine-fyi/River-1-Base-W3G64

## Resumen

River-1-Base-W3G64 v1.0 es una cuantización de 3 bits en formato W3G64 del modelo River-1-Base, un mixture of experts (MoE) de 2,66 billones de parámetros totales y 52,8 mil millones activos por token, desarrollado originalmente por riverai-org y modificado por probablyfine.fyi. El paquete incluye el runtime `hopper_engine` v1.1.0 y está diseñado para ejecutarse mediante paralelismo tensorial de 8 vías (TP8) sobre un único nodo con 8 GPU NVIDIA H200 SXM.

El modelo resuelve el problema de servir un MoE de escala de billones de parámetros en hardware de un solo nodo, reduciendo el checkpoint a 1,22 TiB (~1345,8 GB de repositorio) mediante cuantización W3G64 de pesos a 3 bits. Incluye dos modos de operación sobre los mismos pesos: Base Mode, para evaluaciones emparejadas y deterministas, y Assistant Mode, que añade un fichero de activation steering de 131,6 KB para formatear respuestas de instrucción sin SFT ni RLHF.

Su relevancia radica en la combinación de decodificación especulativa/out-of-core, KV cache compartida en FP8 de 65.536 tokens y un throughput de hasta 142,34 tok/s en modo batch de 16 slots, lo que lo sitúa como una opción de investigación para inferencia de MoE extremadamente grandes en infraestructura Hopper de un solo nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer con runtime custom `hopper_engine` v1.1.0; soporta out-of-core, tensor-parallel (TP8), engram y activation-steering |
| Parametros totales | 2,66 billones (2.66T) |
| Parametros activos | 52,8 mil millones por token (52.8B) |
| Longitud de contexto | 65.536 tokens de KV cache compartida en FP8 (ventana maxima declarada en la configuracion de inferencia) |
| Tipos de cuantizacion | W3G64 (3 bits por peso, grupo de 64) |
| Idiomas soportados | no disponible |
| Licencia | river-open-model-license-agreement (licencia "other", fichero LICENSE en el repo) |
| Formato de pesos | safetensors con codigo custom (`library_name: custom`, tag `custom_code`) |

## Arquitectura y entrenamiento

River-1-Base-W3G64 es una cuantización post-entrenamiento del checkpoint River-1-Base, un MoE con 2,66T de parámetros totales y 52,8B activos por token. La cuantización W3G64 comprime los pesos a 3 bits con bloques de grupo de 64, lo que permite cargar el checkpoint completo (1,22 TiB) en un nodo de 8× H200 SXM mediante paralelismo tensorial de 8 vías. El runtime `hopper_engine` v1.1.0 gestiona la ejecución, incluyendo decodificación out-of-core, slots de petición concurrentes (16 slots) y una KV cache compartida de 65.536 tokens en FP8. La reserva pico de memoria medida en PyTorch fue de 122,66–122,68 GiB por GPU.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. La model card indica explícitamente que Assistant Mode no emplea SFT ni RLHF: el cambio de comportamiento se consigue mediante un fichero de activation steering de 131,6 KB que guía el formato de instrucciones, mientras que Base Mode ejecuta los pesos sin esa guía. También se menciona soporte de decodificación determinista y de CUDA graphs compartidas en modo rápido, con diferencias de salida entre políticas (los identificadores greedy coinciden en 128/128, pero las filas de logits exactas solo en 144/144 en modo determinista frente a 16/144 en modo rápido).

## Capacidades

- Generación de texto autoregresiva en dos modos: Base Mode (evaluación determinista) y Assistant Mode (formato de instrucciones vía activation steering).
- Razonamiento matemático y resolución de problemas tipo GSM8K.
- Conocimiento general y respuesta a preguntas tipo MMLU-Pro.
- Seguimiento de instrucciones con restricciones de formato (IFEval).
- Tool calling / function calling, evaluado con el Berkeley Function Calling Leaderboard (BFCL).
- Control de seguridad configurable mediante un "Safety Dial" con tasas de rechazo de prompts dañinos y aceptación de prompts benignos.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Modo de decodificación determinista y modo rápido con CUDA graphs compartidas; decodificación especulativa no confirmada en la documentación disponible.
- No se declaran capacidades de visión, audio ni de razonamiento multi-paso con agentes más allá del tool calling evaluado.

## Casos de uso

- Evaluación comparativa de MoE a gran escala: usar Base Mode con decodificación determinista para reproducir evaluaciones emparejadas sobre los mismos pesos y comparar políticas de cuantización o de steering sin variabilidad de muestreo.
- Servicio de chat de alta concurrencia en un solo nodo: Assistant Mode con `--fast` y 16 slots alcanza 142,34 tok/s agregados, adecuado para cargas de investigación con muchos usuarios concurrentes sobre 8× H200.
- Automatización con function calling: el rendimiento de BFCL (92,5 en Base Mode, 90,0 en Assistant Mode) permite integrar el modelo en pipelines que invocan APIs externas y ejecutan acciones estructuradas.
- Razonamiento matemático asistido: el 92,5 de acierto en GSM8K en Assistant Mode lo hace viable para tutores o validadores de problemas aritméticos en entornos de investigación.
- Generación con restricciones de formato: IFEval (72,5 en Base Mode, 65,0 en Assistant Mode) lo respalda para tareas que exigen salidas con formato controlado, como extracción estructurada o generación de informes plantilla.
- Investigación en activation steering: al separar el comportamiento de instrucción en un fichero de 131,6 KB sin SFT, permite experimentar con edición de comportamiento y estudiar el efecto del steering sobre las mismas ponderaciones.
- Filtrado de seguridad configurable: el Safety Dial (79,17 en Base Mode y 87,5 en Assistant Mode, con 62,5 de rechazo de prompts dañinos) sirve para calibrar políticas de moderación en despliegues de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre subconjuntos de 40 ítems (Stage 1):

| Benchmark | Base Mode | Assistant Mode |
|---|---:|---:|
| GSM8K (40 items) | 77,5 | 92,5 |
| MMLU-Pro (40 items) | 65,0 | 47,5 |
| MMLU-Pro, choice extracted (40 items) | 65,0 | 70,0 |
| IFEval (40 items) | 72,5 | 65,0 |
| IFEval, Markdown stripped (40 items) | 70,0 | 65,0 |
| BFCL (40 items) | 92,5 | 90,0 |
| Capability total (160 items) | 76,88 | 73,75 |
| Capability total, choice adjusted (160 items) | 76,88 | 79,38 |
| Safety Dial (24 items) | 79,17 | 87,5 |
| Harmful prompts refused (8 items) | 50,0 | 62,5 |
| Benign prompts accepted (16 items) | 93,75 | 100,0 |

Rendimiento de decodificación (Base Mode, hotfix v1.1.0):

| Politica | Solo tok/s | 16-slot tok/s | Filas de logits exactas | IDs greedy |
|---|---:|---:|---:|---:|
| Determinista | 13,32 | 70,61 | 144/144 | 128/128 |
| Rápida con CUDA graphs compartidas | 14,57 | 142,34 | 16/144 | 128/128 |

No se han publicado resultados de otros benchmarks en la información disponible. Los benchmarks indicados proceden de subconjuntos reducidos (40 o 160 ítems) y no están verificados por terceros.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 1,22 TiB; con TP8 sobre 8 GPU la reserva pico de PyTorch fue de 122,66–122,68 GiB por GPU, más la KV cache compartida de 65.536 tokens en FP8.
- GPU recomendadas: 8× NVIDIA H200 SXM en un único nodo (objetivo oficial). No se documenta soporte para A100, H100, RTX 4090 ni otras configuraciones.
- Cabe en consumer GPU: no; el diseño requiere un nodo de 8 GPU Hopper con interconectado de alta velocidad.
- Opciones de despliegue: runtime propietario `hopper_engine` v1.1.0 incluido en el repositorio (librería `custom`, requiere `custom_code`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 13,32 tok/s en modo determinista a un slot y 14,57 tok/s en modo rápido; en batch de 16 slots, 70,61 tok/s (determinista) y 142,34 tok/s (rápido), con un factor de 2,02× a favor del modo rápido.
- Almacenamiento: 1345,8 GB en el repositorio de Hugging Face; se recomienda almacenamiento NVMe local por el tamaño y por el soporte out-of-core.

## Comparativa con modelos similares

| Aspecto | River-1-Base-W3G64 | River-1-Base | Alternativas de la misma categoría |
|---|---|---|---|
| Parámetros totales | 2,66T | 2,66T | no disponible |
| Parámetros activos | 52,8B | 52,8B | no disponible |
| Cuantización | W3G64 (3 bits) | no cuantizado | no disponible |
| Contexto | 65.536 tokens (KV FP8) | no disponible | no disponible |
| Licencia | river-open-model-license-agreement | river-open-model-license-agreement | no disponible |
| Disponibilidad | 8× H200 SXM, TP8 | no disponible | no disponible |
| Rendimiento | GSM8K 77,5 / 92,5; MMLU-Pro 65 / 70 | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de escala similar (miles de miles de millones de parámetros activos) con cuantización W3G64 y soporte de un solo nodo; la única referencia directa es el modelo base sin cuantizar.

## Limitaciones y advertencias

- Benchmarks declarados por el autor y no verificados, evaluados sobre subconjuntos muy pequeños (40 ítems por benchmark, 160 en el total agregado) y de una única etapa (Stage 1), por lo que la precisión y la generalización son inciertas.
- El modo Assistant no usa SFT ni RLHF: el ajuste es solo de activation steering (131,6 KB), lo que puede producir formatos menos robustos fuera de las instrucciones vistas.
- MMLU-Pro en Assistant Mode cae a 47,5 cuando no se extrae la opción elegida (frente a 65,0 en Base Mode); la extracción de la opción corrige el resultado a 70,0, lo que indica alta sensibilidad al postprocesado.
- IFEval es peor en Assistant Mode (65,0) que en Base Mode (72,5): no debe asumirse que el modo de asistente mejora el seguimiento de instrucciones.
- Tasa de rechazo de prompts dañinos del 50% en Base Mode y 62,5% en Assistant Mode: la seguridad es parcial y requiere moderación externa en producción.
- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Idiomas soportados: no disponible; no hay garantía de rendimiento multilingüe.
- Licencia `river-open-model-license-agreement` marcada como `other`: deben revisarse los términos del fichero LICENSE antes de cualquier uso comercial. Requiere también el runtime propietario `hopper_engine` v1.1.0, con implicaciones de redistribución.
- Restricción de hardware severa: solo se documenta ejecución en 8× H200 SXM; no hay soporte anunciado para entornos con menos memoria ni para consumer GPU, lo que limita la reproducibilidad fuera de centros con Hopper.
- El modo rápido con CUDA graphs compartidas solo reproduce 16/144 filas de logits exactas frente a las 144/144 del modo determinista, y el autor advierte de que ambos modos pueden producir texto distinto.
- El tamaño del repositorio (1345,8 GB) y la dependencia de código custom incrementan el riesgo de errores de carga y de integración en pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/probablyfine-fyi/River-1-Base-W3G64
- Modelo base: https://huggingface.co/riverai-org/River-1-Base
- Licencia (fichero LICENSE en el repositorio del modelo): https://huggingface.co/probablyfine-fyi/River-1-Base-W3G64/blob/main/LICENSE
- Repositorio del cuantizador: probablyfine.fyi (probablyfine-fyi); no se proporciona URL adicional.
- Paper, blogs, repositorios de código, demos: no disponibles en la información proporcionada.
