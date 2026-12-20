# rezraf/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino (finetune) del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, desarrollado por el usuario rezraf y publicado en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4, orientado a ciberseguridad defensiva, seguridad de aplicaciones (AppSec) y operaciones de blue team: generación y revisión de reglas YARA y Sigma, triaje de alertas SOC y análisis de logs de seguridad. El modelo es bilingüe inglés/ruso y se distribuye bajo licencia MIT.

El modelo se publica en formato BF16 fusionado, acompañado de cuantizaciones GGUF (Q4_K_M, IQ4_XS, IQ3_XXS), una variante NVFP4 para Basalt en GPUs Blackwell (SM_120), una variante FP8, soporte para Apple Silicon MLX y un LoRA opcional `cyber_ru_fix` de rango 1 para despliegues estrictamente en ruso. Incluye además un drafter especulativo propio denominado Cyber-DFlash2, entrenado on-policy sobre trayectorias del propio modelo v4, que según el autor aporta una aceleración de 2,48× frente a decodificación estándar.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: tareas de seguridad verificables y con métricas held-out propias (SecBench, Rook-SecOps, SecLog-Bench y una suite ejecutable de AppSec en Python), con resultados declarados por el autor y no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (`qwen4_moe`), con Gated DeltaNet congelado en el ajuste bilingüe |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (Basalt), FP8, GGUF (Q4_K_M, IQ4_XS, IQ3_XXS), MLX (Apple Silicon) |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4, FP8, MLX, LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen4 MoE de 35B parámetros totales y 3B activos, según la nomenclatura del repositorio, ajustado sobre la variante sin censura de AtomicChat. El pipeline declarado es `image-text-to-text`, aunque la model card no detalla capacidades de visión más allá de esa etiqueta. El ajuste se realizó con LoRA sobre un conjunto de datos que incluye trazas de codificación y depuración (`DSFFGFG456/fable-5-coding-and-debugging-traces`), decisiones SecOps (`nuhmanpk/rook-secops-decisions`), razonamiento de código (`nvidia/OpenCodeReasoning`), matemáticas (`open-r1/OpenR1-Math-220k`), function calling (`Archangel-system/glaive-function-calling-v2-openai-native`), conversación general (`HuggingFaceTB/smoltalk`) y conocimiento de ciberseguridad (`secbench-hf/SecBench`).

El ajuste bilingüe inglés/ruso se entrenó sobre 6.464 conversaciones nativas con el codificador `Qwen4ChatEncoder`, con una pérdida de validación que descendió de 0,9622 a 0,4443 y con la capa Gated DeltaNet congelada al 100 %. El autor declara ausencia de fugas de caracteres CJK o cirílicos no rusos en el modelo fusionado y en la cuantización IQ3_XXS. Adicionalmente, se entrenó un drafter especulativo Cyber-DFlash2 durante 2.500 pasos sobre 1.736 trayectorias on-policy del propio modelo v4, con 5 capas de taps HC y logits top-32 del profesor. El modelo incorpora además el MTP "1207" de Alibaba (diciembre) según la model card.

## Capacidades

- Generación de texto y razonamiento técnico en inglés y ruso.
- Conocimiento especializado en ciberseguridad: reglas YARA, reglas Sigma, triaje de alertas SOC, análisis de logs y operaciones de blue team.
- Generación de código, en particular Python orientado a AppSec verificable.
- Soporte de tool calling / function calling (entrenado con Glaive Function Calling v2).
- Razonamiento multi-paso y uso en agentes, con un drafter especulativo específico para llamadas a herramientas.
- Capacidades multilingües limitadas a inglés y ruso, con un LoRA opcional `cyber_ru_fix` para despliegues estrictamente en ruso.
- Decodificación especulativa integrada mediante Cyber-DFlash2 (hasta 745 t/s en NVFP4 según el autor).
- Etiquetas think para modo de razonamiento (mencionadas en la model card como protocolo nativo de Qwen4).

## Casos de uso

