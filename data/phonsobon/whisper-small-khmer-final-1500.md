# phonsobon/Whisper-Small-Khmer-Final-1500

## Resumen

Whisper-Small-Khmer-Final-1500 es un ajuste fino (fine-tuning) del modelo Whisper Small de OpenAI, especializado en reconocimiento automático del habla (ASR) en idioma jemer (khmer, código `km`). Lo publica el usuario `phonsobon` en Hugging Face y deriva directamente de su versión anterior `phonsobon/Whisper-Small-Khmer-Final-v2`, sobre la que aplica un nuevo entrenamiento. El modelo cuenta con 241.734.912 parámetros y un tamaño de repositorio de 1,0 GB en formato safetensors.

Su relevancia radica en cubrir una lengua de bajos recursos como el jemer, para la que existen pocos modelos ASR públicos ajustados y de calidad. Al partir de la arquitectura Whisper Small, ofrece un equilibrio razonable entre precisión y requisitos de cómputo, permitiendo su despliegue en GPU de consumo. El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (`km`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder entrenado originalmente para transcripción de audio multilingüe, con una ventana de entrada de audio de 30 segundos y tokens especiales de idioma y tarea. El ajuste fino se realizó sobre `phonsobon/Whisper-Small-Khmer-Final-v2`, lo que indica un proceso iterativo de especialización en jemer.

No se dispone de información detallada sobre el conjunto de datos de entrenamiento, el número de tokens o horas de audio utilizadas, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste fino supervisado estándar de Whisper.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en idioma jemer.
- Pipeline de Hugging Face: `automatic-speech-recognition`.
- Especialización en una única lengua (`km`), lo que limita su uso fuera del jemer.
- No se documenta soporte de traducción, identificación de idioma, tool calling, agentes ni capacidades multimodales más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y entrevistas en jemer: el modelo convierte grabaciones de audio en texto para actas o subtítulos, aprovechando su especialización en la lengua.
- Subtitulado automático de vídeo en jemer: generación de pistas de subtítulos para contenido audiovisual local, con la ventaja de un modelo ligero desplegable en GPU de consumo.
- Atención al cliente en jemer: transcripción de llamadas o mensajes de voz para su posterior análisis o archivado en sistemas de CRM.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contextos de habla jemer.
- Documentación de audio histórico o periodístico: digitalización de archivos sonoros en jemer para su indexación y búsqueda.
- Integración en pipelines de datos: procesamiento por lotes de audio para construir corpus de texto en jemer destinados a entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~242 M de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 1 GB de VRAM; en fp16 alrededor de 0,5 GB, más el overhead de activaciones y buffers de audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con latencia mayor.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), faster-whisper, whisper.cpp, vLLM (soporte limitado para Whisper), TGI (soporte parcial). Ollama no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponible; dependerá del hardware y de la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Small-Khmer-Final-1500 | 241,7 M | 30 s | jemer | Apache 2.0 | gated en HF |
| Whisper Small (OpenAI) | 244 M | 30 s | multilingüe (incluye km) | MIT | abierto |
| Whisper-Small-Khmer-Final-v2 | no disponible | 30 s | jemer | no disponible | HF (modelo base) |
| Whisper Medium (OpenAI) | 769 M | 30 s | multilingüe | MIT | abierto |

El modelo se compara con el Whisper Small original, del que deriva, y con su versión base v2. Frente a Whisper Small multilingüe, este ajuste fino debería ofrecer mejor precisión específica en jemer a costa de perder cobertura multilingüe. Whisper Medium ofrece mayor capacidad pero con casi el triple de parámetros y mayores requisitos de cómputo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste fino sobre datos no documentados, pueden existir sesgos propios del corpus de entrenamiento.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: solo soporta jemer (`km`); no está diseñado para otros idiomas ni para traducción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face.
- Caveat para producción: no hay benchmarks publicados ni documentación del entrenamiento, lo que dificulta evaluar su calidad frente a alternativas; se recomienda validar con datos propios antes de desplegarlo.
- El modelo base es `phonsobon/Whisper-Small-Khmer-Final-v2`, cuya licencia y condiciones no están documentadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/phonsobon/Whisper-Small-Khmer-Final-1500
- Modelo base: https://huggingface.co/phonsobon/Whisper-Small-Khmer-Final-v2
- Whisper Small original (OpenAI): https://huggingface.co/openai/whisper-small
