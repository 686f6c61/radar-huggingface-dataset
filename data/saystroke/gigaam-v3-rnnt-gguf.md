# Saystroke/gigaam-v3-rnnt-gguf

## Resumen

GigaAM v3 RNN-T en formato GGUF es una redistribución del modelo de reconocimiento automático del habla GigaAM v3 de ai-sage, convertido a GGUF por el usuario handy-computer y publicado en el repositorio Saystroke/gigaam-v3-rnnt-gguf. Está pensado para transcripción de audio en ruso una vez finalizada la grabación ("transcription after recording") y se ejecuta localmente mediante el motor transcribe.cpp dentro de la aplicación Saystroke.

El modelo cuenta con 222 millones de parámetros y se distribuye en cuantización Q8_0 con un peso en disco de 273,0 MB. Su relevancia radica en ofrecer una alternativa ligera y ejecutable en CPU o GPU de consumo para transcripción en ruso con marcas de tiempo, sin depender de servicios en la nube.

La ficha recoge únicamente los datos disponibles en la información proporcionada; los apartados sin datos verificables se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) sobre el modelo base GigaAM v3; detalles internos no disponibles |
| Parametros totales | 221.883.426 (222M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero gigaam-v3-rnnt-Q8_0.gguf) |

Datos adicionales: tamaño del repo 0,3 GB; tamaño del fichero 273,0 MB; SHA-256 del fichero `130d54450be2922144b265d90d453b781fc2b5adaee52a16954b00f3686201f7`; pipeline automatic-speech-recognition; runtime transcribe.cpp; funciones: timestamps.

## Arquitectura y entrenamiento

Se trata de una cuantización Q8_0 a GGUF del modelo ai-sage/GigaAM-v3 en su variante RNN-T (Recurrent Neural Network Transducer), una arquitectura de transducer empleada habitualmente para reconocimiento de voz end-to-end, que combina un encoder acústico, un predictor y una red de unión para alinear audio y texto. La información proporcionada no detalla la composición interna del encoder ni el número exacto de capas.

No se dispone de datos sobre el volumen de tokens de audio, la composición del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas específicas del modelo base. La conversión a GGUF fue realizada por handy-computer y redistribuida sin cambios por Saystroke; la model card indica que Saystroke no ha reproducido de forma independiente las métricas publicadas.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso.
- Transcripción posterior a la grabación ("transcription after recording").
- Generación de marcas de tiempo (timestamps) en la transcripción.
- Ejecución local mediante transcribe.cpp.
- Integración en la aplicación Saystroke (sección Models: buscar "GigaAM v3 RNN-T", descargar y usar).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni otros idiomas distintos del ruso.

## Casos de uso

- Transcripción local de notas de voz en ruso: el modelo procesa el audio grabado y devuelve el texto con marcas de tiempo, ejecutándose en el equipo del usuario sin enviar datos a la nube.
- Subtitulado de vídeos en ruso: los timestamps permiten alinear fragmentos de texto con intervalos del audio para generar subtítulos.
- Actas de reuniones en ruso: transcripción de grabaciones completas una vez finalizada la sesión, con soporte de marcas temporales para localizar intervenciones.
- Archivado y búsqueda de contenido hablado: convertir grabaciones en texto indexable para búsqueda posterior en herramientas internas.
- Aplicaciones de escritorio de dictado o productividad: integración mediante transcribe.cpp en herramientas que transcriben tras detener la grabación (flujo descrito por Saystroke).
- Prototipado de pipelines ASR en ruso: al ser un GGUF de 273 MB ejecutable localmente, sirve para pruebas de concepto y validación de calidad antes de escalar a modelos mayores.
- Procesamiento por lotes en equipos sin GPU dedicada: el tamaño reducido y la cuantización Q8_0 facilitan la inferencia en CPU, aunque no se publican cifras de rendimiento.

## Benchmarks y rendimiento

La model card incluye una medición de tasa de error de palabra (WER) procedente de mediciones upstream para esta cuantización, no reproducida de forma independiente por Saystroke:

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · ru | 8,08% |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El fichero GGUF Q8_0 ocupa 273,0 MB en disco; la model card advierte de que hay que reservar memoria adicional para el motor (transcribe.cpp) y los búferes de audio.
- GPU recomendadas: no disponible. Por tamaño (222M parámetros en Q8_0), el modelo es apto para GPU de consumo, pero la información no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, por tamaño de pesos (273,0 MB); no se detallan GPUs concretas ni requisitos mínimos.
- Opciones de despliegue: transcribe.cpp (runtime indicado en la model card) y la aplicación Saystroke. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Saystroke/gigaam-v3-rnnt-gguf | 222M | no disponible | ru | MIT | GGUF (Q8_0) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta para este modelo ASR; las métricas de WER (8,08% en FLEURS ru) indican errores de transcripción, no necesariamente de contenido inventado.
- Limitaciones de idioma: el modelo solo declara soporte para ruso (ru).
- Licencia: el repositorio declara licencia MIT, pero la model card advierte de que el modelo tiene su propia licencia, separada de la aplicación Saystroke (MIT). Conviene revisar el fichero LICENSE y NOTICE del repositorio antes de uso comercial.
- Verificación: las métricas publicadas no han sido reproducidas de forma independiente por Saystroke; además, la cuantización Q8_0 procede de una conversión de terceros (handy-computer).
- Memoria: la model card advierte de que el tamaño de descarga es el tamaño en disco y que hay que reservar memoria adicional para el motor y los búferes de audio.
- Contexto: no se dispone de datos sobre la longitud máxima de audio procesable en una sola pasada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Saystroke/gigaam-v3-rnnt-gguf
- Descarga del GGUF: https://huggingface.co/Saystroke/gigaam-v3-rnnt-gguf/resolve/main/gigaam-v3-rnnt-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/gigaam-v3-rnnt-gguf/blob/main/LICENSE
- Créditos (NOTICE): https://huggingface.co/Saystroke/gigaam-v3-rnnt-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/ai-sage/GigaAM-v3
- Conversión GGUF original de handy-computer: https://huggingface.co/handy-computer/gigaam-v3-rnnt-gguf/blob/8f30356b4607ae2d79353ab7dc9e5eea6dc46b48/README.md
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
