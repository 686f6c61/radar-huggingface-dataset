# palli23/whisper-tiny-samromur2105-10h

## Resumen

whisper-tiny-samromur2105-10h es un ajuste fino del modelo de reconocimiento automático de voz Whisper-Tiny (aproximadamente 39 millones de parámetros) sobre un subconjunto anidado de 10 horas del corpus islandés Samrómur 21.05. Lo desarrolla Páll Rúnarsson en el laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte de un conjunto de checkpoints de escalado creados para el artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", enviado a revisión para ICASSP 2027.

El modelo aborda un problema concreto: la evaluación del rendimiento de modelos ASR pequeños entrenados específicamente para una lengua de bajos recursos como el islandés, frente a modelos multilingües de gran tamaño. Este checkpoint concreto representa el punto de 10 horas de datos de entrenamiento dentro de una curva de escalado, lo que permite analizar cómo varía la calidad de transcripción al aumentar el volumen de datos supervisados.

Es relevante para investigadores que trabajen en ASR de bajos recursos y en el estudio de curvas de escalado, ya que ofrece un punto de referencia reproducible con licencia abierta (CC BY-SA 4.0) y pesos en formato safetensors. El repositorio ocupa 0,2 GB y acumula 34 descargas, lo que refleja su carácter de artefacto de investigación más que de modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante tiny |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny usa ventanas de audio de 30 s; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandes (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Whisper-Tiny, la variante más pequeña de la familia Whisper de OpenAI, con arquitectura transformer encoder-decoder orientada a la transcripción de audio a texto. El ajuste fino se realizó sobre un subconjunto anidado de 10 horas del pool de escalado samromur-21.05, un corpus de habla islandesa entrenado de forma independiente. Al ser un subconjunto anidado, las 10 horas están contenidas dentro de los conjuntos mayores de la serie de checkpoints, lo que garantiza comparaciones controladas a lo largo de la curva de escalado.

La model card no detalla el número de tokens de audio procesados, la composición exacta del dataset, ni si se aplicaron técnicas de regularización, aumento de datos o ajuste de hiperparámetros específicos. Tampoco se documentan innovaciones técnicas adicionales más allá del propio procedimiento de ajuste fino sobre Whisper-Tiny. Los resultados de WER y CER se remiten al artículo asociado, que se encuentra en revisión.

## Capacidades

- Reconocimiento automático de voz (ASR) en islandés: transcripción de audio a texto.
- Ajuste específico sobre habla islandesa del corpus Samrómur, orientado a mejorar la precisión en esa lengua frente al Whisper-Tiny original.
- Punto de referencia para análisis de escalado: permite medir el efecto de 10 horas de datos frente a otros checkpoints de la serie.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el modelo está especializado en islandés, aunque hereda la arquitectura multilingüe de Whisper.
- No se documentan capacidades de visión, audio más allá de ASR, ni modo de razonamiento explícito.

## Casos de uso

- Investigación en curvas de escalado para ASR: usar este checkpoint como punto de 10 horas dentro de una serie de modelos entrenados con volúmenes crecientes de datos, comparando WER y CER para estimar la ganancia marginal de datos adicionales.
- Transcripción de audio islandés en entornos de investigación: el modelo puede transcribir grabaciones del corpus Samrómur o de dominio similar, con la ventaja de estar ajustado específicamente a esa variedad lingüística.
- Evaluación comparativa frente a modelos multilingües grandes: sirve como baseline pequeño para contrastar con Whisper large o modelos multilingües en tareas de islandés, tal como plantea el artículo asociado.
- Reproducibilidad de experimentos: al publicarse con pesos safetensors y licencia abierta, permite replicar los resultados del artículo y verificar metodologías de evaluación.
- Prototipado de pipelines ASR de bajo coste: con 37,7 millones de parámetros y 0,2 GB de repositorio, es adecuado para experimentos rápidos en entornos con recursos limitados antes de escalar a modelos mayores.
- Docencia y formación en ASR de bajos recursos: útil como ejemplo práctico de ajuste fino de Whisper sobre un corpus pequeño y de análisis de compromisos entre tamaño de modelo y datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic" (en revisión para ICASSP 2027) para los resultados de WER y CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 37,7 millones de parámetros, el modelo en precisión completa ocupa aproximadamente 150 MB de pesos, por lo que la VRAM necesaria es muy reducida (del orden de cientos de MB incluyendo activaciones y buffers de audio).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 o superior, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo Whisper, es compatible con implementaciones estándar de la familia, como la librería transformers de Hugging Face, faster-whisper, whisper.cpp y servidores de inferencia que soporten Whisper. No se documentan configuraciones específicas en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur2105-10h | 37,7 M | no disponible | WER/CER en artículo (no disponible) | cc-by-sa-4.0 | Hugging Face |
| Whisper-Tiny (original) | ~39 M | ventanas de 30 s | referencia multilingüe de OpenAI | MIT | Hugging Face / OpenAI |
| Whisper-Small | ~244 M | ventanas de 30 s | superior a tiny en multilingüe | MIT | Hugging Face / OpenAI |
| Otros checkpoints de la serie samromur-21.05 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Whisper-Tiny original es la más directa: mismo tamaño y arquitectura, pero este checkpoint está especializado en islandés mediante ajuste fino. No se dispone de cifras de WER para cuantificar la mejora en la información proporcionada.

## Limitaciones y advertencias

- Especialización monolingüe: el modelo está ajustado para islandés, por lo que su rendimiento en otras lenguas puede degradarse respecto al Whisper-Tiny original.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos de audio ruidoso o silencioso.
- Sesgos de dominio: entrenado sobre 10 horas del corpus Samrómur, puede no generalizar bien a acentos, edades, géneros o condiciones acústicas poco representadas en ese subconjunto.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Carácter de investigación: es un checkpoint de un estudio en revisión, sin validación en producción ni documentación de robustez.
- Sin datos de benchmarks públicos en la model card: la evaluación de calidad depende del artículo asociado, aún no publicado.
- Contexto de audio limitado: hereda las restricciones de Whisper-Tiny para audio de larga duración, que requiere segmentación en ventanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur2105-10h
- Glóð (financiación): https://glod.ai
- Whisper (OpenAI, modelo base): https://github.com/openai/whisper
- Artículo asociado: no disponible (en revisión para ICASSP 2027)
