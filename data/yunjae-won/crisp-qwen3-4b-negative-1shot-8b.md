# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-8B

## Resumen
CRISP-Qwen3-4B-Negative-1Shot-8B es un ajuste fino de Qwen/Qwen3-4B mediante destilacion contrastiva ("Negative-1Shot") para razonamiento matematico. Lo desarrolla el autor de Hugging Face yunjae-won y forma parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies), asociada al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El modelo se entrena con una perdida de destilacion contrastiva en la que la recompensa compara Qwen3-14B bajo un prompt matematico estandar frente a una politica de referencia Qwen3-8B "negativamente dirigida" (un prompt que incluye un ejemplo resuelto con un enfoque invalido). Se anade una penalizacion KL inversa con coeficiente beta=1 para regularizar al estudiante hacia su politica inicial. El entrenamiento dura 50 pasos sobre un split de 30 000 problemas de OpenThoughts math.

Es un modelo de 4 022 468 096 parametros (4B) pensado para generar soluciones de problemas matematicos competitivos. Su relevancia radica en la metodologia: demuestra que usar profesores "peores pero fiables" de forma contrastiva mejora la destilacion frente a esquemas estandar, con una metrica de Accuracy@12 media del 30,67 % en el paso 50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste fino del modelo base Qwen/Qwen3-4B |
| Parametros totales | 4 022 468 096 (~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; el autor usó hasta 16 384 tokens nuevos en evaluacion) |
| Tipos de cuantizacion | Safetensors en precision de pesos no especificada; no se publican versiones GGUF ni cuantizadas |
| Idiomas soportados | No disponibles (heredados de Qwen3-4B) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen/Qwen3-4B, un transformer denso de ~4 022 millones de parametros. El entrenamiento emplea una perdida de destilacion contrastiva (CRISP) en la que la recompensa se define como una comparacion entre las salidas de Qwen3-14B bajo el prompt matematico estandar (numerador) y Qwen3-8B bajo un prompt negativamente dirigido que incluye un ejemplo resuelto con un enfoque invalido (denominador). Esta senal contrastiva se combina con una penalizacion KL inversa hacia la politica inicial del estudiante, con coeficiente beta=1.

El dataset de entrenamiento es yunjae-won/openthoughts_math_30k_opsd_split (30 000 problemas matematicos de OpenThoughts). El proceso consistio en 50 pasos de entrenamiento; se publican checkpoints etiquetados cada 10 pasos (step-10 a step-50), y la rama principal apunta a step-50.

## Capacidades
- Generacion de texto y razonamiento matematico (especialidad principal del ajuste).
- Resolucion de problemas de competicion matematica (AMC23, AIME24, AIME25, HMMT25).
- Generacion de soluciones paso a paso en modo no-thinking (la evaluacion del autor se hizo con el modo thinking desactivado; el modelo base Qwen3 soporta etiquetas think, pero no se documenta su comportamiento con thinking activo en este ajuste).
- Capacidades generales de lenguaje heredadas de Qwen3-4B (generacion conversacional, codigo, etc.), aunque el ajuste esta orientado a matematicas.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica.
- Capacidades multilingues: no documentadas de forma especifica (heredadas del modelo base).

## Casos de uso
- Resolucion de problemas de olimpiadas matematicas: el modelo esta especificamente afinado para problemas tipo AIME, AMC y HMMT; se usaria con muestreo multiple (el autor promedia 12 completions por problema) para maximizar la tasa de acierto en el examen final.
- Generacion de soluciones explicadas paso a paso: adecuado para construir asistentes de estudio que muestran el desarrollo de una demostracion, gracias a su entrenamiento sobre OpenThoughts math.
- Aumento de datos sinteticos para entrenar modelos mas pequenos: puede generar soluciones razonadas de calidad para maestros matematicos o problemas de curricula.
- Evaluacion automatica de razonamiento matematico: usar el modelo como referencia para comparar con otros estudiantes destilados en pipelines de investigacion.
- Integracion en pipelines de investigacion sobre destilacion: sirve como reproduccion de la linea CRISP para comparar tecnicas contrastivas.
- Asistente en plataformas de tutorizacion: con el modo thinking desactivado y 16K tokens de generacion, puede responder consultas matematicas de forma directa y con cadenas de razonamiento acotadas.
- Contexto de baja concurrencia: por sus 4B parametros, cabe en una GPU de consumo para pruebas puntuales o entornos personales.

