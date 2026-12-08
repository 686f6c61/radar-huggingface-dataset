# voidful/barbet-1b-base-agent-sft-tw-fullft

## Resumen

Barbet 1B Agent SFT TW Full Fine-Tune es un ajuste fino supervisado de pesos completos del modelo base OpenFormosa/barbet-1b-base, desarrollado por el usuario voidful. El modelo parte de una arquitectura transformer de aproximadamente 1.264 millones de parametros (1,26 B) y se ha entrenado sobre el dataset voidful/agent-sft con el objetivo de dotarlo de capacidades de uso de herramientas (tool use) y comportamiento agentico en chino tradicional de Taiwan (zh-Hant) e ingles. No se trata de un adaptador LoRA ni de un entrenamiento cuantizado: es un fine-tune completo de todos los parametros.

La relevancia de esta ficha es doble. Por un lado, documenta un checkpoint de exploracion reproducible, publicado junto con su playbook de entrenamiento, configuraciones de Axolotl, manifiestos de filtrado de datos y resultados de evaluacion en bruto. Por otro, es un ejemplo honesto de los limites de un ajuste SFT sobre un modelo de 1B: la mejora en el benchmark objetivo es marginal y las puntuaciones absolutas siguen siendo bajas, tal como reconoce el propio autor.

El modelo emplea un tokenizador propio (OpenFormosa/PangolinTokenizer) y codigo de modelado personalizado, por lo que requiere cargarse con `trust_remote_code=True`. Su licencia figura como "other", heredada del modelo base, lo que obliga a revisar los terminos upstream antes de cualquier uso comercial o redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codigo de modelado personalizado Barbet, requiere `trust_remote_code=True`) |
| Parametros totales | 1.264.678.904 (1,26 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento incluyo una pasada de continuacion con secuencia 2048 |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors sin cuantizar) |
| Idiomas soportados | Chino tradicional de Taiwan (zh-Hant / zh-TW) e ingles (en) |
| Licencia | other (heredada del modelo base; revisar terminos upstream) |
| Formato de pesos | safetensors |
| Tamano del repo | 2,5 GB |
| Tokenizador | OpenFormosa/PangolinTokenizer |
| Metodo de entrenamiento | Full-parameter supervised fine-tuning (Axolotl + Transformers + FSDP) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,26 B de parametros con codigo de modelado propio de la familia Barbet, distribuido por OpenFormosa. No se dispone de detalles publicos sobre el numero total de tokens de preentrenamiento del modelo base ni sobre la composicion exacta de su corpus. El ajuste fino se realizo con entrenamiento supervisado de parametros completos (no LoRA, no QLoRA, no adaptadores) sobre el dataset voidful/agent-sft, empleando el framework Axolotl junto con Transformers y FSDP sobre un nodo Slurm de 8 GPU en la particion `dev`.

El conjunto de entrenamiento se filtro para conservar unicamente ejemplos con al menos un turno de asistente entrenable, un turno final de asistente y una longitud de conversacion acotada, evitando conversaciones atipicamente largas que bloqueaban el preprocesamiento antes del entrenamiento FSDP. Los manifiestos exactos de filtrado se incluyen en el repositorio bajo `data_filter_manifests/`. El checkpoint final liberado corresponde a `wave003a` checkpoint-100, limpiado del artefacto de entrenamiento FSDP para permitir una carga de inferencia normal. Se realizo una pasada de continuacion con secuencia 2048 (`wave003a`) y otra con mayor utilizacion de GPU (`wave003b`), ninguna de las cuales mejoro el benchmark objetivo. La evaluacion principal se realizo con el modelo juez `google/gemma-4-31B-it`.

## Capacidades

- Generacion de texto conversacional multi-turno en chino tradicional de Taiwan e ingles.
- Uso de herramientas y function calling, objetivo central del ajuste SFT sobre voidful/agent-sft.
- Comportamiento agentico basico orientado a completar tareas mediante herramientas.
- Plantilla de chat propia (`chat_template.jinja`) incluida en el repositorio para formatear conversaciones con roles system/user/assistant.
- Capacidad multilingue limitada a zh-Hant y en; no se declaran otros idiomas.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Prototipado de agentes de tool calling en chino tradicional: el modelo puede integrarse en un bucle de agente que reciba definiciones de herramientas y genere llamadas, sirviendo como banco de pruebas de bajo coste antes de escalar a modelos mayores.
- Investigacion sobre SFT agentico en modelos pequenos: util como checkpoint reproducible junto con su playbook, configuraciones y manifiestos para estudiar como responde un modelo de 1B al ajuste completo en tareas de agente.
- Asistentes conversacionales ligeros en zh-TW: para entornos con recursos muy limitados donde se priorice el idioma y el formato conversacional sobre la precision factual.
- Evaluacion comparativa de pipelines de entrenamiento: permite contrastar tecnicas de filtrado de datos, continuacion de contexto y utilizacion de GPU frente a una linea base medible.
- Generacion de respuestas en formato chat con plantilla controlada: util para validar integraciones de `apply_chat_template` en stacks de Transformers personalizados.
- Docencia y experimentacion con FSDP y Axolotl: el repositorio incluye configuraciones y artefactos que sirven de ejemplo practico de un fine-tune completo multi-GPU.

