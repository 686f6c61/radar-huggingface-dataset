# yunjae-won/CRISP-Qwen3-4B-Exploration-14B

## Resumen

CRISP-Qwen3-4B-Exploration-14B es un ajuste fino (destilación por conocimiento) del modelo Qwen3-4B de Alibaba, desarrollado por el usuario yunjae-won como parte del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena para explorar estrategias alternativas de razonamiento matemático, utilizando como profesor a Qwen3-14B: la recompensa compara las probabilidades logarítmicas por token del estudiante con las del profesor bajo un prompt matemático estándar.

El modelo se construye sobre la arquitectura transformer de Qwen3-4B, con 4.022.468.096 parámetros totales según los metadatos del Hub. Se entrena sobre el split matemático de OpenThoughts (30.000 ejemplos) durante 50 pasos con un coeficiente KL de 0,05. Su relevancia radica en que demuestra una técnica de destilación contrastiva con "profesores peores fiables", publicada en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027), que mejora la exploración del estudiante sin necesidad de un profesor más grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo | Destilacion contrastiva (Exploration, profesor Qwen3-14B) |
| Coeficiente KL (beta) | 0,05 |
| Pasos de entrenamiento | 50 |
| Dataset | yunjae-won/openthoughts_math_30k_opsd_split |
| Checkpoint reportado | step-50 (main) |
| Accuracy@12 media (step 50) | 33,13 % |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. El entrenamiento es un ajuste fino por destilación de conocimiento contrastiva: se pide a Qwen3-14B (profesor) que explore estrategias alternativas y la recompensa compara las probabilidades logarítmicas por token del estudiante (Qwen3-4B) con las del profesor bajo un prompt matemático estándar. La pérdida incluye un término KL con coeficiente beta = 0,05.

El ajuste se realiza durante 50 pasos sobre el split matemático de OpenThoughts (30.000 ejemplos, `yunjae-won/openthoughts_math_30k_opsd_split`). El artículo asociado ("Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers", ICLR 2027) propone usar profesores "peores pero fiables" para mejorar la exploración del estudiante. Se publican checkpoints cada 10 pasos (`step-10` a `step-50`), siendo `step-50` el que apunta `main` y el reportado en la Figura 4 y la Tabla 5 del artículo.

## Capacidades

- Generación de texto y razonamiento matemático (foco principal del ajuste).
- Exploración de estrategias alternativas de resolución de problemas matemáticos.
- Razonamiento multi-paso orientado a problemas de competición (AMC, AIME, HMMT).
- Capacidades conversacionales (etiqueta `conversational` en el Hub).
- Compatible con `text-generation-inference` y endpoints compatibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: la evaluación se realizó con thinking desactivado; no se documenta su comportamiento con thinking activado.
- Visión y audio: no disponibles (modelo de texto).

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está ajustado específicamente sobre datos matemáticos y evaluado en AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en dominios de olimpiadas matemáticas.
- Generación de múltiples candidatos de solución (best-of-N): la métrica Accuracy@12 indica que el modelo está pensado para muestrear varias completaciones por problema y seleccionar la mejor, útil en pipelines de verificación matemática.
- Investigación en destilación de conocimiento: sirve como referencia reproducible para estudiar técnicas de destilación contrastiva con profesores de mayor tamaño (Qwen3-14B) sobre estudiantes de 4B.
- Experimentación académica en razonamiento: al publicar checkpoints intermedios cada 10 pasos, permite analizar la evolución del rendimiento durante el ajuste.
- Base para ajustes posteriores en dominios matemáticos: al derivar de Qwen3-4B y estar especializado en matemáticas, puede servir como punto de partida para tareas de razonamiento cuantitativo.
- Evaluación comparativa de métodos de destilación: útil como línea base frente a otros métodos de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) para medir el efecto de la estrategia de exploración.
- Despliegue en entornos con recursos limitados: con 4.022 millones de parámetros es viable en GPU de consumo, aunque no se documentan requisitos específicos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 33,13 % (step-50) |

Condiciones de evaluación: thinking desactivado, 12 completaciones por problema, temperatura 1,0, top-p 1,0, sin corte top-k, límite de 16.384 tokens nuevos. No se han publicado resultados desglosados por benchmark ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.022 millones de parámetros, en fp16 serían aproximadamente 8 GB de pesos, y en cuantizaciones de 8 o 4 bits, aproximadamente 4 GB o 2-3 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente sí (modelo de 4B), aunque no se documenta.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles según las etiquetas del Hub. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Exploration-14B | 4.022 M | no disponible | Accuracy@12 media 33,13 % | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4.022 M | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14 B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar en el repositorio antes de usarlo en producción.
- Idiomas no documentados: no se especifica el soporte multilingüe del ajuste.
- Especialización matemática: el ajuste se centra en datos matemáticos (OpenThoughts math split), por lo que su rendimiento en otras tareas puede degradarse respecto al Qwen3-4B base.
- Entrenamiento muy corto (50 pasos): el ajuste es limitado y los checkpoints intermedios sugieren un proceso experimental más que un modelo final pulido.
- Evaluación con thinking desactivado: no se documenta el comportamiento con el modo thinking activado, que es una capacidad destacada de la familia Qwen3.
- Riesgo de alucinación: no se han publicado análisis específicos; como modelo de razonamiento matemático, puede generar pasos incorrectos plausibles.
- Sin datos de sesgos: no se documentan sesgos conocidos.
- Repositorio con 0 descargas y 0 likes: modelo reciente y poco validado por la comunidad.
- Tamaño del repo de 40,2 GB: incluye múltiples checkpoints, lo que puede complicar la descarga selectiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-14B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-14B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
