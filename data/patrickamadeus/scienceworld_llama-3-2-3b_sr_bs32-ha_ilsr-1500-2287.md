# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas del entorno ScienceWorld, un benchmark de agentes que simula experimentos científicos elementales y requiere razonamiento multi-paso, manipulación de objetos y planificación secuencial. El nombre del repositorio codifica la receta de entrenamiento: benchmark scienceworld, modelo Llama-3.2-3B, variante de self-reflection (SR), batch efectivo de 32 filas y un checkpoint intermedio en el paso 1.500 de una programación de 2.287 pasos.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de ajuste fino orientado a agentes con datos de "early experience" (experto más reflexión), una técnica que combina trayectorias expertas con respuestas de auto-reflexión para mejorar la toma de decisiones del agente. Por otro, sirve como ejemplo de artefacto de investigación con trazabilidad explícita del entrenamiento, algo poco habitual en modelos derivados de Llama.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros reales en safetensors, y hereda la licencia Llama 3.2. No se han publicado datos sobre idiomas soportados ni sobre el pipeline de inferencia en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Descargas | 39 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de aproximadamente 3.600 millones de parámetros, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento incluye learning rate 1e-5, programación coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La receta de datos es el aspecto más distintivo. La etapa 1 (ILSR, pasos 1.500 de 2.287) mezcla y baraja dos fuentes: 38.119 trayectorias expertas publicadas, con una muestra por estado y las respuestas anteriores reducidas a la acción, y 35.065 filas de reflexión publicadas del dataset osunlp/early-experience, también con las respuestas previas reducidas a la acción. En total son 73.184 filas, lo que equivale a 0,66 épocas en el checkpoint publicado. El checkpoint corresponde al paso 1.500 de una programación de 2.287 pasos, es decir, una instantánea intermedia y no el modelo final. La variante SR (self-reflection) combina filas de experto con filas de reflexión generadas por el propio agente, una técnica de "early experience" que busca que el modelo aprenda tanto de acciones correctas como de razonamientos sobre estados previos.

No se documentan innovaciones arquitectónicas propias: el modelo mantiene la arquitectura estándar de Llama 3.2 y toda la innovación reside en el pipeline de datos y en el ajuste fino.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de tareas en entornos simulados.
- Planificación secuencial de acciones en el entorno ScienceWorld (manipulación de objetos, experimentos, mediciones).
- Toma de decisiones basada en observaciones del entorno, con formato de acción reducido.
- Aprendizaje de self-reflection: el entrenamiento incluye filas de reflexión que modelan el razonamiento sobre estados previos.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generación de texto, código y matemáticas básicas, no verificadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo puede ejecutarse sobre las 200 partidas de test de AgentGym (y las 139 no vistas) para medir la tasa de éxito de políticas entrenadas con datos de experto y reflexión. Es adecuado porque el ajuste fino se realizó específicamente sobre ese benchmark.
- Investigación en aprendizaje por imitación con early experience: sirve como referencia para comparar recetas de datos (experto puro frente a experto más reflexión) en tareas de agentes con estado parcialmente observable.
- Generación de trayectorias sintéticas para aumentar datos de entrenamiento: el modelo puede producir secuencias de acciones en ScienceWorld que luego se filtran y se reutilizan en pipelines de SFT.
- Estudio de checkpoints intermedios: al ser una instantánea en el paso 1.500 de 2.287, permite analizar la evolución del rendimiento a lo largo del entrenamiento y el efecto del sobreajuste en etapas tardías.
- Prototipado de agentes de razonamiento científico en entornos simulados: útil para validar arquitecturas de agente (memoria, reflexión, planificación) antes de escalar a modelos mayores.
- Baseline en competiciones o papers de agentes LLM: proporciona un punto de comparación reproducible con semilla 0 y configuración de entrenamiento documentada.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test y 139 no vistas) | 30 rondas, temperatura 0,4, pesos en el update 1.500 de 2.287 | 66,0 de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16 GB o más para contextos largos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bf16, y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se genere la cuantización correspondiente a partir de los safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este modelo) | 3.606.752.256 | no disponible (entrenado a 4.096) | 66,0 de éxito | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | ~3.600 millones | 128.000 tokens (modelo base) | no disponible | llama3.2 | Hugging Face |
| Otros ajustes ScienceWorld de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- El checkpoint publicado es intermedio (paso 1.500 de 2.287), no el modelo final; el rendimiento puede diferir del de la programación completa.
- El ajuste fino está orientado a ScienceWorld; el rendimiento en tareas generales de conversación, código o matemáticas puede degradarse respecto al modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en entornos de agente, las acciones inválidas o inventadas son un fallo frecuente.
- Sesgos conocidos: no documentados; hereda los sesgos del corpus de Llama 3.2 y de los datasets de trayectorias y reflexión utilizados.
- Idiomas soportados: no disponibles; el entrenamiento se realizó sobre datos en inglés presumiblemente, aunque no se confirma.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- El nombre del repositorio codifica la receta, pero no se incluyen tarjetas de evaluación detalladas ni métricas por tarea dentro de ScienceWorld.
- Solo 39 descargas y 0 likes: el modelo tiene muy poca validación comunitaria, por lo que conviene reproducir los resultados antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.1500.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexión citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno): no disponible en la información proporcionada
- AgentGym (benchmark): no disponible en la información proporcionada
