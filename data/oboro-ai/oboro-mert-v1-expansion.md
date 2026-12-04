# oboro-ai/Oboro-MERT-V1-Expansion

## Resumen

Oboro Mert Expansion v1.0.0 es un adaptador de recuperación de similitud musical construido sobre el codificador MERT-v1-95M (m-a-p/MERT-v1-95M). Lo desarrolla oboro-ai y su función no es generar texto ni audio, sino transformar fragmentos de audio en vectores de 768 dimensiones que permiten buscar música por características concretas: ritmo de batería, timbre del bombo, melodía, tempo percibido, instrumentación, género, voz o valencia emocional. El modelo añade 12 modos de búsqueda especializados más un modo general (`global`), de modo que el mismo cómputo de características puede reutilizarse cambiando únicamente la proyección de salida.

La relevancia práctica está en la recuperación audio-a-audio (query-by-example): dado un fragmento de referencia, devolver las pistas de un catálogo que comparten un atributo musical concreto. El autor reporta una mejora media de 19,69 puntos porcentuales frente a una línea base interna cuando se usa el modo correspondiente a cada criterio, y de 12,10 puntos con `global`. Estas cifras son de selección de modelo sobre el mismo conjunto de validación usado para elegir los pesos, no de un test independiente.

El repositorio distribuye dos artefactos GGUF: el modelo completo (377,75 MB, con el codificador MERT congelado incluido) y el adaptador solo (247,23 kB). La arquitectura personalizada `oboro_mert_expansion` requiere el script `oboro_mert.py` del repositorio y no es compatible con llama.cpp ni con los runners GGUF habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MERT-v1-95M congelado + cabeceras de proyección por modo (arquitectura GGUF personalizada `oboro_mert_expansion`) |
| Parametros totales | 94,43 millones de valores F32 en el GGUF completo (incluye el codificador congelado); el adaptador solo tiene 59.956 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 (único formato publicado) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | `oboro-mert-component-licenses` (licencia propia, categoría "other"; ver LICENSE en el repositorio) |
| Formato de pesos | GGUF (F32), pesos PyTorch del adaptador |
| Pipeline | feature-extraction |
| Dimensionalidad del embedding | 768 por modo |
| Modos de búsqueda | 13 (`global`, `overall` y 11 especializados por criterio) |
| Dataset de entrenamiento | oboro-ai/SBS-Music-Training |
| Modelo base | m-a-p/MERT-v1-95M |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de MERT-v1-95M, un codificador transformer de 95 millones de parámetros preentrenado para representaciones musicales, y lo mantiene congelado. Sobre sus representaciones por capa, Oboro añade un ajuste específico por característica y por capa: cada uno de los 13 modos aprende una proyección propia que convierte las características del codificador en un vector de 768 dimensiones. La línea base interna que se usa como referencia aprendía un único coeficiente por capa de MERT; la versión 1.0.0 incorpora un ajuste separado para cada característica dentro de cada capa. Esta separación es la que permite cachear las características una sola vez y cambiar de modo sin volver a ejecutar el codificador.

El entrenamiento se realizó sobre el dataset oboro-ai/SBS-Music-Training con un esquema de metric learning y triplet ranking: se presentan comparaciones de tres audios y el modelo debe puntuar más alto al candidato preferido según el criterio del modo. La evaluación reportada cubre 3.652 comparaciones y exige que la elección sea estrictamente superior para contarse como acierto. El modo `overall` se entrenó con juicios de oyentes sobre qué dos audios de un trío suenan más parecidos, pero dispone de muy pocos datos de validación (24 comparaciones procedentes de 12 tareas de escucha). No se documentan en la información disponible el número de tokens de audio, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de recuperación).

## Capacidades

- Extracción de embeddings de audio musical de 768 dimensiones, uno por modo de búsqueda.
- Recuperación audio-a-audio (query-by-example) sobre catálogos musicales.
- Búsqueda por ritmo de batería (`drum_rhythm`) y por timbre de la batería (`drum_timbre`).
- Búsqueda por patrón de bombo (`kick_pattern`) y por timbre del bombo (`kick_timbre`).
- Búsqueda por melodía (`melody`), tempo percibido (`perceived_tempo`) e instrumentación (`instrument`).
- Búsqueda por género (`genre`) y por presencia de voz (`vocals`).
- Búsqueda por energía o arousal (`mood_arousal`) y por valencia o estado de ánimo (`mood_valence`).
- Modo general `global`, entrenado con los 12 criterios a peso igual, y modo `overall` de similitud global percibida.
- Reutilización de características: el cómputo del codificador se cachea y los modos se aplican después.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un extractor de características.

