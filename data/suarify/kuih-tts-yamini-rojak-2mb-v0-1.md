# Suarify/kuih-tts-yamini-rojak-2mb-v0.1

## Resumen

kuih-tts-yamini-rojak-2mb-v0.1 es un modelo de sintesis de voz (text-to-speech) compacto desarrollado por Suarify, orientado a la generacion de audio en contextos multilingues de Malasia y Singapur. Concretamente, la voz "Yamini" esta disenada para pronunciar frases en singlish, bahasa malayo, mandarin y oraciones mezcladas (code-switching), lo que cubre un caso de uso poco frecuente en los TTS convencionales.

El modelo se distribuye en formato ONNX y el grafo pesa 1.998.267 bytes (aproximadamente 2 MB), lo que representa un 78,4% menos que la variante de 9m (9.270.946 bytes) del mismo autor. Genera audio mono a 24 kHz. Su relevancia actual radica en que permite ejecutar sintesis de voz en CPU sin GPU dedicada, con una huella de pesos minima, lo que lo hace candidato para despliegues en dispositivos o entornos con recursos muy limitados.

La carga completa incluye, ademas del grafo ONNX, un frontend de pronunciacion en Python, dependencias (spacy con `en_core_web_sm`) y memoria en tiempo de ejecucion, por lo que el consumo real excede ampliamente los 2 MB del archivo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neural TTS exportado a ONNX; el predictor compacto estima duracion, tono y energia para el grafo de 2m) |
| Parametros totales | no disponible en numero de parametros; el autor denomina "2m" al modelo. Tamano del grafo ONNX: 1.998.267 bytes |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto; procesa una frase por inferencia) |
| Tipos de cuantizacion | no disponible; el autor menciona "calibrated low-bit weights" en el decoder |
| Idiomas soportados | en, ms, zh (ingles/singlish, bahasa malayo, mandarin) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kuih-tts-2m-yamini-0.1.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, numero de capas, dimensiones) ni el dataset o volumen de entrenamiento. El autor describe un esquema de compresion: un "compact predictor" estima duracion, pitch y energia para el grafo de 2m, mientras que el decoder conserva sus bloques con pesos de baja precision calibrados. La salida es audio mono a 24 kHz.

La validacion reportada por el autor indica que las 60 entradas retenidas (held-out) produjeron formas de onda finitas y no silenciosas, con una diferencia media absoluta de duracion del 2,19% frente a las duraciones por token redondeadas del modelo de 9m. El propio autor advierte que estas comprobaciones no miden precision de pronunciacion ni naturalidad. No se informa de uso de RLHF, DPO ni de detalles de composicion del dataset.

## Capacidades

- Sintesis de voz (TTS) en ingles/singlish, bahasa malayo y mandarin.
- Soporte de code-switching: frases que mezclan idiomas dentro de una misma oracion (por ejemplo, mandarin + ingles + malayo).
- Salida de audio mono a 24 kHz.
- Control de prosodia mediante parametros: pitch offset (semitones), speed, pitch range.
- Opciones de ecualizacion (EQ) en el script Python: `match`, `bright` u `off`.
- Ejecucion en CPU sin GPU.
- Entrada ONNX directa con `input_ids` int64 de forma `[1,T]` y `speed`, `pitch` y `range` float32 de forma `[1]`, previo paso por el frontend de pronunciacion compartido.
- No consta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atencion al cliente en Singapur y Malasia: el modelo puede leer respuestas en singlish o malayo manteniendo el code-switching presente en la conversacion real, algo que los TTS de un solo idioma no resuelven.
- Anuncios y avisos en transporte publico: reproducir mensajes mezclados (por ejemplo, mandarin con prestamos de ingles) en equipos embebidos o altavoces locales gracias a que la inferencia corre en CPU.
- Asistentes de voz en dispositivos de bajo consumo: el grafo de 2 MB permite empaquetar el TTS junto al resto del firmware sin depender de GPU.
- Prototipado de interfaces conversacionales multilingues: usar el script `synth.py` para generar rapidamente pistas de audio de prueba en los tres idiomas antes de invertir en un TTS de mayor calidad.
- Accesibilidad en comercios y servicios locales: locuciones en malayo y mandarin para pantallas o kioscos con hardware modesto.
- Generacion de material de aprendizaje de idiomas: sintetizar frases de ejemplo con mezcla de idiomas para ejercicios de comprension auditiva.
- Pruebas de integracion de pipelines TTS en CI: al ser ONNX y ligero, se puede ejecutar en runners de CPU para validar que el sistema de sintesis produce audio no silencioso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, CER) en la informacion disponible. El autor unicamente reporta:

| Metrica | Valor |
|---|---|
| Diferencia media absoluta de duracion frente al modelo 9m | 2,19% (60 entradas held-out) |
| Entradas held-out con forma de onda finita y no silenciosa | 60 de 60 |
| Tamano del grafo ONNX | 1.998.267 bytes |
| Reduccion frente al modelo 9m (9.270.946 bytes) | 78,4% |

El autor advierte explicitamente que estas cifras no miden precision de pronunciacion ni naturalidad.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para ejecucion en CPU.
- GPU recomendadas: no disponible (no se documenta uso de GPU).
- Cabe en consumer GPU: si, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: runtime ONNX (via Python con `requirements.txt` y el script `synth.py`), con `spacy` y el modelo `en_core_web_sm` como dependencia del frontend de pronunciacion.
- Memoria en tiempo de ejecucion: el autor indica que, ademas de los 2 MB de pesos, el frontend de lenguaje, el entorno Python y la memoria de runtime requieren espacio adicional; no se da una cifra concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kuih-tts-yamini-rojak-2mb-v0.1 | 1.998.267 bytes (ONNX) | en, ms, zh | ONNX | Apache-2.0 | Version compacta; 78,4% menor que la de 9m |
| kuih-tts-9m-yamini-1.0 | 9.270.946 bytes | en, ms, zh | no disponible en la ficha | no disponible en la ficha | Modelo de referencia del mismo autor |
| Otros TTS multilingues | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

No se dispone de informacion sobre otros modelos comparables en la documentacion facilitada.

## Limitaciones y advertencias

- El autor no garantiza la precision de pronunciacion ni la naturalidad; recomienda escuchar los ejemplos emparejados antes de desplegar.
- La validacion se limita a 60 entradas held-out y a comprobar que el audio es finito y no silencioso, no a una evaluacion perceptual.
- La calidad puede degradarse frente al modelo de 9m; la comparacion de duracion del 2,19% no informa sobre fidelidad fonetica.
- El modelo cubre en, ms y zh; no se documenta soporte para otros idiomas ni de variantes regionales.
- El repositorio indica un tamano de 0,0 GB y 0 descargas, lo que sugiere un estado muy reciente o poco validado por la comunidad.
- Licencia Apache-2.0, pero el autor exceptua las partes sujetas a licencias upstream (por ejemplo, CC BY-SA 4.0 de Wiktionary o lexicones de hokkien, o CC BY 4.0 de fuentes de cantonés); hay que revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- El modelo se entrega "AS IS", sin garantia ni responsabilidad por parte de Suarify.
- El frontend de pronunciacion y `spacy` (con `en_core_web_sm`) anaden dependencias y consumo de memoria no incluidos en los 2 MB del grafo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1
- Muestra de audio "Yamini 2M": https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1/resolve/main/samples/Yamini_2M.wav
- Comparativa 9m vs 2m: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1/resolve/main/samples/Yamini_AB.wav
- Resumen de validacion y checksum: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-2mb-v0.1/blob/main/validation.json
- Repositorio GitHub: https://github.com/suarify/kuih-tts
