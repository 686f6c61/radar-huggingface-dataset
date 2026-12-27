# sitao/X-Tree-WebShop-RLVR-1.5B

## Resumen
X-Tree-WebShop-RLVR-1.5B es un modelo de lenguaje especializado en tareas de agente para entornos WebShop, desarrollado por el autor de Hugging Face «sitao» (Sitao Cheng y colaboradores). Se construye sobre Qwen/Qwen2.5-1.5B-Instruct y se ajusta mediante SFT y RLVR (GRPO) con una bonificación basada en nodos de un árbol de habilidades reutilizables denominado X-Tree, presentado en el artículo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027).

El modelo está orientado a la navegación y compra de productos en entornos WebShop simulados: genera acciones secuenciales (búsqueda, selección, compra) para cumplir los requisitos de una instrucción en un máximo de 15 acciones por episodio. Su relevancia radica en que demuestra que un modelo de 1.500 millones de parámetros puede obtener buenos resultados en tareas de agente con aprendizaje por refuerzo verificado, guiado por una estructura de experiencias reutilizable extraída sin llamadas a LLM.

Es un modelo de propósito específico (agente WebShop en inglés), con licencia Apache 2.0 y pesos en safetensors, publicado en diciembre de 2026 y compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 (~1.5B según nomenclatura del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se distribuyen en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.777.088.000 parámetros con arquitectura Qwen2. Sobre esa base se realiza un calentamiento mediante SFT con 500 trayectorias y, a continuación, un ajuste con RLVR (Reinforcement Learning with Verifiable Rewards) usando GRPO en el entorno WebShop.

La innovación principal es la bonificación basada en nodos de X-Tree: el artículo describe un árbol de habilidades reutilizables extraído de las trayectorias de agente sin llamadas a LLM. Durante el entrenamiento GRPO, cada episodio recibe, además de la recompensa de resultado, una bonificación por cada nodo de X-Tree ejecutado, ponderada por la tasa de éxito del nodo en el corpus y por el número de pasos que contribuyen al objetivo de la tarea, normalizada por la longitud del episodio. El peso de la bonificación se fija por grupo GRPO y decrece a medida que el grupo gana con más frecuencia (λ0 = 0.75, w_ref = 0.85). El entrenamiento consta de 150 pasos GRPO con 16 tareas × 8 rollouts por paso, un máximo de 15 acciones por episodio, tasa de aprendizaje 1e-6 y pérdida KL de 0.01, ejecutado con verl-agent.

## Capacidades
- Generación de texto orientada a la toma de decisiones secuencial en entornos de agente (WebShop).
- Ejecución de acciones de navegación y compra simuladas: búsqueda, selección de productos y compra.
- Razonamiento multi-paso con un límite de 15 acciones por episodio.
- Seguimiento de instrucciones en inglés para cumplir requisitos de compra (atributos, restricciones, objetivo).
- Formato de conversación compatible con plantillas de chat de Qwen2.5.
- Integración con pipelines de text-generation-inference y transformers.
- No se documentan capacidades de visión, audio, tool calling general ni otros dominios fuera de WebShop.

## Casos de uso
- Investigación en aprendizaje por refuerzo para agentes: el modelo sirve como punto de comparación reproducible en WebShop, con scripts de entrenamiento (`webshop/scripts/run_rlvr.sh`) y evaluación (`webshop/scripts/run_eval.sh`) incluidos en el repositorio.
- Evaluación de agentes navegadores: permite medir éxito de compra en los 512 episodios de test retenidos con temperatura 0.4 y 15 acciones máximas.
- Prototipado de asistentes de compra restringidos: puede integrarse en entornos simulados de comercio electrónico para validar estrategias de búsqueda y selección antes de desplegar agentes mayores.
- Estudio de generalización de habilidades: al estar entrenado con la bonificación X-Tree, es útil para analizar si las rutinas reutilizables mejoran la generalización frente a GRPO estándar.
- Base para ajuste fino en dominios similares: su tamaño de 1.5B y licencia Apache 2.0 permiten usarlo como modelo inicial para otros entornos de agente con requisitos de navegación.
- Docencia y experimentación en RLVR: el modelo y sus scripts permiten reproducir el flujo SFT + GRPO con bonificación estructurada en hardware modesto.
- Comparación de métodos de RL para agentes: sirve como referencia frente a modelos base sin la bonificación X-Tree en el mismo entorno y presupuesto de acciones.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible. La model card describe la evaluación en 512 episodios de test retenidos de WebShop con temperatura 0.4 y hasta 15 acciones, donde el éxito significa que la compra cumple todos los requisitos del objetivo, pero no incluye la cifra concreta de éxito ni una tabla comparativa. Tampoco se proporcionan resultados de episodios de desarrollo o validación.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 3,6 GB de pesos, más overhead de contexto y activaciones; en torno a 4-6 GB según la longitud de contexto.
- Cuantización a 8 bits: alrededor de 1,8-2 GB de pesos; a 4 bits: alrededor de 1 GB de pesos. No se lista qué métodos de cuantización específicos ha publicado el autor.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4090); para entrenamiento con GRPO (verl-agent) se recomiendan GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se mencionan explícitamente llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles. El límite de 15 acciones por episodio acota el coste de cada episodio de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-RLVR-1.5B | 1.777.088.000 | No disponible | Agente WebShop (inglés) | Apache 2.0 | Hugging Face, 71 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | ~1.5B | 32.768 tokens (según documentación pública de Qwen2.5) | Instrucciones generales multilingüe | Apache 2.0 | Hugging Face |
| Modelos de agente WebShop comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del modelo frente a alternativas en el mismo entorno, por lo que la comparativa se limita a la relación con el modelo base y a la ausencia de modelos directamente equivalentes documentados en la información proporcionada.

## Limitaciones y advertencias
- Dominio muy restringido: está especializado en WebShop; su uso fuera de ese entorno o como asistente general no está validado.
- Idioma: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede confirmar la capacidad para conversaciones o historiales largos.
- Riesgo de alucinación y acciones inválidas: como modelo de agente, puede generar acciones no ejecutables o seleccionar productos que no cumplen los requisitos; la evaluación se basa en éxito de compra en 15 acciones.
- Entrenamiento con refuerzo sobre un entorno simulado: puede sobreajustarse a las dinámicas y distribución de WebShop y degradarse en entornos reales de comercio electrónico.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos no evaluados del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantías de idoneidad ni soporte del autor.
- Popularidad y madurez bajas: 71 descargas y 0 likes en el momento de la consulta; es un modelo de investigación reciente.
- No se documentan métodos de cuantización publicados; la cuantización a 4 u 8 bits requeriría generarla el usuario y validar su impacto en el éxito de los episodios.

## Enlaces
- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-RLVR-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Artículo (arXiv): https://arxiv.org/abs/2609.32993
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.32993
- Código: https://github.com/sitaocheng/X-Tree
- Página del proyecto: https://sitaocheng.github.io/xtree/
- Datasets X-Tree: https://huggingface.co/datasets/sitao/X-Tree
