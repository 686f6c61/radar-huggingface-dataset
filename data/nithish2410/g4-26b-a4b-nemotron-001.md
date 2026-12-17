# Nithish2410/G4-26B-A4B-NEMOTRON-001

## Resumen

G4-26B-A4B-NEMOTRON-001 es un ajuste fino (fine-tuning) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario Nithish2410 y publicado en Hugging Face. El modelo ha sido entrenado mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), la tecnica introducida en DeepSeekMath, utilizando la libreria TRL de Hugging Face. El nombre interno del entrenamiento (12k_msm_parallelai_nemotron_stock_recall_ndcg_001) sugiere un ajuste orientado a tareas de recuperacion de informacion bursatil, con metricas de recall y NDCG.

El modelo hereda la arquitectura y el tamano del modelo base google/gemma-4-26B-A4B-it, que por su nomenclatura corresponde a un modelo Mixture of Experts (MoE) de aproximadamente 26.000 millones de parametros totales con unos 4.000 millones de parametros activos por token. El repositorio ocupa 8,6 GB en formato safetensors y es compatible con la libreria transformers y con endpoints compatibles.

La relevancia de esta ficha es limitada: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, sin licencia ni idiomas declarados en los metadatos, y sin resultados de benchmarks publicados. Es util como ejemplo de un pipeline de RL con GRPO aplicado a un modelo base de gran tamano, pero no hay evidencia publicada de su calidad frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), heredada de google/gemma-4-26B-A4B-it |
| Parametros totales | Aproximadamente 26.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 4.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card indica "licence: license", sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un modelo de la familia Gemma 4 con arquitectura Mixture of Experts: la nomenclatura "26B-A4B" indica 26.000 millones de parametros totales y 4.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. No se dispone de detalles adicionales sobre el numero de expertos, la longitud de contexto nativa ni la composicion del dataset de preentrenamiento del modelo base en la informacion proporcionada.

Sobre esa base se ha aplicado un ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo sin modelo critico que estima la ventaja relativa dentro de un grupo de respuestas generadas para cada prompt. El entrenamiento se realizo con TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. El identificador del run (12k_msm_parallelai_nemotron_stock_recall_ndcg_001) apunta a un conjunto de datos de unas 12.000 muestras orientado a recuperacion de acciones ("stock recall") con evaluacion mediante NDCG, aunque no se documenta la composicion exacta del dataset ni la funcion de recompensa empleada.

## Capacidades

- Generacion de texto en formato conversacional (chat), heredada del modelo base instruct.
- Razonamiento y respuesta a preguntas de proposito general, segun las capacidades del modelo base google/gemma-4-26B-A4B-it.
- Ajuste especifico orientado a tareas de recuperacion y ranking (recall y NDCG en el dominio bursatil), segun el nombre del run de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Recuperacion y ranking de activos financieros: el ajuste con GRPO sobre metricas de recall y NDCG sugiere su uso para ordenar candidatos (por ejemplo, acciones relevantes para una consulta) en un pipeline de busqueda o recomendacion financiera, donde el modelo puntua o selecciona resultados.
- Evaluacion de pipelines de RL con GRPO: sirve como referencia practica para reproducir un entrenamiento GRPO con TRL sobre un modelo MoE de 26B, incluyendo la configuracion de recompensas basadas en NDCG.
- Generacion de texto conversacional general: al estar construido sobre un modelo instruct, puede emplearse en tareas de chat y respuesta a preguntas, aunque sin garantias de calidad frente al modelo original.
- Prototipado de asistentes financieros: integrable mediante transformers con `pipeline("text-generation")` para experimentar con respuestas sobre consultas bursatiles en entornos de investigacion.
- Investigacion academica sobre ajuste fino de modelos MoE: util para estudiar el efecto de GRPO en modelos de gran tamano con parametros activos reducidos.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` indica que puede servirse en infraestructuras compatibles con la API de Hugging Face, aunque no hay datos de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 8,6 GB en el repositorio, la inferencia en precision reducida (por ejemplo, bf16 o fp16) requiere del orden de 50-55 GB de VRAM para los 26.000 millones de parametros totales; en cuantizacion de 8 bits, aproximadamente 26-30 GB; en 4 bits, aproximadamente 14-16 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no datos publicados.
- GPU recomendadas: A100 80 GB, H100 80 GB o varias GPU de 24-48 GB para precision completa; una RTX 4090 (24 GB) solo seria viable con cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en GPUs de 24 GB como la RTX 4090, unicamente con cuantizacion de 4 bits y asumiendo que la arquitectura MoE permita cargar los expertos de forma eficiente.
- Opciones de despliegue: transformers (libreria declarada en el repositorio); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo, aunque podrian ser compatibles si se generan los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-26B-A4B-NEMOTRON-001 | ~26B totales / ~4B activos | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (modelo base) | ~26B totales / ~4B activos | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (modelo oficial) |
| Modelos MoE de ~26B de otras familias | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa solida es frente a su modelo base: el ajuste fino anade un entrenamiento GRPO orientado a ranking bursatil, pero no hay datos que permitan afirmar mejora o degradacion respecto al modelo original en tareas generales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, arrastra los sesgos de este, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el ajuste con recompensas de ranking no elimina la posibilidad de generar contenido incorrecto, especialmente en datos financieros.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no esta declarada de forma concreta ("licence: license"), lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base google/gemma-4-26B-A4B-it antes de cualquier uso en produccion.
- Caveats para produccion: el modelo tiene cero descargas y cero likes, no incluye benchmarks ni evaluacion de calidad, y el identificador del run sugiere un experimento acotado a un dataset de 12.000 muestras; no hay evidencia de robustez ni de generalizacion fuera del dominio de entrenamiento.
- El repositorio ocupa 8,6 GB, lo que sugiere pesos en precision reducida o parcialmente cuantizados, pero no se documenta el formato exacto de los tensores.
- La model card incluye un ejemplo de codigo con `model="None"`, lo que indica que la documentacion no esta completa ni revisada.

## Enlaces

- Hugging Face: https://huggingface.co/Nithish2410/G4-26B-A4B-NEMOTRON-001
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Run de Weights & Biases: https://wandb.ai/typesense/RL%20Retrieval/runs/12k_msm_parallelai_nemotron_stock_recall_ndcg_001_clean
