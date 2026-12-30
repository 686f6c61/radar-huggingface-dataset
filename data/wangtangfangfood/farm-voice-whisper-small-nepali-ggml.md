# wangtangfangfood/farm-voice-whisper-small-nepali-ggml

## Resumen

Farm Voice Nepali Whisper GGML es una conversión a formato GGML del modelo de reconocimiento automático del habla (ASR) Whisper Small, originalmente ajustado para nepalí por el usuario Dragneel de Hugging Face. El modelo ha sido convertido por el usuario wangtangfangfood para su uso con whisper.cpp en su versión v1.9.6, orientado a aplicaciones de voz en el ámbito agrícola («farm voice») con idioma nepalí.

Se basa en la arquitectura Whisper Small de OpenAI, un modelo encoder-decoder de tipo transformer con aproximadamente 244 millones de parámetros, diseñado para transcripción y traducción de voz. El formato GGML permite la ejecución en CPU y en hardware de consumo sin necesidad de GPU dedicada, lo que lo hace adecuado para despliegues en entornos con recursos limitados, como dispositivos de campo o estaciones de trabajo agrícolas.

El repositorio tiene un tamaño de 0,5 GB y se distribuye bajo licencia Apache 2.0. La información disponible es escasa: no se detallan idiomas soportados, benchmarks ni datos de entrenamiento más allá de la referencia al modelo base. La relevancia actual reside en su utilidad como pieza de infraestructura para ASR en nepalí dentro de pipelines de whisper.cpp, aunque la falta de documentación limita su evaluación exhaustiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parámetros totales | Aproximadamente 244 millones (derivado de Whisper Small; no confirmado en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGML (formato de cuantización para whisper.cpp; nivel específico no disponible) |
| Idiomas soportados | Nepalí (según el nombre del modelo y la referencia al modelo base); no se detalla lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (whisper.cpp v1.9.6) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint Dragneel/whisper-small-nepali (commit 72c458faca071ea24b84f566fb3439485df1e2f4) al formato GGML para whisper.cpp v1.9.6. La arquitectura subyacente es Whisper Small de OpenAI, un transformer encoder-decoder con atención estándar, diseñado para tareas de reconocimiento automático del habla y traducción de voz. El modelo base Whisper Small fue entrenado por OpenAI con datos de audio multilingües, pero no se proporcionan detalles sobre el ajuste fino para nepalí (número de horas de audio, composición del dataset, uso de RLHF o DPO).

La innovación técnica destacable es el formato GGML, que permite la inferencia eficiente en CPU y en hardware de consumo mediante whisper.cpp, una implementación en C/C++ optimizada para ASR. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El SHA-256 del archivo es `392fdf2db596d90df1086a741ba0468b0616f14013f062f5c1b1ab16ea0da1fa`, lo que permite verificar la integridad de la conversión.

## Capacidades

- Transcripción de voz a texto en nepalí (según el nombre del modelo y el modelo base).
- Reconocimiento automático del habla (ASR) mediante whisper.cpp.
- Ejecución en CPU sin necesidad de GPU (formato GGML).
- Compatibilidad con la versión v1.9.6 de whisper.cpp.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción.
- No se confirma soporte multilingüe completo; el enfoque parece ser el nepalí.

## Casos de uso

- Transcripción de notas de voz en nepalí para agricultores: el modelo puede convertir grabaciones de campo en texto mediante whisper.cpp en dispositivos de bajo consumo, facilitando el registro de datos agrícolas sin conexión.
- Sistemas de asistencia vocal en nepalí para entornos rurales: integrado en aplicaciones móviles o embebidas, permite dictar instrucciones o consultas en nepalí y procesarlas localmente.
- Digitalización de entrevistas o encuestas en nepalí: el formato GGML permite ejecutar la transcripción en portátiles o mini-PC sin GPU, agilizando la recogida de datos en campo.
- Pipeline de subtitulado para vídeos en nepalí: usando whisper.cpp como motor de ASR, se pueden generar subtítulos automáticos en entornos con recursos limitados.
- Automatización de call centers o líneas de atención en nepalí: el modelo puede transcribir llamadas para su posterior análisis, aunque la falta de benchmarks impide garantizar precisión en producción.
- Investigación lingüística en nepalí: como herramienta de transcripción para corpus de audio, aprovechando la licencia Apache 2.0 para uso académico y comercial.
- Integración en sistemas de control por voz para maquinaria agrícola: el modelo puede reconocer comandos hablados en nepalí en tiempo casi real si se despliega en hardware adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se proporcionan métricas como WER (Word Error Rate) para nepalí, ni comparaciones con otros modelos ASR. La ausencia de datos impide evaluar el rendimiento real del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el formato GGML está orientado a CPU; el uso de RAM dependerá del nivel de cuantización, no especificado).
- GPU recomendadas: no disponible; el modelo está diseñado para whisper.cpp, que prioriza CPU. Podría ejecutarse en GPU mediante backends de whisper.cpp, pero no se documenta.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 0,5 GB del repositorio y la naturaleza de Whisper Small, aunque no se confirma.
- Opciones de despliegue: whisper.cpp v1.9.6 (principal), potencialmente otras herramientas compatibles con GGML.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Farm Voice Nepali Whisper GGML | ~244M (Whisper Small) | No disponible | No disponible | Apache 2.0 | Hugging Face (GGML) |
| Dragneel/whisper-small-nepali | ~244M (Whisper Small) | No disponible | No disponible | No disponible | Hugging Face (checkpoint original) |
| OpenAI Whisper Small | 244M | 30 s de audio (ventana estándar) | WER variable por idioma; no específico para nepalí | MIT (según OpenAI) | Hugging Face, OpenAI |

No se dispone de datos de rendimiento para comparar objetivamente. La principal diferencia es el formato GGML, que facilita la ejecución en CPU frente a los checkpoints originales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste fino en nepalí podría heredar sesgos del dataset de entrenamiento, no documentado.
- Riesgo de alucinación: los modelos Whisper pueden generar texto plausible pero incorrecto en segmentos de audio ambiguos o ruidosos; no se han publicado evaluaciones específicas.
- Limitaciones de contexto o idioma: el modelo parece especializado en nepalí, pero no se confirma si soporta otros idiomas. La ventana de contexto de audio no está documentada (Whisper Small estándar usa 30 segundos).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, con atribución y aviso de cambios. Es necesario verificar la licencia del modelo base Dragneel/whisper-small-nepali, no indicada.
- Caveats para producción: la falta de benchmarks y documentación sobre el ajuste fino impide garantizar precisión. El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación comunitaria. La conversión a GGML v1.9.6 puede no ser compatible con versiones anteriores o posteriores de whisper.cpp. El tamaño del repo (0,5 GB) es coherente con Whisper Small, pero no se especifica el nivel de cuantización, lo que afecta al equilibrio precisión/rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/wangtangfangfood/farm-voice-whisper-small-nepali-ggml
- Modelo base: https://huggingface.co/Dragneel/whisper-small-nepali/tree/72c458faca071ea24b84f566fb3439485df1e2f4
- whisper.cpp: no se proporciona enlace directo en la información disponible, pero se referencia la versión v1.9.6.
