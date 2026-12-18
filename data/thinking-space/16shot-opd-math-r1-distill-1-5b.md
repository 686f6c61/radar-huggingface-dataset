# Thinking-Space/16Shot-OPD-Math-R1-Distill-1.5B

## Resumen

16Shot-OPD-Math-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del profesor JustRL-DeepSeek-1.5B. Lo desarrolla el grupo Thinking-Space y su objetivo es demostrar que es posible transferir capacidades de razonamiento matematico con un conjunto de entrenamiento extremadamente reducido: 16 prompts semanticamente diversos, uno por cada cluster generado con BGE-M3 sobre el dataset DAPO-Math-17k.

El modelo mantiene la arquitectura Qwen2 del estudiante base (transformer decoder-only de 1.5B parametros) y se especializa en razonamiento matematico paso a paso, con soporte para modo de razonamiento mediante etiquetas think. Su relevancia radica en que, con solo 16 ejemplos y 300 pasos de entrenamiento, mejora la media de los benchmarks de matemáticas de 59.05 a 70.90 puntos, acercandose al profesor (72.74) y superando claramente al estudiante base en tareas como AIME 2025 (de 22.92 a 36.25).

Por su tamano reducido y licencia MIT, es un candidato practico para despliegue en GPU de consumo y para investigacion sobre metodos de destilacion eficientes en datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (~1.78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso max prompt 1.024 y max response 7.168 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser safetensors en transformers es compatible con cuantizacion estandar (fp16, bf16, int8, int4 via bitsandbytes/GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del estudiante DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros. El entrenamiento se realizo mediante destilacion on-policy (OPD) con muestreo de tokens (sampled-token), usando como profesor a JustRL-DeepSeek-1.5B. El conjunto de entrenamiento consistio en 16 prompts representativos de cluster (uno por cluster BGE-M3) extraidos de DAPO-Math-17k, exportados en el paso 300.

La configuracion de entrenamiento fue de 300 pasos, con 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW, y longitudes maximas de prompt de 1.024 tokens y de respuesta de 7.168 tokens. La innovacion principal es la eficiencia extrema en datos: con solo 16 ejemplos se obtiene una mejora sustancial en razonamiento matematico, lo que sugiere que la seleccion semantica de prompts representativos es suficiente para guiar la destilacion on-policy. El modelo conserva el modo de razonamiento del estudiante base, con etiquetas think para el proceso de pensamiento paso a paso.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con salida final en formato \boxed{}.
- Modo de razonamiento explicito mediante etiquetas think, heredado del estudiante DeepSeek-R1-Distill-Qwen-1.5B.
- Resolucion de problemas de competicion matematica (MATH-500, AMC 2023, AIME 2025).
- Generacion de cadenas de razonamiento largas (hasta 7.168 tokens de respuesta en entrenamiento; la generacion de ejemplo usa max_new_tokens=16384).
- Soporte de chat conversacional mediante apply_chat_template.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion automatica de problemas matematicos de competicion: el modelo puede generar razonamiento paso a paso y respuesta final en \boxed{}, adecuado para sistemas de correccion automatica o tutoria de olimpiadas matematicas gracias a su entrenamiento especifico en MATH-500, AMC y AIME.
- Tutoria matematica interactiva: con soporte de chat template y modo de razonamiento, puede gestionar conversaciones multi-turno donde el estudiante plantea dudas y el modelo desglosa la solucion, siendo viable en GPU de consumo por su tamano de 1.5B.
- Generacion de explicaciones didacticas: el modo think permite mostrar el proceso de resolucion antes de la respuesta final, util para materiales educativos y plataformas de aprendizaje.
- Evaluacion de metodos de destilacion: como checkpoint de investigacion, sirve para reproducir y comparar experimentos de On-Policy Distillation con pocos ejemplos frente al estudiante base y al profesor.
- Prototipado de asistentes matematicos en entornos con recursos limitados: al caber en GPU consumer y soportar cuantizacion, es adecuado para demos locales y pruebas de concepto sin infraestructura de datacenter.
- Filtrado y verificacion de soluciones matematicas: puede usarse como generador de soluciones candidatas en pipelines de evaluacion de datasets o en la creacion de datos sinteticos de razonamiento.
- Integracion en pipelines de transformers y TGI: los tags indican compatibilidad con text-generation-inference y endpoints_compatible, lo que facilita su despliegue como servicio de generacion de texto.

## Benchmarks y rendimiento

| Benchmark | Estudiante base | 16Shot-OPD-Math-R1-Distill-1.5B | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83.93 | 89.58 | 91.47 |
| AMC 2023 | 70.31 | 86.88 | 88.43 |
| AIME 2025 | 22.92 | 36.25 | 38.33 |
| Media | 59.05 | 70.90 | 72.74 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.6 GB de pesos mas overhead de activaciones y KV cache; el repo ocupa 3.6 GB en safetensors.
- En cuantizacion int8: alrededor de 2 GB de VRAM; en int4/GGUF Q4: aproximadamente 1-1.5 GB, aunque estos formatos no se documentan explicitamente en la model card.
- GPU recomendadas: cabe holgadamente en GPU de consumo como RTX 3060 12GB, RTX 4070, RTX 4090; tambien en A100, H100 y L4 para despliegue en servidor.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag text-generation-inference), endpoints_compatible; llama.cpp/Ollama/vLLM no se documentan explicitamente pero son compatibles con pesos safetensors convertibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La generacion de ejemplo usa max_new_tokens=16384, temperature=0.6, top_p=0.95 y do_sample=True, lo que implica respuestas potencialmente largas y mayor latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| 16Shot-OPD-Math-R1-Distill-1.5B | 1.78B | No disponible | 89.58 | 36.25 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.78B | No disponible | 83.93 | 22.92 | MIT (segun modelo base) | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | ~1.5B | No disponible | 91.47 | 38.33 | No disponible | Hugging Face |

El modelo destilado se situa entre el estudiante base y el profesor, con una mejora de +5.65 puntos en MATH-500 y +13.33 en AIME 2025 respecto al base, y a menos de 2 puntos de media del profesor. No se dispone de datos de contexto ni de otros benchmarks para una comparativa mas amplia.

## Limitaciones y advertencias

- Entrenado exclusivamente para matematicas y en ingles; el rendimiento en otras tareas (codigo, conocimiento general, multilingue) no esta documentado y probablemente sea inferior al del estudiante base en dominios no matematicos.
- Riesgo de alucinacion en problemas fuera de distribucion o en contextos conversacionales no matematicos, dado el ajuste especifico con 16 prompts de DAPO-Math-17k.
- La longitud de contexto no esta documentada; el entrenamiento uso prompts de hasta 1.024 tokens y respuestas de hasta 7.168, por lo que contextos muy largos pueden degradar el rendimiento.
- El modo de razonamiento con etiquetas think puede generar respuestas muy largas (hasta 16.384 tokens en el ejemplo), aumentando coste y latencia.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-1.5B y del profesor JustRL-DeepSeek-1.5B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigacion sin validacion comunitaria extensa.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/16Shot-OPD-Math-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en HF: https://huggingface.co/papers/2609.04172
- Repositorio GitHub One-Shot-OPD: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor JustRL-DeepSeek-1.5B: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
