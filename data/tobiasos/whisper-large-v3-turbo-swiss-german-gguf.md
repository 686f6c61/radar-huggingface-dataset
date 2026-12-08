# tobiasos/whisper-large-v3-turbo-swiss-german-gguf

## Resumen

Voxli Swiss German Turbo (GGUF) es una conversión al formato GGUF del modelo de reconocimiento automático del habla `gcoli/whisper-large-v3-turbo-swiss-german-mit`, un ajuste fino de Whisper large-v3-turbo de OpenAI especializado en dialecto suizo alemán. El modelo toma audio en suizo alemán y produce texto en alemán estándar, lo que resuelve un problema concreto: los modelos Whisper originales rinden de forma deficiente con las variantes dialectales del alemán suizo, que difieren notablemente del alemán estándar en fonética y léxico. La conversión la publica el usuario tobiasos para integrarla en la aplicación de dictado Voxli mediante el runtime transcribe.cpp.

Arquitectura transformer encoder-decoder propia de la familia Whisper, con aproximadamente 809 millones de parámetros (la variante "turbo" de Whisper large-v3, que reduce el decoder respecto a large-v3 completo). Se distribuye únicamente en formato GGUF cuantizado, con dos variantes: Q8_0 (por defecto) y Q5_K_M. El repositorio ocupa 1,5 GB y la licencia es MIT tanto para el ajuste fino como para la conversión.

Es relevante para desarrolladores que necesiten transcripción de audio dialectal suizo en local, con despliegue ligero y sin dependencia de servicios en la nube, especialmente en aplicaciones de dictado o subtitulado en tiempo real sobre hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parámetros totales | 808.904.208 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no confirmado en la información) |
| Tipos de cuantización | Q8_0 (por defecto), Q5_K_M |
| Idiomas soportados | alemán (de), suizo alemán (gsw) |
| Licencia | MIT |
| Formato de pesos | GGUF (runtime transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder con atención completa entrenado originalmente para reconocimiento y traducción del habla multitarea. La variante "turbo" reduce el número de capas del decoder respecto a large-v3, lo que rebaja el coste de inferencia a costa de una ligera pérdida de precisión, y es la que se ha ajustado aquí. Sobre esa base, gcoli realizó un ajuste fino supervisado con datos de audio en suizo alemán para mapear la entrada dialectal a salida en alemán estándar.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio ajuste fino dialectal. La conversión a GGUF se realizó con las herramientas `convert-whisper.py` y `transcribe-quantize` del proyecto transcribe.cpp, que generan los ficheros cuantizados Q8_0 y Q5_K_M.

## Capacidades

- Reconocimiento automático del habla (ASR) en suizo alemán con salida en alemán estándar.
- Transcripción de audio de entrada con la ventana de 30 segundos característica de Whisper (procesamiento por segmentos).
- Manejo de variantes dialectales del alemán suizo (gsw), no solo alemán estándar.
- Ejecución local mediante el runtime transcribe.cpp, orientado a despliegue ligero.
- No se documentan en la información disponible capacidades de traducción a otros idiomas, tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Aplicación de dictado personal: es el caso de uso original (app Voxli); el usuario habla en suizo alemán y obtiene texto en alemán estándar listo para pegar en documentos o correos, con inferencia local.
- Subtitulado de reuniones y entrevistas: transcripción de audio de hablantes dialectales suizos a texto estándar, útil para actas y documentación corporativa en Suiza.
- Atención al cliente en regiones germanoparlantes de Suiza: conversión de llamadas o mensajes de voz en dialecto a texto estándar para su procesamiento posterior en sistemas de ticketing.
- Archivado y búsqueda de contenido audiovisual: transcripción de grabaciones históricas o emisiones en suizo alemán para indexación y búsqueda textual.
- Accesibilidad: generación de subtítulos para vídeos o streaming en directo dirigidos a audiencias suizas, con salida en alemán estándar comprensible para todo el ámbito germanoparlante.
- Investigación lingüística y dialectología: obtención de transcripciones normalizadas a partir de corpus orales dialectales para análisis comparativos.
- Integración en pipelines de transcripción por lotes: al ser GGUF cuantizado, permite procesar grandes volúmenes de audio en servidores modestos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~809 M de parámetros, la variante Q8_0 ronda 0,8-0,9 GB de pesos y Q5_K_M algo menos, más overhead del runtime. Cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas, e incluso en CPU.
- Opciones de despliegue: transcribe.cpp (runtime para el que se ha convertido); no se confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tobiasos/whisper-large-v3-turbo-swiss-german-gguf | ~809 M | de, gsw | GGUF (Q8_0, Q5_K_M) | MIT | Ajuste dialectal suizo, runtime transcribe.cpp |
| gcoli/whisper-large-v3-turbo-swiss-german-mit | ~809 M | de, gsw | safetensors (base) | MIT | Modelo base del que deriva esta conversión |
| Whisper large-v3-turbo (OpenAI) | ~809 M | multilingüe | safetensors, GGUF (comunidad) | MIT | Base general; peor rendimiento en dialecto suizo |

No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre estas alternativas.

## Limitaciones y advertencias

- El modelo está especializado en suizo alemán y alemán; su rendimiento en otros idiomas no está garantizado ni documentado.
- Al ser un ajuste fino de Whisper, hereda los sesgos y errores del modelo base de OpenAI, incluida la tendencia a alucinar texto en pasajes de audio ruidoso o silencioso.
- La ventana de audio de Whisper (30 s por segmento) limita el procesamiento de audio largo a estrategias de segmentación por parte del runtime.
- Solo se ofrecen dos cuantizaciones (Q8_0 y Q5_K_M); no hay versión en precisión completa en este repositorio.
- Dependencia del runtime transcribe.cpp; no se confirma compatibilidad con otros motores de inferencia.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base y del ajuste fino original.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento en producción.
- No se documentan métricas de precisión (WER) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tobiasos/whisper-large-v3-turbo-swiss-german-gguf
- Modelo base (ajuste fino): https://huggingface.co/gcoli/whisper-large-v3-turbo-swiss-german-mit
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Whisper (OpenAI): no disponible en la información proporcionada.
