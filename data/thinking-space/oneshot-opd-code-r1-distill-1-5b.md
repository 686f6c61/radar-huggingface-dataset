# Thinking-Space/OneShot-OPD-Code-R1-Distill-1.5B

## Resumen

OneShot-OPD-Code-R1-Distill-1.5B es un modelo de lenguaje de 1.500 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (OPD) de un unico ejemplo de entrenamiento. Parte del modelo base DeepSeek-R1-Distill-Qwen-1.5B (arquitectura Qwen2) y utiliza como profesor a Nemotron-Research-Reasoning-Qwen-1.5B-v2 de NVIDIA. El objetivo es demostrar que la destilacion on-policy puede producir mejoras medibles en razonamiento y generacion de codigo con una sola muestra de prompt, lo que reduce drasticamente el coste computacional del proceso.

El modelo esta especializado en tareas de codigo y razonamiento, con soporte para modo de pensamiento mediante etiquetas think heredado de la familia DeepSeek-R1. Su relevancia actual radica en que cuestiona la necesidad de grandes volumenes de datos en la destilacion on-policy: con 300 pasos de entrenamiento y un unico prompt aleatorio del dataset Open-R1 Codeforces, logra mejorar la puntuacion de LiveCodeBench v6 de 19,43 a 22,86 respecto al estudiante base. Se distribuye bajo licencia MIT en formato safetensors y esta orientado a un publico de investigacion en destilacion y entrenamiento eficiente de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 1.777.088.000 (aprox. 1,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max prompt de entrenamiento: 4.096 tokens; max response: 7.680 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, heredada de DeepSeek-R1-Distill-Qwen-1.5B. El proceso de entrenamiento consiste en destilacion on-policy (sampled-token) donde el estudiante genera rollouts y el profesor (Nemotron-Research-Reasoning-Qwen-1.5B-v2) proporciona la senal de supervision token a token. Los hiperparametros reportados son 300 pasos, 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW, y longitudes maximas de 4.096 tokens para el prompt y 7.680 para la respuesta.

La innovacion tecnica principal es el uso de un unico prompt muestreado aleatoriamente del dataset Open-R1 Codeforces, exportado en el paso 300. Esto contrasta con los enfoques convencionales de destilacion on-policy que requieren miles o millones de ejemplos. El modelo conserva las etiquetas think de la familia DeepSeek-R1 para el razonamiento explicito. No se reporta informacion sobre RLHF, DPO ni composicion detallada del dataset de entrenamiento mas alla del unico prompt de Codeforces.

## Capacidades

- Generacion de texto y razonamiento paso a paso con etiquetas think.
- Generacion de codigo en Python y otros lenguajes, orientada a problemas de programacion competitiva.
- Razonamiento matematico y logico dentro del dominio de Codeforces.
- Soporte de conversacion multi-turno mediante chat template (apply_chat_template).
- Capacidad de razonamiento multi-paso con cadenas de pensamiento extensas (hasta 16.384 tokens nuevos en el ejemplo de uso).
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni vision.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Generacion de soluciones a problemas de programacion competitiva: el modelo puede resolver problemas estilo Codeforces gracias a su entrenamiento con datos de ese dominio y su modo de razonamiento con etiquetas think, generando soluciones Python con explicacion paso a paso.
- Asistente de codigo para desarrolladores: integrable en editores o IDE mediante transformers, puede completar funciones y explicar algoritmos, aprovechando su ventana de generacion de hasta 16.384 tokens nuevos para respuestas largas.
- Investigacion en destilacion on-policy: sirve como caso de estudio reproducible para validar la hipotesis de que un solo ejemplo de entrenamiento basta para mejorar el rendimiento en tareas de codigo, con todos los hiperparametros publicados.
- Evaluacion comparativa de metodos de destilacion: util como baseline en experimentos que comparen OPD con un ejemplo frente a OPD con datasets completos, dado que su rendimiento en LiveCodeBench v6 esta documentado.
- Generacion de tests unitarios y explicaciones de codigo: el modelo puede razonar sobre fragmentos de codigo y producir casos de prueba o documentacion tecnica en ingles.
- Prototipado rapido de pipelines de razonamiento: su tamano de 1,78 mil millones de parametros permite desplegarlo en una sola GPU consumer para experimentos de razonamiento con cadenas de pensamiento, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

| Benchmark | Student Base (DeepSeek-R1-Distill-Qwen-1.5B) | OneShot-OPD-Code-R1-Distill-1.5B | Teacher (Nemotron-1.5B-v2) |
|---|---:|---:|---:|
| LiveCodeBench v6 | 19,43 | 22,86 | 30,10 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB para los pesos (el repo ocupa 3,6 GB), mas overhead de activaciones y cache KV; se recomienda al menos 6-8 GB de VRAM para generacion con contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 2 GB de pesos; con 4 bits: alrededor de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, incluyendo RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (metodo oficial documentado), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp, Ollama y vLLM mediante conversion a GGUF o carga directa de safetensors, aunque no se documentan explicitamente en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| OneShot-OPD-Code-R1-Distill-1.5B | 1,78 B | no disponible | 22,86 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | no disponible | 19,43 | MIT | Hugging Face |
| Nemotron-Research-Reasoning-Qwen-1.5B-v2 | 1,5 B (aprox.) | no disponible | 30,10 | no disponible | Hugging Face |

La comparativa se limita a los tres modelos documentados en la model card. El modelo destilado supera a su estudiante base en 3,43 puntos en LiveCodeBench v6, aunque queda 7,24 puntos por debajo del profesor. No se dispone de datos de contexto, licencia del profesor ni benchmarks adicionales para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado con un unico prompt de Codeforces, el modelo puede estar sobreajustado a ese ejemplo concreto y generalizar peor en dominios fuera de programacion competitiva.
- Riesgo de alucinacion: como todo modelo de 1,5 B con razonamiento explicito, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente en problemas matematicos o de codigo fuera de su distribucion de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no esta documentada; el entrenamiento uso maximo 4.096 tokens de prompt y 7.680 de respuesta, por lo que contextos superiores pueden degradar el rendimiento.
- Limitaciones de idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones significativas, pero se recomienda verificar el cumplimiento de las licencias de los modelos base y profesor.
- Caveat para produccion: el modelo fue entrenado con un solo ejemplo y 300 pasos; su uso en produccion para tareas de codigo general requiere validacion exhaustiva, ya que la mejora en LiveCodeBench v6 es modesta y el modelo no ha sido evaluado en otros benchmarks.
- El modelo no documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Code-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper (PDF): https://arxiv.org/pdf/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo profesor: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Dataset: https://huggingface.co/datasets/open-r1/codeforces
- Anuncio en X/Twitter: https://x.com/HBX_hbx/status/2095716853196747175
