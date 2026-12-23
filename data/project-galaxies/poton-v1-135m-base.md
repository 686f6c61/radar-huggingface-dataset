# project-galaxies/Poton-v1-135M-Base

## Resumen

Poton-v1-135M-Base es un modelo de lenguaje de 136,18 millones de parametros desarrollado por Project Galaxies, entrenado integramente desde cero sobre el dataset HuggingFaceFW/fineweb-edu. Se trata de un small language model (SLM) de tipo decoder-only transformer con atencion GQA, sliding-window attention, activacion SwiGLU y embeddings posicionales RoPE. El checkpoint publicado corresponde a los pesos base pre-entrenados (sin SFT), tras 20.563 pasos de entrenamiento y 2,695 mil millones de tokens procesados.

El modelo resuelve la necesidad de disponer de un checkpoint base reproducible y ligero para investigacion en arquitecturas de SLM, benchmarking base-a-base frente a GPT-2, Pythia o SmolLM2, y fine-tuning personalizado (SFT, LoRA, DPO, RL) sin heredar sesgos de alineamiento. Su relevancia actual radica en que fue entrenado en GPUs NVIDIA Tesla T4 con una combinacion hibrida de optimizadores Muon + AdamW y un planificador Warmup-Stable-Decay (WSD), y publica telemetria de entrenamiento abierta.

