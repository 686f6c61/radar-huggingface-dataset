# SyzygyResearch/Majorana-1-GGUF

## Resumen

Majorana 1 GGUF es la versión cuantizada a pesos GGUF de Majorana 1, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por SyzygyResearch y distribuido bajo licencia Apache 2.0. El modelo es un derivado cuantizado de Inkling-2-Mini (Thinking Machines), del que conserva los 26,07 mil millones de parámetros de texto, y se ofrece en dos variantes de compresión extrema: 1,5 bits por peso (Majorana 1S, 5,01 GB) y 1,716 bits por peso (Majorana 1, 5,71 GB).

Su relevancia radica en la densidad de inteligencia: consigue retener el 99,9 % de la puntuación media global del modelo original (medida sobre 14 benchmarks) con un tamaño de pesos empaquetados de 4,89-5,59 GB, lo que permite ejecutar un modelo de 26B parámetros en una única GPU de consumo. La contrapartida es que requiere un fork específico de llama.cpp (SyzygyResearch/llama.cpp-mach), ya que el llama.cpp estándar carece de las operaciones necesarias para decodificar estos pesos.

La fecha de creación del repositorio (diciembre de 2026) y el número de descargas (11.818) indican una adopción temprana moderada. El pipeline no está declarado y los idiomas soportados no están disponibles en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), derivada de Inkling-2-Mini |
| Parametros totales | 26,07B (parámetros de texto); 2.810.117.459 en metadatos del Hub (posiblemente parámetros activos o empaquetados) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en los comandos de la model card; no se declara un máximo oficial) |
| Tipos de cuantizacion | 1,5 bpw (Majorana 1S) y 1,716 bpw (Majorana 1, por defecto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base SyzygyResearch/Majorana-1) |

## Arquitectura y entrenamiento

Majorana 1 es una cuantización del modelo Inkling-2-Mini de Thinking Machines, que emplea una arquitectura mixture-of-experts con 26,07B parámetros de texto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica el número de expertos ni los parámetros activos por token.

La innovación técnica destacable es el esquema de cuantización a 1,5-1,716 bits por peso, que reduce los pesos empaquetados a 4,89-5,59 GB. Para decodificar estos pesos se necesita el fork llama.cpp-mach, que implementa las operaciones de códec ausentes en llama.cpp estándar. El camino rápido de decodificación es CUDA, optimizado para Ampere, Hopper y Blackwell; otros backends ejecutan las operaciones de códec en CPU. La model card menciona soporte de decodificación especulativa mediante el drafter DSpark oficial de Inkling-2-Mini (archivo `mtp.safetensors`), exportable con el conversor del fork.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento matemático y de código, evidenciado por benchmarks como AIME 2025/2026, MATH-500, HumanEval+, MBPP+ y GSM8K.
- Capacidades agénticas: Terminal-Bench 2.1, AutomationBench 1.0.6 y DeepSWE v1.1, con uso de agentes como Claude Code.
- Tool calling / function calling: BFCL v3 evaluado (67,01).
- Seguimiento de instrucciones: IFEval e IFBench evaluados.
- Razonamiento multi-paso y de sentido común: MuSR evaluado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y API compatible con OpenAI vía `llama-server`.
- Decodificación especulativa con el drafter DSpark de Inkling-2-Mini.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana de contexto de 32.768 tokens (configurable en los comandos de ejemplo), suficiente para hilos largos con historial e instrucciones de sistema. Su tamaño de 5,7 GB permite desplegarlo en una sola GPU de consumo.
- Generación de código en producción: con HumanEval+ de 94,51 y MBPP+ de 96,56, puede integrarse en pipelines de CI/CD para revisión, generación de tests o autocompletado, sirviendo una API compatible con OpenAI mediante `llama-server`.
- Agentes autónomos de terminal: Terminal-Bench 2.1 de 76,11 y AutomationBench 1.0.6 de 55,67 lo hacen adecuado para tareas de automatización de shell y flujos multi-paso con hasta 50 pasos por tarea.
- Agentes de ingeniería de software: DeepSWE v1.1 de 46,73 con Claude Code como agente y contexto de 512K BF16 KV, útil para tareas de parcheo y resolución de issues en entornos de desarrollo.
- Razonamiento matemático y educativo: AIME 2025 de 95,83 y MATH-500 de 98,20 permiten usarlo en tutores o generadores de problemas con verificación.
- Despliegue en hardware limitado: la variante 1S (5,01 GB, 1,5 bpw) permite ejecutar un modelo de 26B parámetros en GPUs de consumo con 8 GB de VRAM, algo inviable con pesos BF16.
- Servicio local con tool calling: BFCL v3 de 67,01 y soporte `--jinja` en llama-server permiten exponer function calling a aplicaciones locales sin depender de APIs en la nube.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden únicamente a la variante de 1,716 bits por peso. La retención se calcula como la puntuación de Majorana 1 dividida por la de Inkling-2-Mini original, ejecutados con el mismo harness, ajustes y tareas.

