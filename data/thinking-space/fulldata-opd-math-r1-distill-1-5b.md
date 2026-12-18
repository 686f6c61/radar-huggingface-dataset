# Thinking-Space/FullData-OPD-Math-R1-Distill-1.5B

## Resumen

FullData-OPD-Math-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del profesor JustRL-DeepSeek-1.5B sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B. El objetivo es especializar un modelo pequeno de 1.5B en razonamiento matematico de multiples pasos, manteniendo la capacidad de generar cadenas de razonamiento largas (hasta 7.168 tokens de respuesta) propias de la familia R1.

El entrenamiento utiliza el conjunto completo DAPO-Math-17k (aproximadamente 17.000 prompts) durante 300 pasos con 64 rollouts por paso y una tasa de aprendizaje de 1e-6. La propuesta es relevante porque demuestra que la destilacion on-policy con datos completos permite a un modelo de 1.5B acercarse al rendimiento de su profesor en benchmarks de matematicas competitivas, con una mejora media de 11,7 puntos porcentuales respecto al estudiante base.

Arquitectura Qwen2, licencia MIT y pesos en safetensors, lo que facilita su despliegue en infraestructura modesta y su integracion en pipelines de generacion de texto con transformers o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max prompt de entrenamiento: 1.024 tokens; max response: 7.168 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del estudiante base DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1,78B de parametros. El proceso de entrenamiento es una destilacion on-policy (sampled-token) en la que el profesor JustRL-DeepSeek-1.5B genera las trayectorias sobre las que se entrena el estudiante, en lugar de usar destilacion offline sobre respuestas fijas. Se emplearon 300 pasos, 64 rollouts por paso, optimizador AdamW con learning rate 1e-6, y el conjunto completo DAPO-Math-17k (unas 17.000 prompts matematicos). Los limites de entrenamiento fueron 1.024 tokens de prompt y 7.168 tokens de respuesta, lo que condiciona la longitud maxima practica de las cadenas de razonamiento.

La innovacion principal es metodologica: el articulo asociado ("Rethinking On-Policy Distillation of Large Language Models II: One Training Example", arXiv:2609.04172) estudia el uso de datos completos frente a subconjuntos reducidos en OPD. El resultado es un estudiante que recupera la mayor parte de la brecha con el profesor sin necesidad de un modelo de mayor tamano en inferencia.

## Capacidades

- Generacion de texto en ingles con modo conversacional (chat template).
- Razonamiento matematico de multiples pasos, con cadenas de razonamiento extensas (hasta 7.168 tokens de respuesta).
- Resolucion de problemas de competicion (MATH-500, AMC 2023, AIME 2025).
- Generacion de respuestas con formato `\boxed{}` para extraccion de respuesta final.
- Soporte de decodificacion con sampling (temperature 0.6, top_p 0.95 recomendados en la model card).
- Capacidad multilingue: limitada al ingles segun los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el razonamiento multi-paso se limita al dominio matematico.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta especializado en MATH-500, AMC y AIME, por lo que puede usarse como solucionador automatico en plataformas de evaluacion o entrenamiento con feedback inmediato.
- Generacion de explicaciones paso a paso para tutoria: sus cadenas de razonamiento largas permiten producir soluciones detalladas que un estudiante puede seguir, con la respuesta final en `\boxed{}`.
- Verificacion de soluciones en pipelines educativos: puede compararse su respuesta final con la solucion de referencia para detectar errores en ejercicios generados automaticamente.
- Generacion de datos sinteticos de razonamiento matematico: al estar entrenado con OPD, puede producir trayectorias de razonamiento etiquetadas que sirvan para aumentar datasets de entrenamiento de modelos mayores.
- Evaluacion de tecnicas de destilacion: como artefacto de investigacion, sirve para reproducir y comparar resultados de OPD frente a destilacion offline en un modelo de 1.5B.
- Despliegue en entornos con recursos limitados: al caber en GPU consumer y tener licencia MIT, es adecuado para prototipos, demos y servicios de bajo coste centrados en matematicas.
- Integracion en asistentes de resolucion de deberes: mediante el chat template de transformers, puede incrustarse en aplicaciones conversacionales que reciben un problema y devuelven una solucion razonada.

## Benchmarks y rendimiento

| Benchmark | Estudiante base | FullData-OPD-Math-R1-Distill-1.5B | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 88,88 | 91,47 |
| AMC 2023 | 70,31 | 87,19 | 88,43 |
| AIME 2025 | 22,92 | 36,25 | 38,33 |
| Media | 59,05 | 70,77 | 72,74 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,6 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB de VRAM para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB (los formatos concretos no estan documentados en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; en centros de datos, A100, H100 o L40S con amplio margen.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion o BF16 y secuencias moderadas.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio llama.cpp, Ollama o vLLM si se dispone de conversion a GGUF o configuracion compatible (no documentado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME 2025 | Licencia |
|---|---|---|---|---|---|
| FullData-OPD-Math-R1-Distill-1.5B | 1,78B | No disponible | 88,88 | 36,25 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | No disponible | 83,93 | 22,92 | MIT |
| JustRL-DeepSeek-1.5B (profesor) | ~1,5B | No disponible | 91,47 | 38,33 | No disponible |

La comparativa se limita a los tres modelos presentes en la informacion proporcionada; no se dispone de datos de otros modelos de la misma categoria para contrastar.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente con DAPO-Math-17k, por lo que su rendimiento fuera del dominio matematico no esta garantizado y puede degradarse respecto al estudiante base.
- Idioma: solo ingles segun los metadatos; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Longitud de contexto: no documentada; el entrenamiento se realizo con prompts de hasta 1.024 tokens y respuestas de hasta 7.168, por lo que secuencias mas largas pueden degradar la calidad.
- Riesgo de alucinacion: como cualquier modelo de razonamiento, puede producir cadenas plausibles pero incorrectas; se recomienda verificar la respuesta final.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento con datos matematicos no elimina sesgos heredados del modelo base.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveat de produccion: el modelo se publico recientemente (diciembre de 2026) con 0 descargas y 0 likes en el Hub, por lo que no existe validacion comunitaria extensa ni soporte documentado fuera de la model card.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Math-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Articulo: https://arxiv.org/abs/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
