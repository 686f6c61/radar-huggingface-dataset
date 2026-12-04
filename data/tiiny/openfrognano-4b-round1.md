# Tiiny/OpenFrogNano-4B-Round1

## Resumen

OpenFrogNano-4B-Round1 es un checkpoint intermedio de un modelo de lenguaje de 4.539 millones de parametros (4,54 mil millones) especializado en tareas de agente de codigo (coding agent), desarrollado por Tiiny AI. Se inicializa a partir de Qwen/Qwen3.5-4B y se entrena mediante aprendizaje por refuerzo agéntico multironda para resolver tareas de ingenieria de software ejecutables, evaluadas sobre SWE-bench. Este checkpoint concreto corresponde al paso 200 de la primera ronda de entrenamiento y sirve como base para la version final (Round 2).

El modelo resuelve el problema de dotar a un modelo pequeno de 4B de capacidades competitivas en resolucion autonoma de issues de software mediante tool calling nativo, alcanzando un 57,33% en SWE-bench Verified (500 tareas, avg@3), lo que supone una mejora de +16,88 puntos porcentuales respecto al modelo base Qwen3.5-4B (40,73%). Es relevante porque demuestra que el RL agéntico con sintesis de tareas ejecutables puede cerrar buena parte de la brecha entre modelos pequenos y grandes en tareas de agente.

La arquitectura es la de Qwen3.5-4B (transformer multimodal image-text-to-text), con el codificador de vision congelado y el backbone de texto actualizado durante el RL. Soporta una ventana de contexto de 131.072 tokens y esta publicado bajo licencia Apache-2.0. Es un checkpoint de investigacion, no la version recomendada para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 131.072 tokens (contexto nativo de Qwen3.5); entrenamiento con 64K y 75 turnos |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16; sin GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con capacidad image-text-to-text. Durante el RL se congela el codificador de vision (identico al del modelo base) y se actualiza el backbone de texto. No se exporto la cabeza de Multi-Token Prediction (mtp.*), con text_config.mtp_num_hidden_layers = 0, por lo que no dispone de decodificacion especulativa MTP.

El entrenamiento de esta ronda (Round 1) se inicializa desde el checkpoint Round 0 (global_step100) y utiliza 300 tareas SWE ejecutables recien sintetizadas (split round1 del dataset Tiiny/OpenFrogNano-Tasks; 494 tareas acumuladas entre Round 0 y Round 1). El algoritmo combina DPPO asincrono de rollout parcial (delta = 0.2, C = 3.0) con ventaja GRPO (epsilon = 1e-6, beta_KL = 0, max_epochs = 1). El rollout usa 32 prompts x 8 rollouts = 256 trayectorias por paso, max_len = 65.536, max_new_tokens = 8.192, max_turns = 75, temperatura 1.0, top_p 1.0, presencia 0.0 y recompensa binaria de resultado (0.0 en truncamiento). Optimizador Adam con lr = 1e-6, betas (0.9, 0.98), weight_decay 0.1, schedule constante, grad_clip 1.0, computo BF16 y pesos maestros FP32. Se completaron 200/200 pasos (unas 21 pasadas sobre el pool de 300 tareas).

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Resolucion autonoma de tareas de ingenieria de software (SWE agent): lectura de repositorios, edicion de codigo y ejecucion de comandos.
- Tool calling / function calling nativo en el formato de Qwen3.5.
- Razonamiento agéntico multi-paso (hasta 75 turnos en entrenamiento; 150 turnos en la version final).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el codificador de vision esta congelado y no fue evaluado en tareas multimodales.
- Capacidades multilingues limitadas: solo se declara ingles.
- No dispone de cabeza MTP (sin decodificacion especulativa multi-token).

## Casos de uso

