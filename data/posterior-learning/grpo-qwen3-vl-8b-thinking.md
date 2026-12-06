# posterior-learning/grpo-qwen3-vl-8b-thinking

## Resumen

grpo-qwen3-vl-8b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-8B-Thinking, desarrollado por el grupo posterior-learning (vinculado al DECLARE Lab y a los autores del paper arXiv:2611.32884). El modelo parte de la base Qwen3-VL-8B-Thinking, un transformer multimodal de 8.767 millones de parametros que procesa imagen y texto, y le incorpora un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) mediante el framework verl. El adaptador se ha fusionado en los pesos base, de modo que el repositorio contiene un modelo completo listo para cargar con transformers, no un adaptador separado.

La relevancia del modelo reside en su procedimiento de entrenamiento: el paper asociado, "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", estudia como el aprendizaje por refuerzo con recompensas verificables enseña a los agentes a actuar conforme a lo que creen, en lugar de responder de forma perezosa o inconsistente. El ajuste se realizo sobre un escenario de agente por turnos ("per-turn one-line action turn"), con un learning rate de 1e-5 y 50 pasos globales, lo que sugiere un entrenamiento corto y dirigido a modificar el comportamiento agentico mas que a reentrenar conocimiento general.

Se trata, por tanto, de un modelo de investigacion orientado a experimentacion con agentes multimodales y RL, no de un modelo de produccion pulido: la model card no declara licencia, idiomas ni resultados de benchmarks, y el numero de descargas (94) y likes (2) indica una difusion muy limitada. Su interes esta en reproducir o extender el trabajo del paper, no en sustituir a un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), base Qwen/Qwen3-VL-8B-Thinking con LoRA fusionado |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; el repo no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-8B-Thinking: un transformer multimodal que acepta entradas de imagen y texto (pipeline image-text-to-text) e incorpora un modo de razonamiento ("thinking") en la generacion. Sobre esta base se entreno un adaptador LoRA con r=16 y lora_alpha=32 (escala 2.0), mediante una ejecucion GRPO de verl identificada como grpo_qwen3vl_8b_thinking_turn, con learning rate 1e-5 y 50 pasos globales. El entrenamiento se realizo en un escenario de agente por turnos con acciones de una linea por turno, y segun la model card esta vinculado a la evidencia "Evidence-order 2df2d059" (pack-v48-sftrl8b).

La fusion se aplico a 252 modulos LoRA con la regla W <- W + (lora_alpha / r) * B @ A, calculada en fp32 y almacenada en bf16. El resto de tensores (498) son byte-identicos al modelo base, y los ficheros de configuracion, tokenizer, chat template, processor y generation config se mantienen sin cambios respecto a Qwen3-VL-8B-Thinking. El informe MERGE-REPORT.json verifica que tres modulos aleatorios quedan dentro del redondeo bf16 de la operacion y que el total de bytes de tensores coincide con el base (17.534.247.392). Al estar fusionado en bf16, las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador por separado. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de texto y razonamiento multimodal: hereda del base Qwen3-VL-8B-Thinking la capacidad de procesar imagenes junto con texto y de generar cadenas de razonamiento (modo thinking) antes de la respuesta.
- Comprension de imagen-texto: pipeline image-text-to-text, adecuado para tareas de descripcion, respuesta a preguntas sobre imagenes y extraccion de informacion visual.
- Comportamiento agentico por turnos: el ajuste GRPO se entreno especificamente para acciones de una linea por turno, orientado a que el agente actue conforme a sus creencias verificables.
- Razonamiento multi-paso: el modo thinking del base permite descomponer problemas en pasos intermedios.
- Tool calling / function calling: no disponible en la informacion proporcionada (el base Qwen3-VL suele soportarlo, pero no se confirma para este ajuste).
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales: modo thinking heredado del base; no se documentan vision adicional, audio ni otras modalidades.

## Casos de uso

- Investigacion en RL para agentes: reproducir o extender el experimento del paper arXiv:2611.32884, evaluando si el ajuste GRPO hace que el agente actue conforme a creencias verificables en entornos por turnos.
- Agentes que operan sobre capturas de pantalla o interfaces: al combinar vision y modo thinking, el modelo puede interpretar el estado visual de una UI y emitir una accion de una linea por turno, que es exactamente el formato con el que fue entrenado.
- Evaluacion de consistencia creencia-accion: usar el modelo como sujeto de prueba en experimentos que midan la brecha entre lo que el agente "cree" (evidencia disponible) y lo que hace, comparando con el base sin ajustar.
- Analisis de imagenes con razonamiento explicito: tareas de VQA o inspeccion visual donde se requiere una cadena de razonamiento auditable antes de la respuesta final.
- Baseline para estudios de fusion LoRA: el repositorio incluye verificaciones de fusion (MERGE-REPORT.json) utiles para comparar el comportamiento de un modelo fusionado en bf16 frente a base + adaptador en tiempo de ejecucion.
- Prototipado de pipelines multimodales con transformers: al ser un modelo completo en safetensors con configuracion del base intacta, se puede cargar directamente en transformers para experimentos de laboratorio sin gestionar adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.767 millones de parametros en bf16, los pesos ocupan aproximadamente 17,5 GB; se necesita margen adicional para activaciones y cache KV, por lo que en bf16 se recomienda al menos 24 GB de VRAM.
- En cuantizacion de 8 bits, los pesos bajan a unos 8,8 GB y en 4 bits a unos 4,4 GB, aunque el repositorio no distribuye variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 (40/80 GB) o H100 para bf16 sin compromisos; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto moderado, y tarjetas de 16 GB requeririan cuantizacion.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090 de 24 GB) en bf16 con contexto limitado; en 16 GB o menos hace falta cuantizar.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, y al tratarse de un modelo multimodal la compatibilidad con llama.cpp/Ollama requeriria conversion y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen3-vl-8b-thinking (este) | 8.767 M | no disponible | imagen-texto | no disponible | Hugging Face, 94 descargas |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8.8 B | no disponible en esta ficha | imagen-texto | la del base (no verificada aqui) | Hugging Face, ampliamente distribuido |
| Alternativas de 8B multimodales | no disponible | no disponible | imagen-texto | no disponible | no disponible |

La comparacion cuantitativa con alternativas no puede completarse: no hay benchmarks publicados para este ajuste ni datos de contexto declarados, y la unica referencia directa fiable es el propio modelo base, del que este se diferencia unicamente por los 252 modulos LoRA fusionados.

## Limitaciones y advertencias

- Licencia no declarada: la model card no especifica licencia, por lo que el uso comercial no esta garantizado y requiere contactar con el autor o consultar la licencia del modelo base.
- Idiomas no declarados: no se puede asumir soporte multilingue verificado para este ajuste concreto.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo thinking no elimina la posibilidad de razonamientos plausibles pero incorrectos.
- Ajuste de investigacion muy acotado: 50 pasos globales de GRPO sobre un escenario especifico (acciones de una linea por turno) pueden degradar o sesgar comportamientos fuera de ese formato.
- Fusion en bf16: las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion, lo que complica la reproducibilidad exacta de resultados.
- Sin benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales, lo que impide validar su calidad frente al base.
- Adopcion minima (94 descargas, 2 likes): escaso soporte comunitario, sin garantias de mantenimiento ni issues resueltos.
- Contexto no documentado: no se conoce la ventana maxima efectiva de este ajuste, lo que limita el diseno de aplicaciones con entradas largas.
- No apto como sustituto de produccion de un modelo generalista sin evaluacion previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/grpo-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
