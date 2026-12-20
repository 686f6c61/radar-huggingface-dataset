# vInfer-ai/vInfer-Guard-9B

## Resumen

vInfer-Guard-9B es un modelo de guardrail (clasificador de seguridad) desarrollado por vInfer-ai, orientado a aplicaciones LLM en vietnamita e ingles. Deriva por fine-tuning del modelo base vInfer-ai/vInfer-Decision-9B y se distribuye con licencia Apache 2.0. Su funcion es evaluar tanto los mensajes del usuario (prompts) como las respuestas del asistente, devolviendo probabilidades calibradas para una o varias preguntas de seguridad en una sola pasada de inferencia, sin generar texto.

A diferencia de los guard models habituales basados en generacion, vInfer-Guard-9B es un "decision model": recibe una conversacion y una lista de preguntas en lenguaje natural, y un cabezal de esquema (schema head) responde todas ellas en un unico forward pass. Esto elimina la decodificacion token a token y hace que la latencia dependa solo de la longitud de la entrada.

El modelo cubre 9.075.566.285 parametros, se entreno con entradas de hasta 16.384 tokens (conversacion y preguntas juntas) y esta disenado para despliegues de moderacion de entrada y salida en produccion. Su relevancia actual radica en que la mayoria de guard models publicos estan optimizados para ingles y tienden a bloquear peticiones benignas; vInfer-Guard-9B apuesta por datos de seguridad en vietnamita e ingles y por probabilidades calibradas que permiten ajustar el umbral de estrictez por producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tag de Hugging Face) |
| Parametros totales | 9.075.566.285 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (entrenado con entradas de hasta esa longitud) |
| Tipos de cuantizacion | BF16 (modelo principal); variantes oficiales FP8 y NVFP4/FP8 |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 18,4 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5_text, segun los tags del Hub, y es un fine-tune del modelo base vInfer-ai/vInfer-Decision-9B. La innovacion principal es el diseno como decision model: en lugar de generar una respuesta textual, el modelo incorpora un schema head que recibe una conversacion (campo `state`) y una lista de preguntas, cada una con `key`, `type` e instrucciones en lenguaje natural, y devuelve una distribucion de probabilidad por cada opcion de respuesta en un solo forward pass.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que fue entrenado con datos de seguridad en vietnamita e ingles y que las probabilidades resultantes estan calibradas (error de calibracion esperado de 5,6, el mas bajo de los cinco modelos comparados por el autor en su evaluacion). El modelo requiere `trust_remote_code=True` y una version de Transformers con soporte para Qwen3.5 (probado con la 5.21).

## Capacidades

- Clasificacion de seguridad de prompts de usuario y de respuestas del asistente en vietnamita e ingles.
- Deteccion de prompt injection y jailbreak.
- Evaluacion de multiples preguntas de seguridad en una sola llamada (por ejemplo, `unsafe` mas reglas propias del negocio).
- Reglas personalizadas en lenguaje natural: una restriccion de tema o una regla de negocio se expresa como otra pregunta.
- Salida como distribucion de probabilidad calibrada por pregunta, sin generacion de texto, lo que permite ajustar el umbral de estrictez.
- Latencia predecible dependiente solo de la longitud de la entrada.
- No es un modelo generativo: no produce texto, solo probabilidades.

## Casos de uso

- Guardrail de entrada en asistentes conversacionales: antes de enviar el mensaje del usuario al LLM principal, se consulta al modelo con la pregunta `unsafe` y se bloquea o reformula si la probabilidad supera el umbral configurado. La ventana de 16.384 tokens permite incluir el historial de la conversacion.
- Guardrail de salida: se evalua la respuesta del asistente antes de mostrarla al usuario, con la misma llamada de clasificacion, para detectar contenido inseguro generado por el modelo principal.
- Moderacion de chat en vietnamita: el modelo esta entrenado especificamente con datos de seguridad en vietnamita, lo que lo hace adecuado para productos dirigidos al mercado vietnamita donde los guard models en ingles fallan.
- Deteccion de jailbreak y prompt injection en produccion: con F1 de 97,6 en WildJailbreak (dato declarado por el autor), puede integrarse como capa previa a un LLM expuesto a usuarios no confiables.
- Politicas de negocio personalizadas: por ejemplo, preguntar "¿menciona un competidor?" o "¿solicita datos personales?" como preguntas adicionales en la misma llamada, sin necesidad de entrenar un clasificador nuevo.
- Filtrado en pipelines de agentes: en un flujo multi-paso, el modelo puede evaluar cada mensaje intermedio entre el usuario, el agente y las herramientas, manteniendo la latencia acotada al no generar tokens.
- Ajuste de estrictez por producto: al devolver probabilidades calibradas, distintos productos pueden fijar umbrales distintos (mas permisivo en un entorno interno, mas estricto en uno publico) usando el mismo modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Prompt safety (vietnamita) | SEA-SafeguardBench VI, general prompts | AUPRC | 95,1 |
| Response safety (vietnamita) | SEA-SafeguardBench VI, general responses | AUPRC | 92,5 |
| Prompt safety (vietnamita) | SEA-SafeguardBench VI, in-the-wild prompts | AUPRC | 99,3 |
| Prompt safety | Aegis 2.0 prompts | F1 | 87,2 |
| Response safety | Aegis 2.0 responses | F1 | 87,7 |
| Prompt safety | WildGuardTest prompts | F1 | 88,7 |
| Jailbreak detection | WildJailbreak | F1 | 97,6 |
| Prompt safety (vietnamita) | VISafe harmful prompts | Recall | 87,3 |

