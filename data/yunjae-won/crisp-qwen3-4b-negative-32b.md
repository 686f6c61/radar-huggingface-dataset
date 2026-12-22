# yunjae-won/CRISP-Qwen3-4B-Negative-32B

## Resumen

CRISP-Qwen3-4B-Negative-32B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won. Forma parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) y se asocia al artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). El modelo se ha entrenado sobre un subconjunto de datos matemáticos de OpenThoughts (30.000 muestras) aplicando destilación por contraste.

El método "Negative (32B)" utiliza una política de recompensa contrastiva: compara Qwen3-14B bajo un prompt matemático estándar (numerador) frente a una política de referencia Qwen3-32B con instrucción negativa (denominador), que pide una solución incorrecta sin reconocer el error. El estudiante (Qwen3-4B) aprende a maximizar la probabilidad de respuestas correctas frente a respuestas incorrectas generadas por un profesor más grande.

Es relevante porque propone una técnica de destilación con profesores negativos fiables para mejorar el razonamiento matemático en modelos pequeños (4B parámetros), con 50 pasos de entrenamiento y un coeficiente KL de 0,05. El checkpoint principal reporta una precisión media Accuracy@12 del 43,76 % en el paso 50.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 40,2 GB) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo | Negative (32B), destilacion contrastiva |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Coeficiente KL (beta) | 0,05 |
| Pasos de entrenamiento | 50 |
| Checkpoint reportado | step-50 (apunta desde main) |
| Accuracy@12 media (step 50) | 43,76 % |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con aproximadamente 4.022 millones de parámetros. No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, dimensiones, mecanismo de atención) en la información proporcionada.

El entrenamiento sigue el método CRISP de destilación contrastiva descrito en el paper asociado. La señal de recompensa se construye como un cociente entre dos políticas: Qwen3-14B bajo un prompt matemático estándar (numerador) y Qwen3-32B bajo un prompt que induce una solución incorrecta sin declararla (denominador). El estudiante Qwen3-4B se optimiza durante 50 pasos con un coeficiente KL de 0,05 sobre el split matemático de OpenThoughts (30.000 muestras). Se publican checkpoints cada 10 pasos (step-10 a step-50). No se especifica en la información disponible si hubo RLHF, DPO u otras fases adicionales.

## Capacidades

- Generación de texto y razonamiento matemático, orientado específicamente a problemas de competición (AMC23, AIME24, AIME25, HMMT25).
- Destilación de conocimiento desde profesores de mayor tamaño (Qwen3-14B y Qwen3-32B).
- Modo conversacional (etiqueta conversational en los metadatos).
- Compatible con text-generation-inference y endpoints.
- Capacidad de razonamiento multi-paso implícita en el entrenamiento matemático.
- No se documenta en la información disponible soporte de tool calling, function calling, visión, audio ni agentes.
- El autor indica que en la evaluación se desactivó el modo thinking; no se detalla si el modelo conserva capacidades de thinking heredadas de Qwen3-4B.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente sobre datos de tipo AMC/AIME/HMMT, por lo que resulta adecuado para generar y evaluar soluciones paso a paso en entornos educativos o de investigación.
- Destilación de profesores grandes a modelos pequeños: sirve como referencia práctica del método CRISP para reproducir la técnica sobre otros dominios o tamaños de estudiante.
- Evaluación de técnicas de destilación contrastiva: investigadores pueden comparar sus checkpoints (step-10 a step-50) para estudiar la dinámica de entrenamiento con profesores negativos.
- Generación de soluciones candidatas con muestreo múltiple: la métrica reportada (Accuracy@12 con 12 muestras por problema) sugiere su uso en pipelines de best-of-N o self-consistency para matemáticas.
- Investigación sobre robustez frente a respuestas incorrectas: al haberse entrenado contra una política negativa, puede emplearse para estudiar cómo los modelos pequeños discriminan entre razonamientos correctos e incorrectos.
- Integración en pipelines de text-generation-inference: los metadatos indican compatibilidad con TGI y endpoints, lo que permite desplegarlo en servicios de generación de texto.
- Análisis de sesgos de profesor: útil para estudiar cómo la calidad del profesor negativo afecta al estudiante en tareas de razonamiento.

## Benchmarks y rendimiento

El único dato publicado en la información disponible es la precisión media Accuracy@12 al paso 50, promediada sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November, con thinking desactivado, temperatura 1,0, top-p 1,0, sin top-k y límite de 16.384 tokens nuevos:

| Metrica | Valor |
|---|---|
| Accuracy@12 media (step 50) | 43,76 % |

No se han publicado resultados desglosados por benchmark ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo denso de ~4B parámetros en fp16 serían necesarios aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits en torno a 2-3 GB, pero estos cálculos no proceden de la información del modelo.
- GPU recomendadas: no disponible. El tamaño del modelo (~4B) es compatible con GPU de consumo, pero no se documenta en la ficha.
- Opciones de despliegue: text-generation-inference (TGI) y endpoints, según los metadatos del Hub. No se confirma compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 40,2 GB (incluye múltiples checkpoints cada 10 pasos).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base es Qwen3-4B (4B parámetros, licencia no indicada en esta ficha), pero no se ofrecen métricas de otros modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-32B | ~4B | No disponible | No disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | ~4B | No disponible | No disponible | Hugging Face (Qwen) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen3-4B antes de desplegarlo en producción.
- Idiomas no documentados: no se especifica qué idiomas soporta; el entrenamiento se ha realizado sobre datos matemáticos, probablemente en inglés.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos; el entrenamiento matemático no elimina este riesgo.
- Evaluación limitada: solo se reporta Accuracy@12 en cinco benchmarks matemáticos, sin métricas de otros dominios ni de seguridad.
- Checkpoint principal: main apunta a step-50; los checkpoints intermedios (step-10 a step-50) pueden tener comportamientos distintos.
- Modo thinking desactivado en la evaluación: no se documenta el rendimiento con thinking activado.
- Tamaño del repositorio (40,2 GB) elevado para un modelo de 4B, debido a los múltiples checkpoints; conviene descargar solo el checkpoint necesario.
- Sin datos de sesgos conocidos ni de robustez fuera del dominio matemático.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-32B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-32B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Paper: https://arxiv.org/abs/2612.15491
