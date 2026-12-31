# tozuo/Nemotron-3-Diarization-gguf

## Resumen
`tozuo/Nemotron-3-Diarization-gguf` es una redistribución del fichero `Nemotron-3-Diarization-Q8_0.gguf`, una conversión a GGUF del modelo base `nvidia/Nemotron-3-Diarization` publicada originalmente por `handy-computer`. El repositorio lo firma el usuario `tozuo` y no introduce cambios sobre el fichero fuente: se trata de una copia byte a byte verificable mediante SHA-256 (`8bb6dbb3...b9770028`) de la revisión `dfb4385f5adcd8a108821404b787dbf3835b4590`.

La relevancia de esta ficha es acotada pero útil: permite desplegar la tarea de diarización de audio (segmentar y etiquetar quién habla en una grabación) del modelo de NVIDIA en entornos con `transcribe.cpp`, un runtime de inferencia basado en GGUF. Los metadatos del Hub indican 99.259.800 parámetros de pesos completos y un tamaño de repositorio de 0,1 GB, coherente con un único fichero cuantizado en Q8_0 que ocupa una décima parte de los ~0,4 GB que requerirían los pesos en precisión original.

Al ser un artefacto recién creado (30 de diciembre de 2026, con 0 descargas y 0 likes), no existe model card técnica propia del autor ni resultados de evaluación publicados; toda la información disponible proviene de los metadatos del Hub y de la model card heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no documenta la arquitectura del modelo base) |
| Parametros totales | 99.259.800 (pesos completos según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 GGUF (único fichero publicado) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (`Nemotron-3-Diarization-Q8_0.gguf`) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo base `nvidia/Nemotron-3-Diarization`: la model card de este repositorio no describe la topología de red, la estrategia de atención, ni si el modelo combina un encoder de audio con un clasificador de turnos de habla. Tampoco se documentan los datos de entrenamiento (número de tokens u horas de audio, composición del corpus, idiomas de origen) ni si se aplicaron etapas de ajuste por retroalimentación humana.

La única innovación técnica verificable en este repositorio es de empaquetado: el fichero está convertido a GGUF para su uso con la librería `transcribe.cpp`, lo que permite ejecutar el modelo fuera de `transformers` y ahorrar memoria mediante cuantización de 8 bits. La cuantización Q8_0 suele implicar pérdidas mínimas de precisión frente a FP16, aunque en este caso no hay evaluación publicada que lo confirme para la tarea de diarización.

## Capacidades
- Diarización de audio: identificación y segmentación de quién habla en una grabación, deducida del nombre del modelo y de la referencia al modelo base `nvidia/Nemotron-3-Diarization`.
- Inferencia vía GGUF con `transcribe.cpp`, compatible con ficheros cuantizados en formato estándar.
- Región de distribución `us` y etiqueta de cuantización `base_model:quantized:nvidia/Nemotron-3-Diarization`.
- Capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- No se documenta soporte de function calling ni de modos de razonamiento extendido.

## Casos de uso
- Transcripción de reuniones con atribución de hablante: grabar una reunión corporativa, pasar el audio por el fichero Q8_0 con `transcribe.cpp` y obtener segmentos etiquetados como hablante 1, 2 o 3, que después se traducen a nombres tras una breve asignación manual. Es adecuado porque el modelo está entrenado específicamente para la tarea de diarización y cabe en una sola GPU de gama media.
- Subtitulado de entrevistas y pódcast: la diarización previamente al ASR permite alternar líneas de guion en función del interlocutor, algo que un简单 transcriptor por texto no resuelve. El coste de memoria reducido (0,1 GB de repo) facilita su integración como etapa de un pipeline de subtitulado.
- Análisis de grabaciones de atención al cliente: segmentar conversaciones telefónicas para medir tiempos de habla del agente frente al cliente y detectar solapamientos. El tamaño compacto permite procesar lotes grandes en CPU o GPU consumer.
- Herramientas locales de reunión en escritorio: aplicaciones tipo app de notas que agrupan el audio en el propio ordenador sin enviar datos a la nube. El formato GGUF y `transcribe.cpp` encajan con despliegues offline.
- Investigación en procesamiento de habla: servir como línea base cuantizada para comparar sistemas de diarización en castellano u otros idiomas, siempre que se documente el SHA-256 del fichero para reproducibilidad.
- Pipelines de archivado audiovisual: etiquetar audios históricos con marcas de hablante y almacenarlas como segmentos indexados; la cuantización Q8_0 reduce el coste de mantenimiento de múltiples copias en un clúster de inferencia.
- Integración en herramientas de transcripción como `whisper.cpp`-derivados: usar este GGUF como módulo complementario para asignar hablantes a los segmentos transcritos por un ASR paralelo, ya que ambos usan GGUF y flujos de ejecución similares en CPU/GPU local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 0,1 GB con el único fichero Q8_0, por lo que la inferencia cabe holgadamente en memorias de tarjetas consumer; no se conoce el pico de memoria runtime exacto (buffers de activación y KV), pero con 99,26 M de parámetros no debería superar 0,5-1 GB en la práctica.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM funciona en principio. No hay recomendaciones oficiales del autor; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 ejecutarían el modelo sin problemas de memoria, pero el rendimiento real no está documentado.
- Cabe en GPU consumer: sí, con toda probabilidad, y también en CPU, porque el tamaño de pesos en Q8_0 ronda los 100 MB.
- Opciones de despliegue: `transcribe.cpp` (la librería declarada). No se indica compatibilidad explícita con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes para comparar el rendimiento de esta cuantización con alternativas del mismo tipo (por ejemplo, otros GGUF derivados de `nvidia/Nemotron-3-Diarization` u otros sistemas de diarización). Se indica a continuación la comparativa estructural más directa:

| Modelo | Parametros | Formato | Licencia | Estado |
|---|---|---|---|---|
| `tozuo/Nemotron-3-Diarization-gguf` | 99.259.800 (completos) | GGUF Q8_0 | OpenMDW-1.1 | Republicación con 0 descargas y 0 likes |
| `handy-computer/Nemotron-3-Diarization-gguf` | Mismo fichero | GGUF Q8_0 | OpenMDW-1.1 (según model card) | Fuente original citada, revisión `dfb4385f...` |
| `nvidia/Nemotron-3-Diarization` | No disponible | No disponible | No disponible | Modelo base original de NVIDIA |

Otras alternativas de diarización (como modelos de la familia pyannote o diarización integrada en ASR) no están documentadas en la información proporcionada; no se dispone de su comparación.

## Limitaciones y advertencias
- Es una copia exacta de otro repositorio: no aporta mejoras, pesos nuevos ni configuración adicional; el autor no ha escrito model card propia.
- No hay datos de evaluación, por lo que no se puede garantizar la precisión de la cuantización Q8_0 en tareas de diarización.
- Idiomas soportados no documentados: se desconoce si cubre castellano o solo inglés.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto no disponibles.
- Licencia OpenMDW-1.1 (Model Documentation Workspace): revise sus condiciones antes de uso comercial; el campo `license` en los tags aparece como `other` con nombre `openmdw-1.1`, lo que puede causar fricción en algunas herramientas de licencias automáticas.
- Solo se publica un fichero Q8_0; no hay disponibles cuantizaciones más agresivas (Q4, Q5) ni variantes FP16 en este repositorio.
- El repositorio lleva menos de una hora en el Hub con 0 descargas: no ha habido validación comunitaria ni verificación independiente de la integridad más allá del SHA-256 declarado.
- No se documenta compatibilidad con otros runtimes distintos de `transcribe.cpp`, lo que limita las opciones de despliegue a ese ecosistema.
- El etiquetado de un hablante específico depende de la salida del modelo base; la conversión a nombres reales requiere un paso de post-procesado o asignación manual.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tozuo/Nemotron-3-Diarization-gguf
- Fuente original del GGUF: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf
- Revisión citada del fichero origen: https://huggingface.co/handy-computer/Nemotron-3-Diarization-gguf/tree/dfb4385f5adcd8a108821404b787dbf3835b4590
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Librería de inferencia: `transcribe.cpp` (sin URL directa en la información proporcionada)
