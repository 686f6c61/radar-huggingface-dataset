# Saystroke/gigaam-v3-e2e-ctc-gguf

## Resumen
GigaAM v3 E2E-CTC en formato GGUF es una redistribución del modelo de reconocimiento automático de voz (ASR) ai-sage/GigaAM-v3 de Sber/SaluteDev, cuantizado a Q8_0 y empaquetado para el runtime transcribe.cpp. El repositorio, publicado por el usuario Saystroke bajo licencia MIT, contiene un único fichero GGUF de 272,2 MB (0,3 GB de tamaño total del repo) con 220.889.985 parámetros según los metadatos del Hub. El modelo está orientado a la transcripción de audio en ruso (código de idioma `ru`) y se integra en la aplicación Saystroke como modelo descargable de transcripción local.

El modelo resuelve el problema de la transcripción offline en ruso en equipos de usuario, sin depender de servicios en la nube: la model card describe el uso como "transcription after recording", es decir, se graba y al detener la grabación se obtiene la transcripción, con inferencia ejecutada en el propio ordenador. Es relevante por su tamaño compacto (221M parámetros en Q8_0), la disponibilidad de marcas de tiempo y su formato GGUF compatible con un runtime específico, lo que facilita el despliegue local en CPU o GPU modesta.

La ficha se basa en la información pública del repositorio y de la model card; los datos no publicados (arquitectura exacta, composición del dataset, cuantizaciones adicionales) se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR end-to-end con cabecera CTC, según el nombre del repositorio; no se detalla en la model card) |
| Parametros totales | 220.889.985 (221M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; no se especifica duración máxima de audio) |
| Tipos de cuantizacion | Q8_0 (único fichero publicado: `gigaam-v3-e2e-ctc-Q8_0.gguf`) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Runtime | transcribe.cpp |
| Tarea (pipeline) | automatic-speech-recognition |
| Features | timestamps |
| Modelo base | ai-sage/GigaAM-v3 |
| Modelo base (relación) | quantized |
| Tamano del repo | 0,3 GB (fichero GGUF de 272,2 MB) |
| SHA-256 del fichero | `9ccce4750dc813a493d96ca15ee251712bedec15ac9a02fa3d2bd732f08ae5eb` |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo más allá de la indicación derivada del nombre del repositorio: se trata de un sistema ASR end-to-end con CTC (E2E-CTC) del proyecto GigaAM v3. La información disponible no detalla el número de capas, el tipo de encoder, la dimensión de embeddings ni si se usa atención lineal u otra variante. Tampoco se especifican los datos de entrenamiento (número de tokens de audio, composición del corpus, si hubo etapas de RLHF/DPO, que en un modelo ASR no son aplicables del mismo modo que en un LLM).

Lo que sí se documenta es el proceso de conversión y empaquetado: el GGUF de este repositorio es la conversión a GGUF de ai-sage/GigaAM-v3 realizada por Handy, redistribuida sin cambios por Saystroke, y cuantizada en Q8_0. El runtime objetivo es transcribe.cpp, que consume el fichero GGUF y produce transcripciones con marcas de tiempo. La evaluación de calidad que aparece en la model card remite a mediciones del propio autor original de la conversión, no reproducidas de forma independiente por Saystroke.

## Capacidades
- Reconocimiento automático de voz (ASR) para ruso (`ru`): transcripción de audio a texto.
- Generación de marcas de tiempo (timestamps) en la transcripción, según la fila "Features" de la model card.
- Modo de uso "transcription after recording": detener la grabación desencadena la transcripción; la inferencia se ejecuta localmente en el equipo.
- Integración con la aplicación Saystroke (menú Models, búsqueda de "GigaAM v3 E2E-CTC", descarga y uso).
- Ejecución mediante transcribe.cpp a partir de un GGUF Q8_0 de 272,2 MB.
- No se documentan capacidades de traducción, diarización de hablantes, visión, audio generativo, tool calling, agentes ni modo de razonamiento.

## Casos de uso
- **Transcripción local de reuniones en ruso**: el modelo procesa grabaciones posteriormente (transcription after recording) y devuelve texto con marcas de tiempo, útil para actas o búsqueda dentro de audio sin enviar datos a servidores externos.
- **Subtitulado y notas de voz en aplicaciones de escritorio**: las marcas de tiempo permiten alinear fragmentos de audio con subtítulos o crear índices temporales navegables en reproductores y herramientas de notas.
- **Dictado por voz offline**: al ser un GGUF Q8_0 de 272,2 MB ejecutable con transcribe.cpp, encaja en asistentes de escritura por dictado que requieren funcionamiento sin conexión y baja huella en disco.
- **Procesado de entrevistas y contenido periodístico**: transcripción de material en ruso en equipos de redacción, con un fichero de pesos único y verificación de integridad mediante SHA-256 para auditar el artefacto.
- **Preservación de audio institucional**: transcripción por lotes de archivos de audio en ruso para generar texto buscable, aprovechando el tamaño reducido del modelo para ejecutarlo en máquinas sin GPU dedicada.
- **Punto de partida para experimentación con ASR en español/euskera/ruso comparado**: siendo un modelo abierto con pesos GGUF y licencia MIT, sirve de línea base reproducible (WER de 5,5 % en FLEURS ruso) para comparar pipelines de reconocimiento en local con otros modelos.

