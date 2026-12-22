# obito97/cheap-sft-a1-qwen35-2b-lora-r64

## Resumen

`obito97/cheap-sft-a1-qwen35-2b-lora-r64` es un adaptador LoRA publicado en Hugging Face por el usuario obito97, entrenado sobre el modelo base `Qwen/Qwen3.5-2B` mediante el framework `cheap-sft` (basado en TRL v1.20.0). No es un modelo completo, sino un artefacto PEFT de 0.2 GB que debe combinarse con los pesos del modelo base para su uso en inferencia.

El adaptador se ha entrenado con un objetivo de SFT agéntico (*agentic-sft*), es decir, ajuste supervisado orientado a tareas de seguimiento de instrucciones, llamadas a funciones y razonamiento multi-paso. La configuración LoRA emplea rango 64 y alpha 128 sobre 12 módulos objetivo, incluyendo proyecciones de atención y de las capas MLP, así como módulos específicos del bloque de atención lineal de la arquitectura Qwen3.5 (`in_proj_z`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`).

Su relevancia radica en que documenta un flujo de entrenamiento reproducible y de bajo coste (822 pasos, 65.5 M de tokens acumulados, 4 GPUs, 35 minutos de reloj) con resultados verificados en benchmarks de instrucciones y funciones, además de una advertencia importante sobre cómo servir correctamente el adaptador en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B; transformer con atención lineal (módulos `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) |
| Parametros totales | No disponible para el adaptador; parámetros no-embedding del base indicados en el run: 1.373.265.728 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento se realizó con secuencias de 16K) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el checkpoint fusionado se genera en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA); se recomienda fusionar a BF16 para servir |

Configuración LoRA concreta: `r=64`, `alpha=128`, módulos objetivo `['q_proj', 'in_proj_z', 'k_proj', 'in_proj_a', 'o_proj', 'v_proj', 'in_proj_b', 'in_proj_qkv', 'out_proj', 'up_proj', 'down_proj', 'gate_proj']`. Auditoría de integridad: 372 tensores, 186 tensores LoRA-B, norma L2 total 64,152231, norma L2 de LoRA-B 10,040127.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 entrenado con TRL v1.20.0 dentro del proyecto `cheap-sft`. El modelo base es `Qwen/Qwen3.5-2B`, cuya arquitectura incluye módulos de atención lineal además de las proyecciones estándar de atención y MLP, lo que se refleja en los módulos objetivo del adaptador.

El entrenamiento se ejecutó en modo LoRA con DDP sobre 4 procesos (world_size=4), 3 épocas, 822 pasos globales y un total acumulado de 65.537.649 tokens, con secuencias de 16K. La duración fue de 2.146 s de tiempo de reloj, con 8.696,7 tokens/s por GPU y 34.786,8 tokens/s agregados, y un 22,97 % de MFU. El consumo de VRAM por GPU fue de 8,579 GiB asignados (9,121 GiB reservados), lo que indica que el entrenamiento cabe en GPUs de gama media-alta con precisión mixta. No se documentan detalles sobre la composición del dataset, ni si hubo RLHF o DPO; el tag `agentic-sft` sugiere datos orientados a agentes y llamadas a herramientas.

## Capacidades