## Benchmarks y rendimiento

Los unicos datos publicados son las evaluaciones internas del autor sobre `voidful/claw-eval-zh --language tw`, expresadas como suma de `grading.mean` por tarea.

| Candidato | Suite de evaluacion | Puntuacion |
|---|---|---|
| OpenFormosa/barbet-1b-base | automated TW quick eval | 2,755 / 25 |
| wave002a checkpoint-100 | automated TW quick eval | 2,790 / 25 |
| wave003a checkpoint-50 | automated TW quick eval | 2,790 / 25 |
| wave003a checkpoint-100 | automated TW quick eval | 2,790 / 25 |
| wave003a checkpoint-150 | automated TW quick eval | 2,790 / 25 |
| wave003a checkpoint-200 | automated TW quick eval | 2,790 / 25 |
| wave003b checkpoint-50 | automated TW quick eval | 2,790 / 25 |
| wave003b checkpoint-100 | automated TW quick eval | 2,790 / 25 |
| wave003b checkpoint-150 | automated TW quick eval | 2,790 / 25 |
| wave002a checkpoint-100 | all/core TW judge eval | 1,267 / 20 |
| wave003a checkpoint-100 | all/core TW judge eval | 1,267 / 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor senala que la mejora se estanco tras la primera iteracion (`wave002a`) y que las puntuaciones absolutas siguen siendo bajas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3 GB en precision completa (fp16/bf16) para los 1,26 B de parametros, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits cabria en torno a 1,5 GB y en 4 bits alrededor de 1 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente para inferencia en fp16; para entrenamiento completo se uso un nodo de 8 GPU en la particion `dev` de Slurm.
- Cabe en GPU consumer: si, con amplio margen, incluso en tarjetas de gama de entrada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada; al usar codigo de modelado personalizado, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada y no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| voidful/barbet-1b-base-agent-sft-tw-fullft | 1,26 B | No disponible (entrenado hasta 2048) | zh-Hant, en | other | Fine-tune completo agentico; benchmark interno bajo (2,790/25) |
| OpenFormosa/barbet-1b-base | 1,26 B | No disponible | zh-Hant, en | other | Modelo base sin ajuste agentico; 2,755/25 en el mismo benchmark |
| Alternativas de ~1B con tool calling | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de comparaciones con modelos de terceros de la misma categoria en la informacion proporcionada; la unica referencia cuantitativa es el modelo base del que deriva.

## Limitaciones y advertencias

- La mejora sobre el modelo base es marginal (de 2,755 a 2,790 sobre 25 en la evaluacion rapida) y las puntuaciones absolutas son bajas; el autor lo describe explicitamente como artefacto de exploracion, no como agente listo para produccion.
- Riesgo elevado de alucinacion y de errores en la seleccion y el formateo de llamadas a herramientas, dado el tamano reducido del modelo y la debilidad de los resultados.
- Cobertura idiomatica limitada a chino tradicional de Taiwan e ingles; el rendimiento fuera de estos idiomas no esta documentado y probablemente sea deficiente.
- Requiere `trust_remote_code=True` por el codigo de modelado personalizado, lo que implica ejecutar codigo del repositorio y revisar su contenido antes de desplegarlo.
- Licencia "other" heredada del modelo base, tokenizador y dataset; es imprescindible verificar los terminos upstream antes de uso comercial o redistribucion.
- Sin datos publicados sobre sesgos, comportamiento en dominios sensibles ni robustez frente a prompts adversarios.
- La compatibilidad con motores de inferencia optimizados (vLLM, TGI, llama.cpp) no esta documentada y puede verse afectada por el codigo custom.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voidful/barbet-1b-base-agent-sft-tw-fullft
- Modelo base: https://huggingface.co/OpenFormosa/barbet-1b-base
- Tokenizador: https://huggingface.co/OpenFormosa/PangolinTokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/voidful/agent-sft
- Suite de evaluacion: https://huggingface.co/voidful/claw-eval-zh
- Modelo juez de evaluacion: https://huggingface.co/google/gemma-4-31B-it
- Agradecimientos y comunidad OpenFormosa: https://openformosa.com/community/#thanks
