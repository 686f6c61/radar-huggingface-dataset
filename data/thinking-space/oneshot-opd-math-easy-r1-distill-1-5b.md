# Thinking-Space/OneShot-OPD-Math-Easy-R1-Distill-1.5B

## Resumen

OneShot-OPD-Math-Easy-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros (aproximadamente 1,8B) especializado en razonamiento matematico, desarrollado por Thinking-Space. Se obtiene mediante destilacion on-policy (On-Policy Distillation, OPD) de un unico ejemplo de entrenamiento: el modelo profesor JustRL-DeepSeek-1.5B se destila sobre el estudiante DeepSeek-R1-Distill-Qwen-1.5B usando una sola prompt facil (`t59`) del dataset DAPO-Math-17k, exportada en el paso 300.

El modelo parte de la arquitectura Qwen2 del estudiante base y conserva el formato conversacional con etiquetas think propio de la familia DeepSeek-R1. Su relevancia radica en que demuestra empiricamente que la destilacion on-policy con un solo ejemplo puede mejorar de forma medible el rendimiento matematico del estudiante (de 59,05 a 66,73 de media en los tres benchmarks evaluados), lo que cuestiona la necesidad de grandes volumenes de datos en este tipo de destilacion.

El modelo se publica bajo licencia MIT, con pesos en safetensors y compatibilidad con transformers y text-generation-inference. Esta orientado exclusivamente al idioma ingles y a tareas de matematicas y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 (aproximadamente 1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso maximo de prompt de 1.024 tokens y respuesta de 7.168 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura Qwen2 con 1.777 millones de parametros, obtenido por fine-tuning del modelo DeepSeek-R1-Distill-Qwen-1.5B. La innovacion principal es el metodo de entrenamiento: destilacion on-policy (OPD) con un unico ejemplo. El profesor es JustRL-DeepSeek-1.5B y el estudiante es DeepSeek-R1-Distill-Qwen-1.5B. Se utiliza una sola prompt facil (`t59`) del dataset BytedTsinghua-SIA/DAPO-Math-17k, exportada en el paso 300 del entrenamiento del profesor.

El procedimiento de entrenamiento consistio en 300 pasos, con 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, longitud maxima de prompt de 1.024 tokens y longitud maxima de respuesta de 7.168 tokens. La destilacion se realiza sobre tokens muestreados (sampled-token), es decir, el estudiante genera sus propias trayectorias y se alinea con la distribucion del profesor en esos tokens. No se menciona el uso de RLHF o DPO adicional. El modelo conserva el modo de razonamiento con etiquetas think caracteristico de la familia DeepSeek-R1, que el estudiante debe emitir antes de la respuesta final.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con salida final en formato `\boxed{}`.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) heredado del modelo base DeepSeek-R1.
- Resolucion de problemas de matematicas competitiva (MATH-500, AMC 2023, AIME 2025).
- Formato conversacional mediante `apply_chat_template`.
- Generacion de codigo y matematicas basicas como capacidad derivada del modelo base, aunque no se documenta de forma especifica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado de forma explicita; el modo de pensamiento permite cadenas de razonamiento, pero no se describe integracion con agentes.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de pensamiento (etiquetas think) y destilacion on-policy con un solo ejemplo.

## Casos de uso

- Resolucion de problemas matematicos de nivel competitivo: el modelo esta entrenado para problemas de MATH-500, AMC y AIME, y puede generar soluciones paso a paso con respuesta final en `\boxed{}`. Es adecuado para tutoria matematica automatizada o generacion de soluciones de referencia.
- Generacion de explicaciones matematicas paso a paso: el modo de pensamiento permite producir cadenas de razonamiento detalladas, util para materiales educativos o sistemas de ayuda al estudiante.
- Evaluacion de tecnicas de destilacion: por su naturaleza de modelo experimental con un solo ejemplo de entrenamiento, es util como referencia para investigadores que estudian OPD y eficiencia en datos.
- Prototipado rapido en entornos con recursos limitados: con 1,8B de parametros, puede ejecutarse en GPUs de consumo, lo que facilita experimentos de razonamiento matematico sin infraestructura de gran escala.
- Fine-tuning posterior para dominios matematicos especificos: al estar bajo licencia MIT y en formato transformers, sirve como punto de partida para ajustes en tareas de algebra, calculo o estadistica.
- Integracion en pipelines de generacion de problemas y soluciones: puede usarse para generar pares problema-solucion en ingles, aprovechando su formato conversacional y su salida estructurada.
- Benchmarking de modelos pequenos de razonamiento: util como linea base en comparativas de modelos de 1,5B-2B en tareas matematicas.

## Benchmarks y rendimiento

| Benchmark | Estudiante base | OneShot-OPD-Math-Easy-R1-Distill-1.5B | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83,93 | 88,00 | 91,47 |
| AMC 2023 | 70,31 | 80,94 | 88,43 |
| AIME 2025 | 22,92 | 31,25 | 38,33 |
| Media | 59,05 | 66,73 | 72,74 |

Los datos provienen de la model card del autor. El modelo mejora al estudiante base en los tres benchmarks, con incrementos de 4,07 puntos en MATH-500, 10,63 en AMC 2023 y 8,33 en AIME 2025, acercandose al profesor sin alcanzarlo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en precision FP16/BF16 (el tamano del repo es de 3,6 GB). En cuantizacion de 8 bits se estima alrededor de 2 GB y en 4 bits alrededor de 1,2 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como RTX 3060, RTX 4060, RTX 4070 o superiores. Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en GPUs con 4 GB o mas de VRAM en FP16, y en GPUs de 2 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama o vLLM mediante conversion a GGUF o formatos compatibles, aunque no se documentan oficialmente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-Math-Easy-R1-Distill-1.5B | 1,8B | No disponible | Media 66,73 en MATH-500/AMC/AIME | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (estudiante base) | 1,8B | No disponible | Media 59,05 en los mismos benchmarks | MIT | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | 1,5B | No disponible | Media 72,74 en los mismos benchmarks | No disponible en la informacion | Hugging Face |
| Qwen2.5-1.5B (referencia de la misma familia) | 1,5B | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de benchmarks de Qwen2.5-1.5B ni de otros modelos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Entrenado con un unico ejemplo (`t59`) de un dataset matematico: el modelo esta muy especializado en matematicas y puede degradarse en tareas generales de lenguaje.
- Riesgo de alucinacion en problemas matematicos fuera de la distribucion de entrenamiento; los benchmarks muestran un rendimiento inferior al profesor en todos los casos.
- La longitud de contexto no esta documentada; el entrenamiento uso maximos de 1.024 tokens de prompt y 7.168 de respuesta, por lo que contextos mas largos no estan garantizados.
- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek-R1-Distill-Qwen-1.5B y el profesor JustRL-DeepSeek-1.5B pueden tener condiciones adicionales que conviene verificar antes de produccion.
- Modelo experimental con solo 2 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni soporte documentado.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.
- El formato de salida esperado incluye etiquetas think y respuesta en `\boxed{}`; los consumidores deben parsear correctamente esa estructura.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Easy-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
