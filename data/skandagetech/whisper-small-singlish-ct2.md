# skandagetech/whisper-small-singlish-ct2

## Resumen
`skandagetech/whisper-small-singlish-ct2` es una conversión a CTranslate2 en int8 del modelo `mjwong/whisper-small-singlish`, un ajuste fino de Whisper small orientado a reconocimiento automático de voz (ASR) de Singlish (variante del inglés hablado en Singapur). Lo desarrolla el usuario skandagetech, que no entrena el modelo: únicamente cambia el formato del checkpoint original de mjwong para hacerlo viable en un ordenador convencional mediante `faster-whisper`.

El principal problema que resuelve es de despliegue: Whisper small en FP32 requiere recursos de memoria y cómputo que complican la inferencia en CPU, y esta versión reduce el peso a 248 MB con cuantización int8, manteniendo la licencia Apache 2.0 del original. Es relevante para proyectos que necesitan transcripción en inglés con acentos de Singapur en entornos sin GPU. Según la propia model card, el modelo no genera puntos, mayúsculas ni apóstrofes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder de ASR, segun modelo base) |
| Parametros totales | No disponible en la informacion proporcionada (Whisper small base de OpenAI, sin dato explicitado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | Ingles (`en`), variante Singlish |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (formato nativo de faster-whisper) |
| Tamano del modelo | 248 MB (tamano del repositorio: 0,2 GB) |
| Libreria de inferencia | CTranslate2 / faster-whisper |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Whisper small en su configuración encoder-decoder, adaptada para la tarea de reconocimiento automático de voz. No se ha encontrado en la información proporcionada un detalle de dimensiones de capas, número de tokens de entrenamiento ni composición del dataset.

El entrenamiento corresponde en su totalidad al modelo `mjwong/whisper-small-singlish` (revisión `048604a6731fa71b08895a3dd13fb12436381824`), ajustado al dominio Singlish. El autor de esta ficha (`skandagetech`) solo realiza la conversión a CTranslate2 y la cuantización int8. No se detalla si el modelo base usó RLHF, DPO ni otras técnicas de optimización.

## Capacidades
- Reconocimiento automático de voz (ASR) sobre audio en inglés con acento Singlish.
- Generación de transcripciones con marcas temporales a nivel de palabra (`word_timestamps=True`), tal como muestra el ejemplo de la model card.
- Ejecución en CPU con cuantización int8 a través de `faster-whisper`.
- Detección de idioma a nivel de segmento mediante la librería `faster-whisper` (no confirmado en la model card; disponible, pero no verificado en este modelo).
- No se documentan capacidades de razonamiento, código, visión ni tool calling, que no son propias del pipeline ASR.
- No se documentan capacidades multilingües más allá del inglés. La model card señala que el modelo no produce puntos, mayúsculas ni apóstrofes.

## Casos de uso
- Transcripción de grabaciones de reuniones con acento singapurense: el modelo puede procesar audio en CPU con `faster-whisper`, generando segmentos y marcas temporales de palabra para alinear las transcripciones con el audio.
- Subtitulado automático de vídeos o pódcasts con hablantes de Singapur, usando `word_timestamps=True` para construir archivos SRT o VTT.
- Indexación y búsqueda de audio en entornos sin GPU: al pesar 248 MB en int8, el modelo cabe en servidores modestos o portátiles, permitiendo transcribir volúmenes medios de grabaciones.
- Análisis de llamadas de atención al cliente con turnos conversacionales, siempre que se mida porque el modelo no introduce puntuación y las transcripciones requieren postprocesado.
- Prototipado rápido de aplicaciones de voz en Python: el ejemplo de `faster_whisper.WhisperModel("path/to/this/folder", device="cpu", compute_type="int8")` permite integrar ASR en pocas líneas.
- Pipelines de transcripción embebidos en dispositivos de borde (edge) o entornos air-gapped que no pueden depender de APIs en la nube.
- Generación de datos para entrenar o evaluar modelos ASR en el dominio Singlish, aprovechando la conversión ligera para procesar audio de forma local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: al usar cuantización int8 sobre 248 MB de pesos, el modelo puede ejecutarse íntegramente en CPU; no se ha publicado una cifra específica de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de la model card emplea `device="cpu"`.
- Compatibilidad con GPU de consumo: no se documenta, pero al ser una conversión int8 de un modelo pequeño es razonable esperar que quepa en cualquier GPU de consumo con suficiente memoria para el modelo; conviene validarlo en el entorno objetivo.
- Opciones de despliegue: `faster-whisper` sobre CTranslate2 (soporte directo), y despliegue en CPU con `compute_type="int8"`. Otras opciones como llama.cpp, vLLM o TGI no aplican a este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `skandagetech/whisper-small-singlish-ct2` | No disponible (Whisper small) | No disponible | en (Singlish) | Apache 2.0 | Hugging Face, CTranslate2 |
| `mjwong/whisper-small-singlish` (base) | No disponible (Whisper small) | No disponible | en (Singlish) | No disponible en la informacion proporcionada | Hugging Face |
| Whisper small de OpenAI (no incluido en la busqueda) | No disponible en la informacion proporcionada | No disponible | multilingue | No disponible en la informacion proporcionada | No disponible |

La información disponible solo permite comparar esta conversión con el modelo base `mjwong/whisper-small-singlish`. El único cambio explícito es el formato y la cuantización (CTranslate2, int8), sin modificaciones en el entrenamiento. El resto de alternativas no se han podido contrastar con datos disponibles.

## Limitaciones y advertencias
- La model card indica que la salida no contiene puntos, mayúsculas ni apóstrofes, por lo que es necesario un postprocesado si se requiere texto formateado.
- El dominio está restringido a inglés con acento Singlish; no se documenta rendimiento en otros dominios o idiomas.
- No hay benchmarks publicados, por lo que no es posible verificar la precisión frente al modelo base ni a otras alternativas.
- La cuantización int8 puede introducir degradaciones en la calidad de transcripción respecto al checkpoint original en FP32/FP16; no se aportan medidas.
- El modelo hereda los sesgos y las limitaciones del modelo base `mjwong/whisper-small-singlish`; no se han documentado sesgos específicos en la información proporcionada.
- Licencia Apache 2.0, apta para uso comercial sin garantías. Al ser una conversión, el crédito al autor original (mjwong) y la licencia del modelo base deben respetarse.
- Este modelo solo realiza ASR: no es un modelo de chat, no soporta tool calling ni generación de texto libre.

## Enlaces
- Hugging Face: https://huggingface.co/skandagetech/whisper-small-singlish-ct2
- Modelo base: https://huggingface.co/mjwong/whisper-small-singlish
- Repositorio original de referencia para la conversión: CTranslate2 y `faster-whisper` (no se incluyen URLs adicionales en la información disponible).
