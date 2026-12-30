# ttsfree/bodo-tts-fs2-onnx

## Resumen
`ttsfree/bodo-tts-fs2-onnx` es un paquete de conversión a formato ONNX con cuantización int8 de un sistema de síntesis de voz (text-to-speech) en bodo, una lengua tibeto-birmana hablada en el noreste de la India. El modelo subyacente es `aaiiaxom/bodo-tts-aaii-fs2-mb`, desarrollado por AAII/Xobdo, que combina un acústico FastSpeech2 con un vocoder MB-MelGAN (multi-band MelGAN) entrenado sobre el corpus Rasa Bodo de AI4Bharat.

La contribución de este repositorio no es el entrenamiento del modelo, sino la exportación a ONNX con cuantización int8 del encoder, el decoder y el predictor de varianza, manteniendo el grafo fp32 del vocoder sin cambios. El objetivo es doble: reducir el tamaño del artefacto (el repositorio ocupa unos 0,1 GB) y permitir la descarga de un fichero fijado y verificado por SHA-256 desde el navegador dentro del proyecto TTSFree4U.

Es relevante porque demuestra una vía práctica para llevar TTS de largo recorrido a lenguas con pocos recursos: cuantización sobre ONNX para inferencia ligera en cliente, con licencia Apache-2.0 y procedencia trazable de los pesos originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (acústico no autorregresivo) + MB-MelGAN (vocoder multi-banda) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de texto, sin ventana de contexto) |
| Tipos de cuantizacion | int8 (encoder, decoder y predictor de varianza); vocoder en fp32 sin cuantizar |
| Idiomas soportados | bodo (lengua tibeto-birmana, India); no se indican otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (librería `onnx`) |

## Arquitectura y entrenamiento
FastSpeech2 es un modelo acústico no autorregresivo que predice secuencias de mel-espectrogramas a partir de texto, usando duraciones, tono (pitch) y energía como características de variación condicionada (el llamado predictor de varianza). En este flujo, el texto se convierte en fonemas mediante un frontend externo (no incluido en el repositorio) y el modelo genera el mel-espectrograma, que después pasa por un vocoder MB-MelGAN que lo transforma en forma de onda audible.

El modelo original fue entrenado con el corpus Rasa Bodo de AI4Bharat (licencia CC BY 4.0), y el código base procede de ESPnet (Apache-2.0), con un vocoder MB-MelGAN bajo licencia MIT-family. No se indican en la información disponible el número de tokens, horas de audio ni la composición detallada del dataset, ni si hubo etapas de ajuste con RLHF o DPO. La innovación técnica de este repositorio concreto es la conversión a ONNX con cuantización int8 de los tres componentes acústicos, dejando el vocoder en fp32 para preservar la calidad de la síntesis.

## Capacidades
- Síntesis de voz (text-to-speech) en bodo a partir de texto en ese idioma.
- Generación de mel-espectrogramas y conversión a audio mediante el vocoder MB-MelGAN.
- Modelo no autorregresivo, lo que permite inferencia rápida y determinista en longitud.
- Inferencia en ONNX Runtime, incluida la ejecución en navegador con fichero verificado por SHA-256.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- No se documenta capacidad multilingüe más allá del bodo.

## Casos de uso
- **Lectura de contenidos en bodo en el navegador**: el paquete ONNX int8 permite cargar el modelo en el cliente y reproducir texto seleccionado por el usuario sin servidor de inferencia, algo útil para webs educativas en lenguas minoritarias.
- **Accesibilidad para hablantes de bodo**: convertir avisos, formularios y textos administrativos a voz para usuarios con discapacidad visual o dificultades lectoras, aprovechando que el artefacto ocupa unos 0,1 GB.
- **Aplicaciones educativas de alfabetización**: síntesis de palabras y frases para ejercicios de lectura y pronunciación, con la ventaja de que el modelo es compacto y ejecutable offline.
- **Locución para contenido audiovisual en línea**: generar narración previa para vídeos o pódcasts en bodo sin coste de API, usando el vocoder fp32 para mantener calidad de audio.
- **Integración en pipelines de TTS de código abierto**: sustituir el backend de síntesis en herramientas como ESPnet o servicios self-hosted mediante runtime ONNX, reduciendo consumo de memoria frente a la versión fp32.
- **Investigación sobre TTS de bajos recursos**: base reproducible para estudiar el impacto de la cuantización int8 en lenguas con pocos datos, comparando el grafo int8 con el fp32 original del autor.
- **Servicios de IVR o mensajería en bodo**: generar respuestas de voz pregrabadas dinámicamente en entornos con recursos limitados, siempre que se añada un frontend de texto a fonemas adecuado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (aproximadamente 0,1 GB) cabe holgadamente en GPU de consumo y en CPU para los grafos int8, con el vocoder fp32 añadiendo una carga adicional moderada.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime (RTX 3060 y superiores, o GPUs integradas en portátiles) es suficiente por el tamaño del artefacto.
- Ejecución en consumer GPU: sí, cabe en GPU de gama media y baja, así como en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), otras plataformas compatibles con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ttsfree/bodo-tts-fs2-onnx` | FastSpeech2 + MB-MelGAN en ONNX int8 | repo ~0,1 GB | no aplica | Apache-2.0 | Hugging Face |
| `aaiiaxom/bodo-tts-aaii-fs2-mb` | FastSpeech2 + MB-MelGAN (fp32 original) | no disponible | no aplica | Apache-2.0 | Hugging Face |
| Alternativas TTS para bodo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio solo contiene los grafos ONNX; no incluye el frontend de texto a fonemas ni el tokenizador, que hay que obtener de otra fuente (ESPnet o el repositorio original de AAII/Xobdo).
- El vocoder se mantiene en fp32, por lo que la reducción de tamaño y de memoria es parcial frente a una cuantización completa.
- La cuantización int8 puede introducir artefactos audibles o pérdida de naturalidad; no hay evaluación publicada de comparación de calidad entre int8 y fp32.
- Soporte exclusivo del idioma bodo; no se documentan otros idiomas.
- La licencia Apache-2.0 aplica al paquete, pero los derechos de los pesos subyacentes permanecen en sus autores originales; el dataset Rasa Bodo está bajo CC BY 4.0, por lo que conviene revisar condiciones de atribución en usos comerciales.
- No hay benchmarks ni evaluación objetiva publicada; el rendimiento real debe validarse en propio entorno.
- No se ha documentado manejo de sesgos, riesgo de alucinación (en TTS, errores de pronunciación o entonación) ni límites de longitud de texto.

## Enlaces
- https://huggingface.co/ttsfree/bodo-tts-fs2-onnx
- https://huggingface.co/aaiiaxom/bodo-tts-aaii-fs2-mb
- https://ttsfree4u.vercel.app
- https://ttsfree.com/
- https://ttsfree.net/en
- https://ttsfree.in/
- No se han encontrado papers, repositorios de código ni demos adicionales específicos de este modelo en la información proporcionada.
