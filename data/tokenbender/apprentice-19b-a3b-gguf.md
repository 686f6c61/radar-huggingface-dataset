# TokenBender/Apprentice-19B-A3B-GGUF

## Resumen

Apprentice 19B A3B es un modelo derivado de Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B activos, publicado por el usuario TokenBender en Hugging Face. El autor lo presenta como un especialista "agentic y de investigación en ML" obtenido mediante una técnica propia llamada Chantless, que combina poda física de expertos con asignación de precisión mixta por tensor. El resultado es un checkpoint con la mitad de expertos por capa (256 → 128) y un tamaño efectivo de 18,9B parámetros totales manteniendo los 3B activos del modelo base.

La propuesta central es reducir drásticamente el coste de despliegue: el autor declara un "core" de 11,2 GB en VRAM a 2,50 bits por peso y un fichero GGUF total de 22,72 GB, frente a los ~70 GB en BF16 del padre. La ventana de contexto nativa del padre (1M tokens) queda recortada a 196K tokens con KV en f16 en una GPU de 24 GB. El modelo se distribuye únicamente en formato GGUF y requiere una compilación parcheada de llama.cpp con soporte para el decodificador especulativo DFlash2.

Es relevante ahora porque ejemplifica una tendencia de 2025-2026: destilar subredes funcionales de modelos MoE grandes mediante poda selectiva de expertos en lugar de cuantización uniforme, buscando preservar capacidades concretas (agentes, código, MLE) a un coste de memoria mucho menor. No obstante, la ficha se basa exclusivamente en la model card del autor y carece de validación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con poda de expertos y precisión mixta |
| Parámetros totales | 18,9B (según model card); 39.401.452.672 en safetensors del repo (dato de la plataforma, no coincide con la card) |
| Parámetros activos | 3B |
| Longitud de contexto | 196K tokens (KV f16 en GPU de 24 GB); padre: 1M nativo |
| Tipos de cuantización | GGUF con mezcla de precisiones (2,50 bpw de media en el core, sin pesos de 2 bits según el autor); PLE en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 24,0 GB; fichero total 22,72 GB según la card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 256 expertos por capa y 3B parámetros activos. El autor no entrena desde cero ni hace fine-tuning clásico: aplica el framework Chantless, que primero identifica la subred responsable de la capacidad objetivo usando datos de sesiones agentic y de ML engineering recogidos en un "pi harness". Después asigna presupuestos de bits (de 8 a 0, donde 0 implica poda) a toda la red, de modo que la subred se selecciona con el mínimo presupuesto posible que maximiza la concordancia con el modelo base.

La poda es física: la mitad de los expertos de cada capa se elimina (256 → 128). Los tensores restantes se asignan con un algoritmo denominado Robinhood, descrito por el autor como un método que "roba capacidad de una comunidad de subred" para reasignar precisión. El resultado declarado es un core de 11,20 GB a 2,50 bits por peso, con una tabla PLE (probablemente embeddings posicionales o de vocabulario, el autor no lo detalla) de 11,52 GB en IQ4_NL que puede residir en RAM o VRAM. No se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; el proceso es de compresión, no de entrenamiento adicional. La decodificación especulativa se delega en un drafter DFlash2 convertido desde RadixArk/Qwen4-35B-A3B-Dflash2, con `n_max` de 4 o 5 según la variante.

## Capacidades

- Generación de texto conversacional, con modo "no-think" rápido y modo thinking con control de esfuerzo (`low`, `high`, `xhigh`) mediante `chat_template_kwargs`.
- Razonamiento agentic multi-paso orientado a tareas de terminal, repositorios y automatización.
- Codificación y trabajo en terminal: los benchmarks reportados son Terminal-Bench, DeepSWE, NL2Repo y FrontierCode.
- Ingeniería de ML (MLE): el autor declara que la subred se extrajo con datos de sesiones MLE, lo que sugiere especialización en tareas de este dominio.
- Tool calling y function calling: el modelo se presenta como "agentic" y el arranque recomendado usa `--jinja`, lo que implica soporte de plantillas de chat con herramientas.
- Capacidades multimodales: el padre Qwen4-35B-A3B reporta GPQA, VideoIndex, Chartography y HealthBench Pro, pero no se confirma que estas capacidades sobrevivan a la poda en Apprentice.
- Multilingüismo: no disponible (la card no lista idiomas).
- Decodificación especulativa integrada mediante DFlash2 con llama.cpp parcheado.

## Casos de uso

- Agentes de terminal y automatización de shell: el modelo reporta 73,33 en Terminal-Bench 2.1 (pass@3) y está pensado para ejecutar comandos, interpretar salidas y corregir errores en bucles multi-paso. Su tamaño de 22,7 GB permite desplegarlo en una sola GPU de 24 GB.
- Reparación y navegación de repositorios (NL2Repo, 48,2 pass@3): útil para tareas de generación de código a partir de lenguaje natural y localización de ficheros en proyectos grandes, aprovechando la ventana de 196K tokens para incluir varios ficheros en contexto.
- Asistente de ingeniería de ML: dado que la subred se extrajo con datos MLE, encaja en flujos de experimentación (escritura de scripts de entrenamiento, ajuste de hiperparámetros, depuración de pipelines) siempre que se valide su comportamiento real.
- Automatización de flujos de trabajo de oficina (AutomationBench-AA, 58,5): orquestación de tareas con tool calling en entornos tipo agente.
- Despliegue en estaciones de trabajo con GPU consumer: con 11,2 GB de core más tabla PLE, cabe en RTX 3090, 4090 o L4 (24 GB) y en RTX 5090 (32 GB) con `--lazy-mode off` para mantener todo en VRAM.
- Servicio de inferencia de bajo coste con decodificación especulativa: 70 tok/s en L4 y 225 tok/s en RTX 5090 según el autor, adecuado para prototipos interactivos o entornos de desarrollo donde el throughput importa más que la paridad exacta con el modelo base.
- Evaluación comparativa de técnicas de poda: útil como referencia para investigadores que quieran reproducir o auditar el enfoque Chantless frente a cuantizaciones convencionales.

