# nightmedia/Qwen3.6-35B-A3B-Mirage-Deckard-mxfp8-mlx

## Resumen

Qwen3.6-35B-A3B-Mirage-Deckard-mxfp8-mlx es un modelo de lenguaje de tipo mezcla de expertos (MoE) obtenido mediante la fusión de dos modelos derivados de la familia Qwen3.6: nightmedia/Qwen3.6-35B-A3B-Mirage y DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune. Lo publica el usuario nightmedia en Hugging Face bajo licencia Apache 2.0, y su propósito es combinar las capacidades de razonamiento y el matiz conversacional de ambos linajes en un único checkpoint experimental. Cuenta con 35.107.181.936 parámetros totales (35B) y, según la nomenclatura A3B, 3 mil millones de parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño.

La versión aquí descrita está cuantizada en formato mxfp8 para el ecosistema MLX de Apple, con un tamaño de repositorio de 36,7 GB. La model card declara soporte para inglés, chino, japonés y español, y un pipeline image-text-to-text, aunque la información disponible no detalla la torre de visión ni su entrenamiento multimodal. El modelo se presenta como experimental, orientado a investigación, generación de código, matemáticas y conversación multi-turno, e incorpora un mecanismo de alternancia de razonamiento mediante etiquetas think en la plantilla de chat.

Es relevante ahora porque ejemplifica la práctica de la comunidad de fusionar checkpoints especializados (merge de modelos) para obtener capacidades híbridas sin reentrenar desde cero, y porque ofrece una ruta de despliegue en hardware Apple Silicon mediante MLX con una cuantización de 8 bits que mantiene un equilibrio razonable entre perplejidad y memoria. No obstante, se trata de un artefacto de autor individual, con escasa validación externa y sin benchmarks estándar publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen3_5_moe / qwen3_6), con torre multimodal declarada en el pipeline |
| Parametros totales | 35.107.181.936 (35B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (esta versión); el linaje Mirage documenta además bf16, q8-hi y mxfp4 |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 36,7 GB), orientado a MLX |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, heredada de la familia Qwen3.6. El modelo no se entrena desde cero: es una fusión (merge) de nightmedia/Qwen3.6-35B-A3B-Mirage y DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune, y la model card enumera además una lista extensa de modelos participantes en el linaje, entre ellos shunzou05/TerminalHorizon-35B-A3B, thomsonreuters/Thomson-1.0-Small, nightmedia/Qwen3.6-35B-A3B-Fable-Holo3.1, nightmedia/Qwen3.6-35B-A3B-FSM, Qwen/Qwen-AgentWorld-35B-A3B, orcarouter/Nex-N2.5-mini-Uncensored y Jiunsong/SuperQwen-AgentWorld-35B-A3B-abliterated. La herramienta de fusión citada es mergekit.

Los componentes de origen se describen como destilados, ajustados por instrucciones con SFT y LoRA, y con capacidad de cadena de pensamiento larga (long-cot). La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la plantilla de chat fija de froggeric/Qwen-Fixed-Chat-Templates, que intercepta las etiquetas think en el prompt de sistema o de usuario, las elimina del contexto y alterna el modo de razonamiento; se añaden además etiquetas para gestionar el flag preserve_thinking. La cuantización mxfp8 se orienta al runtime MLX de Apple.

## Capacidades

- Generación de texto conversacional multi-turno con instrucciones de sistema.
- Razonamiento con cadena de pensamiento larga y modo de pensamiento alternable mediante etiquetas think.
- Matemáticas y disciplinas STEM, según los tags del autor.
- Generación y asistencia de código, con tags de coding y research.
- Capacidad multimodal declarada (pipeline image-text-to-text), aunque sin detalle de la torre de visión en la información disponible.
- Soporte multilingüe en inglés, chino, japonés y español.
- Capacidades de agente y razonamiento multi-paso inferidas de los tags y de los modelos participantes (AgentWorld), no verificadas de forma independiente.
- Estilo con matiz de humor y fábula (tags fable, humour) procedente del linaje Deckard.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo puede mantener diálogos con contexto de sistema e instrucciones, alternando el modo de razonamiento con etiquetas think para respuestas rápidas o deliberadas según la tarea.
- Razonamiento matemático y STEM asistido: adecuado para resolver problemas paso a paso activando el modo de pensamiento largo, útil en entornos de investigación y docencia.
- Generación y revisión de código en flujos de desarrollo: puede integrarse en editores o scripts para explicar fragmentos, proponer parches y documentar, aprovechando su entrenamiento en coding.
- Prototipado de agentes experimentales: los tags y modelos participantes de tipo AgentWorld sugieren uso en pipelines de razonamiento multi-paso, aunque requiere validación propia antes de producción.
- Atención al cliente en varios idiomas: cubre inglés, chino, japonés y español, lo que permite desplegar un asistente multilingüe en un único checkpoint.
- Investigación sobre fusión de modelos: sirve como caso de estudio reproducible de mergekit y de cuantización mxfp8 en MLX para comparar perplejidad y memoria frente a los componentes de origen.
- Despliegue en Apple Silicon: al estar empaquetado para MLX en mxfp8, encaja en estaciones de trabajo Mac con memoria unificada amplia para experimentación local sin GPU dedicada.

