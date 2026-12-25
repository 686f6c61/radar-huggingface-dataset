# yunjae-won/CRISP-Qwen3-4B-Exploration-Error-Revision-32B

## Resumen

CRISP-Qwen3-4B-Exploration-Error-Revision-32B es un ajuste fino (finetune) del modelo Qwen/Qwen3-4B publicado por el autor yunjae-won. Se trata de un modelo de generacion de texto especializado en razonamiento matematico, entrenado mediante destilacion contrastiva de conocimiento (contrastive distillation) a partir de un esquema de recompensa que compara las probabilidades de tokens de Qwen3-32B frente a las de Qwen3-14B. El metodo, denominado "Exploration + Error-Revision (32B)", proviene del articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El modelo parte de la arquitectura Qwen3 de 4B de parametros (4.022.468.096 parametros totales segun los metadatos del Hub) y se entrena sobre el split matematico OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split) durante 50 pasos, con un coeficiente KL (beta) de 5. Su relevancia radica en que demuestra como un modelo pequeno (4B) puede mejorar su rendimiento en matematicas competitivas mediante senales de destilacion procedentes de modelos profesores mas grandes, alcanzando un Accuracy@12 medio del 24,99% en el checkpoint step-50.

Es un modelo de investigacion reciente (creado el 22 de diciembre de 2026) con 71 descargas y sin likes, orientado a experimentacion academica mas que a despliegue en produccion. La licencia no esta indicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Qwen3-4B no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen3-4B, sobre el que se aplica un ajuste fino con una perdida de destilacion contrastiva descrita por Won et al. (2026). En dicha perdida se emplean dos politicas de recompensa: Qwen3-32B (numerador) y Qwen3-14B (denominador). Qwen3-32B explora estrategias alternativas y corrige errores intermedios, y la recompensa compara sus log-probabilidades de token con las de Qwen3-14B bajo el prompt matematico estandar. Se anade una penalizacion KL inversa (con coeficiente beta=5) que regulariza al estudiante hacia su politica inicial, evitando el colapso durante la destilacion.

El entrenamiento se realizo sobre el conjunto de datos yunjae-won/openthoughts_math_30k_opsd_split, derivado de OpenThoughts en su particion matematica. El proceso consto de 50 pasos, con checkpoints etiquetados cada 10 pasos (de step-10 a step-50); la rama main apunta a step-50.

## Capacidades

- Generacion de texto y razonamiento matematico, con especial enfasis en problemas de competicion (AMC, AIME, HMMT).
- Destilacion de estrategias de exploracion y correccion de errores intermedios procedentes de Qwen3-32B.
- Generacion de multiples completions por problema (evaluado con 12 muestras, temperature 1.0, top-p 1.0).
- Modo de pensamiento desactivado en la evaluacion oficial (se indica "thinking disabled").
- Compatible con el pipeline text-generation de transformers y text-generation-inference (segun los tags).
- Sin datos sobre soporte de tool calling, agentes, vision o audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Resolucion de problemas de matematicas competitivas: el modelo permite generar varias soluciones por problema (hasta 12 completions) y seleccionar la mas consistente, aprovechando su entrenamiento en Accuracy@12 sobre AIME, AMC y HMMT.
- Experimentacion academica en destilacion contrastiva: sirve como referencia reproducible para comparar tecnicas de distillation con profesores de distinta calidad y penalizaciones KL.
- Generacion de cadenas de razonamiento matematico paso a paso: el entrenamiento con error-revision fomenta que el modelo explore y corrija errores intermedios, util para construir datasets sinteticos de razonamiento.
- Benchmarking de metodos de destilacion: al disponer de checkpoints cada 10 pasos (step-10 a step-50), permite analizar la evolucion del rendimiento a lo largo del entrenamiento.
- Evaluacion de modelos pequenos frente a profesores grandes: por su origen en Qwen3-32B/14B, es un caso de estudio para medir la transferencia de capacidad en el rango de 4B.
- Prototipado de asistentes de matematicas en entornos de investigacion con recursos de GPU limitados: al ser un modelo de 4B, puede ejecutarse en hardware de consumo con cuantizacion adecuada.
- Generacion de datos de entrenamiento para otros modelos matematicos: las soluciones exploratorias y revisadas pueden reutilizarse como corpus de destilacion.

## Benchmarks y rendimiento

Informacion disponible en la model card: Accuracy@12 medio del 24,99% en el checkpoint step-50, promediado sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November. La evaluacion se realizo con thinking desactivado, 12 completions por problema, temperature 1.0, top-p 1.0, sin corte top-k y con un limite de 16.384 tokens nuevos.

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (step-50) | 24,99% |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov |
| Configuracion | thinking disabled, 12 completions, T=1.0, top-p=1.0, max 16.384 tokens |

No se han publicado en la informacion disponible resultados desglosados por benchmark ni comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general para un modelo de 4B en fp16 se situa en torno a 8-9 GB, aunque este dato no aparece en la ficha.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el modelo es compatible con transformers y text-generation-inference segun los tags del Hub; no se mencionan otras herramientas.
- Latencia y throughput estimados: no disponibles.
- Nota: el tamano del repositorio (40,2 GB) sugiere la inclusion de multiples checkpoints (step-10 a step-50) ademas del principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Exploration-Error-Revision-32B | 4B | No disponible | Accuracy@12 medio 24,99% | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | 4B | No disponible | No disponible en la ficha | No disponible en la ficha | Hugging Face |
| Qwen3-14B (profesor en denominador) | 14B | No disponible en la ficha | No disponible | No disponible en la ficha | Hugging Face |
| Qwen3-32B (profesor en numerador) | 32B | No disponible en la ficha | No disponible | No disponible en la ficha | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada para otros modelos de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas no disponibles: se desconoce el alcance multilingue del ajuste.
- Modelo de investigacion reciente (diciembre de 2026) con solo 71 descargas y sin likes; no hay evidencia de uso en produccion.
- Riesgo de alucinacion en generacion de razonamiento matematico: la evaluacion se hizo con sampling multiple (Accuracy@12) y thinking desactivado, lo que implica que el rendimiento en una sola pasada puede ser menor.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada en la informacion disponible.
- Entrenado especificamente en un split matematico (openthoughts_math_30k_opsd_split), por lo que su comportamiento en otras tareas (codigo, dialogo general) no esta documentado.
- La evaluacion emplea un limite de 16.384 tokens nuevos; problemas que requieran cadenas de razonamiento mas largas pueden verse truncados.
- No hay informacion sobre sesgos, seguridad o filtros de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-Error-Revision-32B
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion de modelos: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-Error-Revision-32B/tree/step-50
