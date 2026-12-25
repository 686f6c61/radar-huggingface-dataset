# yunjae-won/CRISP-Qwen3-4B-No-Steering-8B

## Resumen
CRISP-Qwen3-4B-No-Steering-8B es un modelo de generacion de texto obtenido por destilacion contrastiva de conocimiento a partir de Qwen/Qwen3-4B, publicado por el usuario yunjae-won. Lo desarrolla el equipo autoral del articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027), que propone usar un profesor peor (Qwen3-8B) frente a uno mejor (Qwen3-14B) para definir una recompensa basada en la diferencia de log-probabilidades por token.

El modelo se entrena sobre el split de matematicas OpenThoughts(math) y una penalizacion KL inversa que regulariza al estudiante hacia su politica inicial. Resuelve el problema de mejorar el razonamiento matematico de un estudiante de 4B sin datos adicionales mas alla del conjunto de prompts, usando solo la senal diferencial de dos profesores.

Su relevancia actual es metodologica: documenta un experimento reproducible de destilacion contrastiva con 50 pasos de entrenamiento y checkpoints cada 10 pasos, orientado a la comunidad de investigacion en distillation y RL para modelos pequenos de matematicas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el experimento limita a 16.384 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizaciones estandar de Qwen3-4B) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 40,2 GB |
| Pipeline | text-generation |
| Libreria | transformers |
| Checkpoint por defecto | step-50 |
| Modelo base | Qwen/Qwen3-4B |

## Arquitectura y entrenamiento
El modelo conserva la arquitectura transformer del Qwen/Qwen3-4B original (~4,02B parametros) y se ajusta mediante destilacion contrastiva. La perdida se define como la diferencia de log-probabilidades por token entre Qwen3-14B (numerador) y Qwen3-8B (denominador) bajo el prompt estandar de matematicas. Segun la model card, se aplica una penalizacion KL inversa con coeficiente beta = 1 que regulariza al estudiante hacia su politica inicial.

El entrenamiento se realizo durante 50 pasos sobre el dataset yunjae-won/openthoughts_math_30k_opsd_split. Los checkpoints se publican cada 10 pasos (step-10 a step-50), y main apunta a step-50. No se especifican RLHF, DPO ni otros procedimientos adicionales en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en el pipeline text-generation.
- Razonamiento matematico, objetivo principal del entrenamiento (evaluado en AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).
- Resolucion de problemas de competicion con muestreo multiple (12 completions por problema configurados en la evaluacion).
- Muestreo configurable: en evaluacion se uso temperatura 1.0, top-p 1.0 sin top-k y limite de 16.384 tokens nuevos.
- Modo de razonamiento: la evaluacion indica que se desactiva el pensamiento ("disabled thinking"), por lo que existe soporte para alternar el modo de pensamiento heredado de Qwen3.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes multi-turno: no disponible en la informacion.
- Idiomas: no disponibles en la informacion.

## Casos de uso
- Investigacion en destilacion contrastiva: el modelo sirve como punto de partida reproducible para estudiar como profesores de distintas capacidades (8B frente a 14B) afectan al rendimiento de un estudiante de 4B en matematicas.
- Evaluacion de tecnicas de OPSD (on-policy self-distillation) frentes alternativas: el checkpoint step-50 permite comparar la curva de Accuracy@12 a lo largo de pasos (step-10 a step-50) con otros metodos de la coleccion CRISP.
- Generacion de soluciones matematicas de competicion: en pruebas y prototipos de sistemas de resolucion de problemas tipo AMC/AIME con muestreo multiple.
- Prototipado de tutores matematicos: el modelo, derivado de Qwen3-4B, es lo suficientemente pequeno para ejecutarse en entornos de investigacion y validar interfaces conversacionales antes de pasar a modelos mayores.
- Banco de pruebas en pipelines de evaluacion (por ejemplo, harness estilo lm-evaluation o scripts propios) para medir Accuracy@12 con configuraciones de muestreo fijas (temperatura 1.0, top-p 1.0, 16.384 tokens).
- Estudio de regularizacion KL en destilacion: el coeficiente beta = 1 hace del modelo un buen caso practico para analizar el compromiso entre fidelidad a la politica inicial y aprovechamiento de la senal de recompensa de los profesores.
- Reproduccion de experimentos academicos asociados al articulo arXiv:2612.15491, incluidos analisis de la diferencia de log-probabilidades entre Qwen3-14B y Qwen3-8B.

