# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5

## Resumen

`gsm8k-en-s01c_language_medium-llama32-3b-sft-r5` es un checkpoint de ajuste fino mediante LoRA publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de investigación sobre preference tuning nativo (serie `s01c_language_medium`) en el que se entrena con RFT-SFT (reinforcement fine-tuning seguido de supervisión fina) un adaptador LoRA sobre el conjunto de datos `sanggusti/gsm8k-en-rft`, derivado de GSM8K en inglés. El objetivo declarado es evaluar el efecto del ajuste en un idioma de recursos medios sobre el rendimiento en ese idioma y su transferencia a otros idiomas de Indonesia (javanés, minangkabau, sundanés).

El modelo se distribuye como repositorio de 6,5 GB con pesos en formato safetensors y licencia MIT. Aunque el autor lo etiqueta como adaptador LoRA sobre Llama-3.2-3B-Instruct, el tamaño del repositorio indica que incluye pesos completos o fusionados además del adaptador; no se detalla en la información disponible. Se trata de un artefacto de investigación con 139 descargas y 1 like en el momento de la consulta, no de un modelo listo para producción.

La relevancia actual es metodológica: sirve como punto de comparación dentro de una matriz de experimentos sobre fine-tuning en dominios matemáticos y lenguas de bajos recursos, con métricas de precisión y intervalos de confianza Wilson publicados para cinco idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (etiqueta `language: [en]`); se evalúa transferencia a javanés, minangkabau y sundanés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-en-rft (914 filas, revisión 5c8d0bac) |
| Semilla | 55 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal y RoPE, y se ajusta mediante LoRA con rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `k_proj`, `q_proj`, `gate_proj`, `o_proj`, `up_proj`, `down_proj` y `v_proj`, es decir, todas las proyecciones lineales del bloque de atención y del MLP. El entrenamiento usa 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0 y `max_grad_norm=1.0`. Se activa `train_on_inputs=True`.

El método declarado es RFT-SFT: primero se genera un conjunto de respuestas mediante reinforcement fine-tuning sobre GSM8K en inglés (dataset `sanggusti/gsm8k-en-rft`, 914 filas con cobertura 0,914) y después se aplica supervisión fina con LoRA sobre esas trayectorias. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las 914 filas. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens generados.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct.
- Razonamiento matemático de tipo GSM8K: problemas aritméticos de varios pasos con respuesta numérica final.
- Evaluación de transferencia multilingüe a javanés (jv), minangkabau (min) y sundanés (su) mediante anclaje en inglés.
- Formato conversacional (etiqueta `conversational`) y compatibilidad con `text-generation-inference` y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.
- No se documenta capacidad de código ni de matemáticas avanzadas más allá de GSM8K.

## Casos de uso

- Investigación sobre fine-tuning en lenguas de bajos recursos: el checkpoint sirve como punto de la matriz experimental para medir cómo un ajuste en inglés afecta al rendimiento en javanés, minangkabau y sundanés, con métricas y intervalos Wilson ya publicados.
- Reproducción de experimentos de RFT-SFT con LoRA: los hiperparámetros y la revisión exacta del dataset están fijados, lo que permite replicar el entrenamiento y comparar semillas (esta es la semilla 55).
- Evaluación de transferencia cross-lingual en tareas aritméticas: útil para estudiar el grado de olvido o arrastre de capacidades matemáticas al cambiar de idioma de evaluación.
- Línea base en estudios de preference tuning: al estar etiquetado como `preference-tuning` y `research`, puede usarse como referencia frente a otros métodos de ajuste en la misma serie.
- Docencia y análisis de adaptadores LoRA: el repositorio expone la configuración completa de LoRA (rango, alpha, módulos objetivo), lo que facilita su uso como ejemplo didáctico de ajuste eficiente en parámetros.
- Validación de pipelines de evaluación numérica: el scorer `numeric_match_locale` con temperatura 0 y 2048 tokens sirve para probar harness de evaluación de modelos matemáticos en varios idiomas.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos Wilson al 95 %, n = 1319 en todos los casos. La columna Base figura como no disponible (`?`) en la model card.

| Eval | Condición | Accuracy | IC 95 % | n |
|---|---|---|---|---|
| en | native, contrast base | 0,7612 | [0,737, 0,783] | 1319 |
| id | English anchor, contrast base | 0,5815 | [0,555, 0,608] | 1319 |
| jv | English anchor, contrast base | 0,2153 | [0,194, 0,238] | 1319 |
| min | English anchor, contrast base | 0,2441 | [0,222, 0,268] | 1319 |
| su | English anchor, contrast base | 0,2335 | [0,211, 0,257] | 1319 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 6,5 GB en safetensors; no se detalla si contiene pesos fusionados en fp16/bf16 o solo el adaptador, por lo que no se puede estimar con rigor la VRAM necesaria.
- GPU recomendadas: no disponible. Al derivar de Llama-3.2-3B-Instruct, cabría esperar ejecución en GPU consumer de gama media-alta (por ejemplo, RTX 3090/4090) en cuantización de 8 o 4 bits, pero esto no está confirmado por el autor.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference`) y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI con cuantización GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada (la propia model card indica "No base reference available"). Como referencia estructural, el modelo se apoya en `meta-llama/Llama-3.2-3B-Instruct` y se compara internamente con evaluaciones en inglés, indonesio, javanés, minangkabau y sundanés, pero no hay cifras de modelos alternativos en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (LoRA sobre Llama-3.2-3B-Instruct) | No disponible (base 3B) | No disponible | MIT | Hugging Face, 139 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B (según nombre del base) | No disponible en esta ficha | Licencia Llama 3.2 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "Research artifact; see the study reports for scope", sin garantías de robustez para producción.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste se centra en respuestas numéricas de GSM8K, por lo que la generalización fuera de ese dominio no está medida.
- Rendimiento multilingüe bajo: las precisiones en javanés (21,5 %), minangkabau (24,4 %) y sundanés (23,4 %) son muy inferiores al inglés (76,1 %), lo que limita su uso en esos idiomas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: el checkpoint se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama 3.2, cuyos términos deben respetarse para uso comercial.
- Idiomas soportados: solo inglés declarado explícitamente; el resto de idiomas se evalúan como transferencia, no como entrenamiento.
- Contexto y cuantizaciones no documentados: no se confirma la longitud de contexto efectiva tras el ajuste ni se ofrecen pesos cuantizados.
- El recuento de parámetros del hub no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r5
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
