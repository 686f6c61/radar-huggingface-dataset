# palli23/wav2vec2-base-samromur-5h

## Resumen

wav2vec2-base-samromur-5h es un modelo de reconocimiento automático del habla (ASR) en islandés, desarrollado por Páll Rúnarsson en el laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del modelo base wav2vec2-base de 94 millones de parámetros sobre un subconjunto anidado de 5 horas del corpus Samrómur, que forma parte del pool de escalado principal Miljón/samromur-500h.

El modelo se publica como parte de un conjunto de checkpoints de escalado para el artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants", actualmente en revisión para ICASSP 2027. Su propósito es estudiar cómo se comportan modelos ASR pequeños y especializados frente a modelos multilingües de gran tamaño en lenguas de bajos recursos como el islandés.

La relevancia de este checkpoint radica en su valor experimental: permite aislar el efecto del volumen de datos de entrenamiento (5 horas) sobre el rendimiento de un modelo wav2vec2-base en una lengua concreta. No obstante, al ser un checkpoint intermedio de un estudio de escalado, no está pensado como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer) |
| Parametros totales | 94.402.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura wav2vec2-base, un modelo de reconocimiento del habla auto-supervisado que combina un extractor de características convolucional con un encoder transformer. El ajuste fino se realizó sobre un subconjunto anidado de 5 horas extraído del pool de escalado principal Miljón/samromur-500h, lo que lo sitúa como el punto de menor volumen de datos dentro de la serie de checkpoints de escalado del estudio.

No se han publicado en la información disponible detalles sobre la composición exacta del dataset, el número de tokens de audio, la estrategia de aumento de datos ni si se aplicaron técnicas de regularización específicas. El artículo asociado (en revisión para ICASSP 2027) contiene la metodología completa y los resultados de WER/CER, pero esos datos no están incluidos en la model card.

## Capacidades

- Reconocimiento automático del habla en islandés (transcripción de audio a texto).
- Especialización en una única lengua, lo que lo hace adecuado para experimentos controlados de ASR monolingüe.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de capacidades multimodales (solo audio de entrada).
- No se documentan capacidades de diarización, puntuación ni normalización de texto.

## Casos de uso

- Investigación en ASR de bajos recursos: sirve como punto de referencia para medir el efecto del volumen de datos (5 horas) en el rendimiento de wav2vec2-base sobre islandés, comparándolo con checkpoints de mayor tamaño del mismo estudio.
- Reproducción de experimentos de escalado: permite replicar las curvas de escalado del artículo asociado para validar la metodología con el mismo subconjunto de datos.
- Evaluación comparativa frente a modelos multilingües grandes: útil para contrastar el rendimiento de un modelo pequeño especializado con sistemas como Whisper en islandés, tal como plantea el artículo.
- Prototipado de transcripción de audio en islandés: puede emplearse en entornos de investigación para transcribir grabaciones cortas y evaluar la calidad base antes de invertir en modelos mayores.
- Análisis de errores lingüísticos: al estar entrenado con pocas horas, permite estudiar qué fenómenos fonéticos o léxicos del islandés fallan primero cuando se reduce el dato de entrenamiento.
- Docencia y formación: adecuado como ejemplo práctico de ajuste fino de wav2vec2 en un contexto académico con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revisión para ICASSP 2027) para consultar los resultados de WER/CER, pero dichos valores no se incluyen en la ficha del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 94 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,4 GB de pesos; en fp16, en torno a 0,2 GB. El consumo real depende del tamaño del lote y de la longitud del audio de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 en adelante), e incluso en CPU para audios cortos.
- Opciones de despliegue: transformers (pipeline de ASR), ONNX Runtime, o exportación a otros runtimes. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| palli23/wav2vec2-base-samromur-5h | 94,4 M | no disponible | islandés | cc-by-sa-4.0 | Hugging Face |
| wav2vec2-base (facebook) | 95 M | no disponible | multilingüe (preentrenamiento) | Apache 2.0 | Hugging Face |
| Whisper small | 244 M | 30 s de audio | multilingüe | MIT | Hugging Face |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingüe | MIT | Hugging Face |

La comparación con Whisper es la que plantea el propio artículo: modelos pequeños especializados frente a modelos multilingües grandes. No se dispone de datos de WER/CER para establecer una comparación cuantitativa en esta ficha.

## Limitaciones y advertencias

- Entrenado únicamente con 5 horas de audio, lo que probablemente limita su robustez ante acentos, ruido de fondo y dominios no representados en el corpus Samrómur.
- Solo soporta islandés; no es un modelo multilingüe.
- Al ser un checkpoint intermedio de un estudio de escalado, no está optimizado para producción ni se han publicado métricas de calidad en la model card.
- Riesgo de alucinación y errores de transcripción en audio fuera de dominio, especialmente con vocabulario técnico, nombres propios o habla espontánea.
- La licencia cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus islandés concreto puede heredar los sesgos demográficos y dialectales del mismo.
- El tamaño del repositorio (90,2 GB) es desproporcionado respecto a los pesos del modelo (menos de 1 GB), probablemente por artefactos de entrenamiento o checkpoints intermedios; conviene revisar qué se descarga antes de clonar el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur-5h
- Laboratorio HUMI, Universidad de Reikiavik: no disponible en la información proporcionada
- Glóð (financiación): https://glod.ai
- Artículo asociado (ICASSP 2027, en revisión): no disponible en la información proporcionada
