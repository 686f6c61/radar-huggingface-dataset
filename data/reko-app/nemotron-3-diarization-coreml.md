# reko-app/nemotron-3-diarization-coreml

## Resumen

`reko-app/nemotron-3-diarization-coreml` es una conversión a formato Core ML del modelo `nvidia/Nemotron-3-Diarization`, una herramienta de diarización de hablantes en streaming con detección de actividad de voz (VAD). El repositorio es una copia sin modificar de ficheros seleccionados de la conversión original publicada por Fluid Inference, y se distribuye con licencia OpenMDW 1.1. El pipeline declarado en Hugging Face es `voice-activity-detection`.

El modelo resuelve el problema de segmentar audio en tiempo real e identificar qué porción corresponde a cada hablante, algo relevante para aplicaciones de transcripción, reuniones y sistemas de voz en dispositivos Apple. La build incluida es una versión "split W8A8", lo que indica cuantización de pesos y activaciones a 8 bits y una estructura de grafo partida en varios ficheros Core ML para reducir el consumo de memoria durante la carga.

Con un tamaño de repositorio de aproximadamente 0,1 GB, el objetivo es el despliegue local en macOS, iOS y otros entornos con Core ML, no la inferencia en servidor. El modelo no incluye pesos en safetensors ni GGUF; todo el artefacto es Core ML.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de diarización; conversión a Core ML) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (audio en streaming; duración de ventana no especificada) |
| Tipos de cuantización | W8A8 (pesos y activaciones a 8 bits), según la model card |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Core ML (`.mlmodel`/`.mlpackage`); build partida en varios ficheros |
| Pipeline | voice-activity-detection |
| Tamaño del repositorio | ~0,1 GB |
| Modelo base | nvidia/Nemotron-3-Diarization |
| Librería | coreml |
| Autor de la conversión | Fluid Inference (copia redistribuida por reko-app) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `nvidia/Nemotron-3-Diarization` en la información proporcionada. La model card únicamente describe el artefacto como un modelo de diarización de hablantes en streaming convertido a Core ML con una build "split W8A8": pesos y activaciones cuantizados a 8 bits y grafo dividido en ficheros separados.

Tampoco se detallan los datos de entrenamiento, el número de tokens o horas de audio, la composición del dataset ni si se empleó ajuste con refuerzo o preferencias. La model card indica que los ficheros son una copia sin modificar de la revisión `25a90f97f254428d4b30374b76af9c74fdee8327` del repositorio de FluidInference, por lo que cualquier innovación técnica de la conversión (por ejemplo, estrategias de partición del grafo o calibración de la cuantización) pertenece a dicho repositorio y no se describe aquí.

## Capacidades

- Diarización de hablantes en streaming: segmentación del audio por hablante a medida que llega la señal.
- Detección de actividad de voz (VAD), declarada como pipeline principal.
- Ejecución nativa mediante Core ML, orientada a Apple Silicon y al framework Core ML en macOS e iOS.
- Cuantización W8A8 para reducir el uso de memoria y el tamaño del artefacto.
- Carga partida del modelo en varios ficheros para gestionar el consumo de memoria.
- No se documentan capacidades de generación de texto, razonamiento, código, visión ni tool calling: es un modelo de audio.
- No se documenta soporte multilingüe ni lista de idiomas.

## Casos de uso

- Transcripción de reuniones en local en macOS: el modelo separa las intervenciones por hablante antes o durante la transcripción con Whisper u otro ASR, de modo que cada segmento de texto se etiqueta con su interlocutor sin enviar audio a la nube.
- Aplicaciones de notas de voz en iOS: la build Core ML se integra en una app nativa y permite identificar quién habla en una grabación o en una conversación en curso.
- Subtitulado en directo con etiquetas de hablante: en una retransmisión o videollamada, el VAD y la diarización en streaming marcan los cambios de turno para que el subtitulado asigne correctamente cada frase.
- Análisis de llamadas de atención al cliente: al ejecutarse en local, permite separar agente y cliente en grabaciones sin salida de datos, útil por requisitos de privacidad.
- Pipelinas de investigación con audio etiquetado: el modelo genera segmentos con identificador de hablante que alimentan corpus de habla para entrenamiento o evaluación de sistemas ASR.
- Detección de actividad de voz en asistentes por voz: el pipeline VAD filtra silencios y ruido antes de activar el reconocedor, reduciendo consumo y falsos positivos.
- Indexación de archivos de audio históricos en un Mac: un script que recorra carpetas y aplique el modelo Core ML puede generar índices de quién habla y cuándo, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de DER (diarization error rate), precisión de VAD, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa aproximadamente 0,1 GB, lo que da una cota superior del peso del artefacto, pero no se especifica el consumo en tiempo de ejecución.
- Hardware objetivo: Core ML, por lo que el despliegue natural es Apple Silicon (serie M) y dispositivos iOS; no se indican GPU NVIDIA ni CUDA.
- GPU de consumo: no aplica en el sentido habitual; cabe esperar ejecución en CPU/GPU integrada de Apple, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: Core ML en macOS/iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| reko-app/nemotron-3-diarization-coreml | Core ML (W8A8, split) | Diarización + VAD en streaming | OpenMDW 1.1 | Hugging Face, copia de FluidInference |
| nvidia/Nemotron-3-Diarization | No disponible | Diarización | No disponible en la información dada | Hugging Face |
| FluidInference/nemotron-3-diarization-coreml | Core ML | Diarización + VAD en streaming | OpenMDW 1.1 (según la copia) | Hugging Face, revisión 25a90f97f254428d4b30374b76af9c74fdee8327 |

No se dispone de datos de rendimiento ni de parámetros para comparar con otros sistemas de diarización como pyannote o DiariZen, por lo que la comparativa se limita a los artefactos derivados del mismo modelo base.

## Limitaciones y advertencias

- Es una copia sin modificar de otro repositorio: no aporta mejoras ni correcciones respecto de `FluidInference/nemotron-3-diarization-coreml`.
- No se documentan idiomas soportados ni comportamiento esperado en audio no inglés.
- No hay métricas publicadas de precisión (DER) ni de latencia; no se puede evaluar su calidad sin pruebas propias.
- La cuantización W8A8 puede degradar la precisión frente a la versión original en fp16/fp32; no se cuantifica esa pérdida.
- El formato Core ML limita el despliegue a entornos Apple; no es directamente utilizable en servidores Linux con GPU NVIDIA.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de asignación errónea de hablantes en audio con solapamiento, ruido o voces similares; no se documenta su comportamiento en esos casos.
- Licencia OpenMDW 1.1: deben respetarse las condiciones del acuerdo, incluida la atribución y la indicación de cambios recogidas en `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria visible.

## Enlaces

- Hugging Face: https://huggingface.co/reko-app/nemotron-3-diarization-coreml
- Repositorio original de la conversión: https://huggingface.co/FluidInference/nemotron-3-diarization-coreml/tree/25a90f97f254428d4b30374b76af9c74fdee8327
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