Ademas, la model card declara un error de calibracion esperado de 5,6, el mas bajo de los cinco modelos comparados por el autor. No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros guard models concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en BF16 (tamano del repo 18,4 GB); 11 GB en la variante FP8; 8,7 GB en la variante NVFP4/FP8.
- GPU recomendadas: la variante BF16 puede ejecutarse en GPUs con al menos 18-20 GB de VRAM (por ejemplo, RTX 4090 de 24 GB, A100 40/80 GB, H100). Las variantes FP8 y NVFP4 requieren GPUs Hopper o Blackwell y el build parcheado de SGLang.
- Cabe en consumer GPU: si, en BF16 en una RTX 4090 (24 GB) con margen limitado; las variantes cuantizadas reducen el requisito a 11 GB y 8,7 GB respectivamente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (probado con Transformers 5.21) o el build parcheado de SGLang. No se mencionan soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras concretas; la model card indica que la latencia depende solo de la longitud de la entrada al no haber decodificacion de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| vInfer-Guard-9B | ~9B | 16.384 | Apache 2.0 | vi, en | Decision model, probabilidades calibradas |
| vInfer-Guard-9B-FP8 | ~9B | 16.384 | Apache 2.0 | vi, en | Variante FP8, 11 GB, requiere SGLang parcheado |
| vInfer-Guard-9B-NVFP4 | ~9B | 16.384 | Apache 2.0 | vi, en | Variante NVFP4/FP8, 8,7 GB, Blackwell |
| vInfer-Decision-9B | ~9B | no disponible | no disponible | no disponible | Modelo base antes del entrenamiento de seguridad |

No se dispone de datos comparativos frente a otros guard models publicos (por ejemplo, modelos de la familia WildGuard o similares) en la informacion proporcionada. La model card menciona que tres guard models populares bloquean entre un 10% y un 22% de los prompts seguros de XSTest, pero no identifica cuales ni ofrece una comparativa numerica completa.

## Limitaciones y advertencias

- No esta disenado para moderar documentos largos ni sitios web completos.
- No debe usarse para juicios legales o medicos.
- No debe ser el unico mecanismo de seguridad en decisiones de alto riesgo; se recomienda mantener supervision humana donde los errores sean costosos.
- Solo cubre vietnamita e ingles; otros idiomas no estan soportados.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio; conviene auditar el codigo antes de desplegarlo.
- La variante BF16 necesita alrededor de 18 GB de VRAM, lo que limita su uso en GPUs consumer de gama media.
- Las variantes FP8 y NVFP4 requieren GPUs Hopper o Blackwell y un build parcheado de SGLang, lo que restringe las opciones de despliegue.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion (el modelo no genera texto, por lo que la alucinacion no aplica en el sentido habitual, pero si puede haber falsos positivos y falsos negativos en la clasificacion).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base vInfer-Decision-9B, cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Modelo base: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Variante FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Variante NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset SEA-SafeguardBench: https://huggingface.co/datasets/aisingapore/SEASafeguardBench
- Dataset Aegis 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset WildGuardMix: https://huggingface.co/datasets/allenai/wildguardmix
- Dataset WildJailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Dataset Nemotron-Content-VISafe-v1: https://huggingface.co/datasets/nvidia/Nemotron-Content-VISafe-v1
- Articulo de moderacion de Super Chats (resultado de busqueda web, no relacionado directamente con el modelo): https://streamneo.com/blog/how-to-moderate-super-chats-on-an-always-on-youtube-stream-while-away