## Benchmarks y rendimiento

El autor reporta una unica metrica agregada: Accuracy@12 media del 30,67 % en step-50, promediando AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November. La evaluacion se realizo con thinking desactivado, muestreando 12 completions por problema, temperatura 1.0, top-p 1.0, sin top-k, y un limite de 16 384 tokens nuevos. No se publican resultados por benchmark individual ni comparaciones numericas con otros modelos.

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23 + AIME24 + AIME25 + HMMT25 feb + HMMT25 nov) | 30,67 % (step-50) |
| Desglose por benchmark | No disponible |

## Requisitos de hardware
- Parametros totales: ~4,02B; el repo pesa 40,2 GB, consistente con multiples checkpoints (step-10 a step-50) en precision no especificada.
- Inferencia en bf16/fp16: aproximadamente 8-9 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; con 16K de generacion, la cache KV crece de forma proporcional y conviene reservar 12-16 GB segun batch.
- Cuantizacion a 8 bits o 4 bits (si se convierte manualmente): aproximadamente 4-5 GB (int8) o 2,5-3 GB (int4), apto para RTX 3060/4060/4070.
- GPUs recomendadas: A100/H100 para produccion con batch alto; RTX 4090/3090 para investigacion con muestreo multiple (12 completions por problema).
- Cabe en GPU de consumo (12-24 GB) si se cuantiza; en bf16 completo requiere al menos 12 GB y conviene una RTX 4070 Ti o superior.
- Opciones de despliegue: transformers y text-generation-inference (etiquetas official), endpoints compatibility; vLLM/llama.cpp/Ollama no estan documentados en la informacion disponible, pero al ser un Qwen3-4B estandar, vLLM o llama.cpp con la arquitectura Qwen3 deberian funcionar; la conversion a GGUF no se proporciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-8B | 4,02B | No disponible (base Qwen3-4B) | Accuracy@12 medio 30,67 % | No disponible | HF yunjae-won |
| Qwen/Qwen3-4B (base) | 4B | Contexto de Qwen3-4B (no disponible en esta ficha) | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |
| Qwen3-8B (politica de referencia) | 8B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de resultados numericos comparativos de los modelos alternativos dentro de la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada a parametros y procedencia.

## Limitaciones y advertencias
- La licencia no esta disponible en la informacion; antes de usar el modelo en produccion o comercialmente, es imprescindible consultar los terminos en el repositorio y los del modelo base Qwen3-4B.
- El ajuste esta orientado a razonamiento matematico; su rendimiento en tareas generales de lenguaje puede degradarse respecto al modelo base.
- La evaluacion se hizo con thinking desactivado; se desconoce el comportamiento con etiquetas think activas.
- El autor no reporta el desglose por benchmark, por lo que la unica cifra agregada (30,67 %) no permite estimar el rendimiento en tareas especificas.
- 98 descargas y 0 likes en el Hub: es un modelo muy reciente (creado el 2026-12-22) con poca validacion independiente.
- Riesgo de alucinacion: como todo modelo generativo, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente lejos de la distribucion de entrenamiento (OpenThoughts math).
- El procedimiento de evaluacion promedia 12 completions por problema; en uso interactivo con una sola muestra el acierto puede ser sensiblemente menor.
- No se proporcionan versiones cuantizadas (GGUF, AWQ, GPTQ); la conversion queda a cargo del usuario.
- Idiomas soportados no documentados de forma especifica.
- El repo ocupa 40,2 GB por incluir multiples checkpoints; conviene descargar solo el checkpoint deseado (main apunta a step-50).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-8B
- Articulo arXiv: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-8B/tree/step-50