| Benchmark | Tareas | Majorana 1 | Original | Retención |
|---|---:|---:|---:|---:|
| DeepSWE v1.1 | 107 | 46,73 | 40,19 | 116,3 % |
| Terminal-Bench 2.1 | 60 x 3 | 76,11 | 78,33 | 97,2 % |
| AutomationBench 1.0.6 | 600 | 55,67 | 58,92 | 94,5 % |
| AIME 2025 | 30 x 8 | 95,83 | 94,58 | 101,3 % |
| HumanEval+ | 164 | 94,51 | 93,90 | 100,6 % |
| GSM8K | 1.319 | 95,68 | 95,22 | 100,5 % |
| MATH-500 | 500 | 98,20 | 98,20 | 100,0 % |
| MBPP+ | 378 | 96,56 | 96,56 | 100,0 % |
| BFCL v3 | 4.441 | 67,01 | 67,01 | 100,0 % |
| AIME 2026 | 30 x 8 | 95,00 | 96,25 | 98,7 % |
| MMLU-Redux | 5.700 | 89,44 | 90,93 | 98,4 % |
| IFEval | 541 | 91,13 | 92,98 | 98,0 % |
| IFBench | 300 | 71,67 | 73,67 | 97,3 % |
| MuSR | 756 | 64,95 | 67,99 | 95,5 % |
| Media núcleo (11 EvalScope) | | | | 99,1 % |
| Media agéntica (3 suites) | | | | 102,6 % |
| Media global (14 benchmarks) | | | | 99,9 % |

Condiciones: harness idéntico, `temperature = 1.0`, AIME 2025/2026 promediado sobre 8 repeticiones por problema, IFEval prompt-strict, IFBench prompt-loose. Terminal-Bench 2.1 con Terminus 2, 3 ensayos por tarea y 4 horas por tarea. AutomationBench 1.0.6 con hasta 50 pasos por tarea y puntuación según la regla de Artificial Analysis. DeepSWE v1.1 con Claude Code como agente, contexto KV de 512K en BF16 y hasta 90 minutos por tarea. Todas las pruebas se ejecutaron sobre `vllm/vllm-openai:inkling-2-mini` sin decodificación especulativa.

