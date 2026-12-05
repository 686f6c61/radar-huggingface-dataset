# ungurenko/Parrot-ASR-0.5B-MLX-6bit

## Resumen

Parrot ASR es una compilación cuantizada a 6 bits en formato MLX del modelo de reconocimiento automático del habla Reson8 Rumble-2-Flash, empaquetada por Alexander Ungurenko para su ejecución local en Macs con chips de Apple Silicon. El modelo resuelve el problema de la transcripción de voz a texto en ruso sin conexión, manteniendo el audio íntegramente en el dispositivo del usuario. Se distribuye como un repositorio autónomo con un script de transcripción (`transcribe.py`) y dependencias fijadas para Python 3.12.

El modelo base pertenece a la familia Qwen3-ASR (según los tags del repositorio) y cuenta con 508.631.552 parámetros totales, lo que lo sitúa en la categoría de 0,5 mil millones de parámetros. Los pesos cuantizados ocupan aproximadamente 635 MB en disco y el repositorio completo 0,6 GB. La compilación no incluye entrenamiento adicional: los conocimientos del modelo son los originales de Reson8 Rumble-2-Flash.

Esta versión 0.1.1 es experimental y está orientada exclusivamente a la transcripción de ruso. Su relevancia radica en ofrecer una alternativa de ASR offline, privada y ligera para el ecosistema Apple Silicon, con un rendimiento medido de 46 minutos de audio procesados en 45 segundos en un M4 con 16 GB de memoria y una tasa de error de palabra del 7,30% sobre 100 enunciados del conjunto Google FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer de reconocimiento del habla, según tags del repositorio) |
| Parametros totales | 508.631.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano de pesos | ~635 MB |
| Tamano del repositorio | 0,6 GB |
| Libreria | mlx-audio |
| Modelo base | Reson8/Rumble-2-Flash |
| Version | 0.1.1 (experimental) |
| Requisito de ejecucion | Python 3.12, Apple Silicon |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-ASR, un modelo de reconocimiento automático del habla basado en transformer, según los tags del repositorio. El modelo original es Reson8 Rumble-2-Flash, desarrollado por Reson8. Esta compilación concreta no ha sido entrenada ni ajustada por el empaquetador: se trata de una conversión de pesos a 6 bits para el framework MLX de Apple, sin cambios en el conocimiento del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La innovación técnica principal de esta compilación es la cuantización a 6 bits en MLX, que reduce el peso a aproximadamente 635 MB y permite la inferencia en Apple Silicon. El empaquetado incluye un script de transcripción con dependencias fijadas (`requirements-lock.txt`) y un protocolo de validación (`package-validation.json`) que verifica que los pesos cuantizados producen transcripciones idénticas a las de la versión previa al guardado. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto en ruso, con soporte para audio de larga duración (se probó con una grabación de 46 minutos).
- Procesamiento offline: el audio no se envía a ningún servidor; la red solo se necesita para la descarga inicial y la instalación de dependencias.
- Ejecución local en Macs con chips de Apple Silicon mediante MLX.
- Entrada de audio en formato WAV mono PCM de 16 kHz y 16 bits; otros formatos requieren conversión previa con FFmpeg.
- Salida de transcripción por terminal, con opción de redirección a archivo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al ruso; el rendimiento en otros idiomas no se ha medido.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa grabaciones de casi una hora en menos de un minuto en un M4, lo que permite transcribir reuniones completas localmente sin subir audio a servicios en la nube, preservando la confidencialidad.
- Notas de voz personales: un usuario puede convertir grabaciones de voz en texto directamente en su Mac, sin conexión, útil en entornos con conectividad limitada o para contenido sensible.
- Subtitulado de contenido en ruso: la transcripción de audio a texto sirve como paso previo para generar subtítulos en vídeos o pódcasts en ruso, con la ventaja de que el audio permanece en el dispositivo.
- Investigación en lingüística o análisis de discurso: investigadores que trabajan con corpus orales en ruso pueden transcribir grandes volúmenes de audio localmente, con un coste marginal nulo tras la instalación y sin depender de APIs externas.
- Archivado y búsqueda de material audiovisual: la transcripción permite indexar y buscar dentro de archivos de audio o vídeo en ruso, al convertir el contenido hablado en texto consultable.
- Desarrollo de aplicaciones de dictado: el script y la librería MLX permiten integrar la transcripción en flujos de trabajo de escritorio en macOS, por ejemplo para dictado en editores de texto o herramientas de productividad.
- Transcripción de diarios personales o entrevistas periodísticas: periodistas que trabajan con fuentes en ruso pueden transcribir entrevistas sin exponer el material a terceros, cumpliendo con requisitos de protección de fuentes.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de error de palabra (WER) | 7,30% | 100 enunciados en ruso de Google FLEURS |
| Tiempo de transcripcion | 44,99 s (mediana de 3 ejecuciones) | Audio de 46 min 32 s, M4 con 16 GB |
| Tiempo de transcripcion (modo previo) | 65,05 s (mediana de 3 ejecuciones) | Mismo audio y hardware |
| Mejora de velocidad | 30,83% | Respecto al modo previo de la misma compilacion |
| Pico de memoria MLX | 3,79 GB (frente a 2,97 GB del modo previo) | Memoria de computo MLX, no consumo total del proceso |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible. Los datos anteriores corresponden exclusivamente a las mediciones del autor sobre esta compilación.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; se ejecuta en memoria unificada de Apple Silicon. El pico de memoria MLX medido es de 3,79 GB durante la transcripción.
- Hardware probado: Mac con chip M4 y 16 GB de memoria unificada.
- No se ha medido el rendimiento en otros modelos de Mac (M1, M2, M3, M4 Pro/Max, etc.).
- No es compatible con GPUs NVIDIA ni con hardware x86; requiere Apple Silicon.
- Opciones de despliegue: script `transcribe.py` incluido en el repositorio, con entorno Python 3.12 y dependencias fijadas en `requirements-lock.txt`. También se integra en el proyecto Parrot (repositorio GitHub del autor).
- Throughput medido: aproximadamente 62 segundos de audio transcritos por segundo de cómputo en M4 (46 min 32 s en 44,99 s), excluyendo carga del modelo, conversión de audio y guardado.
- Formatos de entrada: WAV mono, 16 kHz, PCM 16 bits. Otros formatos requieren FFmpeg.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Parrot ASR 0.5B MLX 6bit | 508.631.552 | no disponible | ruso | Apache 2.0 | safetensors MLX | Hugging Face |
| Whisper (variantes pequenas) | no disponible en la informacion | no disponible | multilingue | MIT (tipicamente) | multiples | amplia |
| Reson8 Rumble-2-Flash (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento. La comparativa se limita a aspectos de licencia, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental (versión 0.1.1): no está pensado para producción sin validación adicional.
- Solo soporta ruso; el rendimiento en otros idiomas no se ha medido y probablemente sea deficiente.
- Requiere hardware Apple Silicon; no funciona en GPUs NVIDIA, AMD ni en CPUs x86 convencionales.
- El rendimiento solo se ha medido en un M4 con 16 GB; en otros chips Apple (M1, M2, M3, variantes Pro/Max) el comportamiento es desconocido.
- Riesgo de alucinación inherente a los modelos ASR: pueden generar texto plausible pero incorrecto en audio con ruido, acentos marcados o solapamiento de hablantes.
- No se documentan sesgos específicos, pero al estar entrenado principalmente para ruso, puede presentar sesgos dialectales o de registro.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo NOTICE para los términos de atribución del modelo base.
- No se dispone de información sobre la longitud máxima de audio soportada ni sobre el manejo de audio con múltiples hablantes.
- El script requiere Python 3.12 y dependencias fijadas; la instalación en otros entornos puede fallar.
- Los formatos de audio distintos de WAV mono 16 kHz PCM requieren conversión previa con FFmpeg.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ungurenko/Parrot-ASR-0.5B-MLX-6bit
- Modelo base Reson8 Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Proyecto Parrot en GitHub: https://github.com/ungurenko/parrot
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Grabación de prueba utilizada en el benchmark: https://youtu.be/kRFgwlrAoNQ
