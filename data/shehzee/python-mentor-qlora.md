# Shehzee/python-mentor-qlora

## Resumen

Python Mentor es un adaptador LoRA (PEFT) entrenado con QLoRA sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, orientado a la ensenanza y asistencia en programacion Python. No es un modelo autonomo: requiere cargar el modelo base y adjuntar los pesos del adaptador (`adapter_model.safetensors`) para funcionar. Lo desarrolla el usuario de Hugging Face Shehzee como proyecto educativo de estudiante, ejecutado en la GPU gratuita de Google Colab.

El adaptador anade comportamiento de tutoria en Python (explicaciones de conceptos, recorrido de codigo, ayuda con errores y ejemplos practicos) sobre un transformer causal de la familia Qwen2 (`Qwen2ForCausalLM`) de 1.500 millones de parametros. El entrenamiento consistio en un ajuste fino supervisado sobre 1.509 ejemplos de pregunta-respuesta de Python de un solo turno, con solo 18.464.768 parametros entrenables (el 1,0284 % del total del modelo base).

Es relevante como ejemplo documentado de un flujo QLoRA reproducible con recursos minimos (menos de 40 minutos en una T4), no como herramienta de produccion. El propio autor declara que el adaptador acerto por completo en 3 de 10 preguntas de una evaluacion manual y que no debe tratarse como referencia autoritativa de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (`Qwen2ForCausalLM`) con adaptador LoRA |
| Parametros totales | 1.795.552.768 (modelo base); 18.464.768 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base cuantizado en 4 bits NF4 durante el entrenamiento (QLoRA); tipos de cuantizacion para inferencia no disponibles |
| Idiomas soportados | Ingles (lenguaje natural); Python (codigo) |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`), formato PEFT/LoRA |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer causal decoder-only de la familia Qwen2 con 1.795.552.768 parametros. El metodo de ajuste es QLoRA: el modelo base se cuantiza en 4 bits NF4 y se entrenan adaptadores LoRA de bajo rango mediante ajuste fino supervisado (SFT). Los pesos entrenables suman 18.464.768 parametros, un 1,0284 % del total, lo que permite el entrenamiento en hardware de gama baja.

Los datos de entrenamiento son 1.509 ejemplos de pregunta-respuesta de Python de un solo turno, divididos en 1.261 para entrenamiento y 248 para evaluacion. El entrenamiento duro 3 epocas (474 pasos) en unos 37 minutos y 53 segundos sobre una unica NVIDIA Tesla T4 (nivel gratuito de Google Colab). El autor no declara optimizacion de hiperparametros ni uso de RLHF/DPO; se trata de un SFT directo. La libreria utilizada es PEFT 0.21.2 sobre Transformers.

## Capacidades

- Generacion de texto y explicaciones de conceptos de Python (de principiante a avanzado).
- Recorrido y explicacion de fragmentos de codigo Python.
- Ayuda con errores y depuracion a nivel basico.
- Generacion de pequenos ejemplos de codigo Python.
- Conversacion de un solo turno con formato de chat (incluye `chat_template.jinja`).
- Hereda del modelo base la capacidad de razonamiento con etiquetas think, aunque el adaptador no la entrena de forma especifica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada.
- Capacidades multilingues: limitadas al ingles en lenguaje natural; no se declara soporte de castellano.
- Vision o audio: no disponible.

## Casos de uso

- Prototipo educativo de tutoria de Python: cargar el modelo base mas el adaptador para generar explicaciones de conceptos basicos en un cuaderno o demo interna, asumiendo supervision humana por su baja fiabilidad.
- Material de apoyo en cursos introductorios: usar el adaptador para redactar borradores de explicaciones y ejemplos que un instructor revisa y corrige antes de publicarlos.
- Reproduccion de un flujo QLoRA: servir como plantilla de referencia para quien quiera entrenar su propio adaptador educativo en una T4 gratuita, reutilizando los hiperparametros y la estructura de datos documentados.
- Experimentacion con PEFT: integrar el adaptador en pipelines de Transformers/PEFT para estudiar como el ajuste de bajo rango altera el comportamiento del modelo base en un dominio concreto.
- Generacion de ejercicios de Python para revision manual: producir enunciados y soluciones candidatas que despues se validan con tests automatizados antes de su uso.
- Demostraciones de docencia e investigacion: ilustrar en clase las diferencias entre un modelo base y su version ajustada, y los limites de un adaptador pequeno con datos escasos.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni ningun escenario sin revision humana, dado su rendimiento declarado (3 de 10 respuestas correctas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una evaluacion manual de 10 preguntas:

| Metrica | Resultado |
|---|---|
| Respuestas totalmente correctas | 3 de 10 |
| Respuestas parcialmente correctas | 3 de 10 |
| Respuestas incorrectas | 4 de 10 |
| Puntuacion media | 2,80 / 5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 1.500 millones de parametros, por lo que en 4 bits ocupa del orden de 1 GB de pesos y en fp16 alrededor de 3,5 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4 (16 GB). Para inferencia, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente en cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, siempre que se cuantice el modelo base.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained`) es el flujo documentado; llama.cpp, Ollama o vLLM requeririan fusionar el adaptador con el modelo base y convertir los pesos, algo no documentado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Python Mentor (este adaptador) | 1.500 M (base) + 18,5 M (adaptador) | no disponible | Tutoria de Python via LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B | MIT | Adaptador PEFT en Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | no disponible | Modelo base generalista de razonamiento | MIT (segun el modelo base) | Modelo completo en Hugging Face |
| Alternativas de tutoria de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con otros adaptadores o modelos de tutoria de Python.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador no esta listo para produccion y que solo acerto por completo en 3 de 10 preguntas de su evaluacion manual.
- No debe tratarse como referencia autoritativa de Python: puede generar codigo incorrecto o explicaciones erroneas (riesgo de alucinacion).
- Entrenado con solo 1.509 ejemplos de un solo turno; no se ha evaluado en conversaciones multi-turno ni en tareas complejas.
- Idioma limitado al ingles en lenguaje natural; no se declara soporte de castellano.
- No se han realizado optimizacion de hiperparametros ni evaluaciones con benchmarks estandar.
- Es un adaptador, no un modelo autonomo: sin el modelo base no funciona, y su licencia efectiva depende tambien de la del modelo base.
- Licencia MIT declarada, lo que permite uso comercial segun los terminos del repositorio, pero sin garantias de calidad ni de exactitud.
- Proyecto educativo con 23 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte declarados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Shehzee/python-mentor-qlora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de referencia del modelo base (arXiv:2501.12948): https://arxiv.org/abs/2501.12948
- Libreria PEFT: https://huggingface.co/docs/peft
