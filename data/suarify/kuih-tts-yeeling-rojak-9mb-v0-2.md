# Suarify/kuih-tts-yeeling-rojak-9mb-v0.2

## Resumen

`kuih-tts-yeeling-rojak-9mb-v0.2` es un modelo text-to-speech (TTS) en formato ONNX int8 de tan solo 9,27 MB, publicado por Suarify como parte del proyecto abierto Kuih TTS. Su objetivo es sintetizar voz con la voz de referencia Yeeling (v0.2) a partir de texto mixto en ingles, bahasa Malaysia (BM) y chino (ZH), el fenomeno conocido como rojak, con una huella extremadamente reducida.

Se trata de un modelo estudiante destilado a partir de un teacher v1.1 afinado sobre la voz de referencia. La novedad de la v0.2 es que la etapa de sonido (sound stage) del estudiante se reentreno con grabaciones reales de la voz de referencia (3,7 h de audio, 90 minutos de GPU) en lugar de copiar el audio del teacher, lo que elimino gran parte del ruido percibido en la v0.1.

Es relevante porque demuestra que es posible desplegar un TTS multilingue en un fichero de 9 MB con ONNX Runtime, ejecutable en una sola hebra de CPU a velocidad mayor que tiempo real (~18-27x realtime), lo que habilita sintesis de voz local en dispositivos de borde sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estudiante destilado de un teacher v1.1 (red TTS neuronal; detalles especificos no disponibles), con etapa de sonido entrenada sobre audio real |
| Parametros totales | No disponible (repo de 0,0 GB, checkpoint int8 de 9,27 MB) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (modelo TTS; entrada `input_ids` int64 [1,T]) |
| Tipos de cuantizacion | int8 ONNX (un MatMul mantenido en fp16) |
| Idiomas soportados | Ingles, bahasa Malaysia (BM) y chino (ZH) en modalidad rojak (mezcla de idiomas); otros idiomas no disponibles |
| Licencia | Apache-2.0 (con upstream CC BY-SA 4.0 Wiktionary/Hokkien y CC BY 4.0 Cantonese segun el proyecto) |
| Formato de pesos | ONNX (int8, un MatMul fp16) |
| Frecuencia de salida | 24 kHz mono |
| Velocidad de inferencia | ~18-27x tiempo real en 1 hebra de CPU |

## Arquitectura y entrenamiento

El modelo sigue un esquema de destilacion de dos etapas con un teacher v1.1 afinado sobre la voz de referencia. El teacher aporto las palabras, el timing, el pitch y el acento, mientras que la etapa de sonido del estudiante se reentreno en una segunda fase sobre 3,7 h de grabaciones reales de la voz de referencia, en lugar de replicar el audio del teacher. Segun la model card, el ruido percibido en v0.1 provenia del propio decoder del teacher, de modo que sustituir el audio sintetico por audio real elimino esa fuente de distorsion.

La entrada del modelo es `input_ids` (int64, forma [1,T]) con el vocabulario de v1.1 tras el procesamiento local, y un tensor `speed` (float32, forma [1]) para controlar la velocidad de habla. La salida es audio mono a 24 kHz. El entrenamiento completo de la etapa de sonido consumio 90 minutos de GPU. No se especifica la arquitectura interna (tipo de decoder, atencion o tamanos de capa) en la informacion disponible.

## Capacidades

- Sintesis de voz (TTS) a partir de texto en modalidad rojak (mezcla de ingles, BM y chino).
- Generacion de audio a 24 kHz mono con control de velocidad mediante el tensor `speed`.
- Ejecucion en CPU con ONNX Runtime, sin necesidad de GPU, a ~18-27x tiempo real en una sola hebra.
- Inferencia local en dispositivos de borde gracias al tamano int8 de 9,27 MB.
- Soporte de pipeline reproducible con `onnxruntime`, `soundfile`, `numpy` y `misaki==0.9.4` junto con utilidades de segmentacion y fonemas para mandarin.
- No dispone de tool calling, agentes, vision, audio input ni razonamiento multi-paso: es un modelo especifico de TTS.

## Casos de uso

