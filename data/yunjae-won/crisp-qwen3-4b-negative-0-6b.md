# yunjae-won/CRISP-Qwen3-4B-Negative-0.6B

## Resumen

CRISP-Qwen3-4B-Negative-0.6B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won en Hugging Face. El modelo se entrena mediante destilación de conocimiento contrastiva con recompensas (CRISP, Contrastive Rewards from Instruction-Steered Policies), un metodo asociado al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). La particularidad del metodo "Negative (0.6B)" es que la recompensa compara las salidas de un profesor positivo (Qwen3-14B con prompt estandar de matematicas) frente a una politica de referencia negativa (Qwen3-0.6B con un prompt que pide una solucion incorrecta sin reconocer el error).

El objetivo es mejorar el razonamiento matematico del estudiante Qwen3-4B aprovechando una senal de contraste entre respuestas correctas e incorrectas, en lugar de usar solo un profesor positivo. El modelo se entrena sobre un split de 30.000 problemas matematicos de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`) durante 50 pasos con coeficiente KL igual a 1.

Es relevante porque propone una tecnica de destilacion mas barata (usa un modelo de 0.6B como profesor negativo en lugar de un segundo modelo grande) y porque publica checkpoints intermedios (cada 10 pasos) y una evaluacion con Accuracy@12 sobre cinco conjuntos de matematicas competitivas. El modelo tiene 4.022.468.096 parametros segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B, no confirmada) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Destilacion contrastiva con recompensas (CRISP), variante Negative (0.6B) |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split (30.000 problemas de matematicas) |
| Pasos de entrenamiento | 50 |
| Coeficiente KL (beta) | 1 |
| Checkpoint reportado | step-50 (apuntado por `main`) |
| Checkpoints intermedios | step-10, step-20, step-30, step-40, step-50 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer de 4.022 millones de parametros, y se ajusta mediante destilacion de conocimiento contrastiva. La senal de recompensa se construye comparando dos politicas: un "profesor positivo" Qwen3-14B con el prompt estandar de matematicas (numerador) y un "profesor negativo" Qwen3-0.6B con un prompt que solicita una solucion incorrecta sin reconocer el error (denominador). El estudiante Qwen3-4B aprende a acercarse a la distribucion del profesor positivo y a alejarse de la del negativo.

El entrenamiento usa el split de OpenThoughts math de 30.000 problemas, con 50 pasos de optimizacion y un coeficiente KL de 1. Se publican checkpoints cada 10 pasos (step-10 a step-50), lo que permite analizar la evolucion del rendimiento. La evaluacion reportada desactiva el modo de razonamiento (thinking) y muestrea 12 completions por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un limite de 16.384 tokens nuevos. La metrica principal es Accuracy@12 promediada sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento matematico: el ajuste se centra en problemas de matematicas competitivas (AMC, AIME, HMMT).
- Razonamiento de multiples pasos: el metodo de destilacion trabaja sobre cadenas de razonamiento ("step by step"), aunque la evaluacion reportada desactiva el modo thinking.
- Soporte de etiquetas think heredado de Qwen3 (segun la model card, la evaluacion desactiva thinking; no se detalla el comportamiento con thinking activado).
- Capacidades de codigo, tool calling, agentes o vision: no disponibles en la informacion proporcionada (heredadas potencialmente de Qwen3-4B, pero no confirmadas para este finetune).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Resolucion de problemas de matematicas competitivas: el modelo esta ajustado especificamente sobre problemas tipo AMC, AIME y HMMT, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de evaluacion de razonamiento matematico.
- Generacion de cadenas de razonamiento para datasets de entrenamiento: puede usarse para producir trazas de razonamiento que alimenten pipelines de destilacion o ajuste de modelos mayores.
- Evaluacion comparativa de tecnicas de destilacion: al publicar checkpoints cada 10 pasos, sirve como referencia reproducible para estudiar el efecto del profesor negativo en la curva de aprendizaje.
- Investigacion en destilacion contrastiva: util como baseline para comparar variantes CRISP (Negative vs. otras variantes de la coleccion) sobre el mismo estudiante Qwen3-4B.
- Tutoria matematica automatizada: puede integrarse en un asistente que explique soluciones a estudiantes, siempre que se valide la correccion de las respuestas por el riesgo de alucinacion.
- Prototipado en entornos con recursos limitados: con 4.022 millones de parametros, es desplegable en GPUs de consumo para experimentos de investigacion, aunque no se han publicado datos de latencia ni throughput.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step 50) | 34,65 % |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November |
| Configuracion de evaluacion | Thinking desactivado; 12 muestras por problema; temperatura 1,0; top-p 1,0; sin top-k; max 16.384 tokens nuevos |

No se han publicado resultados desglosados por conjunto ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia en fp16/bf16 con margen; GPUs consumer de 8-12 GB son viables solo con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas en bf16, y en tarjetas de 8-12 GB con cuantizacion (no se han publicado pesos cuantizados por el autor).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion proporcionada (requeririan conversion a GGUF para llama.cpp/Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-0.6B | 4.022 M | No disponible | Accuracy@12 medio 34,65 % (step 50) | No disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (modelo base) | 4.022 M | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-0.6B (profesor negativo) | ~0,6 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B (profesor positivo) | ~14 B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de resultados comparativos publicados entre este finetune y el Qwen3-4B base u otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion proporcionada; al heredar de Qwen3-4B, es previsible que comparta los sesgos del modelo base, pero no se detallan.
- Riesgo de alucinacion: presente en modelos de generacion de texto; en matematicas puede producir soluciones plausibles pero incorrectas, especialmente con thinking desactivado, que es la configuracion usada en la evaluacion reportada.
- Limitaciones de contexto o idioma: no se especifican; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: la licencia no esta disponible en los metadatos del Hub, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Caveat de evaluacion: el rendimiento reportado (34,65 % de Accuracy@12) se obtiene con thinking desactivado y 12 muestras por problema; el rendimiento con thinking activado o con una sola muestra no se ha publicado.
- Modelo de investigacion: con 0 descargas y 1 like en el momento de la consulta, es un artefacto experimental sin validacion externa ni soporte documentado.
- Tamano de entrenamiento limitado: 50 pasos sobre 30.000 problemas; no se reporta si hubo sobreajuste ni curvas completas mas alla de la Figura 7 del articulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-0.6B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-0.6B/tree/step-50
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
