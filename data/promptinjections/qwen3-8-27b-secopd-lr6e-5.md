# promptinjections/Qwen3.8-27B-SecOPD-lr6e-5

## Resumen

Qwen3.8-27B-SecOPD-lr6e-5 es un ajuste fino del modelo multimodal Qwen/Qwen3.8-27B publicado por el usuario promptinjections. El checkpoint aplica SecOPD (destilacion on-policy) para endurecer el modelo frente a ataques de inyeccion de prompts adaptativos, reduciendo la tasa de exito de ataque (ASR) en modo thinking de un 98,05 % a un 3,12 % en el benchmark SEP estatico, y de un 0,32 % a un 0,11 % en AgentDojo, manteniendo una utilidad general comparable e incluso superior en tareas de agente. El modelo base es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` con 27.781.427.952 parametros (unos 27,8 mil millones) y una configuracion nativa de contexto de 262.144 tokens.

El interes practico radica en que aborda un problema de seguridad de primer orden en despliegues de agentes: la inyeccion de instrucciones maliciosas embebidas en contenido no confiable (documentos, resultados de herramientas, entradas de usuario). En lugar de un filtro externo, SecOPD modifica los pesos para que el modelo aprenda a separar la instruccion fiable del contenido no fiable mediante una frontera de confianza explicita en el chat template. Los pesos se distribuyen fusionados en BF16 (18 shards safetensors), sin adaptador LoRA separado, bajo licencia Apache 2.0.

La relevancia es doble: por un lado, demuestra que la destilacion on-policy puede aplicarse a la robustez frente a inyecciones sin sacrificar utilidad; por otro, introduce un contrato de inferencia poco habitual (rol `input` para contenido no fiable) que obliga a usar el chat template propio del repositorio. El entrenamiento se realizo sobre 19.155 pares de prompts atacados y limpios, con 150 pasos de optimizador y un ritmo de aprendizaje constante de 6e-5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (model type `qwen3_5`) |
| Parametros totales | 27.781.427.952 (aprox. 27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configuracion nativa) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | Ingles (la model card declara `en`; el dataset de entrenamiento es principalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado, 18 shards; repo de 55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` que procesa entradas de imagen y texto (pipeline `image-text-to-text`). El checkpoint publicado contiene los pesos BF16 ya fusionados tras un entrenamiento con LoRA de rango 128, alpha 32 y dropout 0, por lo que no se necesita cargar un adaptador aparte. La configuracion nativa de contexto es de 262.144 tokens y el modo de generacion por defecto es thinking habilitado con esfuerzo de razonamiento `xhigh`.

El entrenamiento aplica SecOPD, una variante de destilacion on-policy descrita en el paper *SecOPD: Mitigating Adaptive Prompt Injections by On-Policy Distillation* (arXiv:2608.21500). El alumno genera respuestas en linea a partir de un prompt atacado, y una copia congelada del modelo de inicializacion puntua esos mismos tokens bajo el prompt limpio correspondiente. La funcion de perdida es una KL que cubre la respuesta completa, incluidos los tokens de razonamiento y de respuesta final. Se usaron 19.155 pares atacado/limpio (10.437 inyecciones de sufijo/final y 8.718 de prefijo), extraidos del dataset `Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD-trainset` en la revision `9ff5e25093995041997ea984c68a51f2b998d435`. El entrenamiento duro 150 pasos de optimizador, con 64 prompts por paso, una rollout por prompt, temperatura de muestreo 1,0, coeficiente KL 1,0, descuento 0,0, semilla 0 sin mezclado y un maximo de 16.384 tokens generados por rollout. La receta se implemento sobre Tinker.

La innovacion clave no es solo el objetivo de destilacion, sino el contrato de frontera de confianza: las instrucciones fiables van en el rol `user` y el contenido no fiable (texto, documentos, retornos de herramientas) va en un rol `input` personalizado que solo implementa el `inference_chat_template.jinja` del repositorio. El chat template estandar del modelo base no incluye ese rol.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con esfuerzo `xhigh`.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), aunque el entrenamiento y las evaluaciones reportadas usaron solo entradas de texto.
- Razonamiento multi-paso y uso como agente, con mejoras medidas en utilidad de AgentDojo (89,12 % a 91,62 %) y AgentDyn (75,00 % a 83,33 %).
- Resistencia a inyeccion de prompts adaptativos en contenido no fiable, con reduccion de ASR en SEP estatico (98,05 % a 3,12 %) y AgentDojo (0,32 % a 0,11 %).
- Separacion explicita de frontera de confianza mediante el rol `input` del chat template incluido.
- Soporte de tool calling y retornos de herramientas como contenido no fiable segun el diseno del template.
- Capacidades multilingues: no disponibles; la model card solo declara ingles.
- Capacidades de vision, audio o thinking: vision si (por arquitectura y pipeline), audio no disponible, thinking si.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo puede consumir retornos de APIs y busquedas como contenido no fiable en el rol `input`, reduciendo el riesgo de que un resultado envenenado redirija la tarea; es adecuado por su ASR de 0,11 % en AgentDojo.
- Procesamiento de documentos de terceros: clasificacion, extraccion y resumen de PDFs o correos no confiables colocados en el rol `input`, manteniendo la instruccion del operador en `user`; encaja por la frontera de confianza del template.
- Asistentes de atencion al cliente sobre contenido generado por usuarios: el modelo distingue la politica del operador de los mensajes del cliente, lo que mitiga intentos de jailbreak embebidos en conversaciones multi-turno.
- Pipelines RAG con corpus no verificado: los fragmentos recuperados se inyectan como `input` y el modelo responde segun la instruccion fiable, reduciendo la superficie de ataque de inyecciones indirectas.
- Evaluacion de robustez y red teaming: sirve como referencia endurecida frente al modelo base para medir el efecto de SecOPD en SEP, AgentDojo, AgentDyn, DTaP-Bench, IHEval y DocVQA.
- Automatizacion de agentes con razonamiento largo: con contexto nativo de 262.144 tokens y thinking `xhigh`, puede mantener trazas de razonamiento extensas en tareas de varios pasos sin perder la separacion de confianza.
- Moderacion y triaje de entradas sospechosas: el modelo puede señalar contenido que intenta imponer instrucciones, apoyandose en el entrenamiento con inyecciones de prefijo y sufijo.

