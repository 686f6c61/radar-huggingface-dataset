# pythainlp/MakHamTTS

## Resumen

MakHam (มะขาม) es una familia de modelos de síntesis de voz (text-to-speech) en tailandés desarrollada por PyThaiNLP, el proyecto de referencia para el procesamiento del lenguaje natural en tailandés. El modelo parte de la arquitectura multi-voz Kokoro-82M y la destila mediante el marco Paradee 1.1 hasta un modelo de una sola voz de tan solo 7,88 millones de parámetros, reduciendo el tamano de 325 MB a 8,07 MB en formato ONNX INT8. El objetivo es ofrecer un TTS tailandés de calidad, con fonología completa de los cinco tonos del idioma, que funcione sin GPU en servidores, CPUs, dispositivos de borde y navegadores web.

La relevancia del modelo reside en su eficiencia extrema: alcanza un factor de tiempo real (RTF) superior a 45x en un único hilo de CPU moderna, frente a las ~4,5x del Kokoro-82M base. Esto lo convierte en una opción viable para aplicaciones de producción con requisitos de latencia estrictos y recursos limitados, algo poco habitual en TTS de calidad para idiomas con sistemas tonales complejos como el tailandés.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en ONNX, y se acompana de un dataset verificado de más de 94.200 enunciados (~100 horas a 24 kHz) y de un conjunto de herramientas de entrenamiento en GitHub. La representación de estilo de voz femenina está integrada directamente en el grafo ONNX, eliminando la necesidad de tensores de voicepack externos en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TextStudent (`s+mlp`) + VDecoder (`v2`), destilada de StyleTTS2 + iSTFTNet (Kokoro-82M) |
| Parametros totales | 7.877.918 (~7,88 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada por fonemas, vocabulario de 115 tokens) |
| Tipos de cuantizacion | INT8 (8,07 MB) y FP32 (33,17 MB) en ONNX |
| Idiomas soportados | tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y FP32), config.json |
| Frecuencia de muestreo | 24.000 Hz |
| Vocabulario | 115 tokens (5 tonos) |
| Voicepack externo | no requerido (estilo embebido en el grafo) |
| Modelo base | hexgrad/Kokoro-82M |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

MakHam emplea una arquitectura destilada compuesta por un módulo `TextStudent` (con configuración `s+mlp`) y un `VDecoder` (versión `v2`), que sustituye al esquema StyleTTS2 + iSTFTNet del Kokoro-82M original. La destilación se realiza mediante el marco Paradee 1.1, descrito en el artículo arXiv:2610.06817, que convierte un modelo multi-voz de 82 M de parámetros en un modelo de una sola voz de ~8 M. La representación de estilo acústico femenino se integra directamente en el grafo ONNX, de modo que no se necesita ningún tensor `ref_s` externo ni segmentación dinámica en tiempo de ejecución.

El entrenamiento parte de un dataset verificado de más de 94.200 enunciados (~100 horas de audio a 24 kHz) procedente de Wikipedia en tailandés, registros conversacionales, corpus con cambio de código y Common Voice. Los datos se filtraron mediante controles automáticos de calidad: recorte por duración (>2,0 s), verificación de hablante con ECAPA-TDNN de SpeechBrain y puntuación de consistencia CER con Whisper. El modelo Kokoro base se entrenó con StyleTTS2 en dos etapas y ajuste adversarial de prosodia con WavLM SLM; posteriormente se destiló con Paradee 1.1. La fonología de cinco tonos se gestiona con FastThaiG2P, que convierte texto tailandés a fonemas IPA y luego a los 115 tokens del vocabulario Kokoro, con representación explícita de tonos (→ medio, ↓ bajo, ↘ descendente, ↑ alto, ↗ ascendente).

## Capacidades

- Síntesis de voz en tailandés con fonología completa de cinco tonos.
- Voz femenina natural, entrenada con datos conversacionales, de noticias y de habla cotidiana.
- Conversión de texto a fonemas mediante FastThaiG2P (G2P tailandés) e integración con el vocabulario Kokoro de 115 tokens.
- Control de velocidad de habla mediante el parámetro `speed` en la inferencia.
- Despliegue autónomo en ONNX Runtime sin dependencia de GPU ni de tensores de voz externos.
- Ejecución en servidores, CPUs, dispositivos de borde y navegadores web.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada al tailandés; no se documentan otros idiomas.

## Casos de uso

