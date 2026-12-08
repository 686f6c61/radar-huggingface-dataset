# yamroom/plamo-3-translate-0.8b-livesub-GGUF

## Resumen

PLaMo-3-Translate-0.8B-LiveSub (GGUF) es una cuantización y ajuste fino del modelo de traducción `pfnet/plamo-3-translate-0.8b` de Preferred Networks, publicada por el usuario `yamroom`. El modelo está especializado en la traducción de subtítulos en directo de vídeo, concretamente de japonés e inglés a chino, y se ha empaquetado en formato GGUF para su uso dentro de la aplicación Android LiveSub. Con 890 millones de parámetros, está pensado para inferencia local en dispositivos con recursos limitados, no para despliegues de servidor a gran escala.

El ajuste se realizó mediante LoRA (r=32) sobre el modelo base de 0.8B, destilando las traducciones generadas por el modelo mayor `pfnet/plamo-3-translate-31b` sobre aproximadamente 20.000 líneas de subtítulos manuales del corpus YODAS2. El resultado es un modelo pequeño que imita el comportamiento de traducción de un modelo 39 veces mayor, con un formato de entrada PFML3 que incorpora historial de traducción para mantener coherencia entre líneas consecutivas.

La relevancia de esta ficha es acotada: se trata de un fine-tune personal, sin descargas ni validación comunitaria en el momento de su publicación, orientado a un caso de uso muy concreto (subtitulado en vivo JP/EN→ZH en Android). No obstante, resulta interesante como ejemplo de destilación de un modelo de traducción grande a un 0.8B ejecutable en local, y como muestra de cuantización con imatrix para GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base PLaMo 3 Translate 0.8B; detalles internos no disponibles) |
| Parametros totales | 890.344.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (GGUF, generado con imatrix) |
| Idiomas soportados | Japonés e inglés como origen, chino como destino (según la model card) |
| Licencia | PLaMo Community License Agreement |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de `pfnet/plamo-3-translate-0.8b`, un transformer de traducción de Preferred Networks con 890 millones de parámetros. Sobre esa base se aplicó un ajuste LoRA con rango 32, destilando las salidas del modelo `pfnet/plamo-3-translate-31b` sobre unas 20.000 líneas de subtítulos manuales procedentes de YODAS2. El formato de entrenamiento es PFML3 e incluye historial de traducción, de modo que el modelo aprende a condicionar cada línea sobre las anteriores para mantener coherencia en el subtitulado secuencial.

La innovación técnica destacable no está en la arquitectura, sino en el proceso: destilación de un modelo de 31B a uno de 0.8B mediante LoRA, con evaluación sobre un conjunto retenido de 828 líneas usando chrF contra las traducciones del modelo profesor. Los resultados reportados son chrF 48,0 para el modelo destilado, 47,9 para el modelo oficial de 0.8B y 48,1 para la recuantización del original, lo que indica que el ajuste no degrada la calidad respecto al base en esa métrica. La cuantización Q4_0 se generó con imatrix para preservar mejor la calidad en 4 bits.

## Capacidades

- Traducción de texto de japonés e inglés a chino, orientada específicamente a subtítulos de vídeo.
- Procesamiento de secuencias de subtítulos con historial de traducción en formato PFML3, lo que permite coherencia entre líneas consecutivas.
- Inferencia local en formato GGUF, apta para ejecución en CPU y dispositivos móviles.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües limitadas a los pares JP→ZH y EN→ZH indicados en la model card.

## Casos de uso

- Subtitulado en directo en Android: integrado en la aplicación LiveSub, el modelo traduce líneas de subtítulos JP/EN a chino en tiempo real sobre el dispositivo, sin depender de la nube, gracias a su tamaño de 0.8B en Q4_0.
- Traducción de vídeos pregrabados con subtítulos existentes: se puede procesar un archivo de subtítulos línea a línea manteniendo el historial PFML3 para conservar coherencia terminológica entre escenas.
- Prototipado de pipelines de traducción de bajo coste: sirve como componente ligero en un sistema mayor donde el coste por token o la latencia importan más que la calidad máxima.
- Investigación sobre destilación de modelos de traducción: el par de archivos incluidos (fine-tune y recuantización del original) permite comparar directamente el efecto de la destilación sobre el mismo modelo base.
- Traducción offline en entornos sin conectividad: al ser GGUF y ejecutable en local, encaja en escenarios con redes restringidas o requisitos de privacidad.
- Evaluación de cuantización con imatrix en modelos pequeños de traducción: el repositorio ofrece un ejemplo reproducible de Q4_0 con imatrix sobre un transformer de 0.8B.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas chrF del conjunto retenido (828 líneas) frente a las traducciones del modelo profesor de 31B:

| Modelo | chrF (828 lineas, vs. profesor 31B) |
|---|---|
| Destilado (fine-tune LiveSub) | 48,0 |
| Oficial 0.8B | 47,9 |
| Recuantización del original | 48,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_0 de 0.8B ocupa del orden de 0,5-0,6 GB, por lo que la inferencia cabe holgadamente en GPUs de 4 GB o menos; en CPU el requisito es de RAM similar.
- El repositorio completo pesa 1,1 GB (incluye el fine-tune y la recuantización de comparación).
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutarlo; también es viable en CPU y en dispositivos Android de gama media-alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPUs con al menos 2 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| plamo-3-translate-0.8b-livesub (este) | 890 M | No disponible | JP/EN→ZH | PLaMo Community License | GGUF Q4_0 |
| pfnet/plamo-3-translate-0.8b | 890 M | No disponible | Según modelo base | PLaMo Community License | Safetensors |
| pfnet/plamo-3-translate-31b | 31 B (aprox.) | No disponible | Según modelo base | PLaMo Community License | Safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de traducción de la misma categoría (por ejemplo, NLLB, M2M-100 o Helsinki-NLP) en la información proporcionada, por lo que la comparación se limita a la familia PLaMo.

## Limitaciones y advertencias

- Fine-tune personal sin validación comunitaria: cero descargas y cero likes en el momento de la publicación, lo que implica ausencia de revisión externa.
- Especializado exclusivamente en subtítulos JP/EN→ZH; su rendimiento fuera de ese dominio (texto técnico, literario, otros pares de idiomas) no está documentado.
- Depende del formato PFML3 con historial de traducción; usarlo sin ese contexto puede degradar la calidad.
- El modelo base y este derivado están sujetos a la PLaMo Community License Agreement, que puede imponer restricciones al uso comercial; es necesario revisar los términos antes de un despliegue en producción.
- Riesgo de alucinación y de errores de traducción en líneas ambiguas o con jerga, inherente a un modelo de 0.8B.
- Los objetivos de entrenamiento fueron generados por el modelo de 31B, por lo que hereda sus sesgos y errores de traducción.
- Solo se ofrece cuantización Q4_0; no hay variantes Q5, Q8 o FP16 en el repositorio, lo que limita el ajuste fino de calidad frente a velocidad.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yamroom/plamo-3-translate-0.8b-livesub-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Modelo profesor (31B): https://huggingface.co/pfnet/plamo-3-translate-31b
- Licencia PLaMo Community (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
