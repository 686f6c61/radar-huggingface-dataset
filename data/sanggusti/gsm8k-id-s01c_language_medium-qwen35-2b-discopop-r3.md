# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r3` es un checkpoint de ajuste fino por preferencias (preference tuning) derivado de `Qwen/Qwen3.5-2B` mediante LoRA, desarrollado por el usuario `sanggusti` como parte de un estudio sobre ajuste fino nativo de preferencias. El objetivo es mejorar el rendimiento en tareas de razonamiento matemático en indonesio (`id`) utilizando el dataset `sanggusti/gsm8k-id-rft-pairs`, un conjunto de 388 pares de preferencia construidos a partir de GSM8K traducido al indonesio.

El método empleado es DiscOpop, una variante de DPO que combina la pérdida de preferencia con una pérdida de SFT sobre la respuesta elegida (`loss_types = ['discopop', 'sft']`, pesos `[1.0, 1.0]`). El entrenamiento se realizó con LoRA (`r=16`, `alpha=32`, `dropout=0.05`) sobre todos los módulos lineales, durante 3 épocas, con una longitud máxima de 3072 tokens y una tasa de aprendizaje de 5e-6.

Es relevante porque documenta un experimento reproducible de ajuste fino en un idioma de bajos recursos con evaluación controlada frente al modelo base, incluyendo una comprobación de regresión en inglés. La ganancia observada en indonesio es modesta (+0.53 puntos de exactitud) y la pérdida en inglés es de -0.15 puntos, lo que sitúa el checkpoint como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, según el tag `qwen3_5_text` del modelo base) |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el adaptador LoRA se publica como safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (longitud máxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el modelo base soporta multilingüe según Qwen, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de unos 2 mil millones de parámetros con arquitectura transformer y módulos de proyección lineal que incluyen `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` (típicos de capas de atención lineal o híbrida en modelos Qwen recientes), además de las proyecciones estándar `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El ajuste se aplica mediante LoRA con rango 16, alpha 32 y dropout 0.05 sobre todos esos módulos lineales.

El entrenamiento usó el dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`, 388 filas, cobertura 0.388) con el método DiscOpop, que suma una pérdida DPO (beta 0.1, tau 0.05) y una pérdida SFT sobre la respuesta elegida con pesos iguales. Hiperparámetros clave: batch size efectivo 4 (per_device 1 × grad accumulation 4), 3 épocas, learning rate 5e-6 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, max grad norm 1.0, max length 3072, truncation `keep_end`, `train_on_inputs=True` y semilla 33.

## Capacidades

- Generación de texto y razonamiento matemático en indonesio, orientado a problemas de tipo GSM8K (aritmética de varios pasos).
- Ajuste fino por preferencias con DiscOpop (DPO + SFT sobre la respuesta elegida), lo que favorece respuestas más alineadas con el par preferido del dataset.
- Capacidades heredadas del modelo base Qwen3.5-2B (generación conversacional, instrucciones, código y matemáticas en varios idiomas), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el entrenamiento se centra en indonesio; se evalúa regresión en inglés.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de métodos de preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, configuración `s01c_language_medium`) frente al modelo base y a otras variantes del estudio.
- Investigación sobre alineación con DPO y variantes (DiscOpop): permite analizar el efecto de combinar pérdida de preferencia y pérdida SFT sobre la respuesta elegida en un modelo de 2B.
- Razonamiento matemático en indonesio para prototipos educativos: el modelo puede resolver problemas aritméticos de varios pasos en indonesio con una exactitud del 66,72 % en GSM8K-id, adecuado para demos y validación de pipelines, no para producción crítica.
- Generación de pares de preferencia sintéticos: al estar ajustado con datos RFT, puede usarse para generar respuestas candidatas que alimenten nuevos ciclos de anotación o filtrado en indonesio.
- Estudio de regresión multilingüe: la evaluación en inglés (78,92 % frente a 79,08 % del base) permite medir el coste de especializar un modelo en un idioma concreto.
- Base para experimentos de cuantización y despliegue ligero: al ser un modelo de 2B con adaptador LoRA, es un candidato manejable para probar cuantizaciones y comparar latencia en GPUs de consumo.
- Fine-tuning posterior en dominios específicos en indonesio: el checkpoint puede servir como inicialización para tareas como atención al cliente o extracción de información en ese idioma.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7892 [0.766, 0.810] | 1319 | 0.7908 | -0.15 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint DiscOpop nativo | 0.6672 [0.641, 0.692] | 1319 | 0.6619 | +0.53 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 2B parámetros y el repositorio ocupa 3,9 GB, pero no se detalla el tamaño de los pesos ni el formato de cuantización.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (2B), cabría esperar ejecución en GPUs de consumo como RTX 3060/4060/4090, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo?: no disponible explícitamente; el tamaño del repo (3,9 GB) sugiere que sí en GPUs con al menos 6-8 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: la model card indica `library_name: transformers` y el tag `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `Qwen/Qwen3.5-2B` actúa como línea base en las evaluaciones (66,19 % en GSM8K-id y 79,08 % en GSM8K-en), y este checkpoint se compara directamente contra él. No se han encontrado comparativas con otros modelos de 2B o con otros checkpoints de preference tuning en indonesio.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está pensado para producción sin validación adicional.
- Ganancia modesta: la mejora en indonesio es de +0.53 puntos de exactitud, dentro o cerca del margen de los intervalos de confianza Wilson (0.641-0.692 frente a 0.6619 del base), por lo que la significancia estadística no está garantizada.
- Regresión en inglés: se observa una caída de -0.15 puntos en GSM8K-en, lo que sugiere un ligero coste de especialización en indonesio.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al ser un ajuste sobre un dataset pequeño (388 filas), el riesgo de sobreajuste a ese conjunto es relevante.
- Cobertura del dataset: la cobertura del dataset de entrenamiento es 0.388, lo que indica que solo se usó una fracción del conjunto original.
- Licencia MIT: permite uso comercial, pero al derivar de Qwen3.5-2B conviene verificar la licencia del modelo base (no detallada en la información proporcionada).
- Idiomas: el entrenamiento se limita a indonesio; el soporte multilingüe depende del modelo base y no está evaluado más allá de inglés e indonesio.
- Sin datos de cuantización ni de despliegue: no hay información sobre formatos GGUF, cuantizaciones ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
