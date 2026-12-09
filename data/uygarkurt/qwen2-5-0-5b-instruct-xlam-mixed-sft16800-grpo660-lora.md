# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-grpo660-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-grpo660-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se ha entrenado específicamente para tool calling estructurado y para la abstención cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El entrenamiento combina una fase de supervised fine-tuning (SFT) de 16.800 actualizaciones con una fase posterior de Group Relative Policy Optimization (GRPO) de 660 actualizaciones, ambas sobre el dataset uygarkurt/xlam-tool-calling-mixed.

La relevancia de este modelo radica en su enfoque: demostrar que es posible especializar un modelo pequeño (0,5 mil millones de parámetros) en una tarea concreta de agentes y function calling utilizando únicamente una GPU de consumo, en un tiempo total de entrenamiento de 3,1 horas. El autor documenta el experimento en el artículo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", lo que convierte este adaptador en una referencia práctica para quienes quieren reproducir pipelines de post-entrenamiento con recursos limitados.

Al tratarse de un adaptador PEFT, no es un modelo autónomo: requiere cargar los pesos del Qwen2.5-0.5B-Instruct original y aplicar el adaptador encima. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5, con 0,5 mil millones de parámetros y una ventana de contexto que hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base); los pesos del adaptador LoRA son un subconjunto adicional no cuantificado en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar y 0,5 mil millones de parámetros. El entrenamiento se realizó en dos etapas secuenciales: primero 16.800 actualizaciones de SFT (2,7 horas) y después 660 actualizaciones de GRPO (0,4 horas) partiendo del adaptador SFT, con un total de 3,1 horas de tiempo de bucle de entrenamiento. Ambas fases usaron el dataset uygarkurt/xlam-tool-calling-mixed, orientado a tool calling y a la abstención ante herramientas irrelevantes.

La innovación técnica principal no está en la arquitectura, sino en el procedimiento: el uso de GRPO sobre un adaptador SFT para reforzar la precisión de las llamadas a herramientas y, en particular, la capacidad de rechazar herramientas no pertinentes. El autor publica el pipeline en el repositorio Post-Training Lab. Los tiempos reportados excluyen carga de modelo, preparación de datos y evaluación externa. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas adicionales como decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, evaluado con los conjuntos xLAM y BFCL.
- Abstención ante herramientas irrelevantes: el entrenamiento GRPO refuerza la capacidad de no invocar herramientas cuando no son pertinentes (métrica de irrelevancia).
- Razonamiento básico y matemáticas elementales, con rendimiento limitado por el tamaño del modelo (MATH-500 del 15,60% en el checkpoint final).
- Seguimiento de instrucciones a nivel de prompt (IFEval del 29,02% en precisión estricta).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes de tool calling en producción ligera: el adaptador puede integrarse en un pipeline de agentes que necesite decidir qué función invocar y, sobre todo, abstenerse cuando ninguna herramienta encaja, gracias a su entrenamiento específico en relevancia e irrelevancia.
- Enrutamiento de consultas en asistentes: usar el modelo para clasificar si una petición requiere una herramienta disponible o debe responderse en lenguaje natural, aprovechando la métrica de irrelevancia del 54,55% en el checkpoint final.
- Prototipado rápido en GPU de consumo: al ser un adaptador sobre un modelo de 0,5B, se puede desplegar en portátiles o GPUs modestas para validar flujos de function calling antes de escalar a modelos mayores.
- Investigación en post-entrenamiento: sirve como referencia reproducible para estudiar el efecto de GRPO sobre SFT en tareas de tool calling con presupuesto de cómputo reducido.
- Generación de llamadas a API en entornos embebidos: su tamaño permite ejecutarlo en dispositivos con poca VRAM para tareas de extracción de parámetros y construcción de JSON de llamadas.
- Evaluación comparativa de adaptadores: útil como baseline en experimentos que comparen SFT puro frente a SFT + GRPO en precisión de llamadas y abstención.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 16.800 | 38,44% | 18,40% | 28,10% | 81,29% | 97,68% | 56,02% | 83,33% | 67,47% | 2,7 |
| SFT + GRPO (este adaptador) | GRPO 660 | 38,46% | 15,60% | 29,02% | 81,90% | 98,03% | 57,42% | 83,33% | 54,55% | 3,1 |

xLAM ETC es la precisión exacta de llamada a herramienta; xLAM FNA es la precisión del nombre de función. Las puntuaciones xLAM usan el holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. IFEval usa precisión estricta a nivel de prompt. Todas las puntuaciones son porcentajes y agregados específicos del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,5B más un adaptador LoRA, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM; en cuantizaciones de 8 o 4 bits del modelo base, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de portátil y en entornos con poca memoria.
- Cabe en GPU de consumo: sí, holgadamente, incluso en iGPU y CPU con llama.cpp.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI si se fusiona el adaptador con el modelo base, llama.cpp u Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo reporta tiempos de entrenamiento (3,1 horas en total).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA SFT+GRPO) | 0,5B | No disponible | Tool calling y abstención | No disponible | Hugging Face (37 descargas) |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Instrucción general | No disponible en la informacion | Hugging Face (oficial) |
| Adaptador SFT inicial del mismo autor | 0,5B | No disponible | Tool calling (solo SFT) | No disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros en la información proporcionada para comparar con modelos de tamaño similar como Phi-3-mini o SmolLM2; por tanto, la comparativa se limita a las variantes del propio autor y al modelo base.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: debe cargarse sobre Qwen2.5-0.5B-Instruct; no funciona de forma independiente.
- El rendimiento en razonamiento general y matemáticas es bajo (MATH-500 del 15,60%, MMLU del 38,46%), limitado por el tamaño de 0,5B; no es adecuado para tareas que exijan razonamiento complejo.
- La métrica de irrelevancia empeoró tras GRPO (del 67,47% al 54,55%), lo que sugiere que el ajuste reforzó la llamada a herramientas a costa de la abstención; conviene validar este comportamiento en el caso de uso concreto.
- Solo soporta inglés según la model card; no se documenta soporte multilingüe.
- La licencia no está disponible en la información proporcionada; es imprescindible verificar los términos antes de un uso comercial, incluida la licencia del modelo base Qwen2.5.
- Riesgo de alucinación inherente a los modelos de 0,5B, especialmente en la generación de argumentos de funciones y en consultas fuera del dominio de entrenamiento.
- El adaptador tiene muy poca tracción (37 descargas, 0 likes); no hay validación comunitaria independiente de los resultados reportados.
- Los benchmarks son agregados específicos del estudio del autor y no directamente comparables con evaluaciones estándar de terceros.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-grpo660-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft16800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Artículo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
