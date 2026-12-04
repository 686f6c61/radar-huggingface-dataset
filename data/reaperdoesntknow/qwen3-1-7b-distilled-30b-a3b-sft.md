# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1.700 millones de parametros (~2.031.739.904 segun los pesos en safetensors) publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Se construye en dos etapas sobre la base Qwen3-1.7B: primero una destilacion de conocimiento desde el modelo MoE Qwen3-30B-A3B-Instruct-2507 usando 6.122 muestras de razonamiento STEM con cadena de pensamiento, y despues un ajuste supervisado (SFT) sobre datos de instrucciones del dominio legal (Alignment-Lab-AI/Lawyer-Instruct).

La tesis del autor es que ensenar primero *como razonar* (destilacion) y despues *sobre que razonar* (SFT) produce una transferencia de estructura mejor que el SFT directo sobre un modelo base. El resultado es un modelo denso pequeno, sin enrutamiento MoE, pensado para despliegue en el borde (edge) y con licencia Apache 2.0, lo que lo hace atractivo para entornos con recursos limitados.

Es relevante ahora por su enfoque metodologico: usa una perdida ponderada por prueba (proof-weighted cross-entropy) combinada con divergencia KL a temperatura 2.0 para forzar al estudiante a aprender la cadena de derivacion y no solo el formato de la respuesta. No obstante, la informacion publica es limitada: no hay benchmarks, no hay pipeline declarado y el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4.1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso heredado de Qwen3-1.7B, sin mezcla de expertos ni enrutamiento. El entrenamiento se divide en dos etapas. La primera es una destilacion de conocimiento desde Qwen3-30B-A3B-Instruct-2507 (MoE, 30B totales, ~3B activos) sobre 6.122 muestras STEM con cadenas de pensamiento, repartidas entre fisica (2.254), algebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), matematicas (576), ingenieria (574), mecanica clasica (343), mecanica teorica (307), calculo avanzado (268), fisica moderna (177), fisiologia (114) y biologia molecular (71). El split es 95/5 (5.815 entrenamiento, 307 evaluacion), con semilla 42 y formato de tres bloques: problema, prueba y respuesta final.

La innovacion clave es la funcion de perdida combinada: un 55% de entropia cruzada ponderada por prueba (peso 2.5x que decae linealmente a 1.5x sobre los tokens de la derivacion) y un 45% de divergencia KL entre las distribuciones estudiante y profesor a temperatura 2.0, escalada por T al cuadrado. Los hiperparametros de la etapa 1 incluyen 1 epoca, AdamW con weight decay 0.01, learning rate 1.5e-5 a 1e-6 con coseno y 30 pasos de warmup, gradient clipping 1.0 y precision bf16. La segunda etapa aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct, con 1 epoca, batch efectivo 8 (2 x 4 de acumulacion) y formato Instruction/Response. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento estructurado con cadenas de derivacion paso a paso, especialmente en dominios STEM.
- Razonamiento matematico y fisico: resolucion de problemas con derivaciones explicitas (mecanica, electromagnetismo, ecuaciones diferenciales, algebra lineal).
- Analisis legal basico: interpretacion de conceptos juridicos, analisis de casos y razonamiento estatutario, heredado del SFT sobre Lawyer-Instruct.
- Seguimiento de instrucciones en formato Instruction/Response.
- Razonamiento logico: el dataset KK04/LogicInference_OA aparece en las etiquetas, lo que sugiere entrenamiento en inferencia logica.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Tutoria de fisica y matematicas: el modelo puede generar derivaciones paso a paso para problemas de mecanica o electromagnetismo, aprovechando el entrenamiento proof-weighted que prioriza la cadena de razonamiento sobre la respuesta final.
- Generacion de explicaciones tecnicas en documentacion de ingenieria: dado un problema de diseno, produce una derivacion estructurada que sirve como borrador de seccion tecnica.
- Asistencia en analisis legal preliminar: con el SFT sobre Lawyer-Instruct, puede redactar analisis de casos y resumenes de interpretacion estatutaria en ingles, siempre con revision humana.
- Educacion STEM en dispositivos de borde: al ser un modelo denso de 1.7B con licencia Apache 2.0, cabe en GPUs de consumo y puede desplegarse localmente en entornos educativos sin conexion.
- Prototipado de pipelines de razonamiento: sirve como componente de bajo coste para experimentar con formatos de cadena de pensamiento antes de escalar a modelos mayores.
- Investigacion sobre destilacion: el modelo y su predecesor (Qwen3-1.7B-STEM-Proof-Distilled) permiten estudiar el efecto de la perdida ponderada por prueba frente a la destilacion estandar.
- Clasificacion y structured output en dominios cientificos: puede formatear respuestas con secciones Problema/Prueba/Respuesta final, util para extraccion automatica de derivaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas. Tampoco se reportan resultados de la evaluacion del split 5% (307 muestras) de la etapa 1.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para contexto corto.
- Cuantizacion a 8 bits: ~2,1 GB de pesos; a 4 bits: ~1,1 GB, aunque no se han publicado ficheros GGUF oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070, L4, A10). Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; en 4 bits cabria en GPUs de 4 GB.
- Opciones de despliegue: transformers con safetensors; llama.cpp u Ollama requeririan conversion a GGUF (no publicada); vLLM y TGI son compatibles con la arquitectura Qwen3 aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT | 2,03B | no disponible | Apache 2.0 | Destilado de MoE 30B + SFT legal |
| Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | Modelo original de Qwen; sin destilacion ni SFT especifico |
| Qwen3-30B-A3B-Instruct-2507 | 30B totales / ~3B activos | no disponible | Apache 2.0 | Profesor MoE; mucho mayor coste de inferencia |
| reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled | ~1,7B | no disponible | no disponible | Etapa 1 del pipeline, sin SFT legal |

La comparativa con modelos de la misma categoria (1-2B) queda limitada porque no hay benchmarks publicados que permitan contrastar rendimiento con alternativas como Llama 3.2 1B o Gemma 3 1B.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en dominios STEM y legal: el modelo puede generar derivaciones plausibles pero incorrectas, especialmente fuera de la distribucion de los 6.122 ejemplos de entrenamiento.
- El SFT legal se basa en un unico dataset (Lawyer-Instruct) con 1 epoca; la cobertura y calidad del conocimiento juridico son limitadas y no sustituyen asesoramiento profesional.
- No hay benchmarks publicados, por lo que no se puede verificar la eficacia de la perdida ponderada por prueba frente a alternativas.
- La longitud de contexto no esta declarada; asumir la de Qwen3-1.7B sin confirmacion es arriesgado para casos de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 likes y 536 descargas, lo que sugiere poca validacion por la comunidad.
- El tag "convergentintel" y la atribucion a Convergent Intelligence LLC no implican auditoria externa; tratar el modelo como experimental.
- No se han publicado ficheros GGUF ni cuantizaciones oficiales, lo que limita el despliegue en llama.cpp u Ollama sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Modelo base original: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Profesor MoE: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Datasets STEM (autor 0xZee): https://huggingface.co/0xZee
- Dataset de logica: https://huggingface.co/datasets/KK04/LogicInference_OA
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
