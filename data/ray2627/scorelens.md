# Ray2627/ScoreLens

## Resumen

ScoreLens es un modelo de visión por computador disenado para puntuar imágenes en una escala de 1 a 10 según distintos criterios de calidad y estética. Lo desarrollan Haotian Lei, RuiZhe Jiang, Kaixuan Wang y Yang Weng, y se publica junto al paper arXiv 2612.18041. Su propuesta central es unificar varias tareas de scoring de imagen (estética, calidad técnica, atractivo facial y complejidad visual) en un único modelo con un encoder visual compartido y una cabeza de puntuación común, seleccionando el criterio mediante un prompt de dominio aprendido.

El repositorio incluye tres checkpoints. ScoreLens y ScoreLens-9D tienen 357,6 M de parámetros y se basan en el encoder visual de Qwen3-VL-2B-Instruct adaptado con LoRA; cubren seis y nueve dominios respectivamente. ScoreLens-Edge es una versión destilada de 11,43 M de parámetros derivada de MobileCLIP2-S0, orientada a inferencia ligera y restringida a investigación no comercial.

La relevancia del modelo está en sustituir múltiples evaluadores especializados por uno solo que cambia de criterio con un argumento de dominio, lo que simplifica pipelines de curaduría de imágenes, filtrado de datasets y control de calidad en generación visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder visual (Qwen3-VL-2B-Instruct adaptado con LoRA en ScoreLens y ScoreLens-9D; MobileCLIP2-S0 en ScoreLens-Edge) con prompts de dominio aprendidos y cabeza de scoring compartida |
| Parametros totales | 357,6 M (ScoreLens y ScoreLens-9D); 11,43 M (ScoreLens-Edge) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | ScoreLens y ScoreLens-9D: Apache 2.0; ScoreLens-Edge: Apple AMLR (solo investigación no comercial) |
| Formato de pesos | safetensors |
| Tamano del repo | 1,6 GB |
| Salida | Puntuacion escalar de 1 a 10 por imagen y dominio |
| Dominios | `ava`, `tad66k`, `flickr` (estetica); `koniq`, `spaq`, `kadid` (calidad); `scut`, `mebeauty` (atractivo facial, solo 9D); `ic9600` (complejidad, solo 9D) |

## Arquitectura y entrenamiento

ScoreLens parte de un encoder visual preentrenado al que se aplica LoRA para adaptarlo, y anade un conjunto de prompts de dominio aprendidos que condicionan la representación antes de una cabeza de puntuación compartida. De este modo, todas las tareas comparten pesos del encoder y de la cabeza, y el dominio se selecciona en tiempo de inferencia mediante un argumento (`domain="ava"`, `domain="koniq"`, etc.). Los checkpoints principales se entrenaron con semilla 42.

ScoreLens-Edge aplica destilación desde ScoreLens sobre el encoder MobileCLIP2-S0, anadiendo prompts de dominio y la misma cabeza de scoring, lo que reduce el modelo a 11,43 M de parámetros manteniendo los seis dominios base. La model card no detalla el número de imágenes de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o ajuste por preferencias; esa información no está disponible en la documentación proporcionada.

## Capacidades

- Puntuación estética de imágenes en escala 1 a 10 (dominios `ava`, `tad66k`, `flickr`).
- Evaluación de calidad técnica percibida (dominios `koniq`, `spaq`, `kadid`).
- Evaluación de atractivo facial (dominios `scut`, `mebeauty`, solo en ScoreLens-9D).
- Estimación de complejidad visual (dominio `ic9600`, solo en ScoreLens-9D).
- Cambio de criterio de scoring sobre la misma imagen sin recargar el modelo, mediante el argumento de dominio.
- Inferencia offline con el código del repositorio y el checkpoint seleccionado.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de scoring visual.

## Casos de uso

- Curaduría de datasets de imágenes: puntuar lotes con el dominio de calidad técnica (`koniq`, `spaq`) para descartar imágenes borrosas, con ruido o mal expuestas antes de entrenar modelos generativos.
- Filtrado de salidas de modelos de difusión: aplicar el dominio estético (`ava`) para seleccionar las mejores generaciones de un lote y ordenar candidatos por atractivo visual.
- Moderación y control de calidad en plataformas de contenido: evaluar automáticamente la calidad técnica de imágenes subidas por usuarios y priorizar revisiones manuales en las de puntuación baja.
- Investigación en percepción estética: comparar puntuaciones entre dominios (`ava` frente a `flickr`) sobre el mismo conjunto para estudiar discrepancias entre criterios de evaluación.
- Evaluación de retratos en aplicaciones de fotografía: usar los dominios `scut` y `mebeauty` de ScoreLens-9D para ordenar retratos por atractivo percibido, con la cautela de los sesgos del dataset.
- Medición de complejidad visual para tareas de accesibilidad o diseño: emplear el dominio `ic9600` de ScoreLens-9D para estimar la carga visual de una imagen.
- Despliegue en dispositivos con recursos limitados: usar ScoreLens-Edge (11,43 M de parámetros) para scoring en tiempo real en entornos de investigación con poca capacidad de cómputo.

