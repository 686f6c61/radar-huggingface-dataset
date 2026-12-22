# yunjae-won/CRISP-Qwen3-4B-No-Steering-8B

## Resumen

CRISP-Qwen3-4B-No-Steering-8B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba Qwen, publicado por el usuario yunjae-won. El modelo se ha entrenado mediante destilación contrastiva de conocimiento usando como profesores a Qwen3-14B y Qwen3-8B, aplicando una recompensa definida como la diferencia de log-probabilidades por token entre ambos profesores sobre el mismo prompt matemático estándar. La variante "No Steering (8B)" se corresponde con el método descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

El objetivo es mejorar el razonamiento matemático de un modelo pequeño (4B parámetros) sin necesidad de un profesor de recompensas superior, explotando la diferencia entre dos políticas de distinta calidad. El entrenamiento se realizó sobre el split matemático de OpenThoughts (30k ejemplos) durante 50 pasos con coeficiente KL β=1. El checkpoint publicado (step-50) alcanza un Accuracy@12 medio del 25,88% promediando AMC23, AIME24, AIME25 y dos ediciones de HMMT25, evaluando sin modo thinking y con 12 muestras por problema.

Aunque el modelo es pequeño (4.022 millones de parámetros según metadatos del Hub), su relevancia radica en que valida empíricamente una técnica de destilación contrastiva que puede aplicarse a modelos de consumo. La ficha se basa únicamente en la información disponible en el Hub y en la model card; no hay datos adicionales de benchmarks, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, base Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-4B, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. El ajuste se realizó mediante destilación contrastiva: la recompensa es la diferencia de log-probabilidades por token entre dos políticas profesoras (Qwen3-14B como numerador y Qwen3-8B como denominador), ambas evaluadas con el prompt matemático estándar. Este esquema se corresponde con el método "No Steering (8B)" del artículo arXiv:2612.15491, que propone usar profesores peores (o de calidad intermedia) como señal contrastiva en lugar de depender exclusivamente de un profesor fuerte.

Los datos de entrenamiento son el split matemático de OpenThoughts, publicado como `yunjae-won/openthoughts_math_30k_opsd_split` (30.000 ejemplos). El entrenamiento duró 50 pasos con coeficiente de regularización KL β=1. Se publican checkpoints etiquetados cada 10 pasos (`step-10` a `step-50`), y la rama `main` apunta a `step-50`. No se especifican detalles sobre RLHF, DPO ni composición detallada del dataset más allá del split matemático.

## Capacidades

- Generación de texto y razonamiento matemático en el dominio de competición (AMC, AIME, HMMT), según la evaluación reportada.
- Destilación de conocimiento matemático desde profesores de mayor tamaño (Qwen3-14B y Qwen3-8B).
- Modo conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints de text-generation-inference (tag `endpoints_compatible`).
- Capacidad de modo thinking heredada de Qwen3-4B (la evaluación reportada se hizo con thinking desactivado).
- Soporte de tool calling y agentes: no disponible en la información proporcionada (aunque Qwen3-4B base lo soporta, no se confirma en este finetune).
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Evaluación de técnicas de destilación contrastiva: el modelo sirve como referencia reproducible para investigadores que quieran validar el método del artículo arXiv:2612.15491 sobre un modelo pequeño y un dataset público (OpenThoughts math split).
- Razonamiento matemático en entornos con recursos limitados: con 4B parámetros, puede desplegarse en GPUs de consumo para resolver problemas de tipo competición (AMC, AIME, HMMT) con muestreo múltiple (Accuracy@12), útil en pipelines de verificación de soluciones.
- Generación de soluciones paso a paso para datasets educativos: el modelo produce cadenas de razonamiento matemático (con o sin modo thinking) que pueden filtrarse y usarse como datos sintéticos de entrenamiento.
- Componente de un sistema de ensemble matemático: al ser pequeño y rápido, puede combinarse con otros modelos para votar respuestas en problemas de competición, aprovechando el muestreo a temperatura 1.0 y top-p 1.0.
- Base para experimentos de alineación y control de estilo: al ser un finetune "No Steering", permite comparar frente a variantes "Steering" del mismo autor para estudiar el efecto del control de instrucciones en la destilación.
- Prototipado en investigación académica: el checkpoint `step-50` y los intermedios (`step-10` a `step-40`) permiten analizar la evolución de la precisión matemática durante el entrenamiento, útil para estudios de dinámica de destilación.
- Despliegue en TGI o endpoints compatibles: el tag `endpoints_compatible` facilita integrarlo en infraestructuras de inferencia estándar para pruebas de concepto.

## Benchmarks y rendimiento

La model card reporta un único dato agregado:

| Metrica | Valor |
|---|---|
| Accuracy@12 medio (step-50) | 25,88% |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November |
| Configuracion de evaluacion | Thinking desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin top-k, max 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB para pesos (4B × 2 bytes) más overhead de KV cache; en la práctica, entre 9 y 12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: ~4-5 GB; en 4 bits: ~2,5-3,5 GB (estimaciones basadas en el tamaño, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16; en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) mediante cuantización 8/4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `endpoints_compatible`), vLLM y llama.cpp/Ollama son compatibles con la arquitectura Qwen3 pero no están confirmados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Steering-8B | 4B | no disponible | Accuracy@12 25,88% (5 benchmarks) | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4B | no disponible | no disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |
| Qwen3-8B | 8B | no disponible | no disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |
| Qwen3-14B | 14B | no disponible | no disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face (Qwen) |

Los tres modelos Qwen3 se incluyen como referencia porque son los profesores y la base del finetune, pero no se dispone de sus métricas en la información proporcionada para comparar directamente. No se han identificado otros finetunes comparables en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia de Qwen3-4B (Apache 2.0 según el modelo base) y contactar con el autor.
- Idiomas no declarados: se desconoce si el finetune conserva el multilingüismo de Qwen3-4B o si se ha degradado hacia el inglés por el dataset matemático.
- Riesgo de alucinación en matemáticas: el Accuracy@12 del 25,88% implica que la mayoría de las respuestas en problemas de competición son incorrectas; no debe usarse como oráculo sin verificación.
- Evaluación limitada: solo se reporta un agregado de 5 benchmarks; no hay datos de MMLU, HumanEval, GSM8K ni de rendimiento en otros dominios.
- Modo thinking: la evaluación se hizo con thinking desactivado; el comportamiento con thinking activado no está documentado.
- Entrenamiento corto (50 pasos): el modelo puede estar infraajustado o sobreajustado al split matemático de OpenThoughts; no se reportan curvas de validación más allá del checkpoint step-50.
- Tamaño del repo (40,2 GB) muy superior a los pesos (4B en bf16 ≈ 8 GB): sugiere múltiples checkpoints almacenados; hay que seleccionar la rama correcta al descargar.
- Sin datos de sesgos: no se ha publicado análisis de sesgos ni de seguridad.
- Compatibilidad de cuantizaciones: no confirmada; el tag no incluye GGUF ni AWQ, por lo que las cuantizaciones estándar de Qwen3 pueden requerir conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-8B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-8B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2612.15491
