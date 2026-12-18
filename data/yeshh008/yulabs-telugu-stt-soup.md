# yeshh008/yulabs-telugu-stt-soup

## Resumen

YuLabs Telugu STT (soup) es un checkpoint intermedio de un modelo de reconocimiento automático del habla (ASR) especializado en telugu, desarrollado por el usuario yeshh008 bajo el proyecto YuLabs. Se trata de un fine-tuning de `openai/whisper-large-v3-turbo` (arquitectura encoder-decoder transformer de Whisper) con 808.878.080 parámetros, obtenido mediante el promedio de pesos de dos versiones de entrenamiento (v5 y v6), técnica conocida como model soup.

El modelo resuelve la transcripción de audio en telugu a texto, un idioma con recursos limitados en modelos ASR multilingües genéricos. Su relevancia es acotada: el propio autor indica que este checkpoint no es la versión final y remite a `yeshh008/yulabs-telugu-stt` como el modelo recomendado para uso real (FLEURS WER 21,62; IndicVoices WER 27,91). Este "soup" presenta un WER ligeramente superior (23,13 en FLEURS, 28,61 en IndicVoices).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer), fine-tuning de openai/whisper-large-v3-turbo |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | telugu (te) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, una variante reducida de Whisper large-v3 con menos capas en el decoder que mantiene el encoder y la capacidad multilingüe del original. Sobre esa base se ha realizado un fine-tuning específico para telugu. El checkpoint publicado es un "model soup": la media aritmética de los pesos de dos checkpoints de entrenamiento (v5 y v6), una técnica que suele mejorar la generalización sin coste adicional de inferencia.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación (RLHF/DPO) ni innovaciones técnicas adicionales más allá del propio fine-tuning y el weight averaging. La model card remite a la ficha del modelo principal para los detalles completos de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en telugu: transcripción de audio a texto.
- Pipeline de Hugging Face: `automatic-speech-recognition`.
- Entrada de audio de hasta 30 segundos por ventana (limitación estándar de Whisper).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.
- Capacidad multilingüe limitada al telugu según los metadatos del modelo.

## Casos de uso

- Transcripción de llamadas de atención al cliente en telugu: el modelo convierte grabaciones de audio en texto para su posterior análisis, clasificación o archivado, aprovechando su especialización en el idioma.
- Subtitulado de vídeo y audio en telugu: generación de subtítulos automáticos para contenido audiovisual, con la ventaja de un WER de entorno al 23-29 % según el conjunto de evaluación.
- Documentación clínica o legal dictada en telugu: transcripción de notas de voz para su revisión posterior por personal humano, reduciendo el trabajo manual de escritura.
- Sistemas de búsqueda sobre audio: indexación de archivos de audio en telugu mediante transcripción previa, permitiendo búsqueda por texto sobre el contenido hablado.
- Evaluación comparativa de ASR para telugu: este checkpoint puede servir como referencia intermedia en experimentos de fine-tuning o de model soup, dado que el autor publica métricas de WER en FLEURS e IndicVoices.
- Investigación en idiomas de bajos recursos: base para experimentos de adaptación de Whisper a telugu, con pesos en safetensors y licencia MIT que facilitan la reutilización.
- Integración en pipelines de datos: transcripción por lotes de corpus de audio en telugu para la construcción de datasets de texto etiquetado.

## Benchmarks y rendimiento

| Conjunto de prueba | WER % |
|---|---|
| FLEURS te test (471 clips) | 23,13 |
| IndicVoices te valid (500 clips) | 28,61 |

El autor indica que el modelo principal `yeshh008/yulabs-telugu-stt` obtiene FLEURS WER 21,62 e IndicVoices WER 27,91, por lo que este checkpoint "soup" rinde ligeramente peor. No se han publicado resultados de benchmarks adicionales (p. ej. MMLU, HumanEval) en la información disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 3,2 GB solo de pesos, más overhead de activaciones; en fp16/bf16 alrededor de 1,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son opciones válidas según el volumen de inferencia.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 o superiores) en fp16; en cuantización de 8 bits o 4 bits podría ejecutarse en GPUs con menos VRAM, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM (soporte de Whisper), faster-whisper y servidores compatibles con la API de Hugging Face. No se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER FLEURS te | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeshh008/yulabs-telugu-stt-soup (este) | 808,9 M | 30 s | 23,13 | MIT | Hugging Face |
| yeshh008/yulabs-telugu-stt | no disponible | 30 s | 21,62 | MIT (según ficha principal) | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 808,9 M | 30 s | no disponible | MIT | Hugging Face |

Los datos de WER de la base `openai/whisper-large-v3-turbo` en telugu no están disponibles en la información proporcionada. El modelo principal del mismo autor es la alternativa directa recomendada por él mismo.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor recomienda explícitamente usar `yeshh008/yulabs-telugu-stt` para producción.
- WER de 23-29 % implica una tasa de error considerable; no es adecuado para transcripción sin revisión humana en contextos críticos.
- Limitado al idioma telugu; no se garantiza buen rendimiento en otros idiomas ni en code-switching.
- Ventana de audio de 30 segundos propia de Whisper; audios más largos requieren segmentación.
- Riesgo de alucinación en pasajes de audio con ruido, silencios o habla no inteligible, comportamiento conocido en modelos Whisper.
- Sesgos derivados de los datos de entrenamiento del modelo base y del dataset de fine-tuning, no documentados.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene muy pocas descargas (2) y ningún "like", lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/yeshh008/yulabs-telugu-stt-soup
- Modelo principal recomendado: https://huggingface.co/yeshh008/yulabs-telugu-stt
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
