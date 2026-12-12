# Younicorn/parakeet-realtime-eou-120m-v1-ONNX

## Resumen

Younicorn/parakeet-realtime-eou-120m-v1-ONNX es una conversión a formato ONNX del modelo de reconocimiento de voz en tiempo real nvidia/parakeet_realtime_eou_120m-v1, publicado por el usuario Younicorn. El modelo base es un sistema ASR (reconocimiento automático del habla) de NVIDIA, de aproximadamente 120 millones de parámetros, diseñado para transcripción de flujo continuo con detección de fin de turno (end-of-utterance, EOU), lo que lo hace adecuado para aplicaciones de voz interactivas donde el sistema debe saber cuándo el usuario ha terminado de hablar.

Este repositorio no aporta pesos nuevos ni reentrena el modelo: empaqueta los grafos del modelo original en formato ONNX con pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, entre otros) pueda cargarlos directamente sin depender del ecosistema NeMo de NVIDIA. Se publican dos precisiones, bf16 y q8bf16, con pesos externos en ficheros `*.onnx_data`.

Su relevancia actual radica en la portabilidad: al ofrecer el modelo en ONNX se facilita el despliegue en entornos heterogéneos y en aplicaciones de navegador o de escritorio, manteniendo una calidad de transcripción cercana a la del modelo original según las métricas declaradas por el autor. El repositorio ocupa aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; arquitectura concreta no detallada en la información) |
| Parametros totales | aproximadamente 120 M (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos y cómputo bfloat16), q8bf16 (pesos de 8 bits, cómputo bfloat16) |
| Idiomas soportados | no disponible (las métricas publicadas usan fleurs-en, inglés) |
| Licencia | other (licencia del modelo base nvidia/parakeet_realtime_eou_120m-v1) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentación proporcionada. El modelo base es un sistema de reconocimiento de voz de NVIDIA orientado a transcripción en tiempo real con detección de fin de turno, lo que implica un diseño de streaming de baja latencia. El repositorio ONNX no incluye detalles sobre datos de entrenamiento, número de tokens, composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación técnica de este repositorio es la conversión a ONNX con pesos externos, que permite cargar los grafos en cualquier runtime compatible con ONNX Runtime. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demás precisiones y que no se publican; las variantes que perdían calidad fueron descartadas y no se listan.

## Capacidades

- Reconocimiento automático del habla (ASR) en tiempo real, orientado a transcripción de flujo continuo.
- Detección de fin de turno (end-of-utterance, EOU), útil para sistemas de voz interactivos que necesitan saber cuándo el usuario ha terminado de hablar.
- Ejecución mediante ONNX Runtime en Python, C++, C#, transformers.js y otros lenguajes compatibles.
- Dos precisiones disponibles: bf16 y q8bf16, con pesos externos.
- Soporte de tool calling, agentes, visión, audio generativo o modo de razonamiento: no disponible (no es un modelo de lenguaje; es un modelo ASR).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz interactivos: el modelo puede transcribir el habla del usuario en streaming y detectar el fin de turno, permitiendo que el asistente responda en el momento adecuado sin esperas artificiales.
- Subtitulado en directo: al funcionar en tiempo real y con un tamaño reducido (120 M de parámetros), puede integrarse en aplicaciones de subtitulado para reuniones, clases o retransmisiones con latencia baja.
- Dictado por voz en aplicaciones de escritorio: la conversión a ONNX permite integrar el modelo en aplicaciones nativas en C++ o C# mediante ONNX Runtime, sin depender de frameworks de deep learning pesados.
- Transcripción en el navegador: gracias al formato ONNX y a la compatibilidad con transformers.js, puede ejecutarse en aplicaciones web del lado del cliente para dictado o búsqueda por voz.
- Sistemas de atención al cliente por voz: la detección de fin de turno facilita la gestión de conversaciones multi-turno en IVR y bots telefónicos, reduciendo la necesidad de silencios de espera fijos.
- Procesamiento por lotes de audio en pipelines de datos: el modelo puede transcribir grabaciones en servidores con GPU o CPU mediante ONNX Runtime, integrándose en flujos de análisis de llamadas o generación de actas.
- Prototipado rápido en investigación: al ser un modelo pequeño y portable, sirve para experimentar con arquitecturas ASR en tiempo real sin necesidad de infraestructura NVIDIA NeMo.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la calidad de transcripción y el rendimiento en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad (fleurs-en WER) | Velocidad | VRAM |
|---|---|---|---|---|---|
| bf16 | 241 MB | CUDA | 15,07 % | 4,3x tiempo real | 1.171 MB |
| q8bf16 | 217 MB | CUDA | 15,28 % | 4,2x tiempo real | 1.243 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en las dos precisiones publicadas (1.171 MB para bf16 y 1.243 MB para q8bf16), medidos en una RTX 4070 Ti.
- GPU recomendadas: el autor ha medido en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU NVIDIA con soporte CUDA y al menos 2 GB de VRAM debería ser suficiente según los datos de VRAM publicados.
- Cabe en GPU de consumo: sí, con las cifras de VRAM indicadas (en torno a 1,2 GB) cabe en la mayoría de GPU de consumo modernas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) con soporte CUDA; también es posible ejecución en CPU, aunque el autor solo detalla medidas en CUDA.
- Latencia y throughput: 4,3x tiempo real con bf16 y 4,2x tiempo real con q8bf16, según las medidas del autor en la RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/parakeet-realtime-eou-120m-v1-ONNX | aprox. 120 M | no disponible | ONNX | other (licencia del modelo base) | Hugging Face |
| nvidia/parakeet_realtime_eou_120m-v1 | aprox. 120 M | no disponible | no disponible | other | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo ASR, puede heredar sesgos acústicos y lingüísticos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: en ASR, el equivalente son errores de transcripción y sustituciones de palabras; el WER declarado en fleurs-en es de 15,07 % (bf16) y 15,28 % (q8bf16), lo que implica una tasa de error considerable en condiciones de ese conjunto de datos.
- Limitaciones de contexto o idioma: no se detallan los idiomas soportados; las únicas métricas publicadas corresponden a inglés (fleurs-en). No se especifica la longitud máxima de audio ni el contexto.
- Restricciones de licencia: la licencia es "other" y remite a la licencia del modelo base nvidia/parakeet_realtime_eou_120m-v1; es imprescindible revisar dicha licencia antes de cualquier uso comercial.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad de las precisiones publicadas contra la referencia original.
- Solo se publican dos precisiones (bf16 y q8bf16); no hay variantes para CPU sin CUDA detalladas en las métricas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día, por lo que su validación por la comunidad es inexistente.
- Para producción, conviene validar el WER en el dominio concreto de uso, ya que las métricas publicadas se limitan a fleurs-en.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-realtime-eou-120m-v1-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Licencia del modelo base: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