## Benchmarks y rendimiento
La model card reporta un unico dato agregado de evaluacion. No se han publicado mas resultados en la informacion disponible.

| Metrica | Valor | Configuracion |
|---|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 25,88 % | 12 completions, temperatura 1.0, top-p 1.0, sin top-k, 16.384 tokens nuevos, sin pensamiento, paso 50 |

No se han publicado numeros por tarea individual ni comparativas con modelos externos en la informacion disponible.

## Requisitos de hardware
- Inferencia en precision completa (BF16, ~4,02B parametros): aproximadamente 8 GB de VRAM para pesos, mas memoria para cache KV; se recomienda como minimo 12-16 GB.
- Cuantizacion en 8 bits: entorno a 4-5 GB de pesos; cabe en GPUs consumer de 8 GB con contexto moderado.
- Cuantizacion en 4 bits: entorno a 2,5-3 GB de pesos; cabe en RTX 3060/4060 de 8 GB y GPUs con 6 GB, con margen para cache KV.
- GPUs recomendadas: A100, H100 o L40S para ejecucion en BF16/FP16 con contextos largos; RTX 4090, 4080 o superiores para uso local.
- Compatibilidad con GPU consumer: si, en tarjetas de 12-16 GB sin cuantizar y de 6-8 GB con cuantizacion de 4/8 bits.
- Opciones de despliegue: transformers y text-generation-inference (tags del Hub); llama.cpp / Ollama / vLLM se asumen compatibles por ser safetensors de Qwen3, aunque no aparece verificacion en la informacion. El repo pesa 40,2 GB por incluir multiples checkpoints (step-10 a step-50).
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Steering-8B (este) | 4,02B | no disponible | Accuracy@12 media 25,88 % en cinco benchmarks de matematicas | no disponible | Hugging Face (checkpoint step-50 y steps intermedios) |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Qwen3-8B (profesor denominador) | ~8B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Qwen3-14B (profesor numerador) | ~14B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de verificaciones comparativas publicadas con otros metodos de destilacion en la informacion proporcionada.

## Limitaciones y advertencias
- Rendimiento modesto y agregado: el unico dato publicado es una Accuracy@12 media de 25,88 % tras 50 pasos; no hay desglose por benchmark ni comparativa con el modelo base.
- Entrenamiento muy corto: 50 pasos sobre un conjunto de ~30.000 muestras no equivalen a un ajuste extensivo; el modelo esta disenado como experimento de investigacion, no como modelo listo para produccion.
- Configuracion de evaluacion muy especifica: sin pensamiento, 12 completions por problema, temperatura 1.0 y top-p 1.0; los resultados pueden no transferirse a otros regimenes de decodificacion.
- Licencia no disponible: no se puede determinar si se permite uso comercial; conviene consultar las condiciones del modelo base Qwen3-4B antes de cualquier despliegue.
- Idiomas no especificados: no hay garantia documentada de calidad multilingue, aunque el base es Qwen3.
- Riesgo de alucinacion y sesgos: inherente a los modelos de 4B y a los datos de destilacion; no se han publicado analisis de sesgo ni de robustez frente a errores.
- Tamanos de repositorio grandes (40,2 GB) por incluir todos los checkpoints intermedios, lo que dificulta su clonado y despliegue en entornos con almacenamiento limitado.
- El modelo se entrena con prompts estandar de matematicas; su comportamiento en tareas fuera de dominio no esta documentado.

## Enlaces
- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-8B
- Checkpoint por defecto: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-8B/tree/step-50
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
