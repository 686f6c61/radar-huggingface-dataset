# tekosML/gemma-4-31B-it-EXL3-16GB

## Resumen

Gemma-4-31B-it-EXL3-16GB es una cuantización de precisión mixta en formato nativo EXL3 del modelo multimodal google/gemma-4-31B-it, publicada por el usuario tekosML. Su objetivo es hacer viable la inferencia de un modelo de 31.000 millones de parámetros (según la nomenclatura del modelo base) en GPUs de la clase de 16 GB de VRAM, manteniendo el codificador visual en FP16 sin pérdida. El resultado ocupa 15,82 GiB en repositorio, de los cuales 14,75 GiB corresponden a los pesos de texto y 1,07 GiB al codificador de visión.

La cuantización emplea una asignación mixta de bits por componente: 4,0 bpw en las capas de atención (60 capas), 3,5 bpw en los GatedMLP, 6,0 bpw en el `lm_head` (con 44,58 dB de SQNR), 8,0 bpw en los embeddings y FP16 en el codificador visual. La tasa efectiva del decodificador es de 3,64 bpw, con un SQNR medio por capa de 42,23 dB (rango 30,1–54,8 dB) y un error relativo de Frobenius medio de 0,0114.

Es relevante porque permite ejecutar un modelo multimodal instruction-tuned de gran tamaño en hardware de consumo mediante ExLlamaV3, sin sobrecarga de inferencia adicional al ser formato EXL3 nativo. Sin embargo, el dato real de parámetros en los safetensors es de 8.495.031.148, lo que no concuerda con la denominación "31B" del modelo base; esta discrepancia debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), cuantizado en EXL3 |
| Parametros totales | 8.495.031.148 (según safetensors); el modelo base se denomina "31B" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixto: 4,0 bpw atención, 3,5 bpw MLP, 6,0 bpw lm_head, 8,0 bpw embeddings, FP16 en visión (3,64 bpw efectivos en decodificador) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (hereda la del modelo base google/gemma-4-31B-it) |
| Formato de pesos | safetensors en formato nativo EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un modelo multimodal image-text-to-text de la familia Gemma 4, ajustado para instrucciones. Esta ficha corresponde exclusivamente a la cuantización: no se ha reentrenado el modelo, sino que se han cuantizado sus pesos a EXL3 con una asignación de bits diferenciada por tipo de capa. El decodificador consta de 60 capas con atención a 4,0 bpw y GatedMLP a 3,5 bpw; los embeddings se mantienen a 8,0 bpw y el `lm_head` a 6,0 bpw para preservar la fidelidad de la distribución de salida. El codificador visual se conserva en FP16 sin pérdida.

La model card reporta telemetría de cuantización por capa: SQNR medio de 42,23 dB, con un rango de 30,1 a 54,8 dB, y error relativo de Frobenius medio de 0,0114. El `lm_head` alcanza 44,58 dB de SQNR. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Tampoco se detalla ninguna innovación técnica adicional más allá del propio esquema de cuantización mixta.

## Capacidades

- Generación de texto conversacional con ajuste a instrucciones (sufijo `-it` del modelo base).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con codificador visual en FP16.
- Razonamiento y respuesta multi-turno, presumiblemente, dado el ajuste instruct del modelo base (no verificado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede recibir imágenes y texto y responder de forma conversacional, lo que permite desplegar un asistente con comprensión visual en una estación de trabajo con GPU de 16 GB, sin depender de APIs externas.
- Análisis de documentos con capturas o diagramas: al combinar entrada de imagen y texto, puede extraer información de gráficos, capturas de pantalla o figuras y responder preguntas sobre ellas, manteniendo el codificador visual en FP16 para no degradar la percepción.
- Prototipado de aplicaciones image-text-to-text: gracias a su tamaño contenido en VRAM, sirve para iterar rápidamente en el desarrollo de pipelines de visión-lenguaje antes de escalar a modelos mayores.
- Investigación en cuantización: la telemetría por capa (SQNR, error de Frobenius) y el esquema mixto lo convierten en un caso de estudio útil para evaluar el impacto de la cuantización EXL3 en modelos multimodales.
- Despliegue en entornos con restricciones de memoria: al ocupar 15,82 GiB totales, encaja en GPUs de 16 GB, lo que facilita su uso en equipos de sobremesa o servidores de gama media.
- Generación de descripciones y etiquetado de imágenes: puede emplearse para producir descripciones textuales o metadatos a partir de imágenes en lotes, siempre que se valide la calidad de salida.
- Evaluación comparativa de fidelidad de cuantización: útil para medir la degradación respecto al modelo base en tareas de texto e imagen, dado que se publican métricas de reconstrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,82 GiB para cargar todos los pesos (14,75 GiB de texto + 1,07 GiB de visión); se necesita margen adicional para la caché KV, cuyo tamaño depende de la longitud de contexto configurada.
- GPU recomendadas: GPUs con 16 GB o más de VRAM, como RTX 4080, RTX 4090, RTX 5080/5090, A100, H100. En GPUs de 16 GB exactos el margen para caché es muy ajustado.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores, siempre que se limite la longitud de contexto para la caché KV.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| tekosML/gemma-4-31B-it-EXL3-16GB | 8.495.031.148 (safetensors) | no disponible | EXL3 mixto (3,64 bpw efectivos) | apache-2.0 | safetensors EXL3 |
| google/gemma-4-31B-it (base) | no disponible | no disponible | FP16/BF16 original | apache-2.0 | safetensors |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | apache-2.0 | no disponible |

No se dispone de datos de benchmarks ni de otras cuantizaciones comparables en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Discrepancia de tamaño: el modelo se denomina "31B" pero los safetensors declaran 8.495.031.148 parámetros; conviene verificar el modelo base antes de asumir capacidades.
- La cuantización introduce pérdida de fidelidad: SQNR medio de 42,23 dB y mínimo de 30,1 dB en algunas capas; puede degradar tareas sensibles a precisión numérica.
- Riesgo de alucinación inherente al modelo base; no se documenta mitigación específica.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada; la caché KV debe dimensionarse manualmente y consume VRAM adicional.
- Licencia: aunque la model card declara apache-2.0, indica que hereda la licencia del modelo base; deben revisarse los términos de google/gemma-4-31B-it para uso comercial.
- Compatibilidad limitada a ExLlamaV3; no hay soporte confirmado en otros motores de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de la calidad de la cuantización.
- El margen de VRAM en GPUs de 16 GB es mínimo; contextos largos pueden provocar OOM.

## Enlaces

- Hugging Face: https://huggingface.co/tekosML/gemma-4-31B-it-EXL3-16GB
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
