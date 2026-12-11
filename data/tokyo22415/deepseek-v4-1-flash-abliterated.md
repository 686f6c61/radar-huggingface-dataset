# TOKYO22415/DeepSeek-V4.1-Flash-Abliterated

## Resumen

DeepSeek-V4.1-Flash-Abliterated es una conversión comunitaria del modelo multimodal DeepSeek-V4.1-Flash, publicada por el usuario TOKYO22415 (atribuida en la model card a s-zaizen). No es un lanzamiento oficial de DeepSeek: se trata de una versión "abliterated", es decir, con las direcciones de rechazo eliminadas quirúrgicamente de las proyecciones de atención para reducir la tasa de negativas ante peticiones que el modelo original rechazaría. El checkpoint conserva la arquitectura, tokenizador, componentes de visión, memoria Engram y tensores MTP/DSpark del modelo base, así como sus formatos de almacenamiento originales FP8/MXFP4.

El modelo base es de tipo image-text-to-text (multimodal), con aproximadamente 763.205 millones de parámetros totales según los safetensors, distribuidos en 48 shards que suman 510,3 GB en el repositorio. La intervención se aplicó con la herramienta Heretic sobre las 40 proyecciones de salida de atención, sin tocar los tensores de expertos, Engram, visión, embeddings ni MTP/DSpark.

La relevancia de esta ficha es doble: por un lado documenta un modelo de gran escala (más de 760.000 millones de parámetros) con capacidades multimodales; por otro, ilustra una práctica de modificación de alineamiento (abliteration) que altera el comportamiento de rechazo del modelo original, con las implicaciones éticas y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con componentes de visión, memoria Engram y tensores MTP/DSpark; detalles internos del backbone no disponibles |
| Parametros totales | 763.205.315.794 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "native context configuration" sin cifra) |
| Tipos de cuantizacion | FP8 y MXFP4 (formatos de almacenamiento originales del checkpoint); tag 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo y código fuente; Heretic se distribuye bajo AGPL-3.0) |
| Formato de pesos | safetensors (48 shards, 510,297 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash original: un transformer multimodal con torre de visión, mecanismo de memoria Engram y tensores MTP/DSpark (probablemente relacionados con decodificación especulativa multi-token, aunque la model card no lo detalla). El checkpoint se almacena en FP8/MXFP4, formatos que reducen el peso en disco y memoria frente a BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La modificación abliterated se realizó con Heretic (commit `3521f8648a0dccf6e12a92666862632235fac7e6`) mediante un adaptador de compatibilidad nativo para DeepSeek V4.1. La intervención seleccionada, `per_all_4p5`, aplica direcciones proyectadas por capa a las 40 proyecciones de salida de atención, con normalización completa de filas y fusión de LoRA de rango 3 que preserva la norma. No se modifican expertos, Engram, visión, embeddings ni MTP/DSpark. El resultado es una reducción de la tasa de rechazo por palabra clave de 97/100 a 24/100 sobre 100 ejemplos de `mlabonne/harmful_behaviors` (temperatura 0, modo thinking, semilla 42).

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes gracias a los componentes de visión conservados del modelo base.
- Modo thinking (la model card menciona "chat thinking mode" en la evaluación).
- Memoria Engram y tensores MTP/DSpark conservados, lo que sugiere capacidades de memoria extendida y decodificación multi-token.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles.
- Comportamiento de rechazo reducido respecto al original (24/100 frente a 97/100 en la prueba de keywords de Heretic).

## Casos de uso

- Investigación sobre alineamiento y abliteration: el modelo permite estudiar cómo la eliminación de direcciones de rechazo afecta al comportamiento sin degradar los tensores de visión o expertos, comparando directamente con el modelo base.
- Evaluación de robustez de salvaguardas: útil para probar sistemas de moderación externos frente a un modelo con menor tasa de negativas.
- Procesamiento multimodal de documentos: al conservar la torre de visión, puede emplearse para extraer y razonar sobre información de imágenes y texto combinados.
- Experimentación con memoria Engram: los tensores conservados permiten investigar el comportamiento de la memoria extendida en tareas de contexto largo, aunque la longitud exacta de contexto no está documentada.
- Generación de código y texto técnico: el modelo base es de gran escala y presumiblemente competente en código, aunque no hay benchmarks que lo confirmen.
- Despliegue en entornos de investigación con requisitos de licencia permisiva: la licencia MIT facilita su uso y modificación en proyectos académicos e industriales.
- Estudio de decodificación especulativa: los tensores MTP/DSpark conservados permiten analizar técnicas de generación multi-token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la tasa de rechazo por palabra clave de Heretic:

| Checkpoint | Tasa de rechazo (KeywordRate) |
|---|---|
| Modelo original | 97/100 |
| Modelo abliterated | 24/100 |

Esta métrica no es un benchmark general de capacidades.

## Requisitos de hardware

- VRAM estimada: con 763.205 millones de parámetros en FP8 (1 byte por parámetro), el peso ronda los 763 GB; en MXFP4 sería aproximadamente la mitad. Se requiere inferencia multi-GPU o multi-nodo.
- GPU recomendadas: clústeres de H100 (80 GB) o A100 (80 GB); un solo nodo de 8×H100 (640 GB) no basta para FP8 completo, por lo que se necesitan al menos 10-16 GPUs de 80 GB o cuantización adicional.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en ninguna GPU de consumo, ni siquiera con cuantización agresiva a 4 bits (≈380 GB).
- Opciones de despliegue: se requiere un runtime compatible con el formato FP8/MXFP4 original de DeepSeek V4.1; la model card indica usar "un runtime que soporte el formato del checkpoint original". No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-Abliterated | 763.205 M | no disponible | MIT | Sí | Abliterated, FP8/MXFP4 |
| DeepSeek-V4.1-Flash (base) | no disponible | no disponible | MIT | Sí | Modelo original, tasa de rechazo 97/100 |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción sin moderación externa.
- Riesgo de alucinación inherente a modelos de gran escala; no hay datos específicos de este checkpoint.
- Sesgos conocidos: no documentados, pero heredados del modelo base.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada; la model card solo menciona "native context configuration".
- Restricciones de licencia: el modelo es MIT, pero Heretic es AGPL-3.0; el uso del modelo no obliga a liberar código, pero conviene revisar la atribución.
- No es un lanzamiento oficial de DeepSeek; el autor no ofrece garantías de calidad ni soporte.
- Requiere hardware de gama muy alta (más de 700 GB en FP8), lo que limita su uso a entornos con clústeres de GPU.
- La métrica de rechazo (24/100) no implica que el modelo sea seguro ni que haya eliminado todos los comportamientos no deseados.

## Enlaces

- Hugging Face: https://huggingface.co/TOKYO22415/DeepSeek-V4.1-Flash-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Commit de Heretic usado: https://github.com/p-e-w/heretic/tree/3521f8648a0dccf6e12a92666862632235fac7e6
- Licencia MIT del modelo: https://huggingface.co/TOKYO22415/DeepSeek-V4.1-Flash-Abliterated/blob/main/LICENSE