## Casos de uso

- Buscador de samples para producción musical: un productor sube un loop de batería y el sistema devuelve, usando `drum_rhythm`, las pistas del catálogo con el mismo groove, independientemente del kit utilizado.
- Identificación de kits y timbres: con `drum_timbre` o `kick_timbre` se localizan grabaciones que emplean el mismo sample de bombo en contextos musicales distintos, útil para tareas de sustitución de samples o de limpieza de librerías.
- Deduplicación y agrupación de catálogos: indexar un archivo musical con `global` y agrupar por similitud para detectar versiones, remezclas o duplicados con metadatos inconsistentes.
- Recomendación musical por atributo: construir un motor de recomendación que permita al usuario pedir "más parecido en tempo" (`perceived_tempo`) o "más parecido en instrumentación" (`instrument`) en lugar de una similitud global opaca.
- Playlists por estado de ánimo: usar `mood_arousal` y `mood_valence` para segmentar catálogos por energía y tono emocional en aplicaciones de bienestar, deporte o ambientación.
- Búsqueda de referencia para sincronización y licensing: localizar pistas con tempo y melodía similares a una referencia para tareas de supervisión musical o de sustitución de temas con derechos.
- Análisis de voz en catálogos: filtrar o clasificar por presencia vocal con `vocals` antes de aplicar otros criterios, por ejemplo para separar repertorio instrumental en emisoras temáticas.
- Indexación offline en dispositivos: el GGUF completo (377,75 MB) permite ejecutar la extracción sin conexión, con el codificador y los 13 modos en un solo fichero.

## Benchmarks y rendimiento

Los únicos datos publicados son los de validación interna del autor, medidos en puntos porcentuales (pp) sobre 3.652 comparaciones. No hay resultados en MMLU, HumanEval ni GSM8K porque el modelo no realiza tareas de texto.

| Selección de modo | Línea base | v1.0.0 | Cambio (pp) |
|---|---:|---:|---:|
| Modo correspondiente a cada criterio | 59,02 % | 78,70 % | +19,69 |
| `global` para todos los criterios | 50,42 % | 62,52 % | +12,10 |

| Criterio | Modo | Línea base | v1.0.0 | Exactitud | Cambio (pp) |
|---|---|---:|---:|---:|---:|
| Ritmo de batería | `drum_rhythm` | 109/180 | 172/180 | 95,56 % | +35,00 |
| Timbre del kit de batería | `drum_timbre` | 90/180 | 167/180 | 92,78 % | +42,78 |
| Género | `genre` | 342/899 | 581/899 | 64,63 % | +26,59 |
| Instrumentación | `instrument` | 522/845 | 598/845 | 70,77 % | +8,99 |
| Patrón de bombo | `kick_pattern` | 23/66 | 44/66 | 66,67 % | +31,82 |
| Timbre del bombo | `kick_timbre` | 113/128 | 127/128 | 99,22 % | +10,94 |
| Melodía | `melody` | 139/410 | 261/410 | 63,66 % | +29,76 |
| Energía (arousal) | `mood_arousal` | 27/42 | 30/42 | 71,43 % | +7,14 |
| Estado de ánimo (valencia) | `mood_valence` | 10/13 | 11/13 | 84,62 % | +7,69 |
| Similitud global | `overall` | 23/24 | 21/24 | 87,50 % | -8,33 |
| Tempo percibido | `perceived_tempo` | 236/448 | 367/448 | 81,92 % | +29,24 |
| Voz | `vocals` | 213/417 | 274/417 | 65,71 % | +14,63 |