- **Aplicaciones de voz en el dispositivo (on-device)**: al ocupar 9,27 MB y ejecutarse en CPU a mayor velocidad que tiempo real, puede integrarse en moviles o dispositivos IoT para leer notificaciones en voz de la referencia sin enviar texto a la nube.
- **Avisos y anuncios multilingues en Malasia/Singapur**: la combinacion rojak EN/BM/ZH cubre frases reales como la del ejemplo de la model card ("我帮你check一下，kalau boleh, I call you back later lah."), adecuada para mensajeria y respuestas automaticas en contextos bilingues o trilingues.
- **Sistemas de atencion al cliente por voz en call center**: sintetiza respuestas de agente con una voz consistente y control de velocidad, integrable en flujos IVR con encolamiento de texto generado por un LLM.
- **Locucion automatica de contenido traducido**: conversion de guiones en multiples idiomas manteniendo la misma voz, util para doblaje y generacion de audiolibros breves o noticias.
- **Prototipado rapido de TTS en pipelines de CI**: el modelo se carga con ONNX Runtime y `synth.py` permite validar frases de prueba sin infraestructura GPU, adecuado para pruebas de regresion de audio.
- **Accesibilidad y lectura de interfaz**: lectura de notificaciones, correos o mensajes en pantalla para usuarios con discapacidad visual, con velocidad ajustable mediante `speed`.
- **Generacion de datos de audio sintetico para entrenamiento**: produccion rapida de muestras con una voz concreta para pruebas de ASR o sistemas de verificacion de altavoz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta dos metricas tecnicas:

| Metrica | v0.1 | v0.2 |
|---|---|---|
| Frame flutter 40 Hz (dB) | 6,7 | 3,4 |
| Frame flutter 80 Hz (dB) | 8,8 | 1,6 |
| Frame flutter 120 Hz (dB) | 11,0 | 3,2 |
| Velocidad (1 hebra CPU) | no disponible | ~18-27x realtime |
| Tamano del checkpoint | no disponible | 9,27 MB (int8 ONNX) |

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el checkpoint int8 de 9,27 MB cabe en memoria RAM de cualquier dispositivo actual.
- **GPU recomendadas**: innecesarias. El autor especifica ejecucion en CPU.
- **Consumer GPU**: no aplica; no hay dependencia de GPU, por lo que funciona en cualquier portatil o placa embebida con soporte de ONNX Runtime.
- **Opciones de despliegue**: ONNX Runtime (referencia oficial mediante `synth.py`), integrable en otras runtimes compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados**: ~18-27x tiempo real en una sola hebra de CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| kuih-tts-yeeling-rojak-9mb-v0.2 | int8 ONNX 9,27 MB | EN/BM/ZH (rojak) | Apache-2.0 | TTS destilado, ejecucion CPU, 24 kHz |
| Alternativas TTS open source como Piper, Coqui XTTS o VITS | Pesos tipicamente decenas o cientos de MB | Variable | Variable | No hay comparativa directa publicada en la informacion disponible |

No se dispone de datos comparativos especificos frente a otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- **Calidad del tono en mandarin**: el tono 2 del mandarin no sube lo suficiente, segun los problemas conocidos del autor.
- **Dependencia del teacher**: el pitch y el timing aun provienen del lado de texto entrenado con el teacher, lo que puede limitar la naturalidad frente a un modelo entrenado de extremo a extremo.
- **Idiomas limitados**: solo cubre la mezcla EN/BM/ZH; no hay evidencia de uso fuera de ese conjunto, y el propio autor no declara un listado formal de idiomas.
- **Voz unica**: el modelo esta especializado en una unica voz de referencia (Yeeling v0.2); no permite clonar voces nuevas.
- **Riesgo de alucinacion y artefactos**: aunque los indicadores de flutter mejoraron, la evaluacion es subjetiva ("owner listening"), no hay metricas MOS ni benchmarks publicados.
- **Licencia y fuentes upstream**: el proyecto declara Apache-2.0, pero ha de verificarse el NOTICE del repositorio GitHub por las fuentes con licencias CC BY-SA 4.0 y CC BY 4.0 (Wiktionary, lexicos Hokkien, fuentes canto).
- **Sin garantia**: el modelo se distribuye "AS IS"; Suarify no ofrece garantias ni cobertura de responsabilidad por su uso.
- **Ausencia de validacion de produccion**: el modelo se publico el 20 de diciembre de 2026, tiene 0 descargas y 0 likes en el momento de la consulta; no existe evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.2/resolve/main/samples/ (ficheros L1, M2, N1, N2, N3, N4, N5, X2, X6, Z1 en formato WAV)
