# Riksrevisjonen/nb-whisper-large-fp16

## Resumen

El modelo `Riksrevisjonen/nb-whisper-large-fp16` es una conversión a precisión fp16 del modelo Whisper large de OpenAI, publicada por el repositorio de la institución noruega Riksrevisjonen (Oficina del Auditor General de Noruega). Por el nombre del identificador y la convención de nomenclatura (`nb-whisper-large`), se trata de una variante orientada al idioma noruego bokmål (`nb`), derivada de la familia Whisper de reconocimiento automático de voz. La model card publicada es prácticamente vacía: solo declara la licencia Apache 2.0, sin documentación adicional sobre entrenamiento, datos o evaluación.

Whisper es una arquitectura de tipo transformer encoder-decoder entrenada para transcripción y traducción de voz de forma multitarea, con una ventana de audio de 30 segundos por segmento. El tamaño `large` de la familia original ronda los 1550 millones de parámetros. La conversión a fp16 reduce el peso del repositorio a 3,1 GB, coherente con un modelo de ese orden de magnitud en media precisión.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: no hay información publicada sobre el proceso de ajuste al noruego, los datos empleados, el rendimiento ni los benchmarks. Se trata de un artefacto derivado, útil potencialmente para transcripción de audio en noruego, pero sin garantías documentadas por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante large; no confirmado en la model card |
| Parametros totales | no disponible (la familia Whisper large ronda los 1550 M, dato no confirmado para este artefacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s por segmento en el modelo original) |
| Tipos de cuantizacion | fp16 (según el identificador del modelo); otras conversiones no disponibles |
| Idiomas soportados | no disponible (el prefijo `nb` sugiere noruego bokmål, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la model card; el tamaño del repo (3,1 GB) sugiere safetensors o binarios en fp16 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura concreta en la model card, más allá de la inferencia por el nombre de que se trata de una variante Whisper large. La familia Whisper original emplea un encoder de audio y un decoder autorregresivo con atención multitarea, entrenados sobre audio débilmente supervisado a gran escala y con capacidad de transcripción, traducción y detección de idioma.

Tampoco hay datos sobre el proceso de ajuste al noruego: número de horas de audio, composición del corpus, uso de RLHF o fine-tuning supervisado, ni innovaciones técnicas específicas. Cualquier afirmación al respecto sería especulativa y no debe asumirse.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre segmentos de audio, presumiblemente en noruego bokmål según el identificador, aunque no confirmado.
- Posible capacidad de traducción de voz a texto heredada de Whisper, no documentada para esta variante.
- Detección de idioma heredada de la arquitectura base, no verificada.
- No hay información sobre tool calling, function calling ni razonamiento multi-paso.
- No hay información sobre capacidades multimodales más allá del audio.
- No hay información sobre modos especiales (thinking, visión, audio adicional).

## Casos de uso

- Transcripción de actas y reuniones internas en noruego: el modelo podría emplearse para convertir grabaciones de audio en texto, aprovechando la ventana de 30 s por segmento de Whisper y el presumible ajuste al bokmål.
- Subtitulado de contenido audiovisual noruego: generación de subtítulos automáticos para vídeos institucionales o divulgativos, con revisión humana posterior.
- Accesibilidad de documentos sonoros: conversión de material de audio de archivo a texto buscable en repositorios institucionales.
- Análisis de entrevistas cualitativas: transcripción de entrevistas en noruego para investigación social o auditoría, con verificación manual.
- Indexación y búsqueda semántica de audio: alimentar pipelines de búsqueda sobre grabaciones transcritas.
- Prototipado rápido de ASR en noruego: evaluación interna de calidad antes de adoptar un modelo más documentado o con benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el peso del repo (3,1 GB) sugiere que el modelo cabe en GPUs con al menos 6-8 GB de VRAM, aunque no hay mediciones publicadas.
- GPU recomendadas: no disponibles; por tamaño, cabría en tarjetas consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090), si bien no está verificado.
- Cabe en GPU consumer: probablemente sí, según el tamaño del repositorio, sin confirmación oficial.
- Opciones de despliegue: no documentadas; la familia Whisper es compatible con implementaciones como faster-whisper, whisper.cpp, Transformers y vLLM, pero no hay confirmación para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Riksrevisjonen/nb-whisper-large-fp16 | no disponible (≈1550 M por familia, no confirmado) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | ≈1550 M | 30 s de audio por segmento | Benchmarks públicos en la model card original | Apache 2.0 | Hugging Face |
| NB-Whisper (Nasjonalbiblioteket) | no disponible en esta ficha | no disponible | Benchmarks publicados por el autor original | no disponible en esta ficha | Hugging Face |

La comparación con alternativas noruegas específicas no puede completarse con datos verificados en la información proporcionada; los datos de las filas de comparación son orientativos y deben contrastarse con las model cards originales.

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay documentación sobre datos de entrenamiento, evaluación ni sesgos.
- Riesgo de alucinación en la transcripción, especialmente en audio con ruido, acentos o solapamiento de hablantes, sin métricas publicadas que lo cuantifiquen.
- Idiomas soportados no confirmados; el prefijo `nb` sugiere noruego bokmål, pero no hay verificación.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado sin documentación, conviene verificar la procedencia y los términos del modelo base.
- Sin benchmarks públicos: no es posible comparar su calidad con alternativas documentadas.
- Fecha de creación futura en los metadatos (2026), lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Riksrevisjonen/nb-whisper-large-fp16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
