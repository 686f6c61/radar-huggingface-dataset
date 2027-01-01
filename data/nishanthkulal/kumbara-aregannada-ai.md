# nishanthkulal/kumbara-aregannada-ai

## Resumen

Kumbara Aregannada AI es un modelo de reconocimiento automático del habla (ASR) desarrollado por nishanthkulal para transcribir Kumbara Aregannada (también llamado Kumbara Arebhashe), un idioma comunitario de la comunidad Kumbara (Kulal) en torno a Belthangady, en la costa de Karnataka (India). El modelo recibe audio y devuelve la transcripción en escritura kannada, dado que este idioma carece de alfabeto propio y apenas tiene presencia escrita u online.

El modelo parte de Meta Omnilingual ASR 300M CTC (Apache 2.0) en formato ONNX, tal como lo publica sherpa-onnx, y se ha ajustado con 93 clips cortos, en su mayoría de un solo hablante. Se distribuye como un único archivo ONNX de 209 MB en cuantización de 4 bits, con una licencia Apache 2.0 que permite uso comercial y modificación.

Su relevancia radica en el enfoque de preservación lingüística para lenguas de bajos recursos: el autor reconoce explícitamente que es una versión temprana de prueba y solicita correcciones de la comunidad a través de una aplicación de subtitulado en inglés para reels.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en Meta Omnilingual ASR 300M CTC, exportado a ONNX (detalles internos no disponibles) |
| Parametros totales | 300 millones (según modelo base Omnilingual ASR 300M CTC) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio; ventana de audio no especificada) |
| Tipos de cuantizacion | 4 bits (archivo `dialect-ai.onnx`, 209 MB) |
| Idiomas soportados | Kumbara Aregannada (etiquetado como `kn`, kannada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Meta Omnilingual ASR 300M CTC (Apache 2.0) en la forma ONNX publicada por sherpa-onnx. Se ha ajustado (fine-tuning) para la tarea de reconocimiento del habla de Kumbara Aregannada, transcribiendo audio a caracteres en escritura kannada. No se dispone de detalles sobre la arquitectura interna exacta (número de capas, mecanismos de atención, tipo de encoder) más allá de la referencia al modelo base CTC.

El entrenamiento se realizó con 93 clips cortos, principalmente de un único hablante. Según la model card, una versión anterior (ronda 5) obtuvo aproximadamente 15 letras erróneas de cada 100 en 3 frases nuevas, frente a 48 errores por cada 100 del modelo previo al entrenamiento. La versión actual (ronda 6) no ha sido evaluada en frases no vistas. No se especifica el número de tokens ni la composición detallada del dataset, ni se menciona el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla de Kumbara Aregannada y transcripción en escritura kannada.
- Generación de subtítulos en inglés dentro de la aplicación asociada (mediante un traductor pequeño integrado, también en versión temprana), aunque el modelo en sí solo produce transcripciones en kannada.
- Procesamiento de audio de clips cortos (entrenado con clips cortos).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Preservación y documentación lingüística: transcribir grabaciones de hablantes de Kumbara Aregannada para crear un corpus escrito de una lengua sin alfabeto propio, aprovechando la salida en escritura kannada para almacenar y compartir el contenido.
- Subtitulado de contenido en redes sociales: la aplicación asociada (Kumbara Aregannada Captions) genera subtítulos en inglés para reels, con el procesamiento de vídeo en el dispositivo del usuario; el modelo ASR aporta la transcripción base.
- Recogida de correcciones comunitarias: los hablantes pueden usar la aplicación, corregir las transcripciones erróneas y compartir las correcciones en la pestaña Community, alimentando futuras versiones del modelo.
- Aplicaciones educativas y de alfabetización: transcripción de material oral para apoyar la enseñanza del idioma a miembros de la comunidad Kulal, siempre con verificación humana.
- Investigación en lenguas de bajos recursos: servir como punto de partida para experimentos de ASR en dialectos con datos limitados, dado que el modelo es ajustable y de código abierto.
- Archivado de historia oral: transcribir entrevistas y relatos en Kumbara Aregannada de hablantes mayores para conservar vocabulario antiguo, con revisión manual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que una versión anterior (ronda 5) obtuvo aproximadamente 15 letras erróneas de cada 100 en 3 frases nuevas, frente a 48 de cada 100 del modelo previo al entrenamiento, pero esta métrica se basa en solo 3 frases y la versión actual (ronda 6) no ha sido evaluada en frases no vistas.

## Requisitos de hardware

- VRAM estimada: el archivo ONNX de 4 bits ocupa 209 MB; la inferencia en CPU o GPU requiere el modelo completo en memoria más los buffers de activación (no disponibles en detalle).
- GPU recomendadas: no disponible; al ser un modelo de 300M cuantizado a 4 bits, cabe en GPUs de consumo como RTX 4090, RTX 3060 o similares, aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: sí, por el tamaño reducido del archivo (209 MB) y los 300M parámetros del modelo base.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx (el modelo se publica en el formato ONNX de sherpa-onnx). Otras opciones como vLLM, llama.cpp o Ollama no son aplicables o no están documentadas para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Idioma | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumbara Aregannada AI (este modelo) | 300M (base) | Kumbara Aregannada (`kn`) | ~15 errores por cada 100 letras en 3 frases (ronda 5); ronda 6 sin evaluar | Apache 2.0 | ONNX en Hugging Face |
| Meta Omnilingual ASR 300M CTC | 300M | Multilingüe (modelo base) | No disponible en esta ficha | Apache 2.0 | Hugging Face (vía sherpa-onnx) |
| Otros modelos ASR para kanada (p. ej. Whisper) | No disponible | Kannada estándar | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks para establecer una comparativa cuantitativa con alternativas de la misma categoría. El modelo base (Omnilingual ASR 300M CTC) es la referencia más directa, ya que este modelo se deriva de él mediante ajuste.

## Limitaciones y advertencias

- Es una versión temprana de prueba: el autor pide expresamente que se verifique todo lo que escribe.
- Entrenado con solo 93 clips cortos, en su mayoría de un único hablante: cometerá más errores con otras voces.
- La evaluación se realizó con solo 3 frases, una muestra muy pequeña; la versión actual (ronda 6) no ha sido evaluada en frases no vistas.
- El idioma está etiquetado como `kn` (kannada) porque no se conoce un código de idioma propio para Kumbara Aregannada.
- El modelo solo escribe lo que oye en escritura kannada; la traducción al inglés de la aplicación proviene de un traductor pequeño también en versión temprana.
- Riesgo de alucinación y errores de transcripción no cuantificado fuera del pequeño conjunto de prueba.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones de atribución y compartir las modificaciones según los términos de la licencia.
- No se documentan sesgos específicos, aunque el entrenamiento con un único hablante implica sesgo hacia su voz y variante dialectal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishanthkulal/kumbara-aregannada-ai
- Aplicación de subtítulos (Space): https://huggingface.co/spaces/nishanthkulal/kumbara-aregannada-captions
- Perfil del autor: https://huggingface.co/nishanthkulal
- Modelo base citado: Meta Omnilingual ASR 300M CTC (referencia en la model card, vía sherpa-onnx; no se incluye enlace directo en la información disponible)