## Benchmarks y rendimiento

Resultados `pass@3` reportados por el autor para Apprentice 19B A3B:

| Benchmark | Apprentice 19B A3B (pass@3) |
|---|---:|
| Terminal-Bench 2.1 | 73,33 |
| DeepSWE v1.1 | 62,2 |
| NL2Repo | 48,2 |
| Terminal-Bench 4.1 | 20,4 |
| APEX Agents v1.1 | 60,1 |
| AutomationBench-AA | 58,5 |

Referencia del padre Qwen/Qwen4-35B-A3B publicada por el autor (no reevaluada sobre Apprentice):

| Benchmark | Padre |
|---|---:|
| DeepSWE v1.1 | 61,8 |
| NL2Repo | 51,7 |
| Terminal-Bench 4.1 | 21,2 |
| APEX Agents v1.1 | 59,0 |
| AutomationBench-AA | 57,9 |
| GPQA | 86,9 |
| VideoIndex | 52,9 |
| HealthBench Pro | 47,4 |
| Chartography | 27,8 |
| FrontierCode-AA 2.0 | 16,1 |
| Work360 | 42,9 |
| AA-Briefcase v1.1 | 1486 |

Advertencia: las cifras de Apprentice no proceden de una evaluación independiente y el autor no detalla el protocolo (número de muestras, temperatura, versión del harness). Algunas comparaciones son inconsistentes (Terminal-Bench 2.1 frente a 4.1, con resultados muy dispares) y no se aportan intervalos de confianza. No se han publicado resultados de benchmarks verificados de forma externa en la información disponible.

## Requisitos de hardware

- VRAM del core: 11,20 GB según el autor (2,50 bpw, sin pesos de 2 bits).
- Tabla PLE: 11,52 GB en IQ4_NL, ubicable en RAM o VRAM.
- Fichero GGUF total: 22,72 GB; el repo de Hugging Face ocupa 24,0 GB.
- GPU de 24 GB (L4, RTX 3090, RTX 4090): configuración recomendada con `--lazy-mode on`, KV en f16, contexto 196K y DFlash2; ~20 GB de VRAM y ~70 tok/s en L4.
- GPU de 32 GB o más (RTX 5090): `--lazy-mode off` para mantener el fichero completo en VRAM; 225 tok/s de media según el autor.
- Drafter especulativo: `dflash2-bf16.gguf` (801 MB, `n_max=4`) o `dflash2-q8_0.gguf` (431 MB, `n_max=5`, 70,2 tok/s en L4).
- Software: llama.cpp con el parche Chantless Qwen4 (commit `59b71652`); el autor no menciona soporte en vLLM, TGI ni Ollama.
- Ajustes de muestreo sugeridos: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apprentice 19B A3B | 18,9B / 3B (según card) | 196K en 24 GB | Apache-2.0 | GGUF | Poda de expertos + precisión mixta; sin validación externa |
| Qwen/Qwen4-35B-A3B (padre) | 35B / 3B | 1M nativo | Apache-2.0 (según card) | safetensors, GGUF | Referencia de capacidades; ~70 GB BF16 / ~21 GB en 4 bits |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

La comparación con el padre es la única sustentada por datos de la card. No se aportan cifras de modelos competidores de tamaño similar (por ejemplo, otros MoE de ~20-35B con 3B activos) porque no están en la información disponible.

## Limitaciones y advertencias

- La model card la firma el propio autor de la poda; no hay evaluación independiente de los benchmarks ni del proceso Chantless.
- Discrepancia de parámetros: la plataforma reporta 39.401.452.672 parámetros en safetensors, mientras la card afirma 18,9B. Es una inconsistencia que conviene resolver antes de confiar en las cifras de memoria.
- La poda de la mitad de expertos puede degradar capacidades no medidas (multimodalidad, matemáticas, idiomas distintos del inglés); no se aportan evaluaciones en esas áreas.
- El contexto útil baja de 1M a 196K tokens y solo con KV en f16 en 24 GB; ventanas mayores requieren más VRAM o cuantización de KV con posible pérdida de calidad.
- Requiere una compilación parcheada de llama.cpp (commit concreto); no es compatible con versiones estándar ni con otros motores sin trabajo adicional.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo, filtrado de datos ni evaluaciones de seguridad.
- Idiomas soportados no declarados; no se garantiza un rendimiento adecuado en castellano.
- Aunque la licencia es Apache-2.0, conviene verificar las obligaciones de atribución del modelo base Qwen4-35B-A3B y del drafter DFlash2 de RadixArk antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de adopción y de validación por la comunidad.
- La fecha de creación (2026-12-05) y el nombre del modelo base (Qwen4) no son verificables con fuentes independientes en la información disponible; tratar las cifras como declaraciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/TokenBender/Apprentice-19B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Demo 3D interactiva (Chladni explorer): https://huggingface.co/spaces/TokenBender/Apprentice-19B-A3B-Bowl
- Artículo sobre Chantless: https://deusexperiments.com/research/how-do-models-lose-weight-without-crying/
