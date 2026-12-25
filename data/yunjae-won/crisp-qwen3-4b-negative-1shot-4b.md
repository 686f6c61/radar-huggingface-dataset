# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-4B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-4B es un ajuste fino por destilación contrastiva del modelo base Qwen3-4B, desarrollado por el usuario de Hugging Face yunjae-won en el marco del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo aplica el metodo Negative-1Shot descrito en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027), orientado a mejorar el razonamiento matematico de un estudiante de 4B parametros mediante una recompensa contrastiva que compara un profesor fuerte (Qwen3-14B) con una politica de referencia deliberadamente peor (Qwen3-4B con un prompt de ejemplo resuelto de forma incorrecta).

El modelo parte de los 4.022.468.096 parametros de Qwen3-4B y se entrena sobre un split de 30.000 problemas matematicos de OpenThoughts. Tras 50 pasos de entrenamiento con coeficiente KL beta = 1, el checkpoint final alcanza un 28,86% de Accuracy@12 de media en cinco conjuntos de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre), medido con el modo de razonamiento desactivado. Es relevante como ejemplo practico de destilacion contrastiva con profesores negativos fiables, una tecnica que busca evitar que el estudiante aprenda de trayectorias erroneas no verificadas.

El repositorio incluye checkpoints cada 10 pasos (step-10 a step-50) y esta etiquetado como compatible con text-generation-inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, modelo base ajustado por destilacion contrastiva) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del transformer Qwen3-4B y se obtiene mediante destilacion por conocimiento con una funcion de perdida contrastiva. La recompensa compara las salidas de Qwen3-14B bajo el prompt matematico estandar (politica numerador) frente a las de Qwen3-4B bajo un prompt de referencia con sesgo negativo (politica denominador), en el que se incluye un ejemplo resuelto que comienza con un enfoque invalido. Se anade una penalizacion KL inversa con coeficiente beta = 1 para regularizar al estudiante hacia su politica inicial y evitar que se aleje demasiado del comportamiento base.

El entrenamiento se realiza sobre el split matematico de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`, 30.000 problemas) durante 50 pasos. Se publican checkpoints cada 10 pasos; el checkpoint por defecto es `step-50`. La evaluacion se efectua desactivando el modo de pensamiento, con 12 muestras por problema a temperatura 1.0, top-p 1.0, sin corte top-k y un limite de 16.384 tokens nuevos, promediando Accuracy@12 en AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada de Qwen3-4B.
- Razonamiento matematico especializado: el ajuste se orienta a problemas de competicion (AMC, AIME, HMMT).
- Capacidad de modo de pensamiento desactivable (la evaluacion se hizo con el modo thinking desactivado).
- Generacion de codigo y tareas generales del modelo base (no evaluadas especificamente en la model card).
- Soporte de tool calling y function calling: heredado de Qwen3-4B, no verificado en esta ficha.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no documentadas para el ajuste.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas de competicion matematica: el modelo puede generar soluciones paso a paso para problemas de tipo AMC/AIME/HMMT; su Accuracy@12 media del 28,86% lo hace util como generador de candidatos en pipelines de muestreo multiple con verificacion posterior.
- Generacion de soluciones candidatas para reranking: dada su capacidad de muestrear 12 completados por problema, es adecuado como generador de diversidad en sistemas de verificación o best-of-N.
- Investigacion en destilacion contrastiva: sirve como referencia experimental reproducible para comparar profesores negativos frente a profesores positivos en modelos de 4B.
- Entrenamiento de modelos derivados: los checkpoints intermedios (step-10 a step-50) permiten estudiar la dinamica de convergencia y usar el modelo como base para nuevos ajustes.
- Asistente educativo de matematicas: puede explicar enfoques y detectar pasos invalidos al haberse entrenado con ejemplos negativos explicitos.
- Benchmarking de tecnicas de destilacion: util como linea base en experimentos sobre recompensas contrastivas y regularizacion KL inversa.

## Benchmarks y rendimiento

| Benchmark | Metric | Valor |
|---|---|---|
| AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov (media) | Accuracy@12 | 28,86% (step-50) |

No se han publicado en la informacion disponible resultados individuales por benchmark ni comparaciones con modelos similares. La medicion se realizo con modo de pensamiento desactivado, temperatura 1.0, top-p 1.0, sin top-k y 16.384 tokens nuevos por completado.

## Requisitos de hardware

- VRAM estimada: para 4.022 millones de parametros, aproximadamente 8 GB en bf16, 4 GB en fp16, 2-3 GB en cuantizacion 4 bits (estimacion orientativa; no publicada por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, L40S, RTX 4090 (24 GB) para inferencia holgada en bf16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16; en GPUs de 8-12 GB con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles de Hugging Face; GGUF, vLLM, Ollama y TGI no estan verificados para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-4B | 4,02B | no disponible | Accuracy@12 28,86% | no disponible | Hugging Face (89 descargas) |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen/Qwen3-14B (profesor) | 14B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de datos comparativos suficientes para establecer una comparativa directa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3-4B y la del repositorio antes de produccion.
- Idiomas no documentados: no se especifican los idiomas soportados.
- Sesgos conocidos: no disponibles; se heredan los del modelo base Qwen3-4B.
- Riesgo de alucinacion: como todo modelo de generacion, puede producir soluciones matematicas plausibles pero incorrectas; el Accuracy@12 del 28,86% indica que la mayoria de muestras no resuelven correctamente el problema.
- Limitaciones de contexto: la longitud de contexto no se indica en la informacion proporcionada; se asume la heredada del modelo base.
- Restricciones de produccion: el modelo es un ajuste de investigacion con 89 descargas y sin documentacion de licencia; su rendimiento esta evaluado solo en matematicas de competicion con modo de pensamiento desactivado.
- Caveat importante: el entrenamiento se realizo con solo 50 pasos y un split de 30.000 problemas; puede no generalizar fuera del dominio matematico de competicion.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-4B/tree/step-50
