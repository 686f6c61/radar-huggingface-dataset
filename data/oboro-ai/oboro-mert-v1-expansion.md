# oboro-ai/Oboro-MERT-V1-Expansion

## Resumen

Oboro MERT SBS v1.0.0 es un adaptador de extracción de características de audio construido sobre el codificador MERT-v1-95M (m-a-p/MERT-v1-95M), desarrollado por oboro-ai. Su propósito es convertir una grabación musical en un vector de 768 dimensiones orientado a búsqueda por similitud, pero con una particularidad: en lugar de un único embedding genérico, ofrece 13 modos de búsqueda especializados (ritmo de batería, timbre de batería, género, instrumentación, patrones de bombo, melodía, energía, valencia, tempo percibido, voces y similitud global, entre otros). El modelo resuelve el problema de la búsqueda "query-by-example" musical cuando el usuario quiere recuperar pistas por un rasgo concreto (por ejemplo, el mismo patrón rítmico de batería) y no por una noción difusa de parecido global.

La relevancia actual reside en que permite cachear una sola vez las características del catálogo y cambiar de criterio de búsqueda sin volver a ejecutar el codificador, lo que abarata operativamente un motor de búsqueda musical. Se distribuye como GGUF en F32 (versión completa de 377,75 MB y adaptador de 247,17 kB), con arquitectura identificada como `oboro_mert_expansion`, y no es compatible con llama.cpp ni Ollama. La licencia es propia del autor (`oboro-mert-component-licenses`), no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sobre codificador MERT-v1-95M (transformer de audio); identificador `oboro_mert_expansion` |
| Parámetros totales | 94,43 millones de valores F32 en el GGUF completo (incluye el codificador congelado); el adaptador solo almacena unos 60 mil valores |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F32 (GGUF); no se documentan otras precisiones |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | `oboro-mert-component-licenses` (licencia propia, categoría "other") |
| Formato de pesos | GGUF (F32) y PyTorch; archivo `oboro_mert.py` para ejecución |
| Dimensión del embedding | 768 |
| Tamaño del repositorio | 0,8 GB |
| Pipeline | feature-extraction |
| Modelo base | m-a-p/MERT-v1-95M (relación: adapter) |
| Dataset de entrenamiento | oboro-ai/SBS-Music-Training |

## Arquitectura y entrenamiento

El modelo parte del codificador MERT-v1-95M, un transformer de audio preentrenado para representaciones musicales, y le añade un mecanismo de ajuste por capas y por característica. La línea base interna de Oboro aprendía un único coeficiente por capa de MERT; la versión v1.0.0 añade un ajuste independiente para cada característica dentro de cada capa, lo que da lugar a 12 modos especializados más un modo `global` entrenado con los 12 criterios a igual peso y un modo `overall` entrenado con juicios de oyentes sobre qué dos grabaciones de un trío suenan más parecidas. Cada modo proyecta las mismas características de audio a un vector de 768 dimensiones, de modo que las características se pueden cachear una vez y reutilizar entre modos.

El entrenamiento se apoya en el dataset oboro-ai/SBS-Music-Training y en técnicas de metric learning con triplet ranking (etiquetas del modelo: `metric-learning`, `triplet-ranking`). No se documentan en la información disponible el número de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO, algo esperable en un modelo de embeddings de audio. El GGUF completo incluye el codificador MERT-v1-95M congelado, los ajustes de preprocesado de audio y los 13 modos en un único archivo.

## Capacidades

- Extracción de embeddings de audio musical de 768 dimensiones para búsqueda por similitud (query-by-example).
- 13 modos de búsqueda: `global`, `overall`, `drum_rhythm`, `drum_timbre`, `genre`, `instrument`, `kick_pattern`, `kick_timbre`, `melody`, `mood_arousal`, `mood_valence`, `perceived_tempo` y `vocals`.
- Recuperación de audio a audio (audio-to-audio retrieval) y búsqueda musical por ejemplo.
- Discriminación de rasgos concretos: patrón rítmico de batería, timbre de kit de batería, patrón de bombo, timbre de bombo, melodía, tempo percibido, presencia y carácter de voces, instrumentación, género, energía (arousal) y valencia (mood).
- Reutilización de características: las características se calculan una vez y se cambian de modo sin volver a ejecutar MERT.
- No es un modelo generativo: no produce texto ni audio, solo representaciones vectoriales.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a su naturaleza).

## Casos de uso

- Motor de búsqueda musical por ejemplo: el usuario sube un fragmento y el sistema recupera pistas del catálogo comparando embeddings en el modo adecuado; para "misma melodía" se usa `melody` y para "mismo tempo percibido" se usa `perceived_tempo`, con la ventaja de que las características del catálogo se cachean una sola vez.
- Búsqueda por groove de batería: en una biblioteca de samples o loops, `drum_rhythm` permite encontrar el mismo patrón rítmico tocado con otra batería, y `drum_timbre` permite encontrar el mismo kit en un contexto musical distinto.
- Recomendación musical por estado de ánimo: usando `mood_arousal` y `mood_valence` se pueden construir listas por energía y valencia sin depender de metadatos editoriales.
- Organización y deduplicación de catálogos: agrupar versiones, remixes o regrabaciones de un mismo tema comparando en `melody` o `overall`, y detectar duplicados en archivos de una discográfica o plataforma.
- Etiquetado automático asistido: usar `genre`, `instrument` y `vocals` como señales de similitud para validar o priorizar etiquetas existentes en un pipeline de catalogación.
- Búsqueda de samples para producción: un productor busca un bombo concreto por `kick_timbre` o un patrón por `kick_pattern` dentro de una librería propia, reduciendo el tiempo de selección manual.
- Análisis de similitud en investigación musicológica: comparar grabaciones por rasgos aislados (tempo percibido, melodía, timbre) para estudiar versiones y variaciones con una métrica reproducible.