## Benchmarks y rendimiento

La model card incluye evaluaciones propias en tareas tipo ARC, BoolQ, HellaSwag, OpenBookQA, PIQA y WinoGrande, junto con perplejidad, memoria pico y tokens por segundo. Se reproducen a continuación los datos del modelo fusionado y de sus componentes.

| Modelo / cuantización | ARC | ARC-e | BoolQ | HellaSwag | OBKQA | PIQA | WinoGrande | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|---|---|---|---|---|---|---|
| Mirage-Deckard mxfp8 | 0,675 | 0,867 | 0,901 | 0,773 | 0,446 | 0,814 | 0,733 | 3,712 ± 0,022 | 42,65 GB | 1615 |
| Mirage bf16 | 0,677 | 0,868 | 0,903 | 0,770 | 0,454 | 0,820 | 0,714 | 3,765 ± 0,023 | 76,22 GB | 1697 |
| Mirage q8-hi | 0,675 | 0,867 | 0,903 | 0,771 | 0,458 | 0,820 | 0,720 | 3,763 ± 0,023 | 45,89 GB | 1670 |
| Mirage mxfp8 | 0,677 | 0,876 | 0,906 | 0,771 | 0,454 | 0,819 | 0,717 | 3,776 ± 0,023 | 42,65 GB | 1480 |
| Mirage mxfp4 | 0,672 | 0,857 | 0,901 | 0,773 | 0,460 | 0,814 | 0,699 | 3,968 ± 0,025 | 25,33 GB | 1728 |
| Heavy-Deckard mxfp8 | 0,614 | 0,785 | 0,895 | — | — | — | — | 3,952 ± 0,025 | 42,65 GB | 1498 |
| Qwen3.6-35B-A3B-Instruct mxfp8 (baseline) | 0,581 | 0,757 | 0,892 | 0,751 | 0,428 | 0,803 | 0,688 | 5,138 ± 0,037 | 42,65 GB | 1201 |
| Qwen3.6-35B-A3B-Instruct mxfp4 (baseline) | 0,586 | 0,767 | 0,886 | 0,751 | 0,428 | 0,798 | 0,681 | 5,158 ± 0,037 | 25,33 GB | 1355 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son autoinformados por el autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM/memoria estimada: 42,65 GB de memoria pico en mxfp8 según la model card; la variante bf16 del componente Mirage requiere 76,22 GB y mxfp4 baja a 25,33 GB.
- GPU recomendadas: no se especifican en la información disponible; el formato MLX está pensado para Apple Silicon con memoria unificada. Para GPUs NVIDIA equivalentes haría falta una adaptación de runtime no descrita.
- Cabe en consumer GPU: no en GPUs de consumo típicas por el requisito de ~43 GB en mxfp8; la variante mxfp4 (~25 GB) podría ajustarse en GPUs de 24-32 GB solo con adaptación de runtime, no disponible en la información.
- Opciones de despliegue: MLX (formato nativo de esta versión); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint en la información disponible.
- Latencia y throughput: 1615 tokens/s en mxfp8 para el modelo fusionado, frente a 1697 en bf16, 1480 en mxfp8 del componente Mirage y 1201 del baseline Instruct mxfp8, según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Mirage-Deckard (este) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face, MLX mxfp8 | Merge experimental; perplejidad 3,712 en mxfp8 |
| nightmedia/Qwen3.6-35B-A3B-Mirage | 35B | 3B | no disponible | Apache 2.0 (según linaje) | Hugging Face | Componente de origen; perplejidad 3,776 en mxfp8 |
| DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune | 35B | 3B | no disponible | no disponible | Hugging Face | Componente de origen; perplejidad 3,952 en mxfp8 |
| Qwen3.6-35B-A3B-Instruct (baseline) | 35B | 3B | no disponible | no disponible | Hugging Face | Referencia del autor; perplejidad 5,138 en mxfp8 |

## Limitaciones y advertencias

- Modelo experimental de autor individual: los benchmarks son autoinformados y no han sido verificados de forma independiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; el modo de pensamiento largo puede producir cadenas de razonamiento plausibles pero incorrectas.
- La fusión de múltiples linajes (incluidos checkpoints abliterated y uncensored) puede introducir comportamientos inconsistentes o sesgos no documentados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- Cobertura idiomática limitada a en, zh, ja y es; el rendimiento en español no está cuantificado.
- La capacidad multimodal declarada (image-text-to-text) no está documentada en detalle; no debe asumirse paridad con modelos de visión consolidados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos participantes del linaje antes de redistribuir.
- El formato mxfp8 está atado a MLX; el despliegue en GPUs NVIDIA requiere conversión y runtime no descritos.
- La model card incluye contenido narrativo y solicitudes de donación ajenos a la evaluación técnica; no constituyen garantías de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Mirage-Deckard-mxfp8-mlx
- Modelo base Mirage: https://huggingface.co/nightmedia/Qwen3.6-35B-A3B-Mirage
- Modelo base Heavy-Deckard: https://huggingface.co/DavidAU/Qwen3.6-35B-A3B-Heavy-Deckard-Fine-Tune
- Plantilla de chat fija: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Apoyo al autor: https://buymeacoffee.com/nightmedia