- Generación de texto y seguimiento de instrucciones (IFEval 55,0 %/61,2 % en modo nothink, según la model card).
- Llamada a funciones y herramientas (BFCL 80,2 %, con 85,0 % en `live_irrel`).
- Razonamiento matemático (GSM8K 72,0 %).
- Comportamiento agéntico y multi-paso, coherente con el entrenamiento `agentic-sft`.
- Modo de razonamiento "nothink" evaluado explícitamente (se mencionan etiquetas think en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistentes de atención al cliente con llamadas a herramientas: el adaptador mejora el seguimiento de instrucciones y el uso de funciones (BFCL 80,2 %), lo que permite integrarlo en flujos donde el modelo debe consultar APIs de pedidos, devoluciones o estado de cuenta antes de responder.
- Automatización de agentes en pipelines internos: con un modelo base de 2B y un adaptador de 0.2 GB, se puede desplegar en entornos con recursos limitados para tareas de enrutamiento de peticiones, extracción estructurada y ejecución de acciones encadenadas.
- Generación de código asistida en IDE o CI: el modelo puede recibir instrucciones y emitir código o comandos, y su tamaño permite ejecutarlo en GPUs de consumo o incluso CPU con cuantización del modelo fusionado.
- Evaluación de calidad de datos de entrenamiento: el artefacto incluye métricas de auditoría (normas L2 de LoRA-B y totales) y un resumen de benchmark reproducible, útil como referencia para comparar recetas de SFT de bajo coste.
- Clasificación y extracción de información en documentos: el contexto de entrenamiento de 16K permite procesar documentos largos para resumir, etiquetar o extraer campos, siempre que se valide el comportamiento en el dominio concreto.
- Prototipado de agentes con presupuesto reducido: el coste de entrenamiento documentado (4 GPUs, ~36 minutos, 65,5 M de tokens) lo convierte en una plantilla para experimentar con ajuste fino de modelos pequeños antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card (test_163 ciego, checkpoint fusionado en BF16, k=5):

| Benchmark | Este adaptador | Base Qwen3.5-2B | Modelo oficial |
|---|---|---|---|
| SmolDataEnvs (test_163, k=5) | 44,05 % | 13,99 % | 35,46 % |
| IFEval (nothink, layer-0) | 55,0 % / 61,2 % | No disponible | No disponible |
| BFCL (live_irrel) | 80,2 % (85,0 %) | No disponible | No disponible |
| GSM8K | 72,0 % | No disponible | No disponible |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento LoRA consumió 8,579 GiB por GPU con 4 procesos. Para inferencia del modelo fusionado en BF16, un modelo de 2B requiere aproximadamente 4-5 GB de VRAM más overhead de contexto; con cuantización de 4 bits bajaría a unos 2-3 GB (estimación orientativa, no confirmada en la información).
- GPUs recomendadas: no especificadas; el entrenamiento se realizó con 4 GPUs en un contenedor NGC PyTorch 25.11 (CUDA 13.0), lo que sugiere GPUs de centro de datos o gama alta con al menos 10 GB de VRAM por unidad.
- GPU de consumo: no confirmado, pero el tamaño del modelo base (2B) hace plausible su ejecución en RTX 3060/4060/4090 con cuantización.
- Opciones de despliegue: la model card advierte explícitamente de no servir el LoRA sin fusionar en vLLM 0.32.0 con `Qwen3_5ForConditionalGeneration`, porque se ignoran silenciosamente las claves `base_model.model.model.layers.*`. Se debe fusionar a BF16 con `scripts/training/merge_lora.py` antes de servir. No se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 34.786,8 tokens/s agregados con 4 GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test_163) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `obito97/cheap-sft-a1-qwen35-2b-lora-r64` | LoRA r=64 sobre 2B | No disponible (entrenado a 16K) | 44,05 % | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 13,99 % | No disponible | Hugging Face |
| Modelo oficial evaluado en la model card | No disponible | No disponible | 35,46 % | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros LoRA agénticos sobre modelos de 2B) más allá de las cifras aportadas por el propio autor.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autónomo: requiere descargar y fusionar `Qwen/Qwen3.5-2B` antes de usarlo.
- Advertencia crítica de despliegue: en vLLM 0.32.0 con `Qwen3_5ForConditionalGeneration`, el LoRA sin fusionar se ignora silenciosamente sin avisos, lo que puede llevar a servir el modelo base sin el ajuste. Es obligatorio fusionar a BF16.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que verificar la licencia del modelo base y del adaptador antes de producción.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks publicados se centran en instrucciones, funciones y matemáticas.
- Sesgos conocidos: no documentados.
- Los resultados de benchmark provienen del propio autor y de un único conjunto de test (test_163); no hay validación independiente.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a1-qwen35-2b-lora-r64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del framework de entrenamiento: https://github.com/pmahdavi/cheap-sft