La exactitud mejoró en 11 de 12 criterios; `overall` retrocedió de 23 a 21 aciertos sobre 24 comparaciones. Las tareas de batería y bombo usan ejemplos controlados: en `kick_timbre` el candidato preferido contiene exactamente el mismo sample de bombo en otro contexto musical, por lo que el 99,22 % mide reconocimiento en esas condiciones y no se ha probado con bombos de sonido parecido en mezclas de estudio no relacionadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF completo ocupa 377,75 MB en F32; con overhead de ejecución y buffers de audio, cabe holgadamente en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en iGPU con memoria unificada suficiente.
- Opciones de despliegue: exclusivamente mediante `oboro_mert.py` y `requirements.txt` del repositorio, con arquitectura GGUF personalizada `oboro_mert_expansion`. No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño por capas permite cachear las características de MERT y aplicar los 13 modos sin recalcular el codificador, lo que reduce el coste de cambiar de criterio de búsqueda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oboro Mert Expansion v1.0.0 | 94,43 M en GGUF completo (59.956 en adaptador) | No disponible | Recuperación musical multi-criterio sobre MERT-v1-95M | `oboro-mert-component-licenses` | Hugging Face, GGUF F32 |
| m-a-p/MERT-v1-95M | 95 M | No disponible | Codificador musical auto-supervisado, embeddings generales | Ver licencia del modelo base | Hugging Face |
| CLAP (modelos audio-texto) | Varía según variante | No disponible | Embeddings conjuntos audio-texto para búsqueda por descripción | Varía según variante | Hugging Face |
| OpenL3 | No disponible | No disponible | Embeddings de audio para recuperación y clasificación | Código abierto | Repositorio público |

La comparación directa con MERT-v1-95M es la más pertinente: Oboro reutiliza su codificador y añade proyecciones específicas por criterio, de modo que la diferencia está en la selectividad del espacio de embeddings, no en la arquitectura base. Frente a modelos audio-texto como CLAP, Oboro no acepta consultas en lenguaje natural: la consulta es siempre un audio de referencia y el criterio se selecciona explícitamente mediante el modo.

## Limitaciones y advertencias

- Las cifras de exactitud son resultados de selección de modelo sobre el conjunto de validación usado para elegir los pesos; el autor indica que el test independiente de v1.0.0 está pendiente.
- El modo `overall` empeoró respecto a la línea base (-8,33 pp) y solo dispone de 24 comparaciones, por lo que su fiabilidad es baja.
- Los resultados de `kick_timbre` y otras tareas de batería se obtuvieron con ejemplos controlados; no se ha probado con timbres similares en mezclas reales.
- Los modos `mood_arousal` y `mood_valence` se validaron con muy pocas comparaciones (42 y 13), lo que limita la confianza en sus cifras.
- Las puntuaciones de modos distintos no son comparables entre sí; la consulta y los candidatos deben evaluarse siempre en el mismo modo.
- No se documentan sesgos demográficos, culturales o de género musical en la información disponible; al tratarse de un dataset musical propietario, es probable un sesgo hacia los géneros y estilos sobrerrepresentados en él.
- La licencia `oboro-mert-component-licenses` es propia y de categoría "other"; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones pueden variar según el componente (codificador base frente a adaptador).
- El modelo no genera texto ni admite tool calling; no debe evaluarse con benchmarks de razonamiento o generación.
- El formato GGUF es incompatible con los runners estándar; la integración exige el script Python del repositorio y añade una dependencia de mantenimiento.
- La longitud de contexto de audio (duración máxima de fragmento procesable) no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oboro-ai/Oboro-MERT-V1-Expansion
- Descarga del GGUF completo F32: https://huggingface.co/oboro-ai/Oboro-MERT-V1-Expansion/resolve/main/Oboro-Mert-Expansion-v1.0.0-Full-F32.gguf
- Descarga del adaptador F32: https://huggingface.co/oboro-ai/Oboro-MERT-V1-Expansion/resolve/main/Oboro-Mert-Expansion-v1.0.0-F32.gguf
- Modelo base MERT-v1-95M: https://huggingface.co/m-a-p/MERT-v1-95M
- Revisión fijada del modelo base: https://huggingface.co/m-a-p/MERT-v1-95M/tree/12af15fef9d0ac838c3f475bfbbf26d2060dd4f5
- Dataset de entrenamiento: https://huggingface.co/datasets/oboro-ai/SBS-Music-Training
- Organización en Hugging Face: https://huggingface.co/oboro-ai
- Paper de referencia citado en los tags (arXiv:2306.00107): https://arxiv.org/abs/2306.00107