La model card advierte de comparar las dos columnas entre sí y no con puntuaciones publicadas bajo otros agentes o límites de contexto. No hay datos de benchmarks para la variante 1S (1,5 bpw). La comparación con Bonsai 2.5 y Qwen se presenta en gráficos de densidad de inteligencia, pero los valores numéricos de esos modelos no están disponibles en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para Majorana 1S (pesos empaquetados de 4,89 GB) y 5,6 GB para Majorana 1 (5,59 GB), más overhead de contexto KV y activaciones.
- GPU recomendadas: el camino rápido de decodificación es CUDA, optimizado para Ampere, Hopper y Blackwell (por ejemplo, A100, H100, RTX 30/40/50). Otros backends ejecutan las operaciones de códec en CPU.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM, gracias a los 4,89-5,59 GB de pesos empaquetados.
- Opciones de despliegue: llama.cpp-mach (fork obligatorio, con `llama-cli` y `llama-server`), API compatible con OpenAI mediante `llama-server --jinja`. El llama.cpp estándar no es compatible. Para benchmarks se usó `vllm/vllm-openai:inkling-2-mini`, pero la model card no confirma que vLLM pueda cargar directamente el GGUF.
- Latencia y throughput: no disponible. La model card solo indica que existe un camino rápido CUDA y soporte de decodificación especulativa con el drafter DSpark (`--spec-type draft-dspark --spec-draft-n-max 3`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Majorana 1 (1,716 bpw) | 26,07B (MoE) | 32.768 (ejemplo) | Apache 2.0 | GGUF en HF; requiere llama.cpp-mach | Retención del 99,9 % frente a Inkling-2-Mini |
| Majorana 1S (1,5 bpw) | 26,07B (MoE) | 32.768 (ejemplo) | Apache 2.0 | GGUF en HF; requiere llama.cpp-mach | 4,89 GB empaquetados, 12,5 % menos que Majorana 1; benchmarks no publicados |
| Inkling-2-Mini (original) | 26,07B (MoE) | no disponible | no disponible | safetensors en HF (thinkingmachines) | Modelo base; referencia de retención |
| Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | no disponible | GGUF en HF (prism-ml) | Comparado en gráficos de densidad de inteligencia; valores numéricos no disponibles |

La model card compara Majorana 1S con Bonsai 2.5 y Qwen en gráficos de puntuación media por GB, pero no proporciona los números de esos modelos en el texto, por lo que no es posible una comparativa cuantitativa detallada.

## Limitaciones y advertencias

- Requiere el fork SyzygyResearch/llama.cpp-mach; llama.cpp estándar no puede decodificar estos pesos.
- El camino rápido de decodificación es CUDA; otros backends ejecutan las operaciones de códec en CPU, con la penalización de rendimiento correspondiente.
- Los benchmarks publicados corresponden solo a la variante de 1,716 bpw; no hay datos de rendimiento para la variante 1S.
- La model card advierte de no comparar las puntuaciones con las publicadas bajo otros agentes o límites de contexto.
- Los idiomas soportados no están disponibles; no se puede asumir cobertura multilingüe.
- Los sesgos conocidos no están documentados.
- Riesgo de alucinación: no documentado; como modelo generativo de 26B parámetros, es esperable en tareas abiertas, pero no hay evaluación publicada.
- El contexto máximo oficial no está declarado; los 32.768 tokens aparecen solo como valor de ejemplo en los comandos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar la licencia del modelo base Inkling-2-Mini, que no está disponible en la información proporcionada.
- El pipeline no está declarado en los metadatos del Hub.
- La fecha de creación (diciembre de 2026) y el volumen de descargas (11.818) indican un modelo reciente con validación comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SyzygyResearch/Majorana-1-GGUF
- Modelo base: https://huggingface.co/SyzygyResearch/Majorana-1
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp: https://github.com/SyzygyResearch/llama.cpp-mach
- Descarga Majorana 1S (1,5 bpw): https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/1.5bpw/Majorana-1-1.5bpw.gguf?download=true
- Descarga Majorana 1 (1,716 bpw): https://huggingface.co/SyzygyResearch/Majorana-1-GGUF/resolve/main/Majorana-1.gguf?download=true
- Pesos empaquetados Majorana 1S: https://huggingface.co/SyzygyResearch/Majorana-1/tree/1.5bpw
- Pesos empaquetados Majorana 1: https://huggingface.co/SyzygyResearch/Majorana-1/tree/main
- Informe de benchmarks de Bonsai 2.5: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF#benchmarks
