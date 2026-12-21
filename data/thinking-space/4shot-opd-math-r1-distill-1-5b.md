# Thinking-Space/4Shot-OPD-Math-R1-Distill-1.5B

## Resumen

4Shot-OPD-Math-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros especializado en razonamiento matematico, desarrollado por Thinking-Space. Se obtiene mediante destilacion on-policy (OPD) del profesor JustRL-DeepSeek-1.5B sobre el estudiante DeepSeek-R1-Distill-Qwen-1.5B, usando unicamente 4 prompts semanticamente diversos del dataset DAPO-Math-17k (uno por cluster BGE-M3) durante 300 pasos de entrenamiento.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) y hereda el modo de razonamiento de la familia DeepSeek-R1, con etiquetas think para el razonamiento intermedio. Su relevancia radica en demostrar que la destilacion on-policy con muy pocos ejemplos representativos puede recuperar buena parte de la capacidad matematica del profesor: mejora la media de los tres benchmarks evaluados de 59,05 a 69,87 puntos, acercandose al profesor (72,74) con un coste de entrenamiento minimo.

Con 1.777 millones de parametros y licencia MIT, esta pensado para entornos con recursos limitados donde se necesite razonamiento matematico paso a paso en ingles, con un contexto de generacion de hasta 7.168 tokens de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt max. de entrenamiento: 1.024 tokens; respuesta max.: 7.168 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, base del estudiante DeepSeek-R1-Distill-Qwen-1.5B. El entrenamiento consiste en destilacion on-policy (OPD) con muestreo de tokens: el profesor JustRL-DeepSeek-1.5B genera las senales de distribucion sobre las trayectorias muestreadas por el estudiante, y este se actualiza para aproximarlas. La particularidad del metodo es que solo se utilizan 4 prompts representativos, uno por cluster semantico obtenido con embeddings BGE-M3, extraidos de DAPO-Math-17k en el paso 300.

Los hiperparametros de entrenamiento son 300 pasos, 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW, y longitudes maximas de 1.024 tokens de prompt y 7.168 de respuesta. El modelo conserva el formato conversacional y las etiquetas think del estudiante original para el razonamiento intermedio, y la generacion recomendada usa temperatura 0,6 y top_p 0,95.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico paso a paso.
- Resolucion de problemas de matematicas de competicion (MATH-500, AMC, AIME) con respuesta final en formato `\boxed{}`.
- Modo de razonamiento explicito mediante etiquetas think, heredado de DeepSeek-R1.
- Formato conversacional compatible con `apply_chat_template` de transformers.
- Compatible con Text Generation Inference (TGI) y endpoints de Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingueismo; el unico idioma declarado es ingles.

## Casos de uso

- Tutoria matematica interactiva: el modelo puede resolver problemas paso a paso en conversaciones multi-turno, mostrando el razonamiento mediante etiquetas think y la respuesta en `\boxed{}`, adecuado para plataformas educativas en ingles.
- Generacion de soluciones para bancos de problemas: permite producir explicaciones detalladas para problemas de algebra, calculo o competicion con la precision medida en MATH-500 (88,98), util para crear material didactico.
- Evaluacion automatica de razonamiento: se puede usar como estudiante o baseline en investigaciones de destilacion y RL, ya que reproduce el pipeline OPD con solo 4 prompts y 300 pasos.
- Prototipado en entornos con recursos limitados: con 1,78B de parametros cabe en una GPU consumer, lo que permite desplegar un asistente matematico local sin infraestructura cloud.
- Filtrado y validacion de datasets matematicos: el modelo puede etiquetar o verificar soluciones candidatas en pipelines de curación de datos, aprovechando su formato de respuesta estructurado.
- Investigacion en destilacion on-policy: sirve como referencia reproducible para comparar metodos de OPD con pocos ejemplos frente al profesor JustRL-DeepSeek-1.5B.
- Integracion en pipelines de TGI: al ser compatible con endpoints, puede desplegarse como servicio de generacion para aplicaciones que requieran respuestas matematicas razonadas.

## Benchmarks y rendimiento

| Benchmark | Student Base | 4Shot-OPD-Math-R1-Distill-1.5B | Teacher (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 88,98 | 91,47 |
| AMC 2023 | 70,31 | 85,62 | 88,43 |
| AIME 2025 | 22,92 | 35,00 | 38,33 |
| Media | 59,05 | 69,87 | 72,74 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB de pesos, mas overhead de activaciones y cache KV; en la practica entre 4 y 6 GB segun longitud de contexto.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para fp16; A100/H100 no son necesarias pero soportan el modelo sin problema.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers, Text Generation Inference (TGI, declarado en la model card), y herramientas compatibles con safetensors como vLLM o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia |
|---|---|---:|---:|---:|---:|---|
| 4Shot-OPD-Math-R1-Distill-1.5B | 1,78B | no disponible | 88,98 | 85,62 | 35,00 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | no disponible | 83,93 | 70,31 | 22,92 | MIT |
| JustRL-DeepSeek-1.5B (profesor) | ~1,5B | no disponible | 91,47 | 88,43 | 38,33 | no disponible |

La comparativa se limita a los tres modelos documentados en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Entrenado exclusivamente con 4 prompts de matematicas: el dominio fuera de matematicas no esta evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion en problemas matematicos complejos, especialmente en AIME 2025, donde obtiene 35,00 frente a 38,33 del profesor.
- La longitud de contexto no esta documentada; el entrenamiento uso prompts de hasta 1.024 tokens y respuestas de hasta 7.168, por lo que contextos mayores no estan garantizados.
- Licencia MIT permite uso comercial, pero el modelo deriva de DeepSeek-R1-Distill-Qwen-1.5B, cuyas condiciones deben verificarse antes de produccion.
- El modelo genera etiquetas think en el razonamiento intermedio; los consumidores deben gestionar su parseo.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para esos escenarios sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/4Shot-OPD-Math-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub One-Shot-OPD: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion One-Shot OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
