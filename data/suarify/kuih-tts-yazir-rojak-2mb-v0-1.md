# Suarify/kuih-tts-yazir-rojak-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yazir v0.1 es un modelo de sintesis de voz (text-to-speech, TTS) en formato ONNX desarrollado por Suarify. Genera audio mono a 24 kHz en Singlish, Manglish, malayo, mandarin y situaciones de alternancia de codigo (code-switching) entre esos idiomas. El modelo esta pensado para despliegue ligero: el fichero ONNX ocupa 1.998.413 bytes (aproximadamente 2 MB), un 78,4 % menos que la version original Yazir v1, segun la model card.

Su relevancia esta en el tamano extremadamente reducido del predictor compacto, que aprende timing, tono y energia a partir de 740 prompts y conserva los bloques de decodificador con pesos de baja precision calibrados. Esto lo hace adecuado para entornos con recursos muy limitados o para inferencia local en navegador mediante ONNX, aunque el frontend en Python y las dependencias (spaCy, diccionarios de pronunciacion) no entran en esos 2 MB.

La model card reporta una validacion de forma: los 60 inputs de validacion produjeron audio finito y no silencioso, con una diferencia media absoluta de duracion del 2,41 % frente al modelo original. No se proporcionan datos de precision, naturalidad percibida ni benchmarks reconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (predictor compacto con bloques de decodificador de baja precision, segun la model card) |
| Parametros totales | no disponible (pesos ONNX de 1.998.413 bytes) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de baja precision calibrados, segun la model card) |
| Idiomas soportados | ingles (incl. Singlish), malayo (incl. Manglish), mandarin, con alternancia de codigo |
| Licencia | Apache-2.0 (con excepciones declaradas para fuentes upstream como CC BY-SA 4.0 y CC BY 4.0) |
| Formato de pesos | ONNX (fichero `kuih-tts-2m-yazir-0.1.onnx`) |

## Arquitectura y entrenamiento

La model card describe un predictor compacto que aprendio timing, tono y energia a partir de 740 prompts, y que conserva los bloques de decodificador con pesos de baja precision calibrados. El modelo produce audio mono a 24 kHz. No se detallan el tipo exacto de arquitectura (transformer, difusion, etc.), el numero de capas, la dimension de los estados o la composicion del dataset de entrenamiento.

El frontend en Python procesa el texto antes de la inferencia (incluida la descarga de `en_core_web_sm` de spaCy) y aplica ecualizacion (EQ) despues de la sintesis. La validacion reportada compara la duracion del audio generado con el modelo original: 60 inputs de validacion, todos con audio finito y no silencioso, y una diferencia media absoluta de duracion del 2,41 %. La propia model card advierte de que esta comprobacion no mide pronunciacion ni naturalidad.

## Capacidades

- Sintesis de voz (texto a audio) a 24 kHz en mono.
- Soporte de Singlish y Manglish, asi como de malayo y mandarin.
- Generacion de habla con alternancia de codigo entre ingles, malayo y mandarin.
- Control de prosodia basico: tono en semitonos (`--pitch`), variacion de tono (`--range`) y velocidad (`--speed`).
- Opciones de ecualizacion posterior: `match`, `bright` y `off`.
- Inferencia mediante ONNX, compatible con despliegue local y en navegador.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz para audiencias de Singapur y Malasia: el modelo gestiona frases mezcladas en ingles, malayo y mandarin, habituales en conversaciones reales de la region.
- Atencion al cliente automatizada en banca o telecomunicaciones: respuestas habladas con alternancia de codigo para reducir la barrera idiomatica en llamadas.
- Sistemas de anuncios en transporte publico: grabacion de avisos breves en varios idiomas y mezclas con un peso de ONNX de 2 MB, facil de desplegar en dispositivos de borde.
- Aplicaciones web o moviles con TTS embebido: el formato ONNX permite integrar sintesis en navegador o en el dispositivo sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: generacion rapida de locuciones de prueba para demos y validacion de experiencia de usuario.
- Locucion automatizada de contenido en redes sociales o podcasts: produccion de clips de voz a partir de guiones con opciones de tono y velocidad ajustables.
- Sistemas de lectura de informacion en tiempo real (clima, noticias, estado de servicios): el tamano reducido permite ejecutar sintesis en entornos con memoria escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta un dato de validacion interna: de los 60 inputs de validacion, todos generaron audio finito y no silencioso, con una diferencia media absoluta de duracion del 2,41 % frente al modelo original. Este dato no mide calidad subjetiva de la voz ni precision fonetica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por falta de datos sobre el numero de parametros y el consumo del runtime; el fichero ONNX ocupa aproximadamente 2 MB.
- GPU recomendadas: no disponible; el tamano indica que la inferencia puede ejecutarse en CPU.
- Click para ejecutar en GPU consumer: no aplica; el despliegue previsto es ONNX en CPU o entorno de navegador.
- Opciones de despliegue: ONNX Runtime (inferencia local y en navegador) y el script Python `synth.py` del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Dependencias: Python, `requirements.txt` y `en_core_web_sm` de spaCy para el frontend; los diccionarios de pronunciacion y las dependencias de Python no estan incluidos en el tamano del ONNX.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Alternancia de codigo | Formato | Licencia |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yazir v0.1 | ONNX de 1.998.413 bytes | en, ms, zh | Si (Singlish, Manglish) | ONNX | Apache-2.0 |
| Kuih TTS Yazir v1 (9 MB) | 9 MB (referencia de la model card) | en, ms, zh | Si | ONNX | Apache-2.0 |
| Otros modelos TTS de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

El propio autor sitúa la version Yazir v1 (9 MB) como referencia: la v0.1 de 2 MB es un 78,4 % mas pequena y conserva una duracion media de audio un 2,41 % diferente en la validacion. No se dispone de comparativas con modelos TTS generalistas.

## Limitaciones y advertencias

- La validacion reportada mide duracion y ausencia de silencio, no pronunciacion ni naturalidad; no hay evaluacion MOS ni comparativa perceptual.
- El modelo esta orientado a ingles, malayo y mandarin; el rendimiento fuera de esos idiomas y de sus variantes regionales no esta documentado.
- La alternancia de codigo se presenta como capacidad destacada, pero no se cuantifica su precision en mezclas de tres o mas lenguas.
- Ambiguedad de licencia: el modelo se declara Apache-2.0, pero la model card indica excepciones por fuentes upstream (CC BY-SA 4.0 de Wiktionary y lexicos de hokkien, CC BY 4.0 de fuentes cantonesas). Hay que revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de uso comercial.
- Se distribuye sin garantia ("AS IS") y Suarify no asume responsabilidad por su uso.
- Riesgo de alucinacion en el sentido de errores de pronunciacion o prosodia: no se documenta.
- El frontend y los diccionarios de pronunciacion no estan incluidos en el peso ONNX; el despliegue completo requiere dependencias adicionales.
- No se documentan sesgos conocidos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1
- Modelo original Yazir v1: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de voz compacta: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/resolve/main/samples/Yazir_2M.wav
- Comparativa A/B: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/resolve/main/samples/Yazir_AB.wav
- Revision de codigo, sumas de comprobacion y validacion: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-2mb-v0.1/blob/main/validation.json
