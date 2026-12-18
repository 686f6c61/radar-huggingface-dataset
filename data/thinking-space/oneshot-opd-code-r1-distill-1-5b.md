# Thinking-Space/OneShot-OPD-Code-R1-Distill-1.5B

## Resumen

OneShot-OPD-Code-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) de un unico ejemplo. Parte del modelo base DeepSeek-R1-Distill-Qwen-1.5B (arquitectura Qwen2) y utiliza como profesor a Nemotron-Research-Reasoning-Qwen-1.5B-v2 de NVIDIA. El objetivo es demostrar que la destilacion on-policy con una sola muestra de entrenamiento puede mejorar de forma medible el rendimiento en generacion de codigo y razonamiento.

El modelo esta especializado en tareas de codigo y razonamiento, con soporte para modo conversacional y etiquetas think heredadas del linaje DeepSeek-R1. Su relevancia radica en el hallazgo metodologico que acompania al paper (arXiv:2609.04172): 300 pasos de entrenamiento con un unico prompt aleatorio del dataset Open-R1 Codeforces producen una mejora de 3,43 puntos en LiveCodeBench v6 respecto al estudiante base, sin necesidad de un corpus de destilacion extenso.

Con 1.777 millones de parametros y un contexto maximo de entrenamiento de 7.680 tokens de respuesta, es un modelo ligero pensado para entornos con recursos limitados, investigacion sobre metodos de destilacion y despliegue en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (maximo de entrenamiento: 4.096 prompt + 7.680 respuesta) |
| Tipos de cuantizacion | No disponible en la model card (compatible con cuantizacion estandar de transformers/GGUF por arquitectura Qwen2) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,6 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Modelo profesor | nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2 |
| Dataset de entrenamiento | open-r1/codeforces (1 prompt aleatorio) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only denso de 1.777 millones de parametros, heredada directamente de DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo MoE ni de una arquitectura hibrida: es un transformer clasico con atencion por grupos (GQA) y las innovaciones propias de la familia Qwen2.

El entrenamiento consiste en destilacion on-policy (OPD) con muestreo de tokens, en la que el estudiante (DeepSeek-R1-Distill-Qwen-1.5B) genera rollouts y el profesor (Nemotron-Research-Reasoning-Qwen-1.5B-v2) proporciona la senal de destilacion token a token. La configuracion concreta es: 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y un unico prompt aleatorio extraido del dataset Open-R1 Codeforces (exportado en el paso 300). Los limites de entrenamiento fueron 4.096 tokens de prompt y 7.680 tokens de respuesta. La innovacion tecnica destacable es precisamente la economia de datos: un solo ejemplo de entrenamiento basta para producir una mejora medible en benchmarks de codigo, lo que cuestiona la necesidad de corpus de destilacion masivos en este regimen.

## Capacidades

- Generacion de texto en ingles con modo conversacional (chat template de Qwen2/DeepSeek).
- Razonamiento paso a paso mediante etiquetas think heredadas del linaje DeepSeek-R1.
- Generacion y resolucion de problemas de codigo, especialmente algoritmicos y competitivos (entrenado sobre Codeforces).
- Razonamiento matematico y logico derivado del modelo base destilado de DeepSeek-R1.
- Soporte de conversaciones multi-turno mediante `apply_chat_template`.
- Capacidad de generar respuestas largas (hasta 16.384 tokens nuevos en el ejemplo de uso de la model card).
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Generacion de funciones y utilidades en Python: el modelo puede producir funciones completas a partir de una descripcion en lenguaje natural, como se muestra en el ejemplo de la model card (comprobar si un entero es primo), con razonamiento previo en etiquetas think.
- Resolucion de problemas algoritmicos de estilo competitivo: entrenado sobre Open-R1 Codeforces, es adecuado para generar soluciones a problemas de programacion competitiva con explicacion del razonamiento.
- Asistente de codigo en entornos con recursos limitados: con 1,78B de parametros cabe en GPUs de consumo, lo que permite desplegarlo como asistente local de programacion sin depender de APIs externas.
- Investigacion sobre metodos de destilacion: sirve como referencia reproducible para estudiar el efecto de la destilacion on-policy con un unico ejemplo, comparando directamente contra el estudiante base y el profesor.
- Generacion de explicaciones tecnicas paso a paso: el modo de razonamiento con etiquetas think permite obtener cadenas de razonamiento explicitas utiles para depuracion y ensenanza.
- Prototipado de pipelines de evaluacion de codigo: su licencia MIT y su tamano reducido lo hacen adecuado para integrarse en harnesses de evaluacion (LiveCodeBench, HumanEval) en CI/CD sin coste de licencia.
- Fine-tuning posterior como punto de partida: al ser un checkpoint MIT de 1,5B con formato safetensors, puede servir como base para ajustes especificos en dominios de codigo.

## Benchmarks y rendimiento

| Benchmark | Estudiante base (DeepSeek-R1-Distill-Qwen-1.5B) | OneShot-OPD-Code-R1-Distill-1.5B | Profesor (Nemotron-1.5B-v2) |
|---|---:|---:|---:|
| LiveCodeBench v6 | 19,43 | 22,86 | 30,10 |

Unico benchmark publicado en la model card. La mejora respecto al estudiante base es de 3,43 puntos y el modelo alcanza aproximadamente el 76% del rendimiento del profesor en esta metrica. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090); A100/H100 sobredimensionadas para este tamano, utiles solo para batched serving.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en FP16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, como muestra la model card), text-generation-inference (tag presente en el Hub), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no documentado oficialmente, pero viable por arquitectura Qwen2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-Code-R1-Distill-1.5B | 1,78B | No disponible (entrenamiento 4.096+7.680) | 22,86 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 32.768 (segun model card del base, no confirmado aqui) | 19,43 | MIT | Hugging Face |
| Nemotron-Research-Reasoning-Qwen-1.5B-v2 | 1,78B | No disponible | 30,10 | No disponible en esta ficha | Hugging Face |

El modelo se situa entre el estudiante base y el profesor en la unica metrica publicada, con la misma huella de parametros que ambos. Frente al estudiante base, la mejora es de 3,43 puntos en LiveCodeBench v6 a cambio de un sobrecoste de entrenamiento minimo (300 pasos, un prompt). No se dispone de datos comparativos con otros modelos de 1,5B fuera de esta familia.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- El entrenamiento se realizo con un unico prompt de Codeforces, por lo que la mejora puede estar sesgada hacia ese tipo de tareas y no generalizar a otros dominios de codigo.
- Riesgo de alucinacion en codigo y en cadenas de razonamiento, comun en modelos de 1,5B destilados; conviene validar las salidas con tests.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse su disponibilidad.
- La longitud de contexto efectiva no esta especificada en la model card; el maximo de entrenamiento (4.096 de prompt y 7.680 de respuesta) sugiere que contextos muy largos pueden degradar la calidad.
- Licencia MIT: permite uso comercial sin restricciones, pero al derivar de DeepSeek-R1-Distill-Qwen-1.5B conviene revisar las condiciones del modelo base y del profesor para usos concretos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; su uso en produccion deberia ir precedido de evaluacion propia.
- La fecha de creacion (diciembre de 2026) y el identificador de arXiv (2609.04172) corresponden a un trabajo muy reciente; la reproducibilidad independiente es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Code-R1-Distill-1.5B
- Paper (arXiv): https://arxiv.org/pdf/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo profesor: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B-v2
- Dataset: https://huggingface.co/datasets/open-r1/codeforces
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