El modelo esta orientado exclusivamente a generacion de texto en ingles y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con transformers (requiere `trust_remote_code=True`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, sliding-window attention, SwiGLU y RoPE |
| Parametros totales | 136.179.456 (136,18M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el quickstart usa float16/float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Poton-v1-135M-Base es un transformer decoder-only de 136,18M de parametros con atencion de tipo Grouped-Query Attention (GQA) y atencion de ventana deslizante (sliding-window attention) intercalada con atencion global. Emplea activacion SwiGLU y codificacion posicional RoPE. El entrenamiento se realizo desde cero sobre el corpus HuggingFaceFW/fineweb-edu, alcanzando 2,695B tokens en 20.563 pasos, en GPUs NVIDIA Tesla T4.

La innovacion tecnica principal es el uso de un esquema hibrido de optimizadores Muon + AdamW junto con un planificador de learning rate Warmup-Stable-Decay (WSD), que incluye una fase de cooldown al final del entrenamiento. El checkpoint publicado corresponde precisamente a los pesos "cooled-down" previos al SFT: la validacion base sobre un shard retenido de FineWeb-Edu (49k tokens) reporta cross-entropy de 2,7791 y perplejidad de 16,10, frente a 2,9906 tras SFT. No se especifica en la informacion disponible si hubo RLHF o DPO en esta fase base.

## Capacidades

- Generacion de texto por completado autoregresivo (modelo base, no instruct).
- Razonamiento de sentido comun y comprension lectora basica evaluables en tareas zero-shot (HellaSwag, ARC, PIQA, WinoGrande, LAMBADA, BoolQ).
- Modelado de lenguaje en ingles con perplejidad de 16,10 sobre FineWeb-Edu retenido.
- Punto de partida para fine-tuning supervisado (SFT), LoRA, DPO y RL.
- No dispone de modo conversacional ni de plantilla de chat: es un modelo base con `eos_token_id=2` (`</s>`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni etiquetas think.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Benchmarking base-a-base: usar el checkpoint con `lm-eval-harness` en evaluaciones zero-shot y few-shot frente a GPT-2 124M, Pythia-160M y SmolLM2-135M para comparar arquitecturas y recetas de entrenamiento en igualdad de condiciones.
- Fine-tuning de dominio personalizado: partir de estos pesos sin sesgos de SFT para aplicar LoRA o SFT completo sobre corpus tecnicos, legales o cientificos en ingles y obtener un modelo especializado de bajo coste.
- Investigacion en optimizadores: reproducir o extender el esquema hibrido Muon + AdamW y el cooldown WSD usando la telemetria abierta del proyecto para estudiar estabilidad y convergencia en SLMs.
- Experimentos de alineamiento: aplicar DPO o RL sobre un checkpoint base limpio para medir el impacto del alineamiento sin contaminacion previa de instrucciones.
- Generacion de completados en aplicaciones de bajo recursos: desplegar el modelo en CPU o GPUs consumer para tareas de autocompletado de texto en ingles donde el coste y la latencia importan mas que la calidad conversacional.
- Educacion e investigacion academica: servir como modelo de referencia reproducible (2,7B tokens, T4) para cursos y articulos sobre entrenamiento de LLMs desde cero.
- Prototipado de pipelines de evaluacion: integrar el modelo en notebooks y scripts de evaluacion para validar metricas de perplejidad y accuracy antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (`lm-eval-harness`, 0-shot, float16, batch_size=16, splits oficiales completos, NVIDIA T4). Los valores de accuracy normalizada (`acc_norm`) y accuracy (`acc`) se muestran tal cual:

| Modelo | Tokens | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | WinoGrande | LAMBADA | BoolQ | Media 6 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Poton-v1-135M-Base | 2,7B | 30,46 | 43,56 | 23,21 | 60,01 | 51,22 | 22,98 | 57,71 | 44,32 |
| Poton-v1-135M (SFT) | 2,7B + SFT | 30,34 | 41,41 | no disponible | 59,79 | 53,12 | 24,14 | 49,57 | 43,06 |
| GPT-2 124M (Base) | ~40B | 31,14 | 39,69 | no disponible | 62,68 | 51,22 | 32,23 | 48,62 | 44,26 |
| Pythia-160M (Base) | 300B | 30,02 | 39,77 | no disponible | 62,13 | 51,62 | 32,87 | 55,11 | 45,25 |
| SmolLM2-135M (Base) | 2.000B | 43,08 | 58,54 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Metricas de modelado de lenguaje sobre FineWeb-Edu (shard de validacion retenido, 49k tokens):

| Metrica | Valor |
|---|---:|
| Cross-entropy de validacion (base) | 2,7791 |
| Perplejidad de validacion (base) | 16,10 |
| Cross-entropy tras SFT | 2,9906 |

Nota: la model card reporta tambien intervalos de confianza (por ejemplo, HellaSwag 30,46 ± 0,46; ARC-Easy 43,56 ± 1,02; PIQA 60,01 ± 1,14; WinoGrande 51,22 ± 1,40; LAMBADA 22,98 ± 0,59; BoolQ 57,71 ± 0,86). Los resultados de SmolLM2-135M y las filas de GPT-2/Pythia aparecen parcialmente truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 136,18M de parametros. En float32 ocupa aproximadamente 545 MB de pesos; en float16 unos 272 MB; en cuantizacion de 8 bits unos 136 MB y en 4 bits unos 68 MB (estimacion a partir del numero de parametros; el autor no publica cifras de cuantizacion).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor entreno y evaluo en NVIDIA Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado por el autor); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de entrenamiento | Contexto | Media 6 tareas (%) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Poton-v1-135M-Base | 136,18M | 2,7B | No disponible | 44,32 | Apache 2.0 | Hugging Face (transformers) |
| GPT-2 124M (Base) | 124M | ~40B | 1.024 | 44,26 | MIT (segun publicacion original) | Hugging Face |
| Pythia-160M (Base) | 160M | 300B | 2.048 | 45,25 | Apache 2.0 | Hugging Face |
| SmolLM2-135M (Base) | 135M | 2.000B | No disponible | No disponible (parcial) | Apache 2.0 | Hugging Face |

Poton-v1-135M-Base iguala aproximadamente a GPT-2 124M en la media de 6 tareas con una fraccion de los tokens de entrenamiento (2,7B frente a ~40B), y queda ligeramente por debajo de Pythia-160M (44,32 frente a 45,25). En tareas individuales destaca en ARC-Easy (43,56 frente a 39,69 de GPT-2 y 39,77 de Pythia) y en BoolQ (57,71 frente a 48,62 de GPT-2), mientras que queda por detras en LAMBADA (22,98 frente a 32,23 y 32,87) y PIQA (60,01 frente a 62,68 y 62,13).

## Limitaciones y advertencias

- Es un modelo base sin alineamiento ni SFT: no sigue instrucciones ni mantiene conversaciones; para uso conversacional hay que usar el checkpoint SFT `project-galaxies/Poton-v1-135M`.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Riesgo de alucinacion alto por tamano y por tratarse de un modelo base entrenado con solo 2,7B tokens.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas sin verificacion previa.
- La arquitectura usa `custom_code` y requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio al cargar el modelo.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni recetas de despliegue en servidores de inferencia.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del dataset FineWeb-Edu para usos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni comunidad de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/project-galaxies/Poton-v1-135M-Base
- Version instruct/chat: https://huggingface.co/project-galaxies/Poton-v1-135M
- Telemetria y logs de entrenamiento: https://huggingface.co/datasets/project-galaxies/poton-v1-open-data
- Organizacion Project Galaxies: https://huggingface.co/project-galaxies
- Demo interactiva (Space): https://huggingface.co/spaces/project-galaxies/Poton-v1-Showcase
- Notebook reproducible de benchmarks: https://www.kaggle.com/code/shuvonmogumder/poton-benchmark
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
