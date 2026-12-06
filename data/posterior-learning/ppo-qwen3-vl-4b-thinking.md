# posterior-learning/ppo-qwen3-vl-4b-thinking

## Resumen

`posterior-learning/ppo-qwen3-vl-4b-thinking` es un modelo multimodal de tipo image-text-to-text publicado por el colectivo posterior-learning. No se trata de un modelo entrenado desde cero, sino de un ajuste fino por aprendizaje por refuerzo (PPO) del modelo base Qwen/Qwen3-VL-4B-Thinking, cuyos pesos resultantes se han fusionado con el adaptador LoRA generado durante el entrenamiento. El resultado es un checkpoint completo de aproximadamente 4.437 millones de parametros (4,4 B) en formato safetensors, listo para cargarse con transformers.

El modelo forma parte del trabajo de investigacion recogido en el paper arXiv:2611.32884, titulado "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", del grupo Declare-Lab. El objetivo del entrenamiento es ensenar a un agente a actuar de forma coherente con sus propias creencias verificables en entornos de juego oculto (HiddenGames), penalizando respuestas que contradicen la evidencia acumulada.

Su relevancia es doble: por un lado, demuestra un pipeline reproducible de RL con recompensas verificables sobre un VLM de 4 B; por otro, ofrece un checkpoint listo para usar que conserva las capacidades del base Qwen3-VL-4B-Thinking (vision, razonamiento multimodal, etiquetas think) y anade el comportamiento ensenado por PPO. El contexto maximo y los idiomas no se detallan en la model card; se heredan del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3-VL-4B-Thinking); ajuste por PPO con LoRA fusionado |
| Parametros totales | 4.437.815.808 (4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen3-VL-4B-Thinking) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers), repo de 8,9 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Metodo de ajuste | PPO (action only), LoRA r=16, lora_alpha=32, escala 2,0 |
| Modulos fusionados | 252 modulos LoRA; resto de tensores byte-identicos al base |
| Entorno de entrenamiento | suite_train (HiddenGames), 32 episodios por update, 50 updates planificados (global_step_39) |
| Framework de RL | verl (PPO run `ppo_qwen3vl_4b_thinking_turn`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking, un transformer multimodal con torre de vision y decoder de lenguaje que soporta entrada image-text-to-text y un modo de razonamiento explicito (etiquetas think). Sobre ese base se aplico un ajuste por PPO en el que, en cada turno, el modelo razona (hasta 8.192 tokens de pensamiento) y emite una unica linea de accion. La recompensa es 0,999^t si la respuesta final es correcta y 0 en caso contrario, aplicada una vez por episodio, lo que incentiva respuestas correctas y rapidas.

El entrenamiento se realizo con verl sobre el conjunto suite_train de HiddenGames, con 32 episodios por actualizacion y un plan de 50 updates, de los que se completo el global_step_39. El adaptador LoRA (r=16, alpha=32, learning rate 1e-5) se fusiono en los pesos con la regla `W <- W + (lora_alpha / r) * B @ A` (escala 2,0), calculada en fp32 y almacenada en bf16. Se fusionaron 252 modulos; el resto de tensores son byte-identicos al base (8.875.631.616 bytes totales). Los ficheros no-peso (config, tokenizer, chat template, processor configs, generation config) son los del base sin cambios. Al estar fusionado en bf16, las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento multimodal con imagenes (pipeline image-text-to-text).
- Modo de razonamiento explicito con etiquetas think, heredado de Qwen3-VL-4B-Thinking, con hasta 8.192 tokens de pensamiento por turno.
- Emision de acciones de una linea por turno, comportamiento ensenado especificamente por el PPO.
- Razonamiento multi-paso en entornos de juego con informacion oculta (HiddenGames).
- Coherencia entre creencias verificables y acciones (objetivo central del paper).
- Capacidades de codigo, matematicas y vision heredadas del base: no detalladas en la model card, pero presentes en Qwen3-VL-4B-Thinking.
- Soporte de tool calling / function calling: no disponible en la model card (heredado del base, sin confirmar).
- Capacidades multilingues: no disponibles en la model card.

## Casos de uso

- Investigacion en RL con recompensas verificables: usar el checkpoint como referencia reproducible para comparar politicas PPO sobre un VLM de 4 B en tareas de HiddenGames y entornos similares.
- Agentes que deben actuar segun su propia evidencia: el modelo esta entrenado para no contradecir la informacion que ha acumulado, lo que lo hace util en pipelines donde la coherencia entre creencia y accion es critica (auditoria de decisiones, trazabilidad).
- Evaluacion de razonamiento multimodal con imagenes: al conservar la torre de vision del base, puede emplearse en tareas de VQA y descripcion de imagenes con un componente de razonamiento explicito.
- Baseline para ablaciones de PPO: comparar este checkpoint fusionado con el base Qwen3-VL-4B-Thinking permite medir el efecto neto del ajuste RL sin la sobrecarga del adaptador.
- Prototipado de agentes de juego: el formato de una accion por turno encaja en entornos por turnos con estado oculto, como juegos de deduccion o simulaciones con informacion parcial.
- Fine-tuning posterior: al ser un checkpoint completo en safetensors, sirve como punto de partida para nuevos ajustes (SFT, DPO) sobre el comportamiento ya aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta las comprobaciones de fusion (3 modulos aleatorios dentro del redondeo bf16 de `W + s*B@A`, 461 tensores byte-identicos, bytes totales iguales al base) y los detalles del run de PPO, sin metricas de evaluacion estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9 GB solo para pesos (4,4 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB (RTX 4070, RTX 3080).
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI o llama.cpp no estan confirmados en la model card, aunque al ser un checkpoint transformers estandar deberian ser compatibles con las herramientas habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| posterior-learning/ppo-qwen3-vl-4b-thinking | 4,4 B | no disponible (heredado del base) | PPO + LoRA fusionado sobre Qwen3-VL-4B-Thinking | no disponible | Hugging Face, 100 descargas |
| Qwen/Qwen3-VL-4B-Thinking (base) | 4,4 B | no disponible en esta ficha | Preentrenamiento + post-entrenamiento de Qwen | no disponible | Hugging Face, ampliamente usado |
| Otros VLM de ~4 B (p. ej. variantes de Qwen2.5-VL-3B o InternVL) | 3-4 B | variable | SFT/RLHF | variable | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada porque la model card no publica metricas de rendimiento ni licencia, y no se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con otros VLM de 4 B.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la licencia del base Qwen3-VL-4B-Thinking y del paper antes de desplegar en produccion.
- Idiomas no documentados: el soporte multilingue se hereda del base pero no esta verificado en la model card.
- Entrenamiento limitado: el run se detuvo en el global_step_39 de 50 planificados, por lo que la politica PPO puede no haber convergido del todo.
- Dominio estrecho: el ajuste se realizo sobre suite_train de HiddenGames; el comportamiento aprendido puede no generalizar fuera de ese tipo de tareas.
- Riesgo de alucinacion: como cualquier LLM/VLM, puede generar respuestas incorrectas; el modo think con hasta 8.192 tokens incrementa el coste y la latencia.
- Fusion en bf16: las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion, lo que complica la reproducibilidad exacta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en tareas estandar.
- Comunidad pequena: 100 descargas y 2 likes en el momento de la consulta, lo que reduce la validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/ppo-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
