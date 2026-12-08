# Tiiny/OpenFrogNano-4B-Round1

## Resumen

OpenFrogNano-4B-Round1 es un checkpoint intermedio de la familia OpenFrogNano, desarrollada por Tiiny AI como reproduccion independiente y de codigo abierto del modelo FrogNano-4B. Se inicializa a partir de Qwen/Qwen3.5-4B y se entrena mediante aprendizaje por refuerzo para tareas de agente de codigo (coding agent), en concreto para resolver issues de software de extremo a extremo siguiendo el formato de tool calling nativo de Qwen3.5. Este repositorio aloja el estado correspondiente al `global_step200` de la primera ronda de RL, no la version final de despliegue.

El modelo resuelve el problema de dotar a un modelo pequeno (4B parametros) de capacidades de agente autonomo sobre repositorios reales, mediante sintesis cerrada de tareas ejecutables y RL asincrono. Segun la model card, mejora el rendimiento del modelo base en SWE-bench Verified (500 tareas, `avg@3`) desde un 40,73% hasta un 57,61% en su variante nativa, un incremento de 16,88 puntos porcentuales respecto al base y de 6,2 pp respecto al checkpoint Round 0.

Arquitectura basada en transformer multimodal (image-text-to-text, familia `qwen3_5`) con 4.539.265.536 parametros totales, contexto nativo de 131.072 tokens y licencia Apache-2.0. Es relevante ahora porque demuestra que el RL agéntico multi-ronda sobre tareas sinteticas puede llevar a un modelo de 4B a competir en tareas de ingenieria de software, y porque publica la progresion completa entre rondas para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia `qwen3_5`; sin cabeza MTP (`mtp_num_hidden_layers = 0`) |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (nativo Qwen3.5); entrenamiento RL con `max_len = 65.536` y 75 turnos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16/safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.5-4B. Conserva el codificador de vision congelado e identico al del modelo base (no evaluado en tareas multimodales) y actualiza el backbone de texto durante el RL. No se exportaron los pesos de la cabeza de Multi-Token Prediction, por lo que `text_config.mtp_num_hidden_layers = 0`.

El entrenamiento de esta ronda parte del checkpoint Round 0 (`global_step100`) y usa 300 tareas SWE ejecutables sintetizadas nuevas (split `round1` del dataset Tiiny/OpenFrogNano-Tasks; 494 tareas acumuladas entre Rounds 0 y 1). El algoritmo combina DPPO asincrono con rollout parcial (`delta = 0.2`, `C = 3.0`) y ventaja GRPO (`epsilon = 1e-6`, `beta_KL = 0`, `max_epochs = 1`). El rollout genera 32 prompts x 8 rollouts = 256 trayectorias por paso, con `max_len = 65.536`, `max_new_tokens = 8.192`, `max_turns = 75`, `temperature = 1.0`, `top_p = 1.0` y recompensa binaria por resultado (0,0 en truncamiento). Optimizador Adam (`lr = 1e-6`, `betas = (0.9, 0.98)`, `weight_decay = 0.1`, schedule constante, `grad_clip = 1.0`, computo BF16 con pesos maestros FP32). Se completaron 200 de 200 pasos, equivalentes a unas 21 pasadas sobre el pool de 300 tareas.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Resolucion de issues de software (SWE-agent): localizacion de fallos, edicion de codigo y validacion mediante ejecucion de tests.
- Tool calling / function calling en el formato nativo de Qwen3.5.
- Razonamiento agéntico multi-paso con hasta 75 turnos por trayectoria en entrenamiento.
- Capacidad multimodal heredada (image-text-to-text) con codificador de vision congelado, aunque no evaluada en esta version.
- Entrada multimodal via `AutoModelForImageTextToText`.
- No se documentan capacidades de audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un issue y un arbol de codigo, navegar el repositorio con herramientas y proponer un parche validado por tests, gracias a su entrenamiento especifico en SWE-agent.
- Integracion en pipelines de CI/CD: uso como agente que intenta arreglar builds rotos o tests fallidos de forma autonoma antes de escalar a un humano, aprovechando el tool calling nativo.
- Asistente de refactorizacion guiada por tests: dado un conjunto de tests ejecutables, el modelo itera ediciones hasta que pasan, un escenario alineado con la recompensa binaria con la que fue entrenado.
- Automatizacion de tareas de mantenimiento de dependencias: actualizacion de APIs y ajuste de llamadas rotas en codigo legacy con verificacion por ejecucion.
- Investigacion en RL agéntico: este checkpoint intermedio sirve como punto de comparacion para estudiar la progresion multi-ronda del RL sobre tareas sinteticas.
- Generacion de codigo asistida en IDE: con contexto de 131.072 tokens puede ingerir archivos grandes y multiples ficheros relacionados en una sola sesion.
- Evaluacion de agentes de codigo: banco de pruebas para medir mejoras incrementales entre rondas de entrenamiento sobre SWE-bench Verified.

