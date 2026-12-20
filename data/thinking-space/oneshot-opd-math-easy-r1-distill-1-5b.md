# Thinking-Space/OneShot-OPD-Math-Easy-R1-Distill-1.5B

## Resumen

OneShot-OPD-Math-Easy-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros (aproximadamente 1,8B) desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) en un solo paso sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B. El profesor utilizado es JustRL-DeepSeek-1.5B y el entrenamiento se realizo con un unico prompt facil (identificado como `t59`) del dataset DAPO-Math-17k, exportado en el paso 300.

El modelo pertenece a la familia Qwen2 (arquitectura transformer decoder-only) y esta especializado en razonamiento matematico y generacion de cadenas de razonamiento paso a paso. Su relevancia radica en que demuestra que la destilacion on-policy puede producir mejoras sustanciales en benchmarks de matematicas con un solo ejemplo de entrenamiento, lo que reduce drasticamente el coste computacional y de datos frente a esquemas tradicionales de destilacion o RL.

Se distribuye bajo licencia MIT, con pesos en formato safetensors, y esta orientado a inferencia de texto en ingles con soporte para chat y razonamiento estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 (aprox. 1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usa max prompt 1.024 y max response 7.168 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 1.777.088.000 parametros, afinado a partir de DeepSeek-R1-Distill-Qwen-1.5B. La innovacion principal es el metodo de entrenamiento: destilacion on-policy (OPD) con muestreo de tokens, aplicada en un regimen de "un solo ejemplo" (One-Shot). El profesor es JustRL-DeepSeek-1.5B, un modelo de 1,5B entrenado con RL. El estudiante se entrena durante 300 pasos, con 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW, y longitudes maximas de prompt de 1.024 tokens y de respuesta de 7.168 tokens.

El unico dato de entrenamiento es el prompt `t59` (categoria "easy") del dataset BytedTsinghua-SIA/DAPO-Math-17k, exportado en el paso 300. A pesar de la minima cantidad de datos, el modelo mejora de forma consistente sobre su base en todos los benchmarks de matematicas evaluados, lo que sugiere que la senal del profesor en un prompt representativo es suficiente para transferir capacidades de razonamiento. El modelo conserva el formato de chat y las etiquetas think heredadas de la familia DeepSeek-R1-Distill.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con salida final en formato `\boxed{}`.
- Resolucion de problemas de algebra, aritmetica y competicion matematica (MATH-500, AMC, AIME).
- Razonamiento multi-paso con cadenas de pensamiento (etiquetas think heredadas del modelo base).
- Soporte de conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, no evaluada especificamente en la informacion disponible).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion proporcionada.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas de algebra y aritmetica mostrando el razonamiento paso a paso, lo que lo hace adecuado para plataformas educativas que necesitan explicaciones detalladas y no solo la respuesta final.
- Generacion de soluciones para datasets de competicion: su rendimiento en MATH-500 (88,00) y AMC 2023 (80,94) lo hace util para pre-anotar o verificar soluciones en pipelines de curación de datos matematicos.
- Asistente de resolucion de ecuaciones en entornos de desarrollo: integrado via transformers, puede resolver ecuaciones simbolicas sencillas y devolver la respuesta en `\boxed{}` para su parseo automatico.
- Evaluacion de tecnicas de destilacion: como artefacto de investigacion, sirve para reproducir y comparar experimentos de OPD con un solo ejemplo frente a metodos tradicionales.
- Prototipado rapido de modelos de razonamiento en GPU de consumo: con 1,8B de parametros, cabe en GPU consumer y permite experimentar con cadenas de razonamiento sin infraestructura de datacenter.
- Generacion de datos sinteticos de razonamiento: puede producir trazas de razonamiento matematico para aumentar datasets de entrenamiento de modelos mayores.
- Chatbot especializado en matematicas basicas: mediante plantilla de chat, puede gestionar conversaciones multi-turno en ingles sobre problemas matematicos.

## Benchmarks y rendimiento

| Benchmark | Student Base (DeepSeek-R1-Distill-Qwen-1.5B) | OneShot-OPD-Math-Easy-R1-Distill-1.5B | Teacher (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 88,00 | 91,47 |
| AMC 2023 | 70,31 | 80,94 | 88,43 |
| AIME 2025 | 22,92 | 31,25 | 38,33 |
| Promedio | 59,05 | 66,73 | 72,74 |

El modelo supera a su base en los tres benchmarks (+4,07 en MATH-500, +10,63 en AMC 2023, +8,33 en AIME 2025), cerrando aproximadamente la mitad de la brecha hacia el profesor JustRL-1.5B. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, MMLU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1,2 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100 son compatibles.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas en fp16, y en tarjetas con 4 GB o mas con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (TGI, etiqueta presente en el Hub), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible, aunque al ser un Qwen2 en safetensors son habitualmente convertibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| OneShot-OPD-Math-Easy-R1-Distill-1.5B | 1,8B | No disponible | 88,00 | 80,94 | 31,25 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,8B | No disponible | 83,93 | 70,31 | 22,92 | MIT | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | 1,5B | No disponible | 91,47 | 88,43 | 38,33 | No disponible | Hugging Face |

El modelo se situa entre su base y el profesor en los tres benchmarks, con una licencia permisiva (MIT) que facilita su uso comercial, a diferencia de otros modelos de razonamiento con licencias mas restrictivas.

## Limitaciones y advertencias

- Entrenado con un unico prompt de dificultad "easy"; su generalizacion a dominios distintos de las matematicas no esta evaluada.
- Idiomas soportados limitados al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en problemas matematicos fuera de distribucion o de mayor dificultad (AIME 2025 se queda en 31,25 frente a 38,33 del profesor).
- La longitud de contexto no esta documentada; el entrenamiento usa respuestas de hasta 7.168 tokens, por lo que contextos muy largos pueden degradar el rendimiento.
- No se documenta soporte de tool calling ni de agentes; su uso en pipelines que requieran function calling no esta garantizado.
- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek-R1-Distill-Qwen-1.5B tiene su propia licencia que conviene revisar para produccion.
- Modelo de investigacion con 116 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El metodo de entrenamiento con un solo ejemplo puede inducir sobreajuste al estilo del prompt `t59`; se recomienda validar en el dominio objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Easy-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en HF: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion HF: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