## Benchmarks y rendimiento

Resultados reportados en la model card como PLCC / SRCC (correlación de Pearson y Spearman) por checkpoint:

| Dataset | Dominio | ScoreLens | ScoreLens-9D | ScoreLens-Edge |
|---|---|---:|---:|---:|
| TAD66K | `tad66k` | 0,5579 / 0,5253 | 0,5536 / 0,5206 | 0,5389 / 0,5097 |
| AVA | `ava` | 0,8430 / 0,8448 | 0,8425 / 0,8437 | 0,7969 / 0,7974 |
| Flickr-AES | `flickr` | 0,8402 / 0,8184 | 0,8420 / 0,8204 | 0,8244 / 0,7983 |
| KonIQ-10k | `koniq` | 0,9645 / 0,9558 | 0,9657 / 0,9573 | 0,9491 / 0,9357 |
| SPAQ | `spaq` | 0,9397 / 0,9364 | 0,9387 / 0,9356 | 0,9347 / 0,9310 |
| KADID-10k | `kadid` | 0,9533 / 0,9491 | 0,9534 / 0,9499 | 0,9176 / 0,9158 |
| SCUT-FBP5500 | `scut` | — | 0,9536 / 0,9467 | — |
| MEBeauty | `mebeauty` | — | 0,8569 / 0,8536 | — |
| IC9600 | `ic9600` | — | 0,9583 / 0,9557 | — |
| Media seis dominios | | 0,8498 / 0,8383 | 0,8493 / 0,8379 | 0,8269 / 0,8147 |
| Media nueve dominios | | — | 0,8738 / 0,8648 | — |

No se han publicado en la información disponible comparaciones directas con otros modelos de scoring de imagen.

## Requisitos de hardware

- ScoreLens y ScoreLens-9D (357,6 M de parámetros): inferencia viable en GPU consumer con 4-6 GB de VRAM; también en CPU para lotes pequeños.
- ScoreLens-Edge (11,43 M de parámetros): ejecutable en CPU y en dispositivos de borde sin GPU dedicada.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para los checkpoints grandes (RTX 3060, RTX 4060, RTX 4090, A100, H100); para Edge basta CPU.
- Despliegue: el repositorio oficial usa Python 3.11 con el paquete `scorelens` y `predict.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Licencia | Disponibilidad |
|---|---:|---|---|---|
| ScoreLens | 357,6 M | 6 dominios de scoring | Apache 2.0 | Hugging Face |
| ScoreLens-9D | 357,6 M | 9 dominios de scoring | Apache 2.0 | Hugging Face |
| ScoreLens-Edge | 11,43 M | 6 dominios de scoring | Apple AMLR (no comercial) | Hugging Face |
| Qwen3-VL-2B-Instruct | 2 B aprox. | Vision-lenguaje general | no disponible en esta ficha | Hugging Face |
| MobileCLIP2-S0 | no disponible | Vision-lenguaje (retrieval, clasificación) | Apple AMLR | Hugging Face |

La comparación con otros evaluadores específicos de estética o calidad de imagen (por ejemplo, modelos entrenados sobre AVA o KonIQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones de atractivo facial reflejan las preferencias de los anotadores del dataset y pueden reproducir sus sesgos.
- Las puntuaciones solo son comparables dentro de un mismo dominio; no deben mezclarse entre criterios.
- Riesgo de generalización limitada: los dominios están ligados a los datasets de entrenamiento (AVA, KonIQ, SPAQ, etc.) y pueden no representar bien imágenes fuera de su distribución.
- ScoreLens-Edge está restringido a investigación no comercial bajo la licencia Apple AMLR; su uso en producción comercial no está permitido.
- El modelo no genera texto ni razona; no sirve para tareas de visión-lenguaje general.
- La model card no documenta sesgos demográficos, culturales ni de composición de imagen más allá del aviso sobre atractivo facial.
- No se especifican requisitos de idioma porque el modelo no procesa texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/Ray2627/ScoreLens
- Paper: https://arxiv.org/abs/2612.18041
- GitHub: https://github.com/Ray2627/ScoreLens
- Guía de preparación de datos: https://github.com/Ray2627/ScoreLens/blob/main/data/README.md
- Licencia ScoreLens y ScoreLens-9D: https://huggingface.co/Ray2627/ScoreLens/blob/main/LICENSE
- Licencia ScoreLens-Edge: https://huggingface.co/Ray2627/ScoreLens/blob/main/ScoreLens-Edge/LICENSE
- Modelo base del encoder (ScoreLens y 9D): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo base del encoder (Edge): https://huggingface.co/apple/MobileCLIP2-S0
