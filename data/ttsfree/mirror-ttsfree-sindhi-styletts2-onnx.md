# ttsfree/mirror-ttsfree-sindhi-styletts2-onnx

## Resumen

`ttsfree/mirror-ttsfree-sindhi-styletts2-onnx` es un repositorio espejo (mirror) que contiene los ficheros de inferencia del modelo de sínstesis de voz en sindhi `ttsfree/sindhi-styletts2-onnx`, un StyleTTS2 convertido a ONNX en precisión fp16. El espejo lo mantiene el proyecto TTSFree4U (https://ttsfree4u.vercel.app) para garantizar que las voces en navegador sigan funcionando si el repositorio original se mueve; no añade ninguna licencia nueva.

El modelo subyacente es un StyleTTS2 entrenado por sahillatif0 (`sahillatif0/sindhi-tts`, Apache-2.0) sobre el corpus AI4Bharat Rasa Sindhi (CC BY 4.0), inicializado desde StyleTTS2-LibriTTS. El repositorio pesa 0,2 GB y su único artefacto es `sindhi_styletts2_fp16.onnx` (166.494.684 bytes), verificado por SHA-256 contra la revisión fijada `dc1335bbba48bbdadbeb9d3392b1e587ec00d454` del repositorio origen.

Su relevancia es acotada: no es un modelo nuevo ni un lanzamiento de investigación, sino un artefacto de distribución reproducible para inferencia TTS en sindhi en WebGPU (fp16) y en CPU/WASM (grafo int8 upstream). Resulta útil para desarrolladores que necesiten una voz sintética en sindhi verificable por hash y con trazabilidad de licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (síntesis de voz neuronal; red no autorregresiva con modelo de estilo y discriminador, según la familia StyleTTS2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica: entrada de texto TTS, longitud no especificada) |
| Tipos de cuantizacion | fp16 (grafo ONNX incluido); int8 disponible en el grafo upstream para CPU/WASM |
| Idiomas soportados | sindhi (según el nombre y el corpus de entrenamiento; no declarado en la metadata del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`sindhi_styletts2_fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia StyleTTS2, un sistema de síntesis de voz neuronal que combina un generador acústico con condicionamiento de estilo y un discriminador adversarial; la tarjeta no detalla hiperparámetros, número de capas ni dimensiones internas. El artefacto publicado es una conversión a ONNX fp16 realizada por el proyecto TTSFree4U para inferencia en WebGPU, mientras que en CPU/WASM se emplea el grafo int8 del repositorio upstream.

El entrenamiento corresponde al modelo `sahillatif0/sindhi-tts`: StyleTTS2 inicializado (warm-start) desde StyleTTS2-LibriTTS y entrenado sobre el dataset AI4Bharat Rasa Sindhi (CC BY 4.0). El código de StyleTTS2 es MIT y el corpus LibriTTS es CC BY 4.0. El léxico de pronunciación proviene del repositorio del modelo (Apache-2.0) y el frontend G2P lo aporta el proyecto TTSFree4U. No se informa del número de tokens, horas de audio, composición del dataset, ni de si hubo RLHF/DPO (en TTS no aplica habitualmente). Tamaño de parámetros: no disponible.

## Capacidades

- Síntesis de voz (text-to-speech) en sindhi a partir de texto.
- Conversión de texto a fonemas mediante frontend G2P y léxico de pronunciación específicos del proyecto.
- Inferencia en navegador vía WebGPU (grafo fp16 ONNX) y en CPU/WASM (grafo int8 upstream).
- Control de estilo/expresividad propio de StyleTTS2 (condicionamiento de estilo), aunque la tarjeta no documenta el mecanismo expuesto en esta conversión.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento (etiquetas think inexistentes).
- Multilingüismo: no disponible; el artefacto está orientado exclusivamente a sindhi.

## Casos de uso

- Lectura de contenido en sindhi en aplicaciones web: integración del ONNX fp16 en un frontend WebGPU para leer artículos, noticias o documentación en sindhi sin depender de servicios en la nube.
- Accesibilidad web para hablantes de sindhi: convertir texto de interfaces, formularios o mensajes de error en voz, con inferencia local y verificación SHA-256 del modelo descargado.
- Automatización de locuciones en medios locales: generar audio para boletines, avisos institucionales o podcasts en sindhi a partir de guiones de texto, usando el grafo int8 en servidores CPU.
- Prototipado de asistentes de voz en sindhi: embebido en aplicaciones de escritorio o móvil mediante ONNX Runtime para pruebas de concepto de lectura en voz alta.
- Evaluación comparativa de TTS de bajos recursos: uso del modelo como línea base reproducible (hash y revisión fijados) frente a otros sistemas entrenados sobre Rasa Sindhi.
- Archivado y preservación de voces: el espejo garantiza la disponibilidad a largo plazo de un artefacto de voz en sindhi con trazabilidad de licencias (Apache-2.0, CC BY 4.0, MIT).
- Generación de material educativo: locuciones en sindhi para cursos, audiolibros breves o ejercicios de idioma, con procesamiento por lotes en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del modelo no incluye MOS, WER, RTF ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- Tamaño del artefacto: 166.494.684 bytes (~159 MiB) para el ONNX fp16; el repositorio completo ocupa 0,2 GB.
- VRAM estimada: no disponible de forma explícita; por el tamaño del fichero, la inferencia fp16 debería caber holgadamente en una GPU de consumo (estimación orientativa de menos de 1 GB de VRAM, no confirmada por el autor).
- GPU recomendadas: no disponible. El autor indica WebGPU para el grafo fp16 y CPU/WASM para el int8; no cita modelos concretos (A100, H100, RTX 4090, etc.).
- Caben en GPU de consumo: sí, previsiblemente cualquier GPU con soporte WebGPU dado el tamaño del grafo; sin datos oficiales de VRAM pico.
- Opciones de despliegue: ONNX Runtime (CPU/WASM con int8), navegador con WebGPU (fp16), y servidores con ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/mirror-ttsfree-sindhi-styletts2-onnx` | TTS StyleTTS2 ONNX (sindhi) | no disponible | no aplica | Apache-2.0 | Hugging Face (espejo) |
| `sahillatif0/sindhi-tts` | TTS StyleTTS2 (sindhi) | no disponible | no aplica | Apache-2.0 | Hugging Face |
| `ttsfree/sindhi-styletts2-onnx` | TTS StyleTTS2 ONNX (origen) | no disponible | no aplica | Apache-2.0 | Hugging Face |
| Otros TTS multilingües (p. ej. familia indic) | TTS neuronal | no disponible | no aplica | variable | no disponible en la información |

No se dispone de datos de rendimiento (MOS, WER, RTF) que permitan comparar estos sistemas; la única diferencia documentada entre el espejo y el origen es la fijación de revisión y la verificación SHA-256.

## Limitaciones y advertencias

- Es un espejo no modificado: no corrige ni mejora el modelo original; cualquier fallo o sesgo del modelo `sahillatif0/sindhi-tts` se hereda tal cual.
- Cobertura lingüística restringida a sindhi; no hay evidencia de soporte para otras lenguas ni de cambio de idioma.
- El frontend G2P y el léxico de pronunciación son específicos del proyecto TTSFree4U; el comportamiento fuera de ese pipeline no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento sobre Rasa Sindhi puede reflejar la distribución del corpus.
- Riesgo de alucinación acústica / pronunciaciones erróneas en palabras fuera del léxico: no cuantificado por el autor.
- Licencia: Apache-2.0 en el modelo y la conversión, pero los pesos derivan de StyleTTS2 (código MIT), StyleTTS2-LibriTTS (corpus LibriTTS CC BY 4.0) y Rasa Sindhi (CC BY 4.0); es necesario mantener la atribución a los autores originales.
- Los nombres de voz han sido asignados por el proyecto TTSFree4U, no por el autor original del modelo.
- Metadata incompleta en Hugging Face: pipeline no disponible, idiomas no declarados, 0 descargas y 0 likes en el momento de la consulta; conviene verificar el repositorio origen antes de usarlo en producción.
- El repositorio origen puede cambiar; el espejo está fijado a la revisión `dc1335bbba48bbdadbeb9d3392b1e587ec00d454`.

## Enlaces

- Repositorio espejo: https://huggingface.co/ttsfree/mirror-ttsfree-sindhi-styletts2-onnx
- Repositorio origen: https://huggingface.co/ttsfree/sindhi-styletts2-onnx
- Modelo base de sahillatif0: https://huggingface.co/sahillatif0/sindhi-tts
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- TTSFree (servicio relacionado): https://ttsfree.com/
- TTSFree India: https://ttsfree.in/
- TTSFree.net: https://ttsfree.net/en
