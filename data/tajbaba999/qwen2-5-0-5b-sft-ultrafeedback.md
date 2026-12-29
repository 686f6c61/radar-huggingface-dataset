# tajbaba999/Qwen2.5-0.5B-SFT-UltraFeedback

## Resumen

Qwen2.5-0.5B-SFT-UltraFeedback es un adaptador LoRA (PEFT) entrenado mediante fine-tuning supervisado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario tajbaba999 en Hugging Face. El adaptador se ha ajustado con el split `train_sft` del dataset HuggingFaceH4/ultrafeedback_binarized, un conjunto orientado a preferencias y calidad de respuestas conversacionales. El objetivo declarado es mejorar la predicción de respuestas de referencia del asistente sin reentrenar los pesos completos del modelo base.

El repositorio tiene un tamaño de 0,0 GB (solo contiene los ficheros del adaptador, no los pesos del modelo base) y registra 0 descargas y 0 likes en el momento de la consulta. Se trata de un experimento de ajuste reproducible y de bajo coste: 626 conversaciones, una época y un pico de 512 tokens por secuencia, lo que lo sitúa como una pieza útil para estudiar flujos de SFT sobre modelos pequeños de 0,5B de parámetros más que como un modelo listo para producción.

La relevancia actual es acotada pero clara: demuestra un pipeline mínimo de SFT con LoRA en PyTorch sobre un modelo instructivo pequeño, con métricas de pérdida y perplejidad publicadas sobre un subconjunto filtrado de 65 conversaciones de `test_sft`. El adaptador solo es utilizable cargándolo junto con Qwen/Qwen2.5-0.5B-Instruct, y su licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible para el adaptador; modelo base Qwen2.5-0.5B-Instruct de 0,5B (aproximadamente 494M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso un maximo de 512 tokens por secuencia. El modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens segun su documentacion oficial |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador; el modelo base admite cuantizacion en GGUF, AWQ, GPTQ y bitsandbytes segun el ecosistema Qwen2.5 |
| Idiomas soportados | No disponibles (la model card no lo especifica; el modelo base Qwen2.5 declara soporte multilingue) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con un bucle de entrenamiento en PyTorch sobre Qwen/Qwen2.5-0.5B-Instruct. La pérdida de entrenamiento se calcula exclusivamente sobre la respuesta final del asistente y su token de terminación de chat, lo que es la practica habitual en SFT conversacional para no penalizar los turnos del usuario. El dataset empleado es HuggingFaceH4/ultrafeedback_binarized, restringido al split `train_sft`.

La configuracion de entrenamiento declarada es: 626 conversaciones, 1 época, tasa de aprendizaje 0,0002, batch size 1, acumulación de gradientes 8 y un máximo de 512 tokens por conversación. No se especifican el rango de LoRA, los módulos objetivo ni el optimizador. La evaluación se realizo sobre 65 conversaciones del split `test_sft` con el mismo límite de 512 tokens, comparando pérdida de respuesta y perplejidad entre el modelo base y el ajustado.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Ajuste dirigido a mejorar la predicción de respuestas de referencia del asistente sobre datos de tipo UltraFeedback.
- Capacidad de instrucciones básicas y respuesta multi-turno, limitada por el tamaño de 0,5B y por el contexto usado en entrenamiento (512 tokens).
- No se declara soporte específico de tool calling, function calling ni agentes en la model card.
- No se declara soporte de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información del adaptador; dependen del modelo base Qwen2.5.

## Casos de uso

- Experimentos reproducibles de SFT con LoRA: el repositorio documenta configuración y métricas, por lo que sirve como referencia para validar un pipeline de ajuste supervisado sobre modelos de 0,5B.
- Evaluación de pérdida y perplejidad en respuestas de referencia: útil para comparar recetas de ajuste antes de escalar a modelos mayores.
- Prototipado de asistentes conversacionales ligeros: cargando el adaptador sobre Qwen2.5-0.5B-Instruct se obtiene un chatbot de bajo coste para pruebas internas y demostraciones en CPU o GPU consumer.
- Investigación en alineación y calidad de respuesta: permite analizar cómo un SFT mínimo sobre UltraFeedback altera las métricas de predicción sobre respuestas de referencia.
- Educación y formación: ejemplo práctico de entrenamiento LoRA con selección de pérdida solo en el turno del asistente.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para DPO o RLHF sobre el mismo dataset binario de UltraFeedback, aunque esos pasos no están incluidos en el repositorio.

## Benchmarks y rendimiento

| Modelo | Answer loss | Perplexity |
|---|---:|---:|
| Base (Qwen2.5-0.5B-Instruct) | 1,4053 | 4,0767 |
| Fine-tuned (adaptador) | 1,3714 | 3,9408 |

Las métricas corresponden a 65 conversaciones de `test_sft` con un máximo de 512 tokens por conversación. La propia model card advierte de que estas cifras miden la predicción de respuestas de referencia en un subconjunto filtrado y que la calidad y la seguridad de las respuestas generadas requieren una evaluación separada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16/bf16: aproximadamente 1 GB de pesos, más overhead de activaciones y caché KV; en la practica, entre 1,5 y 3 GB según longitud de contexto y batch.
- VRAM estimada del adaptador LoRA: unos pocos MB adicionales sobre el modelo base.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; también es viable en CPU para pruebas puntuales.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, dependiendo del backend.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI requieren fusionar previamente el LoRA o usar soporte de adaptadores dinámicos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un modelo de 0,5B en GPU consumer se espera una generación muy rápida, pero no hay mediciones publicadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-SFT-UltraFeedback (adaptador) | 0,5B base + LoRA | No especificado en el adaptador (base: hasta 32.768 tokens) | Answer loss 1,3714; perplexity 3,9408 en 65 conversaciones | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | Hasta 32.768 tokens | Answer loss 1,4053; perplexity 4,0767 en el mismo test | Apache 2.0 segun el modelo base | Ampliamente disponible |
| Adaptadores SFT similares sobre Qwen2.5-0.5B | 0,5B base + LoRA | Variable | No disponible | Variable | Depende del repositorio |

La comparativa directa con otros adaptadores LoRA sobre Qwen2.5-0.5B no está disponible en la información proporcionada. Frente al modelo base, el adaptador mejora ligeramente la pérdida de respuesta (de 1,4053 a 1,3714) y la perplejidad (de 4,0767 a 3,9408) en el subconjunto evaluado.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere cargar Qwen/Qwen2.5-0.5B-Instruct y aplicar el LoRA con PEFT.
- La licencia del adaptador no está especificada; antes de un uso comercial debe verificarse la licencia del modelo base (Apache 2.0 en Qwen2.5-0.5B-Instruct) y la del dataset UltraFeedback.
- El entrenamiento se limitó a 626 conversaciones y 512 tokens por secuencia, por lo que el adaptador puede degradar el comportamiento en conversaciones largas o fuera de la distribución de UltraFeedback.
- Las métricas publicadas se basan en pérdida y perplejidad sobre 65 conversaciones filtradas; no hay evaluación de calidad generativa, seguridad ni sesgos.
- Riesgo de alucinación: inherente a un modelo de 0,5B de parámetros; el adaptador no incorpora mecanismos de verificación factual.
- Sesgos conocidos: no documentados en la model card; el dataset UltraFeedback puede introducir sesgos de estilo y preferencia propios de sus anotadores.
- Idiomas soportados no documentados para el adaptador; el comportamiento multilingüe depende del modelo base y no ha sido evaluado tras el ajuste.
- El repositorio registra 0 descargas y 0 likes y fue creado el 29 de diciembre de 2026, por lo que no existe validación comunitaria ni mantenimiento conocido.
- No se documentan hiperparámetros de LoRA (rango, alpha, módulos objetivo), lo que dificulta la reproducibilidad exacta del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tajbaba999/Qwen2.5-0.5B-SFT-UltraFeedback
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