## Benchmarks y rendimiento

Evaluacion en SWE-bench Verified (500 tareas, `avg@3`) con formato de tool calling nativo de Qwen3.5 (contexto 131.072, 8.192 tokens maximos por turno, 150 turnos maximos, `temperature = 0.6`, `seed = 42`, rollouts truncados puntuados como 0):

| Etapa | Checkpoint | Inicializado desde | Tareas de entrenamiento | Contexto / turnos | SWE-bench Verified 500 (`avg@3`) | Ganancia vs. base |
|---|---|---|---|---|---|---|
| Base | Qwen/Qwen3.5-4B | — | — | — | 40,73% (500/500) | — |
| Round 0 | OpenFrogNano-4B-Round0 (`step100`) | Qwen3.5-4B | 194 | 64K / 75t | 51,41% nativo (51,20% full-500) | +10,68 pp |
| Round 1 (este modelo) | OpenFrogNano-4B-Round1 (`step200`) | Round 0 | 300 | 64K / 75t | 57,61% nativo (57,33% full-500) | +16,88 pp |
| Round 2 (final) | OpenFrogNano-4B (`step70`) | Round 1 | 300 | 96K / 150t | 61,33% (500/500) | +20,60 pp |

La model card indica ademas que la version final Round 2 alcanza un 51,61% en SWE-bench Pro V2 (`avg@3`). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB de pesos, mas overhead de KV cache; se recomienda un minimo de 16-24 GB de VRAM para contexto corto y bastante mas para contexto largo (131.072 tokens).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue con contexto completo y multiples peticiones concurrentes; RTX 4090 (24 GB) viable en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) para contexto reducido; con cuantizacion a 4-8 bits cabria en GPUs de 12-16 GB, aunque no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: vLLM (comando documentado con `--dtype bfloat16 --max-model-len 131072`) y transformers (`AutoModelForImageTextToText`). No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified (`avg@3`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B-Round1 (este) | ~4,54B | 131.072 | 57,61% nativo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,54B | 131.072 | 40,73% | Apache-2.0 | Hugging Face |
| OpenFrogNano-4B (Round 2, final) | ~4,54B | 131.072 (96K / 150t en RL) | 61,33% | Apache-2.0 | Hugging Face |
| OpenFrogNano-4B-Round0 | ~4,54B | 131.072 (64K / 75t en RL) | 51,41% nativo | Apache-2.0 | Hugging Face |

Comparativa con modelos de otros desarrolladores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion: la propia model card recomienda usar la version final Round 2 para despliegue.
- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en la generacion de parches y en la interpretacion de codigo no validado por tests.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Capacidad multimodal no evaluada: el codificador de vision esta congelado y no se midio en tareas de imagen.
- Sin cabeza MTP: no dispone de decodificacion especulativa por Multi-Token Prediction, lo que puede reducir el throughput frente a otros modelos de la familia.
- Entrenado con recompensa binaria por resultado y truncamiento puntuado como 0; puede mostrar comportamiento fragil en tareas muy largas que excedan los 75 turnos usados en entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5-4B.
- Proyecto no afiliado a Microsoft ni al equipo oficial de FrogNano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Round 0: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Round 2 (version final): https://huggingface.co/Tiiny/OpenFrogNano-4B
- Dataset de tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- SDK de entrenamiento: https://github.com/Tiiny-AI/OpenFrogNano-SDK
- Codigo de RL: https://github.com/Tiiny-AI/OpenFrogNano-RL
- TaskPilot: https://github.com/Tiiny-AI/OpenFrogNano-TaskPilot
- Perfil del autor: https://huggingface.co/Tiiny
