# Some-thy/Honor-MARL-Qwen3-8B-ATGRPO

## Resumen

Honor-MARL-Qwen3-8B-ATGRPO es un conjunto de adaptadores LoRA y datasets publicados por el usuario Some-thy como entregable de la fase 1 del sistema multiagente "Honor MARL". Se construye sobre el modelo base Qwen/Qwen3-8B y aplica una cadena de entrenamiento en dos etapas: primero un SFT de "CoEvoke Thinking" con etiquetas think activadas, y después un entrenamiento de refuerzo con AT-GRPO (una variante de GRPO) en un esquema de doble LoRA con dos roles diferenciados, `reasoning_generator` y `tool_generator`, que colaboran durante 4 turnos.

El objetivo es mejorar el razonamiento matemático de Qwen3-8B mediante un protocolo de colaboración multiagente: un agente razona y otro actúa como generador de herramientas, intercambiando mensajes en una ventana de 4 turnos con `enable_thinking=true`. El paquete incluye los adaptadores ganadores del "round 3" de RL, los datasets de matemáticas libres de filtración (zero-leakage) y los manifiestos de verificación SHA-256.

Es relevante porque documenta de forma reproducible una receta de RL multiagente sobre un modelo de 8B con resultados medidos en cuatro benchmarks estándar (AIME24, AIME25, MATH500, OlympiadBench), y porque el autor verifica explícitamente la ausencia de solapamiento entre los datos de entrenamiento y los conjuntos de test. El repo es pequeño (0,4 GB) porque solo contiene los adaptadores LoRA, no los pesos completos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptadores LoRA de bajo rango |
| Parametros totales | 8B (modelo base Qwen3-8B); adaptadores LoRA de ~167 MiB (SFT) y ~83,31 MiB (cada LoRA de RL) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en BF16; el modelo fusionado resultante es BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) + JSONL/Parquet para datasets |

## Arquitectura y entrenamiento

La base es Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. Sobre él se aplica una etapa de SFT con LoRA de rango `r=16` y `alpha=32`, durante 2 épocas con `lr=1e-5` sobre 672 trayectorias de entrenamiento y 38 de validación, con pérdida de evaluación que baja de 0,9030 a 0,6975. Esta etapa produce el adaptador `sft_v1_lora`, que se puede fusionar con el modelo base mediante `scripts/merge_sft_lora.py` (unos 45 segundos en CPU) para reconstruir un checkpoint BF16 de 15,26 GiB en 4 shards y 399 tensores.

La segunda etapa es un entrenamiento de refuerzo con AT-GRPO en configuración de doble LoRA (L2). El rol `reasoning_generator` se entrena con recompensa de precisión pura (`+2.0 / 0.0`) y `G=8`, `LR=1.5e-5`, manteniendo congelado el segundo adaptador. El rol `tool_generator` se entrena con 30 pasos de AT-GRPO L2. Los dos adaptadores resultantes tienen 252/252 tensores `lora_B` no nulos, con normas ‖B‖₂ de 1,1417 y 1,6352 respectivamente, y una distancia entre ambos de ‖lora_1 − lora_2‖₂ = 2,0013. El protocolo de evaluación usa 4 turnos, `MAX_RESP=8192`, `temp=0.6` y cero errores de ejecución.

## Capacidades

- Razonamiento matemático con modo thinking activado (`enable_thinking=true`), incluyendo problemas de competición tipo AIME y OlympiadBench.
- Colaboración multiagente en 4 turnos entre un generador de razonamiento y un generador de herramientas.
- Generación de texto y razonamiento de cadena larga mediante etiquetas think.
- Tool calling en el sentido de que uno de los roles (`tool_generator`) produce invocaciones o utilidades que el otro rol consume durante el diálogo.
- Ajuste fino eficiente en parámetros mediante LoRA, apto para reentrenamiento sobre el mismo esqueleto.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación en RL multiagente: el paquete permite reproducir la receta SFT + AT-GRPO L2 sobre Qwen3-8B con los datasets y manifiestos incluidos, útil para estudiar cómo la colaboración entre dos roles mejora el razonamiento matemático.
- Evaluación de razonamiento matemático: se puede desplegar el par de LoRA ganador para medir `avg@4` en AIME24/AIME25 y `pass@1` en MATH500 y OlympiadBench con el mismo protocolo de 4 turnos y `temp=0.6`.
- Generación de soluciones paso a paso: el modo thinking y la ventana de respuesta de 8192 tokens permiten producir desarrollos largos para problemas de competición, con trazas intermedias auditables.
- Construcción de pipelines de herramientas matemáticas: el rol `tool_generator` puede emplearse para sintetizar llamadas a calculadoras simbólicas o verificadores que el rol de razonamiento consume en cada turno.
- Ajuste fino sobre dominio propio: al ser adaptadores LoRA de bajo rango, se pueden reentrenar sobre datos internos sin tocar los 8B parámetros completos, reduciendo coste de GPU.
- Docencia y tutoría automatizada de matemáticas: el modelo puede generar explicaciones largas y estructuradas, adecuadas para entornos donde se requiere justificar cada paso.
- Benchmarking interno de modelos: sirve como referencia de "techo" alcanzable con RL multiagente sobre Qwen3-8B para comparar futuras variantes.

