# Thinking-Space/OneShot-OPD-Math-Llama-3.2-3B

## Resumen

OneShot-OPD-Math-Llama-3.2-3B es un modelo de lenguaje de 3.606 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) del profesor GT-Llama-3.2-3B-Instruct-MATH hacia el modelo base Llama-3.2-3B-Instruct de Meta. La particularidad del trabajo es que todo el proceso de destilacion utiliza un unico prompt de dificultad media (`t22`) del dataset DAPO-Math-17k, exportado en el paso 300, durante 300 pasos de entrenamiento con 64 rollouts por paso y una tasa de aprendizaje de 1e-6.

El modelo resuelve el problema de mejorar el razonamiento matematico de un modelo pequeno de 3B parametros sin necesidad de un dataset de destilacion masivo, lo que reduce drasticamente el coste computacional del ajuste. Es relevante ahora porque demuestra que la destilacion on-policy con una sola muestra puede acercar a un estudiante de 3B al rendimiento de su profesor en benchmarks de matematicas (MATH-500 y AMC 2023), con una ganancia media de 11,98 puntos porcentuales sobre el modelo base.

Se distribuye en formato safetensors con licencia Llama 3.2 y esta orientado exclusivamente a generacion de texto en ingles con enfasis en matematicas y razonamiento paso a paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso maximo de prompt de 1.024 tokens y respuesta de 7.168 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Modelo profesor | zhang-wei-cheng/GT-Llama-3.2-3B-Instruct-MATH |
| Dataset de entrenamiento | BytedTsinghua-SIA/DAPO-Math-17k (1 prompt, `t22`) |
| Pasos de entrenamiento | 300 |
| Rollouts por paso | 64 |
| Tasa de aprendizaje | 1e-6 (AdamW) |
| Max prompt / respuesta | 1.024 / 7.168 tokens |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer decoder-only de Llama 3.2 3B Instruct, con 3.606 millones de parametros densos y pesos en safetensors. No se introducen cambios arquitectonicos respecto al modelo base; el ajuste se realiza exclusivamente a nivel de pesos mediante destilacion on-policy (variante sampled-token), en la que el estudiante genera sus propias secuencias y se alinea con la distribucion del profesor token a token.

El entrenamiento se llevo a cabo con un unico prompt de dificultad media (`t22`) extraido del dataset DAPO-Math-17k en el paso 300, durante 300 pasos con 64 rollouts por paso y AdamW con tasa de aprendizaje 1e-6. La longitud maxima de prompt fue de 1.024 tokens y la de respuesta de 7.168 tokens. No se reporta en la informacion disponible el uso de RLHF, DPO ni datos adicionales fuera de ese unico prompt. La innovacion tecnica destacable es precisamente la viabilidad de la destilacion on-policy con una sola muestra de entrenamiento, que acerca al estudiante (3B) al rendimiento del profesor en tareas de matematicas.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico paso a paso.
- Resolucion de problemas de matematicas de competicion y de nivel escolar, con formato de respuesta final en `\boxed{}` segun el ejemplo de uso de la model card.
- Razonamiento multi-paso orientado a problemas matematicos (el modelo ha sido destilado especificamente para esta tarea).
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`), heredada de Llama-3.2-3B-Instruct.
- Generacion de codigo y otras capacidades generales heredadas del modelo base, aunque no se documentan mejoras especificas en la informacion disponible.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion proporcionada.

## Casos de uso

- Tutoria de matematicas paso a paso: el modelo puede recibir un problema en lenguaje natural o LaTeX y devolver una solucion razonada con el resultado final en `\boxed{}`, aprovechando su ajuste especifico en MATH-500 y AMC 2023.
- Generacion de soluciones para bancos de ejercicios: integrado en un pipeline que recibe problemas de un dataset y produce soluciones verificables, util para construir datasets sinteticos de matematicas en ingles.
- Asistente de estudio en entornos educativos: con 3B parametros y pesos safetensors, puede desplegarse en infraestructura modesta para responder consultas matematicas de nivel secundaria y competicion.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible para investigar OPD con una sola muestra frente a metodos clasicos de destilacion supervisada.
- Clasificacion y resolucion de problemas AMC/MATH en pipelines de evaluacion automatica: el modelo puede generar la respuesta final y un verificador externo comprobar el resultado.
- Prototipado de razonadores matematicos en investigacion: al estar basado en Llama-3.2-3B-Instruct y usar transformers, se integra facilmente en experimentos de ajuste adicional o de comparacion con el modelo base.
- Generacion de explicaciones didacticas: el modelo puede producir desarrollos detallados de un problema, utiles para material de refuerzo, aunque requiere revision humana por riesgo de alucinacion.

## Benchmarks y rendimiento

| Benchmark | Student Base (Llama-3.2-3B-Instruct) | OneShot-OPD-Math-Llama-3.2-3B | Teacher (GT-Llama-3B-Math) |
|---|---:|---:|---:|
| MATH-500 | 38,90 | 51,60 | 51,90 |
| AMC 2023 | 17,50 | 28,75 | 29,10 |
| Media | 28,20 | 40,18 | 40,50 |

El estudiante destilado supera al modelo base en 12,70 puntos en MATH-500 y 11,25 puntos en AMC 2023, y queda a 0,30 y 0,35 puntos del profesor respectivamente. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 14,4 GB solo para pesos, mas KV cache y overhead.
- VRAM estimada en bf16/fp16: aproximadamente 7,2 GB para pesos, mas KV cache y overhead (en torno a 8-10 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,6-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1,8-2,5 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16 con contexto largo; RTX 3090/4080 o inferiores son suficientes en cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits, siempre que el contexto no sea muy largo.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en general cualquier runtime compatible con pesos safetensors de Llama 3.2; no se documentan recetas especificas para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| OneShot-OPD-Math-Llama-3.2-3B | 3,6B | no disponible | 51,60 | 28,75 | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,6B | no disponible | 38,90 | 17,50 | llama3.2 | Hugging Face |
| GT-Llama-3.2-3B-Instruct-MATH (profesor) | 3,6B | no disponible | 51,90 | 29,10 | no disponible | Hugging Face |

Los tres modelos comparten el mismo tamano (3,6B) y la misma familia base. La diferencia clave es el rendimiento en matematicas: el modelo destilado iguala practicamente al profesor y supera ampliamente al base. No se dispone de datos de contexto ni de otros modelos comparables de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 3B; el ajuste en matematicas no elimina la posibilidad de pasos erroneos o resultados incorrectos, por lo que se recomienda verificacion externa en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (`en`); no se documenta la longitud de contexto nativa en la informacion disponible, y el entrenamiento uso maximos de 1.024 tokens de prompt y 7.168 de respuesta.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Llama) y requiere cumplir sus terminos para uso comercial.
- Caveat de entrenamiento: el ajuste se realizo con un unico prompt (`t22`) durante 300 pasos, lo que puede limitar la generalizacion fuera de la distribucion de problemas matematicos similar a ese prompt.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento explicito, por lo que no deben asumirse en produccion.
- El modelo esta orientado a matematicas; para tareas generales conviene comparar con el modelo base antes de sustituirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Llama-3.2-3B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- PDF del paper: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub One-Shot-OPD: https://github.com/Thinking-Space/One-Shot-OPD
- HF Paper: https://huggingface.co/papers/2609.04172
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo profesor: https://huggingface.co/zhang-wei-cheng/GT-Llama-3.2-3B-Instruct-MATH
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
