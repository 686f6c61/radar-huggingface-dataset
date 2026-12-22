# yunjae-won/CRISP-Qwen3-4B-Negative-1.7B

## Resumen

CRISP-Qwen3-4B-Negative-1.7B es un ajuste fino (fine-tune) del modelo Qwen3-4B desarrollado por el autor yunjae-won, publicado como parte del trabajo de investigacion "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027). El modelo se entrena mediante destilacion contrastiva de conocimiento (knowledge distillation) para mejorar el razonamiento matematico del estudiante Qwen3-4B, utilizando como politicas de recompensa un Qwen3-14B (numerador) y un Qwen3-1.7B con prompt negativamente dirigido (denominador) que genera soluciones incorrectas de forma deliberada.

El objetivo es que el estudiante Qwen3-4B aprenda a distinguir trayectorias correctas de trayectorias erroneas fiables, mejorando su precision en problemas de competicion matematica. Se entrena sobre un split de 30.000 ejemplos de OpenThoughts math, con 50 pasos de entrenamiento y un coeficiente KL de 1. El checkpoint reportado (step-50) alcanza un 33,64 % de Accuracy@12 de media en AMC23, AIME24, AIME25, HMMT25 (febrero) y HMMT25 (noviembre).

Es relevante porque propone una metodologia de destilacion contrastiva que usa "profesores peores pero fiables" (un modelo pequeno negativamente dirigido) como referencia negativa, en lugar de depender solo de un profesor fuerte, y publica checkpoints intermedios cada 10 pasos para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B; no se especifica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Modelo base | Qwen/Qwen3-4B |
| Metodo | Destilacion contrastiva (Negative 1.7B) |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Pasos de entrenamiento | 50 |
| Coeficiente KL (beta) | 1 |
| Checkpoint reportado | step-50 (main) |
| Accuracy@12 media (step 50) | 33,64 % |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de ~4,02 B de parametros. El entrenamiento aplica destilacion contrastiva con recompensas (CRISP: Contrastive Rewards from Instruction-Steered Policies). La recompensa compara las salidas de un Qwen3-14B con el prompt matematico estandar (numerador) frente a las de un Qwen3-1.7B con un prompt negativamente dirigido que pide una solucion incorrecta sin reconocer el error (denominador). De este modo, el estudiante Qwen3-4B recibe senal para acercarse a trayectorias correctas y alejarse de trayectorias erroneas plausibles.

El entrenamiento se realiza sobre el split `openthoughts_math_30k_opsd_split` (30.000 ejemplos de matematicas), con 50 pasos y coeficiente KL beta = 1. Se publican etiquetas de checkpoint cada 10 pasos (step-10 a step-50), y `main` apunta a step-50. La evaluacion se hace con el modo de razonamiento (thinking) desactivado, muestreando 12 completions por problema con temperatura 1,0, top-p 1,0, sin top-k y con un limite de 16.384 tokens nuevos.

## Capacidades

- Generacion de texto y razonamiento matematico en problemas de competicion (AMC, AIME, HMMT).
- Destilacion de conocimiento contrastiva como tecnica de entrenamiento (no una capacidad de inferencia en si).
- Generacion conversacional (tag `conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas de matematica de competicion: el modelo esta ajustado especificamente para AMC23, AIME24/25 y HMMT, por lo que es adecuado para tareas de razonamiento matematico de nivel avanzado con evaluacion por Accuracy@12.
- Investigacion en destilacion contrastiva: sirve como caso de estudio reproducible (checkpoints cada 10 pasos, hiperparametros y dataset publicados) para experimentar con profesores negativos y recompensas contrastivas.
- Generacion de soluciones paso a paso con modo thinking desactivado: util en pipelines donde se requiere texto directo sin etiquetas think y con limite de 16.384 tokens nuevos.
- Evaluacion comparativa de tecnicas de distillation: al compartir base Qwen3-4B con otros metodos de la coleccion CRISP, permite comparar variantes de recompensa bajo el mismo protocolo.
- Fine-tuning posterior como punto de partida: al ser un checkpoint de 4 B en safetensors, puede servir de inicializacion para ajustes especificos en dominios matematicos.
- Despliegue en entornos con recursos moderados: 4 B de parametros permiten inferencia en GPUs de consumo con cuantizacion, aunque no se publican cuantizaciones oficiales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 33,64 % (step 50) |
| Protocolo | Thinking desactivado, 12 completions, temperatura 1,0, top-p 1,0, sin top-k, 16.384 tokens nuevos |

No se han publicado resultados de benchmarks desglosados por tarea ni comparativas numericas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con ~4,02 B de parametros, la inferencia en FP16/BF16 requiere aproximadamente 8-9 GB de VRAM mas overhead de KV cache, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3090/4090 en BF16 y en GPUs con menos VRAM si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (segun tags del Hub). No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1.7B | ~4,02 B | No disponible | 33,64 % Accuracy@12 media | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B (base) | ~4 B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros metodos CRISP (coleccion) | Base Qwen3-4B | No disponible | No disponible | No disponible | Coleccion CRISP en Hugging Face |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar la licencia del modelo base Qwen3-4B antes de produccion.
- Idiomas no documentados: el ajuste esta orientado a matematicas en ingles (dataset OpenThoughts), por lo que el rendimiento multilingue no esta garantizado.
- Riesgo de alucinacion en razonamiento matematico: aunque se optimiza para precision, no se reportan tasas de error por tipo de problema.
- Evaluacion limitada: solo se reporta Accuracy@12 agregada; no hay desglose por benchmark ni comparacion con el base Qwen3-4B.
- Modo thinking desactivado en la evaluacion: el rendimiento con thinking activado no esta documentado.
- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- El checkpoint `main` apunta a step-50; los checkpoints intermedios pueden tener rendimiento inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1.7B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1.7B/tree/step-50
- Paper: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
