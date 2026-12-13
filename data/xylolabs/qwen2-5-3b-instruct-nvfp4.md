# Xylolabs/Qwen2.5-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-3B-Instruct-NVFP4 es una versión cuantizada en formato NVFP4 (W4A16) del modelo Qwen/Qwen2.5-3B-Instruct, desarrollada por Xylolabs. El modelo conserva la arquitectura transformer decoder-only del original Qwen2.5-3B-Instruct (3.085.938.688 parámetros totales) pero reduce el peso de los checkpoints a 2.184 GB mediante cuantización de pesos a 4 bits con activaciones en 16 bits, manteniendo `embed_tokens`/`lm_head` atados y las layer norms en BF16.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo coste para el modelo instruct de 3B de Qwen, pensada para entornos con GPUs NVIDIA que soporten NVFP4 (arquitecturas Blackwell y posteriores) o para pipelines que usen ModelOpt. El autor publica métricas de fidelidad frente al modelo BF16 original, con una divergencia KL media de 0.029930 en WikiText-2 y una tasa de acuerdo top-1 del 91,85%, lo que permite evaluar el coste de precisión de la cuantización antes de adoptarla en producción.

El modelo está etiquetado como `text-generation` y es compatible con `transformers` y `text-generation-inference`. La licencia es `other`, heredada del modelo base, por lo que las condiciones de uso comercial deben consultarse en el LICENSE y NOTICE del repositorio, así como en la licencia original de Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado NVFP4 W4A16 con ModelOpt |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos a 4 bits, activaciones a 16 bits); layer norms y `embed_tokens`/`lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE y NOTICE del repositorio; sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (1 shard, 2.184 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-3B-Instruct: un transformer decoder-only con atención causal estándar, sin mezcla de expertos. Esta versión no reentrena el modelo, sino que aplica cuantización post-entrenamiento con ModelOpt en el esquema `W4A16_NVFP4`, es decir, pesos en formato NVFP4 (punto flotante de 4 bits con escalas por bloque) y activaciones en 16 bits. Los embeddings de entrada y la cabeza de salida (`lm_head`) permanecen atados y en BF16, al igual que las layer norms, para preservar estabilidad numérica.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni sobre si hubo RLHF o DPO; esos detalles corresponden a la model card del modelo base Qwen2.5-3B-Instruct, no incluida en la información proporcionada. La innovación técnica destacable de esta ficha es precisamente el esquema de cuantización NVFP4 con validación de fidelidad publicada (KL divergence y top-1 agreement frente a BF16) en tres conjuntos: WikiText-2, chat y texto held-out.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredadas del modelo base Qwen2.5-3B-Instruct.
- Razonamiento de propósito general y respuesta a instrucciones en formato chat.
- Generación de código y matemáticas a nivel del modelo base de 3B (no se detallan capacidades específicas en la información disponible).
- Soporte de tool calling / function calling: no confirmado en la información proporcionada para esta versión cuantizada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados en la ficha).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Despliegue de bajo coste en GPUs NVIDIA Blackwell: al ocupar 2.184 GB en disco y pesos de 4 bits, permite servir el modelo instruct de 3B con menor huella de memoria que la versión BF16, adecuado para entornos con soporte NVFP4.
- Prototipado rápido de asistentes conversacionales: el modelo puede gestionar diálogos multi-turno en formato chat, útil para validar prompts y flujos antes de escalar a modelos mayores.
- Generación de texto en pipelines de CI/CD: su tamaño reducido permite integrarlo en tests automatizados de generación o en tareas de resumen y extracción dentro de flujos de integración.
- Evaluación de impacto de cuantización: las métricas de KL y top-1 publicadas permiten comparar el comportamiento frente al BF16 en tareas de chat y texto general antes de adoptar NVFP4 en producción.
- Servicio de inferencia con text-generation-inference: el modelo es compatible con TGI y `transformers`, lo que facilita su integración en stacks de serving existentes.
- Tareas de clasificación y etiquetado ligero: para volúmenes moderados de texto donde no se requiere un modelo de mayor tamaño, el 3B cuantizado puede ejecutarse con latencia contenida en hardware con soporte NVFP4.
- Experimentación académica con cuantización de 4 bits: sirve como referencia reproducible para estudiar la degradación de precisión en modelos instruct pequeños.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA H200 con PyTorch y `transformers 5.27.0` en W4A16 frente a BF16:

| Conjunto | KL | Top-1 | Answer check |
|---|---:|---:|---:|
| WikiText-2 | 0.029930 | 91.85% | — |
| Chat | 0.065291 | 90.68% | — |
| Held-out text | 0.026886 | 92.25% | — |
| Answer check (global) | — | — | 27/33 (BF16 27/33; 0 regresiones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.2 GB solo para pesos en NVFP4; el consumo real depende del runtime y del tamaño de contexto.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs con soporte NVFP4 (arquitectura Blackwell y posteriores).
- Cabe en GPU consumer: no confirmado; requiere hardware con soporte nativo de NVFP4, por lo que muchas GPUs consumer actuales podrían no ser compatibles.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI) y ecosistema ModelOpt.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-NVFP4 | 3.085.938.688 | no disponible | NVFP4 W4A16 | other | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (BF16) | 3.085.938.688 | no disponible | BF16 | Qwen license (ver original) | Hugging Face |
| Otras cuantizaciones de Qwen2.5-3B-Instruct (GPTQ/AWQ/GGUF) | 3.085.938.688 | no disponible | 4-8 bits | según autor | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto a BF16: KL de 0.065291 en chat y top-1 del 90.68%, lo que implica un porcentaje no despreciable de discrepancias en la siguiente token.
- Requiere hardware con soporte NVFP4; en GPUs sin soporte nativo el modelo puede no ser desplegable o rendir por debajo de lo esperado.
- Licencia `other`: es imprescindible revisar LICENSE y NOTICE del repositorio, así como la licencia del modelo base Qwen2.5-3B-Instruct, antes de uso comercial.
- Riesgo de alucinación inherente a los modelos de 3B, no mitigado por la cuantización.
- Idiomas soportados no declarados en la ficha; no asumir cobertura multilingüe sin verificar el modelo base.
- No se confirman capacidades de tool calling ni de agentes en esta versión cuantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/NOTICE
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