- Resolucion automatizada de issues en repositorios: dado un problema descrito en lenguaje natural, el modelo navega el codigo, aplica parches y verifica con tests, aprovechando el contexto de 131K tokens para repositorios medianos.
- Agente de codigo en pipelines de CI/CD: integrado via tool calling para proponer y aplicar correcciones de build o tests fallidos de forma autonoma.
- Asistente de refactorizacion en IDE: conversaciones multi-turno con contexto largo para editar multiples ficheros manteniendo coherencia.
- Generacion y ejecucion de scripts de automatizacion: el modelo puede invocar herramientas de shell y validar resultados en bucle.
- Investigacion en RL agéntico: al ser un checkpoint intermedio con configuracion de entrenamiento documentada, sirve para estudiar la progresion multironda de DPPO/GRPO sobre tareas ejecutables.
- Base para fine-tuning especializado: al estar bajo Apache-2.0 y en formato transformers, puede adaptarse a dominios concretos de software.
- Evaluacion comparativa de agentes pequenos: util como referencia de un modelo 4B con rendimiento cercano a modelos mayores en SWE-bench.

## Benchmarks y rendimiento

Evaluacion sobre SWE-bench Verified (500 tareas, avg@3), contexto 131.072, 8.192 tokens maximos por turno, 150 turnos maximos, temperatura 0.6, seed 42, rollouts truncados puntuados como 0:

| Modelo / etapa | Checkpoint | SWE-bench Verified 500 (avg@3) | Ganancia vs. base |
|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | — | 40,73% | — |
| OpenFrogNano-4B-Round0 | step100 | 51,41% nativo (51,20% full-500) | +10,68 pp |
| OpenFrogNano-4B-Round1 (este modelo) | step200 | 57,61% nativo (57,33% full-500) | +16,88 pp |
| OpenFrogNano-4B (Round 2, final) | step70 | 61,33% | +20,60 pp |

Ademas, la version final reporta 51,61% en SWE-bench Pro V2 (avg@3). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (repo de 9,1 GB), mas overhead de KV cache; con contexto completo de 131K el consumo de KV cache es elevado.
- En cuantizacion de 8 bits cabria en torno a 5-6 GB de pesos; en 4 bits en torno a 3 GB (no se publican GGUF oficiales, requeriria conversion).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo y serving de alta concurrencia; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en BF16 con contexto reducido; en GPUs de 16 GB probablemente solo con cuantizacion.
- Opciones de despliegue: vLLM (comando documentado con --max-model-len 131072), transformers (AutoModelForImageTextToText). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrogNano-4B-Round1 | 4,54 B | 131.072 | 57,33% (avg@3) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | 131.072 | 40,73% | Apache-2.0 | Hugging Face |
| OpenFrogNano-4B (Round 2) | 4,54 B | 131.072 (96K/150t en entrenamiento) | 61,33% (avg@3) | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria (por ejemplo, otros agentes de codigo de ~4B) para ampliar la comparativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (Round 1, step200); el autor recomienda la version final Round 2 para despliegue.
- Solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- El codificador de vision esta congelado y no fue evaluado en tareas multimodales: no debe asumirse buen rendimiento en vision.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en razonamiento complejo o fuera del dominio de codigo.
- Entrenado con recompensa binaria de resultado; los rollouts truncados puntuan 0, lo que puede sesgar hacia soluciones que terminan antes.
- Sin cabeza MTP, por lo que no se beneficia de decodificacion especulativa multi-token.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones de Qwen3.5-4B; conviene revisar la licencia del modelo base.
- No es afiliado ni respaldado por Microsoft ni por el equipo oficial de FrogNano; es una reproduccion independiente.
- No hay resultados publicados de benchmarks generales (MMLU, HumanEval, GSM8K) que permitan evaluar capacidades fuera de SWE-bench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round1
- Checkpoint Round 0: https://huggingface.co/Tiiny/OpenFrogNano-4B-Round0
- Version final Round 2: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Dataset de tareas: https://huggingface.co/datasets/Tiiny/OpenFrogNano-Tasks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor: https://huggingface.co/Tiiny
