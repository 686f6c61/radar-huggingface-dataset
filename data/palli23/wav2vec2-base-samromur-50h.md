# palli23/wav2vec2-base-samromur-50h

## Resumen

wav2vec2-base-samromur-50h es un modelo de reconocimiento automático del habla (ASR) en islandés, desarrollado por Páll Rúnarsson en el Laboratorio HUMI de la Universidad de Reikiavik. Se trata de un ajuste fino de wav2vec2-base (94 millones de parámetros) sobre un subconjunto anidado de 50 horas del corpus Samrómur, que forma parte del conjunto de checkpoints de escalado del artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", actualmente en revisión para ICASSP 2027.

El modelo aborda el problema clásico de las lenguas de bajos recursos: la escasez de datos etiquetados frente a los grandes modelos multilingües. En lugar de recurrir a sistemas masivos, este checkpoint explora hasta qué punto un modelo compacto de 94M de parámetros, entrenado con tan solo 50 horas de audio, puede competir en islandés. Es relevante ahora porque documenta empíricamente la curva de escalado de datos para ASR en una lengua nórdica de bajos recursos y ofrece un punto de referencia reproducible dentro de un conjunto de checkpoints (50h, 500h y otros) que facilita comparaciones controladas.

La arquitectura es la de wav2vec2-base estándar: un extractor convolucional de características seguido de un transformer con modelado contrastivo auto-supervisado y ajuste fino supervisado con CTC. El modelo está pensado exclusivamente para transcripción de voz en islandés y no cubre otras modalidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (CNN feature extractor + transformer encoder, fine-tuning con CTC) |
| Parámetros totales | 94.402.472 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de entrada; típicamente segmentos de varios segundos) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de PyTorch/ONNX) |
| Idiomas soportados | Islandés (is) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: un extractor de características convolucional que convierte la forma de onda de audio en representaciones latentes, seguido de un codificador transformer de 12 capas. El preentrenamiento original de wav2vec2-base es auto-supervisado y contrastivo; este checkpoint aplica un ajuste fino supervisado con Connectionist Temporal Classification (CTC) sobre pares audio-transcripción.

El ajuste fino se realizó sobre un subconjunto anidado de 50 horas extraído del pool principal Miljón/samróms-500h, lo que permite comparar directamente con checkpoints de mayor volumen de datos dentro del mismo conjunto de escalado. La model card no detalla la composición exacta del dataset, el número de épocas, la tasa de aprendizaje ni si se aplicaron técnicas de aumento de datos o decodificación con modelo de lenguaje. Tampoco se especifica si hubo etapas de RLHF o DPO, algo poco habitual en ASR. La innovación metodológica principal es el diseño experimental de escalado controlado de datos para una lengua de bajos recursos.

## Capacidades

- Transcripción de voz a texto en islandés (ASR) mediante decodificación CTC.
- Reconocimiento de habla continua en dominios generales cubiertos por el corpus Samrómur.
- Salida a nivel de carácter o subpalabra, dependiendo del tokenizador CTC empleado.
- No soporta tool calling ni function calling (no es un modelo generativo de instrucciones).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio generativo ni capacidades multimodales más allá de la entrada de audio.
- Capacidad multilingüe limitada exclusivamente al islandés; no se documenta transferencia a otras lenguas.
- No se documentan capacidades de diarización, detección de idioma ni puntuación automática.

## Casos de uso

- Transcripción de archivos de audio en islandés para investigación lingüística: el modelo convierte grabaciones del corpus Samrómur y materiales similares en texto alineado, adecuado para estudios fonéticos y morfológicos.
- Subtitulado automático de contenido audiovisual en islandés: se puede integrar en un pipeline que procese pistas de audio y genere subtítulos preliminares que un humano revise después.
- Atención al cliente en islandés: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, con la ventaja de un modelo compacto que se ejecuta en hardware modesto.
- Generación de datasets etiquetados a bajo coste: al ser un modelo de 94M, permite transcribir grandes volúmenes de audio en islandés con requisitos de cómputo reducidos, sirviendo como paso previo a la revisión humana.
- Evaluación comparativa de técnicas de ASR para lenguas de bajos recursos: el checkpoint forma parte de un conjunto de escalado (50h, 500h) que permite medir el efecto del volumen de datos sobre el WER en condiciones controladas.
- Despliegue en dispositivos con recursos limitados: su tamaño reducido facilita la inferencia en CPU o GPU de gama baja para aplicaciones de dictado o notas de voz en islandés.
- Investigación en adaptación de dominio: sirve como punto de partida para ajustes finos sobre dominios específicos (médico, legal) con pocas horas adicionales de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo en revisión para ICASSP 2027 para consultar los resultados de WER y CER, que no se reproducen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (94M parámetros × 4 bytes), menos de 0,2 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU moderna sirve; una NVIDIA T4, RTX 3060 o superior ofrece holgura. En A100/H100 el modelo está sobredimensionado para su tamaño y el cuello de botella será el preprocesado de audio.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline de ASR), ONNX Runtime, TorchScript, y potencialmente faster-whisper-style wrappers no aplicables; para wav2vec2 se recomienda transformers o ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / datos | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-samromur-50h | 94M | 50 h de audio | Islandés | CC BY-SA 4.0 | Hugging Face |
| wav2vec2-base-samromur-500h (mismo conjunto de escalado) | 94M | 500 h de audio | Islandés | No disponible | Referenciado en el artículo, no confirmado en HF |
| wav2vec2-base (original, preentrenado) | 94M | Preentrenamiento multilingüe | Multilingüe (sin ajuste) | Apache 2.0 / MIT según checkpoint | Hugging Face (facebook/wav2vec2-base) |
| Modelos ASR multilingües tipo Whisper (small/base) | 74M-244M | Miles de horas multilingüe | Multilingüe, incluye islandés de forma limitada | MIT | Hugging Face (openai/whisper) |

La comparación cuantitativa de WER no puede realizarse porque el artículo con los resultados está en revisión y no se han incluido cifras en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con 50 horas de audio en islandés: la cobertura de acentos, edades, géneros y condiciones acústicas es limitada, lo que puede elevar el WER fuera del dominio de Samrómur.
- Riesgo de alucinación y errores de transcripción en audio con ruido, solapamiento de hablantes o vocabulario especializado (términos técnicos, nombres propios).
- No soporta otros idiomas; su uso con audio en otra lengua producirá transcripciones sin sentido.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan sesgos específicos, pero al derivar de un corpus de una lengua de bajos recursos, es probable un sesgo hacia las variedades y hablantes sobrerrepresentados en Samrómur.
- El repositorio ocupa 35,2 GB, muy superior al tamaño de los pesos (unos 0,4 GB), probablemente por artefactos de entrenamiento; conviene revisar qué archivos se descargan.
- No se especifican el tokenizador CTC, la configuración de decodificación ni el modelo de lenguaje externo, lo que dificulta reproducir exactamente los resultados del artículo.
- Al ser un checkpoint de investigación en revisión, la documentación puede cambiar y no hay garantías de soporte o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur-50h
- Laboratorio HUMI, Universidad de Reikiavik: https://www.ru.is
- Glóð (financiación): https://glod.ai
- Corpus Samrómur (referencia del dataset): no disponible en la información proporcionada
- Artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic": no disponible (en revisión para ICASSP 2027)
- Repositorio de código o demo: no disponible