## Benchmarks y rendimiento

Resultados verificados con el mismo protocolo (4 turnos, `MAX_RESP=8192`, `temp=0.6`, errores = 0):

| Etapa | AIME24 (avg@4) | AIME25 (avg@4) | AIME avg | MATH500 (pass@1) | OlympiadBench (pass@1) | Media 3 bench | Media 4 bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Thinking (Qwen3-8B) | 71,67 % | 47,50 % | 59,58 % | 75,60 % | 26,85 % | 64,92 % | 55,41 % |
| CoEvoke SFT v1 | 69,17 % | 53,33 % | 61,25 % | 75,80 % | 26,85 % | 66,10 % | 56,29 % |
| RL Round 1 (s30) | 74,17 % | 55,00 % | 64,58 % | 74,80 % | 27,15 % | 67,99 % | 57,78 % |
| RL Round 3 Champion (r3_s20/lora_1 + r1_s30/lora_2) | 75,83 % | 56,67 % | 66,25 % | 74,80 % | 27,30 % | 69,10 % | 58,65 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en BF16 ocupa 15,26 GiB, por lo que se necesitan al menos ~16-18 GiB de VRAM para cargarlo completo; con cuantización a 8 bits bajaría a ~9 GiB y a 4 bits a ~5 GiB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 y en RTX 3090/4080 con cuantización 8 o 4 bits.
- Opciones de despliegue: los adaptadores son PEFT/LoRA, por lo que se pueden cargar con Transformers + PEFT, vLLM (con soporte LoRA), TGI o fusionarse a un checkpoint completo y servirse con llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honor-MARL-Qwen3-8B-ATGRPO | 8B + LoRA | no disponible | AIME24 75,83 % (avg@4), media 4 bench 58,65 % | apache-2.0 | Hugging Face (repo de 0,4 GB) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | AIME24 71,67 % (avg@4), media 4 bench 55,41 % | apache-2.0 | Hugging Face |
| CoEvoke SFT v1 (misma familia) | 8B + LoRA | no disponible | AIME25 53,33 % (avg@4) | apache-2.0 | Hugging Face (Some-thy/CoEvoke) |
| RL Round 1 (s30) | 8B + LoRA | no disponible | AIME24 74,17 % (avg@4) | apache-2.0 | Hugging Face (mismo repo) |

## Limitaciones y advertencias

- El repositorio contiene solo adaptadores LoRA y datasets; no incluye los pesos completos fusionados, por lo que es necesario descargar Qwen3-8B por separado y ejecutar el script de fusión.
- El modelo está especializado en matemáticas; su rendimiento en tareas generales de lenguaje, código o diálogo no se ha medido en la información disponible.
- El protocolo de evaluación depende de 4 turnos, `MAX_RESP=8192` y `temp=0.6`; cambiar estos parámetros puede alterar los resultados y no hay garantía de que se mantengan.
- OlympiadBench sigue en torno al 27 %, lo que indica margen de mejora y riesgo de fallo en problemas de competición de alta dificultad.
- Riesgo de alucinación en pasos intermedios de razonamiento: las trazas think pueden contener afirmaciones plausibles pero incorrectas, especialmente fuera del dominio matemático.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen3-8B y de los datasets de terceros (DAPO-Math, AIME, MATH500, OlympiadBench) antes de un uso comercial.
- El autor declara ausencia de filtración entre entrenamiento y test, pero no se aportan métricas independientes de robustez ni evaluaciones humanas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Some-thy/Honor-MARL-Qwen3-8B-ATGRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Datasets CoEvoke: https://huggingface.co/Some-thy/CoEvoke
- Datasets CoEvoke-DeepSeek-Thinking: https://huggingface.co/Some-thy/CoEvoke-DeepSeek-Thinking
- Repositorio de despliegue y PettingLLMs parcheado: https://github.com/Wuuu-uu/honor-terminal-agent (rama `delivery/marl-phase1`)
- Paper de AT-GRPO: no disponible en la información proporcionada
- Paper de PettingLLMs: no disponible en la información proporcionada
- Demo: no disponible