- Triaje de alertas SOC: el modelo clasifica alertas y decisiones SecOps con una precisión declarada del 97,4 % en BF16 y del 100 % en Q4_K_M sobre un conjunto held-out de 77 entidades disjuntas, lo que lo hace adecuado para preclasificar alertas antes de la revisión humana.
- Generación de reglas YARA y Sigma: el modelo produce reglas de detección defensiva a partir de descripciones de amenazas, aprovechando el ajuste específico en ciberseguridad y el vocabulario técnico en inglés y ruso.
- Revisión de código con foco en AppSec: con un pass@1 del 83,3 % en BF16 y del 87,5 % en Q4_K_M sobre 24 tareas ejecutables de Python, puede integrarse en pipelines de CI/CD para detectar y corregir vulnerabilidades en código Python.
- Análisis de logs de seguridad: el modelo procesa logs balanceados para clasificación de incidentes, aunque con una precisión declarada del 38,9 % en BF16 (7× sobre la base sin ajustar), por lo que debe usarse como asistente y no como clasificador autónomo.
- Asistencia DFIR bilingüe inglés/ruso: el ajuste bilingüe con ejemplos curados de DFIR y SOC permite atender equipos que operan en ambos idiomas sin fugas de caracteres entre alfabetos.
- Despliegue en GPUs Blackwell con Basalt NVFP4: con 21,32 GiB de VRAM y 11,52 GiB de RAM PLE, el modelo cabe en una GPU consumer de gama alta Blackwell y alcanza 745 t/s con el drafter Cyber-DFlash2.
- Despliegue en Apple Silicon: la variante MLX permite ejecutar el modelo en equipos Mac con memoria unificada.
- Automatización de agentes de seguridad: el soporte de tool calling y el drafter optimizado para llamadas a herramientas (6,251 frente a 3,017 del drafter de referencia) lo hacen adecuado para agentes que consultan APIs de SIEM o SOAR.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Tarea | Métrica | BF16 | Q4_K_M (llama-server) |
|---|---|---|---|---|
| SecBench EN (200 MCQ held-out) | Conocimiento de ciberseguridad | Accuracy | 80,0 % | 82,5 % |
| Rook-SecOps (77 entidades disjuntas) | Triaje SOC/SecOps | Accuracy | 97,4 % | 100,0 % |
| SecLog-Bench-216 (72 logs, effort=off) | Triaje de logs de seguridad | Accuracy | 38,9 % | no disponible |
| Suite Python AppSec (24 tareas) | Generación de código ejecutable | pass@1 | 83,3 % | 87,5 % |

Rendimiento del drafter Cyber-DFlash2 declarado por el autor: 5,186 de media frente a 4,251 de RadixArk (+22,0 %) y 4,783 de dari-ai/DFlash2-Agent (+8,4 %) en 5 categorías held-out no vistas; 6,251 en llamadas a herramientas frente a 3,017. Velocidad declarada: 745 / 1108 / 455 t/s (2,48× sobre 310 t/s en decodificación estándar) en Basalt v0.8.0 NVFP4 con 21,32 GiB de VRAM y 11,52 GiB de RAM PLE.

## Requisitos de hardware

- VRAM estimada: 21,32 GiB en NVFP4 (Basalt) más 11,52 GiB de RAM PLE según el autor; el repositorio ocupa 308,5 GB en total (incluye todas las variantes).
- GPU recomendadas: NVIDIA Blackwell (SM_120) para NVFP4 con Basalt v0.8.0 o superior; GPUs con suficiente VRAM para BF16 (no especificada en la información disponible) o para las cuantizaciones GGUF.
- Cabe en GPU consumer: sí, en GPUs Blackwell de gama alta con la variante NVFP4; las variantes GGUF Q4_K_M, IQ4_XS e IQ3_XXS permiten despliegue en GPUs con menos VRAM.
- Opciones de despliegue: Basalt v0.8.0+ (NVFP4), llama.cpp b13145 (GGUF), Apple Silicon MLX, FP8, transformers.
- Latencia y throughput: 745 / 1108 / 455 t/s con Cyber-DFlash2 en NVFP4 según el autor; 310 t/s en decodificación estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (este) | 35B totales / 3B activos (no verificado) | no disponible | SecBench 80,0 % BF16 / 82,5 % Q4; Rook-SecOps 97,4 % BF16 | MIT | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B totales / 3B activos (según nombre) | no disponible | SecLog-Bench 5,6 % (base sin ajustar, según el autor) | no disponible | Hugging Face |
| RadixArk (drafter de referencia) | no disponible | no disponible | 4,251 de media en categorías held-out (según el autor) | no disponible | no disponible |
| dari-ai/DFlash2-Agent (drafter de referencia) | no disponible | no disponible | 4,783 de media en categorías held-out (según el autor) | no disponible | Hugging Face |

No se dispone de comparativas con modelos generalistas de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El rendimiento en triaje de logs de seguridad (SecLog-Bench) es bajo (38,9 % en BF16), por lo que no es fiable como clasificador autónomo en ese escenario.
- El modelo está ajustado sobre una base "uncensored", lo que puede implicar una menor adherencia a salvaguardas de seguridad en dominios ajenos a la ciberseguridad defensiva.
- El soporte multilingüe se limita a inglés y ruso; no hay datos sobre otros idiomas.
- El modelo está orientado explícitamente a ciberseguridad defensiva (blue team); su uso ofensivo no está avalado por el autor y puede tener implicaciones legales.
- La longitud de contexto no está disponible en la información proporcionada.
- El pipeline declarado es `image-text-to-text`, pero la model card no detalla capacidades de visión; no debe asumirse soporte multimodal sin verificación.
- El tamaño de 35B/3B activos proviene del nombre del modelo y el recuento de parámetros no está verificado por el autor.
- La licencia MIT permite uso comercial, pero el modelo base tiene licencia no disponible en la información proporcionada, lo que puede afectar a la redistribución.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Benchmark SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
- Dataset Rook-SecOps: https://huggingface.co/datasets/nuhmanpk/rook-secops-decisions
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset Glaive Function Calling v2: https://huggingface.co/datasets/Archangel-system/glaive-function-calling-v2-openai-native
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset fable-5 coding traces: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