## Benchmarks y rendimiento

Los datos publicados son de precisión de validación (selección de modelo) frente a una línea base interna de Oboro, sobre 3.652 comparaciones. El autor advierte de que son resultados de selección de modelo y que falta una prueba independiente de v1.0.0.

| Selección de modo | Línea base | v1.0.0 | Cambio (pp) |
|---|---:|---:|---:|
| Modo correspondiente a cada criterio | 59,02% | 78,70% | +19,69 |
| Modo `global` para todos los criterios | 50,42% | 62,52% | +12,10 |

| Criterio de búsqueda | Modo | Línea base | v1.0.0 | Precisión | Cambio (pp) |
|---|---|---:|---:|---:|---:|
| Ritmo de batería | `drum_rhythm` | 109/180 | 172/180 | 95,56% | +35,00 |
| Timbre de kit de batería | `drum_timbre` | 90/180 | 167/180 | 92,78% | +42,78 |
| Género | `genre` | 342/899 | 581/899 | 64,63% | +26,59 |
| Instrumentación | `instrument` | 522/845 | 598/845 | 70,77% | +8,99 |
| Patrón de bombo | `kick_pattern` | 23/66 | 44/66 | 66,67% | +31,82 |
| Timbre de bombo | `kick_timbre` | 113/128 | 127/128 | 99,22% | +10,94 |
| Melodía | `melody` | 139/410 | 261/410 | 63,66% | +29,76 |
| Energía (arousal) | `mood_arousal` | 27/42 | 30/42 | 71,43% | +7,14 |
| Estado de ánimo (valencia) | `mood_valence` | 10/13 | 11/13 | 84,62% | +7,69 |
| Similitud global | `overall` | 23/24 | 21/24 | 87,50% | -8,33 |
| Tempo percibido | `perceived_tempo` | 236/448 | 367/448 | 81,92% | +29,24 |
| Voces | `vocals` | 213/417 | 274/417 | 65,71% | +14,63 |

La precisión subió en 11 de 12 criterios; `overall` bajó de 23 a 21 aciertos sobre 24 comparaciones procedentes de 12 tareas de escucha, cada una puntuada dos veces con una consulta distinta. Las tareas de batería usan ejemplos controlados: en `kick_timbre`, el candidato preferido contiene exactamente la misma muestra de bombo en otro contexto musical, por lo que el 127/128 mide reconocimiento en esas condiciones y no se ha probado con bombos de timbre parecido en mezclas de estudio no relacionadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF completo ocupa 377,75 MB en F32, por lo que cabe holgadamente en cualquier GPU con 1 GB o más de VRAM; el adaptador solo ocupa 247,17 kB además del codificador MERT-v1-95M.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU es suficiente para el modelo en sí. La carga real vendrá del preprocesado de audio y del tamaño del catálogo a indexar.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: ejecución mediante `oboro_mert.py` y `requirements.txt` del repositorio. No es compatible con llama.cpp ni con Ollama. No se documentan integraciones con vLLM, TGI u otros servidores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oboro MERT SBS v1.0.0 | 94,43 M (F32, incluye codificador) | No disponible | Embeddings musicales con 13 modos por rasgo | `oboro-mert-component-licenses` | GGUF F32 y PyTorch en Hugging Face |
| m-a-p/MERT-v1-95M | 95 M (modelo base) | No disponible | Codificador de audio musical auto-supervisado | No disponible en esta ficha | Hugging Face |
| Otros modelos de similitud musical | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de validación son de selección de modelo: Oboro usó ese conjunto para elegir los pesos y falta una prueba independiente de v1.0.0.
- El modo `overall` empeoró respecto a la línea base (de 23/24 a 21/24) y tiene pocos datos de validación (12 tareas de escucha); no es fiable como criterio principal.
- Las puntuaciones de modos distintos no son comparables entre sí; consulta y candidatos deben compararse siempre en el mismo modo.
- Las tareas de batería se evaluaron con ejemplos controlados (misma muestra de bombo en otro contexto); el rendimiento con timbres parecidos en mezclas no relacionadas está sin probar.
- Licencia propia `oboro-mert-component-licenses` (categoría "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no son estándar.
- El modelo no es compatible con llama.cpp ni con Ollama; requiere el script `oboro_mert.py` y sus dependencias.
- Al ser un modelo de embeddings y no generativo, no produce texto ni audio; su utilidad depende de construir un índice vectorial y una métrica de comparación.
- Riesgo de sesgo en los criterios subjetivos (`mood_arousal`, `mood_valence`, `overall`), derivados de juicios de oyentes y de un dataset concreto (oboro-ai/SBS-Music-Training) cuya composición no se detalla.
- No se documentan idiomas soportados ni cobertura multilingüe, algo poco relevante en un modelo de audio pero sin información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oboro-ai/Oboro-MERT-V1-Expansion
- Modelo base MERT-v1-95M: https://huggingface.co/m-a-p/MERT-v1-95M
- Dataset de entrenamiento: https://huggingface.co/datasets/oboro-ai/SBS-Music-Training
- Organización Oboro: https://huggingface.co/oboro-ai
- Artículo referenciado en las etiquetas (arXiv 2306.00107): https://arxiv.org/abs/2306.00107
- Descarga del GGUF completo F32: https://huggingface.co/oboro-ai/Oboro-MERT-SBS/resolve/main/Oboro-MERT-SBS-v1.0.0-Full-F32.gguf?download=true
- Descarga del adaptador F32: https://huggingface.co/oboro-ai/Oboro-MERT-SBS/resolve/main/Oboro-MERT-SBS-v1.0.0-F32.gguf?download=true