## Benchmarks y rendimiento

La model card incluye una única cifra de reconocimiento, remitida a las mediciones "upstream" del autor de la conversión GGUF y no reproducidas de forma independiente por Saystroke:

| Evaluacion | Word error rate |
|---|---:|
| FLEURS · ru | 5,5% |

No se han publicado resultados de benchmark adicionales en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican o no están documentados para este modelo ASR).

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo pesa 272,2 MB en Q8_0; la model card indica que hay que reservar memoria adicional para el motor transcribe.cpp y los buffers de audio (sin cifra concreta).
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPU de consumo con poca VRAM, pero la model card no especifica GPU concretas ni si transcribe.cpp usa CUDA, CPU vectorizada u otro backend.
- Cabe en GPU de consumo: sí, por huella de pesos (del orden de cientos de MB), dado el tamaño de 272,2 MB en disco.
- Opciones de despliegue: transcribe.cpp (runtime documentado) y la aplicación Saystroke; llama.cpp/Ollama/vLLM/TGI no se mencionan en la documentación disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
La información disponible no incluye comparativas con otros modelos ASR; las cifras de la tabla se basan exclusivamente en los datos del propio repositorio.

| Aspecto | GigaAM v3 E2E-CTC (GGUF) | Alternativa de misma tarea | Alternativa de misma tarea |
|---|---|---|---|
| Parametros | 221M | no disponible | no disponible |
| Contexto / duracion de audio | no disponible | no disponible | no disponible |
| WER en ruso (FLEURS) | 5,5% | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Formato | GGUF (Q8_0) | no disponible | no disponible |
| Runtime | transcribe.cpp | no disponible | no disponible |

No se dispone de datos para comparar con Whisper u otros modelos ASR abiertos en términos de WER en ruso, latencia o requisitos, por lo que la comparativa concreta con 2-3 alternativas queda como no disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo entrenado para ruso, cualquier sesgo de acento, vocabulario o dominio queda sin evaluar en la información disponible.
- Riesgo de error de reconocimiento: el WER publicado (5,5% en FLEURS ruso) proviene de mediciones del autor de la conversión GGUF, no reproducidas de forma independiente por Saystroke; el rendimiento real puede variar con el dominio, el ruido y la calidad del audio.
- Limitación de idioma: soporta únicamente ruso (`ru`); no hay datos de multilingüismo ni de otros idiomas.
- Limitación de contexto/duración: no se documenta la duración máxima de audio procesable por el modelo.
- Licencia: el repositorio se publica bajo MIT, pero la model card advierte que el modelo original tiene su propia licencia, separada de la licencia MIT de la aplicación Saystroke; conviene revisar la licencia del modelo base ai-sage/GigaAM-v3 antes de uso comercial.
- Reproducibilidad del artefacto: el repositorio redistribuye sin cambios la conversión GGUF de Handy; se recomienda verificar el SHA-256 del fichero descargado.
- Soporte de runtime: la compatibilidad documentada es con transcribe.cpp y Saystroke; no hay garantía de funcionamiento con otros runtimes GGUF como llama.cpp u Ollama.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con fecha de creación el 1 de enero de 2027; es un artefacto nuevo sin validación de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Saystroke/gigaam-v3-e2e-ctc-gguf
- Descarga del GGUF Q8_0: https://huggingface.co/Saystroke/gigaam-v3-e2e-ctc-gguf/resolve/main/gigaam-v3-e2e-ctc-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/gigaam-v3-e2e-ctc-gguf/blob/main/LICENSE
- Créditos (NOTICE): https://huggingface.co/Saystroke/gigaam-v3-e2e-ctc-gguf/blob/main/NOTICE
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
- Modelo base ai-sage/GigaAM-v3: https://huggingface.co/ai-sage/GigaAM-v3
- Conversión GGUF original de Handy: https://huggingface.co/handy-computer/gigaam-v3-e2e-ctc-gguf/blob/075dff81f843cf23d22b4ce943ffdc4dd8650cd7/README.md
