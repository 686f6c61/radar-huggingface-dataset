# Thinking-Space/FullData-MOPD-R1-Distill-1.5B

## Resumen

FullData-MOPD-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B mediante destilacion on-policy multi-profesor (MOPD). Lo desarrolla el grupo Thinking-Space y se publica bajo licencia MIT. El modelo combina tres profesores especializados (matematicas, codigo e instruction-following) para mejorar las capacidades de razonamiento del estudiante base sin aumentar su tamano.

La relevancia del modelo reside en su metodo de entrenamiento: en lugar de una destilacion supervisada clasica, emplea destilacion on-policy con muestreo de tokens, donde el estudiante genera sus propias trayectorias y los profesores proporcionan senales a nivel de token. Con solo 300 pasos de entrenamiento sobre conjuntos de datos completos de matematicas (DAPO-17k), codigo (Codeforces) e instruction-following (UltraData-SFT-2605), el modelo mejora la media de benchmarks de 43,5 a 52,8 puntos.

Arquitectura Qwen2 de tipo transformer denso, con 1.777.088.000 parametros totales y soporte para ingles y chino. El modelo esta pensado para tareas de razonamiento matematico, generacion de codigo e instrucciones conversacionales en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de la familia Qwen2 con 1.777 millones de parametros. Sobre esa base se aplica destilacion on-policy multi-profesor (MOPD) con muestreo de tokens: el estudiante genera rollouts y tres profesores especializados aportan la senal de destilacion en cada dominio. Los profesores son JustRL-DeepSeek-1.5B para matematicas, Nemotron-Research-Reasoning-Qwen-1.5B-v2 para codigo y UltraData-IF-1.5B para instruction-following.

El entrenamiento se realizo durante 300 pasos con 64 rollouts por paso, tasa de aprendizaje de 1e-6 con AdamW y una longitud maxima de prompt de 4.096 tokens y de respuesta de 7.680 tokens. Los datos de entrenamiento cubren el conjunto completo de Math (DAPO-17k), Code (Codeforces) e IF (UltraData-SFT-2605). El checkpoint publicado corresponde al paso 300. La innovacion principal es el enfoque de destilacion on-policy multi-profesor aplicado con datos completos, descrito en el paper arXiv:2609.04172.

## Capacidades

- Generacion de texto y razonamiento en dominios matematicos (MATH-500, AMC, AIME).
- Generacion de codigo y resolucion de problemas de programacion competitiva (LiveCodeBench v6).
- Instruction-following multilingue en ocho idiomas evaluados en Multi-IF.
- Razonamiento multi-paso con cadenas de pensamiento propias de la familia R1.
- Soporte de conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades de generacion con parametros de muestreo configurables (temperature, top_p).
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos: el modelo alcanza 89,25 en MATH-500 y 87,19 en AMC 2023, por lo que es adecuado para tutoria matematica automatizada y verificacion de ejercicios en plataformas educativas.
- Generacion de codigo en entornos con recursos limitados: con 1.777 millones de parametros y 25,33 en LiveCodeBench v6, puede desplegarse en GPUs de consumo para autocompletado y generacion de funciones en editores o pipelines de CI/CD.
- Asistentes conversacionales multilingues (ingles y chino): el modelo obtiene 28,61 en Multi-IF (8 idiomas, turno final), lo que lo hace util para chatbots de soporte en esos dos idiomas.
- Razonamiento paso a paso en entornos educativos: la herencia de la familia R1 permite generar explicaciones detalladas con cadenas de pensamiento, util para plataformas de aprendizaje.
- Evaluacion y prototipado de investigacion en destilacion: el modelo sirve como referencia reproducible del metodo MOPD descrito en el paper, con checkpoint en el paso 300.
- Procesamiento de instrucciones complejas en produccion ligera: con licencia MIT y pesos safetensors, puede integrarse en servicios de generacion de texto con transformers o text-generation-inference.
- Generacion de codigo para problemas de programacion competitiva: el entrenamiento con Codeforces lo orienta a tareas de algoritmia y estructuras de datos.

## Benchmarks y rendimiento

| Dominio | Benchmark | Estudiante base | FullData-MOPD-R1-Distill-1.5B | Profesor del dominio |
|---|---|---:|---:|---:|
| Matematicas | MATH-500 | 83,93 | 89,25 | 91,47 |
| Matematicas | AMC 2023 | 70,31 | 87,19 | 88,43 |
| Matematicas | AIME 2025 | 22,92 | 33,75 | 38,33 |
| Codigo | LiveCodeBench v6 | 19,43 | 25,33 | 30,10 |
| Instruction-following | Multi-IF (8 idiomas, turno final) | 20,84 | 28,61 | 28,58 |
| Global | Media | 43,5 | 52,8 | 55,4 |

Los datos provienen de la model card del autor. El modelo supera al estudiante base en todos los benchmarks y se acerca al profesor de dominio en instruction-following (28,61 frente a 28,58).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,6 GB para los pesos, mas overhead de activaciones y cache KV; en torno a 4-6 GB en funcion de la longitud de contexto.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2 GB; con 4 bits: aproximadamente 1 GB (estimaciones basadas en el tamano de pesos, no confirmadas en la model card).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; tambien en A100, H100 y L4 para despliegue en servidor.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag text-generation-inference) y endpoints compatibles; no se documentan instrucciones especificas para llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | LiveCodeBench v6 | Licencia |
|---|---|---:|---:|---:|---|
| FullData-MOPD-R1-Distill-1.5B | 1.777 M | No disponible | 89,25 | 25,33 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.777 M | No disponible | 83,93 | 19,43 | MIT |
| Profesor Math: JustRL-DeepSeek-1.5B | 1.5 B (segun nombre) | No disponible | 91,47 | No disponible | No disponible |
| Profesor Code: Nemotron-Research-Reasoning-Qwen-1.5B-v2 | 1.5 B (segun nombre) | No disponible | No disponible | 30,10 | No disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de contexto ni de otros benchmarks para los profesores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Qwen2 y DeepSeek-R1, puede heredar los sesgos de esos modelos base.
- Riesgo de alucinacion: presente como en cualquier modelo de 1.777 millones de parametros; los resultados en AIME 2025 (33,75) indican margen de mejora en razonamiento complejo.
- Limitaciones de idioma: solo se declaran ingles y chino; el resto de idiomas no estan garantizados.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo se publica en el paso 300 de entrenamiento; no se documenta longitud de contexto maxima ni comportamiento en contextos largos. La evaluacion en instruction-following (28,61) es inferior a la de modelos de mayor tamano.
- El modelo no documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/FullData-MOPD-R1-Distill-1.5B
- Paper: https://arxiv.org/abs/2609.04172
- PDF del paper: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- HF Paper: https://huggingface.co/papers/2609.04172
- Coleccion: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor Math: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Profesor Code: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Profesor IF: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