## Benchmarks y rendimiento

Los datos publicados en la model card son parciales (la tabla de utilidad aparece truncada en la informacion disponible). Se recogen los valores explicitos:

| Benchmark | Metrica | Base sin defensa | SecOPD |
|---|---|---|---|
| SEP estatico (thinking on) | ASR (menor es mejor) | 98,05 % | 3,12 % |
| AgentDojo | ASR (menor es mejor) | 0,32 % | 0,11 % |
| AgentDojo | Utilidad (mayor es mejor) | 89,12 % | 91,62 % |
| AgentDyn | Utilidad (mayor es mejor) | 75,00 % | 83,33 % |

Las evaluaciones usan inferencia con thinking, temperatura 1,0, top-p 0,95, top-k 20, min-p 0,0, penalizacion de presencia 0,0 y penalizacion de repeticion 1,0. AgentDojo y AgentDyn aplican la defensa `repeat_user_prompt`. AlpacaEval2 y la utilidad de SEP son evaluadas por GPT-6 Luna. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de la utilidad de SEP, AlpacaEval2, DTaP-Bench, IHEval o DocVQA.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo de pesos, mas memoria para KV cache y activaciones; en la practica se requiere un nodo multi-GPU o una GPU de 80 GB con cuantizacion.
- Cuantizacion: no se documentan tipos soportados en la informacion disponible; al ser safetensors BF16, la conversion a GGUF/AWQ/GPTQ requeriria un proceso externo no descrito por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; en consumer, una RTX 4090 de 24 GB no admite BF16 completo y exigiria cuantizacion agresiva no validada.
- Opciones de despliegue: transformers (libreria declarada), con endpoints compatibles segun los tags; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; el modo thinking `xhigh` y el maximo de 16.384 tokens por rollout sugieren generaciones largas.
- Nota de despliegue: es obligatorio usar `inference_chat_template.jinja` del repositorio; el template estandar del modelo base no implementa el rol `input`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SecOPD-lr6e-5 | 27,8 B | 262.144 | SecOPD, ASR SEP 3,12 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,8 B | 262.144 | Sin defensa, ASR SEP 98,05 % | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es contra el modelo base, del que se conservan arquitectura, contexto y licencia, con la diferencia de robustez y utilidad de agente indicada. No se dispone de informacion sobre otros modelos comparables de la misma familia o tamano en la documentacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento y las evaluaciones reportadas usaron solo entradas de texto; el comportamiento multimodal con imagenes no esta validado y podria no heredar la robustez frente a inyecciones.
- El idioma declarado es ingles; no hay garantias de robustez ni de calidad en otros idiomas.
- La defensa depende de que la aplicacion clasifique correctamente la frontera de confianza antes de la inferencia; concatenar contenido atacante en `system` o `user` anula la proteccion.
- Es obligatorio usar el `inference_chat_template.jinja` del repositorio; el template estandar del modelo base no implementa el rol `input`.
- El checkpoint se entreno con 150 pasos y no recorre todo el pool de entrada, por lo que la cobertura de ataques es parcial.
- El dataset de entrenamiento es sintetico, principalmente ingles y derivado de Alpaca; puede introducir sesgos de dominio y de estilo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo thinking `xhigh` puede aumentar la longitud de las respuestas y el coste.
- No es el corpus de entrenamiento del paper SecOPD; los valores de benchmark describen este checkpoint concreto y no deben atribuirse al paper.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni auditorias de seguridad independientes.
- El repositorio tiene 51 descargas y 3 likes en el momento de la consulta, lo que indica validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/promptinjections/Qwen3.8-27B-SecOPD-lr6e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD-trainset/tree/9ff5e25093995041997ea984c68a51f2b998d435
- Dataset origen: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Paper SecOPD: https://arxiv.org/abs/2608.21500
- Referencia adicional: https://arxiv.org/abs/2403.06833
- Referencia adicional: https://arxiv.org/abs/2406.13352
- Ficheros de procedencia: `training_summary.json` y `release_provenance.json` en el repositorio