- Lectura de noticias y artículos: el modelo sintetiza texto tailandés con prosodia tonal correcta, adecuado para servicios de lectura automática de contenido periodístico o de Wikipedia, gracias a su entrenamiento con datos de noticias y su manejo explícito de los cinco tonos.
- Asistentes de voz para atención al cliente: al ejecutarse a más de 45x RTF en CPU, puede generar respuestas habladas en tiempo real dentro de sistemas de IVR o chatbots telefónicos sin necesidad de GPU.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla y aplicaciones de lectura de documentos en tailandés, con despliegue en dispositivos de bajo consumo.
- Síntesis en el navegador: el formato ONNX INT8 de 8 MB permite ejecutar el modelo en web mediante ONNX Runtime Web, habilitando funcionalidades de voz en aplicaciones web sin backend de inferencia.
- Sistemas embebidos y dispositivos de borde: su tamano reducido y su ejecución en CPU lo hacen apto para altavoces inteligentes, terminales de información y dispositivos IoT con recursos limitados.
- Generación de audiolibros y contenido formativo: producción por lotes de audio en tailandés a 24 kHz con una velocidad muy superior a la del tiempo real, reduciendo costes de síntesis a gran escala.
- Localización de contenidos: doblaje automático de materiales educativos o corporativos al tailandés con una voz consistente y natural.

## Benchmarks y rendimiento

| Propiedad | MakHam Paradee (INT8) | MakHam Paradee (FP32) | Kokoro-82M Thai Base |
|---|---|---|---|
| Parámetros | 7.877.918 (~7,88 M) | 7.877.918 (~7,88 M) | ~82.000.000 (~82 M) |
| Tamano del modelo | 8,07 MB | 33,17 MB | 325,5 MB |
| Arquitectura | TextStudent (`s+mlp`) + VDecoder (`v2`) | TextStudent (`s+mlp`) + VDecoder (`v2`) | StyleTTS2 + iSTFTNet |
| Frecuencia de muestreo | 24.000 Hz | 24.000 Hz | 24.000 Hz |
| Vocabulario | 115 tokens (5 tonos) | 115 tokens (5 tonos) | 115 tokens (5 tonos) |
| Voicepack requerido | No (embebido) | No (embebido) | Sí (`ref_s` [510, 1, 256]) |
| Velocidad (CPU) | ~45x tiempo real | ~28x tiempo real | ~4,5x tiempo real |

No se han publicado resultados de benchmarks objetivos de calidad de audio (MOS, CER de síntesis, etc.) en la información disponible; los datos anteriores son de tamano y velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo INT8 de 8,07 MB cabe holgadamente en memoria RAM de cualquier sistema.
- GPU recomendadas: no necesarias; el modelo está optimizado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; el requisito real es CPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), ONNX Runtime Web para navegadores, y cualquier entorno que soporte ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: ~45x tiempo real en un único hilo de CPU moderna con INT8; ~28x con FP32. Es decir, un segundo de audio se genera en aproximadamente 22 ms (INT8) o 36 ms (FP32) en un solo hilo.
- Dependencias: `onnxruntime`, `soundfile`, `huggingface_hub` y FastThaiG2P (instalable desde el repositorio de awslabs).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Velocidad CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakHam Paradee (INT8) | ~7,88 M | fonemas (vocab 115) | ~45x RTF | Apache 2.0 | Hugging Face + ONNX |
| Kokoro-82M Thai Base | ~82 M | fonemas (vocab 115) | ~4,5x RTF | Apache 2.0 (Kokoro) | Hugging Face |
| Kokoro-82M original (hexgrad) | ~82 M | fonemas | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y su versión original, ya que no se dispone de datos de otros TTS tailandeses en la información proporcionada. MakHam destaca por su reducción de tamano (~10x menor que Kokoro-82M) y su mayor velocidad (~10x en CPU), a costa de ser un modelo de una sola voz y un solo idioma.

## Limitaciones y advertencias

- Modelo de una sola voz (femenina) y un solo idioma (tailandés); no soporta cambio de hablante ni otros idiomas.
- No se han publicado métricas de calidad perceptual (MOS) ni evaluaciones formales de naturalidad en la información disponible.
- Riesgo de errores de pronunciación en palabras fuera del vocabulario o en texto con cambio de código no cubierto por FastThaiG2P.
- La calidad depende de la corrección de la conversión G2P; texto ambiguo o con tonos mal transcritos puede producir prosodia incorrecta.
- El dataset de entrenamiento incluye datos de Common Voice y Wikipedia, por lo que puede heredar sesgos de esos corpus (registro, variedad dialectal).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el modelo según el BibTeX de la model card.
- No es un modelo de lenguaje: no realiza razonamiento, tool calling ni generación de texto; su uso está limitado a síntesis de voz.
- El despliegue requiere FastThaiG2P como dependencia externa para la conversión de texto a fonemas.
- La fecha de creación del repositorio (2026) y el artículo referenciado (arXiv:2610.06817) deben verificarse antes de su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pythainlp/MakHamTTS
- Dataset: https://huggingface.co/datasets/pythainlp/MakHamTTS-dataset
- Demo online: https://github.wannaphong.com/MakHamTTS/webdemo/
- Código y suite de entrenamiento: https://github.com/wannaphong/MakHamTTS
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Artículo Paradee: https://arxiv.org/abs/2610.06817
- FastThaiG2P: https://github.com/awslabs/FastThaiG2P
- PyThaiNLP: https://github.com/PyThaiNLP/pythainlp
