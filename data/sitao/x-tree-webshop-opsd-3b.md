# sitao/X-Tree-WebShop-OPSD-3B

## Resumen
X-Tree-WebShop-OPSD-3B es un modelo de lenguaje especializado en agentes de compra web, desarrollado por el autor "sitao" (Citao Cheng y colaboradores) como fine-tune del modelo base Qwen/Qwen2.5-3B-Instruct. Surge del paper ICLR 2027 titulado *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*, y está orientado al entorno WebShop, una tarea de referencia para agentes que navegan y realizan compras en línea.

El modelo resuelve la generalización eficiente de agentes: en lugar de depender exclusivamente de prompts extensos de experiencia, utiliza una "skill bank" en forma de árbol que se destila de forma on-policy (OPSD) mediante GRPO. Esto permite que el agente aprenda rutinas reutilizables sin que el estudiante vea más información que la tarea, reduciendo coste de inferencia.

Con 3,39 mil millones de parámetros y contexto estándar de Qwen2.5-3B, la relevancia actual radica en su enfoque de auto-destilación y RL aplicada a agentes de e-commerce, un área donde la eficiencia de datos de entrenamiento y la generalización a tareas nuevas son críticas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | qwen-research (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3,39B parámetros. El entrenamiento sigue un pipeline de RL en dos fases: un calentamiento supervisado (SFT) sobre 500 trayectorias del entorno WebShop, seguido de on-policy self-distillation (OPSD) con la skill bank de X-Tree. Durante la fase OPSD se ejecuta GRPO durante 150 pasos con 16 tareas por paso y 8 rollouts por tarea, hasta 15 acciones por episodio, learning rate de 1e-6 y KL loss de 0.01.

La innovación técnica radica en el banco de habilidades X-Tree: consume rutinas recurrentes de trayectorias previas en forma de árbol sin llamadas a LLM. La señal de entrenamiento combina la recompensa de resultado con un término de destilación por token controlado por puerta (coeficiente c = 0,01 y sharpness β = 5), de modo que el profesor consulta el árbol en su prompt mientras el estudiante solo ve la tarea.

## Capacidades
- Generación de texto y razonamiento orientado a entornos de compra web.
- Agentic reasoning multi-paso con hasta 15 acciones por episodio.
- Tool calling y function calling implícitos en el entorno WebShop (acciones de búsqueda, selección y compra).
- Interpretación de objetivos de compra con requisitos múltiples.
- Capacidades limitadas al entorno WebShop y al idioma inglés.
- Comportamiento "thinking" no documentado en la model card.
- No se documenta visión, audio ni capacidades multimodales.

## Casos de uso
- Agentes de compra en entornos simulados: el modelo puede ejecutar búsquedas, comparar productos y completar compras en WebShop siguiendo el objetivo de la tarea.
- Investigación en RL para agentes: sirve como base reproducible para experimentos con OPSD, GRPO y skill banks.
- Evaluación de generalización: el checkpoint permite medir el rendimiento del método X-Tree sobre 512 episodios de test con las condiciones del paper (temperatura 0,4, hasta 15 acciones).
- Prototipado de asistentes de e-commerce: puede integrarse en pipelines que simulan catálogos sobre los que se realizan consultas secuenciales.
- Benchmarking de métodos de destilación: útil como referencia para comparar técnicas de RL con y sin destilación guiada por árbol.
- Integración en entornos de investigación con Hugging Face Transformers: el modelo se carga con la librería estándar y admite endpoints compatibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card describe el protocolo de evaluación (512 episodios de test, temperatura 0,4, máximo 15 acciones, éxito si la compra cumple todos los requisitos) pero no incluye cifras concretas.

## Requisitos de hardware
- VRAM estimada: aproximadamente 7 GB en fp16 (3,39B parámetros × 2 bytes) más overhead de inferencia.
- GPU recomendadas: A10G, A100 40 GB, H100 o RTX 4090 para inferencia en fp16.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) y en GPUs de 8 GB con cuantización (cuantización no documentada por el autor).
- Opciones de despliegue: transformers, Text Generation Inference (TGI) y endpoints compatibles según los tags del repositorio; no se documenta soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento completo (GRPO con 16 tareas × 8 rollouts por paso) requiere infraestructura superior al entorno de inferencia; los detalles están en el script `run_opsd.sh` del repositorio.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-OPSD-3B | 3,39B | No disponible | No publicado | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según el base model) | Benchmark general publicado por Qwen | Apache 2.0 en versiones generales (el modelo base aquí usa qwen-research) | Hugging Face |
| Agentes WebShop genéricos (no hay checkpoint comparable en la información) | No disponible | No disponible | No disponible | Varía | No disponible |

No se dispone de datos públicos en la información proporcionada para comparar directamente con otros agentes WebShop específicos.

## Limitaciones y advertencias
- Domain-specific: entrenado exclusivamente para el entorno WebShop; fuera de ese dominio el rendimiento no está caracterizado.
- Idioma: solo inglés.
- Sesgos: no se documentan análisis de sesgos; hereda los sesgos potenciales de Qwen2.5-3B y del dataset WebShop.
- Alucinación: no se aporta evaluación de tasa de alucinación, pero es un riesgo relevante en agentes de compra multi-paso.
- Licencia restrictiva: "qwen-research", no comercial; el uso en producción comercial requiere revisar los términos del enlace de licencia.
- Entrenamiento limitado: 150 pasos de GRPO y SFT sobre 500 trayectorias; el número total de tokens de entrenamiento no está publicado.
- Contexto efectivo no documentado: aunque el modelo base soporta 32.768 tokens, la model card no especifica la longitud de contexto usada durante el entrenamiento.
- No se documentan cuantizaciones oficiales; el uso en GPUs pequeñas requiere generar los pesos GGUF/INT4 por cuenta propia.

## Enlaces
- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-OPSD-3B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Paper page en Hugging Face: https://huggingface.co/papers/2609.32993
- Repositorio de código: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
