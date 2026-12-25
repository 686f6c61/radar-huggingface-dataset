# yunjae-won/CRISP-Qwen3-4B-Exploration-14B

## Resumen

CRISP-Qwen3-4B-Exploration-14B es un ajuste fino del modelo Qwen3-4B de Qwen (Alibaba) publicado por el usuario yunjae-won. Se entrena mediante destilacion contrastiva de conocimiento usando Qwen3-14B como profesor, aplicando el metodo "Exploration (14B)" descrito en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El objetivo es mejorar el razonamiento matematico de un modelo pequeno (4B parametros) aprovechando trayectorias de exploracion alternativas generadas por un profesor mas grande. El modelo se especializa en tareas de matematicas y razonamiento paso a paso, con 50 pasos de entrenamiento y un coeficiente KL de 0.05 para regularizar al estudiante hacia su politica inicial.

Es relevante porque demuestra que la destilacion contrastiva con profesores "peores pero fiables" puede aportar ganancias medibles a modelos de 4B parametros en benchmarks de matematicas competitiva (Accuracy@12 medio del 33,13% en el paso 50), ofreciendo una alternativa compacta frente a modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino de Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parametros. El entrenamiento aplica una perdida de destilacion contrastiva (Won et al., 2026) en la que Qwen3-14B actua como profesor y explora estrategias alternativas de resolucion; la recompensa compara las log-probabilidades por token del profesor con las que produce bajo el prompt matematico estandar. Se anade una penalizacion KL inversa para regularizar al estudiante hacia su politica inicial.

Los datos de entrenamiento proceden del split de matematicas de OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split, 30.000 ejemplos). El entrenamiento consta de 50 pasos con un coeficiente KL beta de 0.05. El checkpoint principal (`main`) apunta a `step-50`, y existen etiquetas cada 10 pasos desde `step-10` hasta `step-50`.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso.
- Resolucion de problemas de matematicas competitiva (AMC, AIME, HMMT).
- Destilacion de estrategias alternativas mediante el metodo Exploration (14B).
- Generacion conversacional (tag `conversational`).
- Compatible con text-generation-inference y endpoints.
- Soporte de modo thinking heredado de Qwen3 (desactivado durante la evaluacion reportada).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Resolucion de problemas de matematicas competitiva: el modelo esta disenado para generar soluciones paso a paso a problemas de tipo AMC, AIME y HMMT, donde el entrenamiento con exploracion contrastiva aporta trayectorias alternativas.
- Tutoria matematica interactiva: puede usarse en aplicaciones conversacionales para explicar soluciones paso a paso, aprovechando su naturaleza de generacion conversacional.
- Generacion sintetica de datos matematicos: al estar entrenado sobre OpenThoughts math, puede producir trazas de razonamiento etiquetadas para ampliar datasets de entrenamiento.
- Evaluacion comparativa de destilacion: sirve como referencia reproducible para investigar destilacion contrastiva con profesores de 14B sobre estudiantes de 4B.
- Despliegue compacto en entornos con recursos limitados: al tener ~4B parametros en safetensors, puede ejecutarse en una unica GPU de gama alta consumer.
- Investigacion en RLHF/DPO y distillacion: los checkpoints intermedios (step-10 a step-50) permiten estudiar la evolucion del aprendizaje durante el entrenamiento.
- Integracion en pipelines de evaluacion via text-generation-inference y endpoints compatibles.

## Benchmarks y rendimiento

Evaluacion del autor: thinking desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin corte top-k, maximo 16.384 tokens nuevos. Se promedia Accuracy@12 en AMC23, AIME24, AIME25, HMMT25 (febrero) y HMMT25 (noviembre).

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (step 50) | 33,13% |

No se han publicado resultados desglosados por benchmark ni comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~4,02 B parametros en fp16 serian ~8 GB, en fp32 ~16 GB, en 8-bit ~4 GB y en 4-bit ~2-3 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas en la model card. Por tamano, cabria razonablemente en GPUs consumer de gama alta (p. ej. RTX 4090), aunque no se confirma en la documentacion.
- Compatibilidad con consumer GPU: probable por el tamano de 4B, pero no confirmada.
- Opciones de despliegue: text-generation-inference y endpoints compatibles; la libreria es transformers. No se mencionan vLLM, llama.cpp u Ollama en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Exploration-14B | ~4,02 B | no disponible | Accuracy@12 medio 33,13% (step 50) | no disponible | Hugging Face (74 descargas) |
| Qwen3-4B (modelo base) | ~4,02 B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-14B (profesor) | ~14 B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos base o profesor en la informacion proporcionada para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio.
- Idiomas no documentados; hereda los de Qwen3-4B pero no se enumeran.
- Entrenado exclusivamente con un split de matematicas (OpenThoughts math 30k) y 50 pasos: puede degradar capacidades generales fuera del dominio matematico.
- La evaluacion se realizo con thinking desactivado; el comportamiento con modo thinking no se reporta.
- Riesgo de alucinacion en problemas fuera de distribucion; no se han documentado sesgos.
- La metrica reportada es Accuracy@12 (best-of-12), que sobreestima el rendimiento de una sola muestra.
- No se documentan cuantizaciones publicadas ni compatibilidad confirmada con motores distintos de transformers/TGI.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-14B
- Coleccion del autor: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Exploration-14B/tree/step-50
