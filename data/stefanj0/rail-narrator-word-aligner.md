# stefanj0/rail-narrator-word-aligner

## Resumen

Rail Narrator word aligner es un componente de alineamiento forzado de palabras (forced alignment) derivado de CohereLabs/cohere-transcribe-2.0-nano. Lo publica el desarrollador stefanj0 como parte del proyecto Rail Narrator, una aplicación que lee un PDF en voz alta y resalta cada palabra a medida que se pronuncia. El modelo no transcribe: recibe un guion de texto conocido y el audio correspondiente, y devuelve la posición temporal de cada palabra dentro del audio.

Técnicamente es un recorte del export ONNX de Cohere Transcribe 2 Nano: conserva el encoder hasta la capa 18 y las dos cabezas de alineamiento, y elimina el decoder y las capas posteriores del encoder, que el alineamiento nunca lee. No se reentrena ningún peso; solo se recorta el grafo y se convierte a fp16 lo que el export guardaba en fp32. El resultado son unos 0,2 GB de pesos en formato ONNX.

Su relevancia es acotada pero concreta: ofrece un alineador de palabras empaquetado, reproducible (digests SHA-256 publicados) y con licencia Apache 2.0, pensado para integrarse en aplicaciones de lectura sincronizada, subtitulado o karaoke. No es un modelo de propósito general ni compite con ASR completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (recorte de Cohere Transcribe 2 Nano hasta la capa 18) con dos cabezas de alineamiento |
| Parametros totales | no disponible (pesos ONNX: encoder 202.005.504 bytes + heads 27.015.434 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk length configurable en `aligner.json`) |
| Tipos de cuantizacion | fp16 en los pesos del encoder (ensanchados a fp32 al cargar el grafo); cabezas en el formato del export |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder.onnx.data`, `heads.onnx`) |

## Arquitectura y entrenamiento

El modelo es un recorte del export ONNX `whisperian/cohere-transcribe-2.0-nano-onnx` (revision `0f160e83...`), a su vez export del modelo original `CohereLabs/cohere-transcribe-2.0-nano` (revision `1ea4724e...`). La receta de construcción, `tools/cohere-aligner-model.py` del repositorio Rail Narrator (bundle `nano-1ea4724e-l18-fp16/1`), aplica dos cambios sin reentrenar: elimina el decoder, su inicializador de caché y las capas del encoder posteriores a la decimoctava, y convierte a 16 bits los pesos que el export guardaba en 32, ensanchándolos al cargar el grafo (diferencia máxima de 3e-8 respecto al export). Dos ejecuciones de la receta producen los mismos bytes.

El pipeline de inferencia sigue el método de alineamiento forzado de Hugging Face Transformers para este modelo: extracción de características log-mel con las tablas propias del modelo (`frontend.f32`), paso por el encoder hasta las capas 8 y 18, y dos cabezas que producen una puntuación por etiqueta cada 80 ms y puntuaciones de inicio y fin de palabra cada 10 ms. Primero se busca la mejor ruta a través de las etiquetas del guion a 80 ms y después se ajustan los bordes de cada palabra a las fronteras más probables en la resolución de 10 ms. El tokenizador es el vocabulario byte-pair del modelo original (`tokenizer.json`).

## Capacidades

- Alineamiento forzado de palabras: dado un guion de texto y su audio, devuelve la posición temporal de inicio y fin de cada palabra.
- Resolución temporal de 10 ms para los bordes de palabra y de 80 ms para la ruta de etiquetas.
- Procesamiento por fragmentos (chunk length definido en `aligner.json`) con límites de desplazamiento de borde configurables.
- Integración con ONNX Runtime; el proyecto de referencia lo implementa en C# (`CohereForcedAligner`) con tests contra la implementación de referencia de Transformers.
- No soporta tool calling, agentes, visión, audio generativo ni transcripción: carece de decoder.

## Casos de uso

- Lectura sincronizada de documentos: una aplicación recibe el PDF, sintetiza o reproduce su audio y usa el alineador para resaltar cada palabra mientras se pronuncia, que es exactamente el caso de Rail Narrator.
- Subtitulado con guion previo: cuando se dispone de la transcripción exacta (guiones de vídeo, locuciones, audiolibros), el alineador genera marcas de tiempo por palabra para subtítulos karaoke sin necesidad de un ASR completo.
- Audiolibros y narración: sincronizar el texto de un capítulo con su versión narrada para ofrecer seguimiento de lectura o búsqueda por posición de audio.
- Verificación de locuciones: comprobar si una grabación sigue el guion previsto comparando los tiempos alineados con los esperados en produccion de audio.
- Accesibilidad: resaltado palabra a palabra en herramientas de lectura asistida para personas con dificultades de lectura.
- Evaluación de motores TTS: alinear la salida de un sintetizador con el texto de entrada para medir duraciones por palabra y detectar omisiones o repeticiones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Distancia mediana de inicio de palabra frente a Montreal Forced Aligner | 10 ms |
| Corpus de evaluacion | 495 pasajes (61 minutos) de narracion en ingles de dos motores de sintesis |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el unico dato es la concordancia entre alineadores citada por el autor, que el propio autor advierte que no es una medida de precision absoluta.

## Requisitos de hardware

- VRAM estimada: el encoder son unos 202 MB en fp16 y las cabezas unos 27 MB; la inferencia completa cabe holgadamente en menos de 1 GB, incluyendo buffers de activaciones.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo: sí, en practicamente cualquier GPU consumer moderna, y también puede ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (C#, Python, C++), con posibilidad de exportar a TensorRT u OpenVINO; no es compatible con vLLM, llama.cpp ni Ollama, que esperan formatos y arquitecturas de generacion de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stefanj0/rail-narrator-word-aligner | Alineador forzado (recorte de encoder + cabezas) | no disponible (aprox. 230 MB en ONNX) | no disponible | Apache 2.0 | Hugging Face, ONNX |
| Montreal Forced Aligner | Alineador forzado clasico (HMM/GMM) | no aplica | no aplica | MIT | Codigo abierto, ampliamente usado |
| CohereLabs/cohere-transcribe-2.0-nano | ASR completo (encoder + decoder) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| whisperX / wav2vec2 forced aligners | Alineadores forzados basados en wav2vec2 | variable | no aplica | variable (MIT/Apache) | Codigo abierto |

Frente al Montreal Forced Aligner, el modelo de Rail Narrator es mas ligero de desplegar en entornos ONNX y no necesita diccionarios de pronunciacion, aunque el autor solo ha medido concordancia con MFA en ingles. Frente a whisperX, no requiere un ASR previo porque asume que el guion ya se conoce.

## Limitaciones y advertencias

- No transcribe: al carecer de decoder, no puede generar texto a partir de audio.
- No detecta desajustes entre audio y guion: coloca cualquier guion que se le dé, aunque el audio no lo pronuncie, y sus puntuaciones no son una confianza utilizable.
- Evaluado solo en ingles y con narracion de dos motores de sintesis; su comportamiento con voz humana espontanea, acentos o ruido no esta documentado.
- La metrica publicada (10 ms de mediana frente a MFA) mide concordancia entre alineadores, no precision real.
- El recorte a la capa 18 y la conversion a fp16 se validaron contra el export original, pero no hay evaluacion independiente del impacto en casos límite.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de un proyecto personal sin adopcion comunitaria verificable.
- Licencia Apache 2.0 permite uso comercial, pero `NOTICE.md` debe conservarse por los cambios realizados sobre el trabajo de Cohere Labs y whisperian.

## Enlaces

- Hugging Face: https://huggingface.co/stefanj0/rail-narrator-word-aligner
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export ONNX intermedio: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
- Repositorio Rail Narrator: https://github.com/sjvrensburg/rail-narrator
