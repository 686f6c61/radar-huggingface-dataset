# richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF

## Resumen

`richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF` es una cuantización en formato GGUF del modelo `Mistral-Small-Instruct-2409-DiM-heretic`, publicado por el usuario richardyoung. Se trata de un derivado de Mistral Small Instruct 2409 (aproximadamente 22,2 mil millones de parámetros según los metadatos de pesos del Hub) al que se le ha aplicado una técnica de "abliteration" o eliminación de direcciones de rechazo, orientada a producir un modelo sin los mecanismos de censura típicos del modelo original. El repositorio incluye cuantizaciones con `imatrix` para su uso en llama.cpp y Ollama.

La relevancia de esta variante reside en su enfoque de investigación sobre "heretic" y modelos "abliterated" (asociado a la referencia arXiv 2611.17846), así como en su disponibilidad en GGUF para ejecución local en hardware de consumo. El acceso está restringido: requiere aceptar condiciones en Hugging Face antes de descargar.

No obstante, debe tenerse en cuenta que el repositorio tiene cero descargas y cero "likes" en el momento de la consulta, no proporciona resultados de benchmarks y su licencia propia ("mrl") no está claramente definida en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral Small Instruct 2409); detalles específicos de la modificación no disponibles |
| Parámetros totales | 22.247.282.688 (~22,2 B), según metadatos de pesos del Hub |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix; relación completa de niveles de cuantización no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | mrl (`other`) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |
| Tamaño del repositorio | 71,0 GB |
| Pipeline | text-generation |
| Acceso | Restringido (gated) |
| Modelo base | `richardyoung/Mistral-Small-Instruct-2409-DiM-heretic` |

## Arquitectura y entrenamiento

El modelo es un derivado de Mistral Small Instruct 2409, un transformer de aproximadamente 22,2 mil millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, y no se confirma el uso de RLHF o DPO en esta variante.

La innovación técnica destacable es la técnica "heretic" de abliteration, que busca eliminar las direcciones de activación asociadas al rechazo en el modelo original para obtener un modelo sin censura. El repositorio cita la referencia arXiv 2611.17846 y emplea cuantización con `imatrix` para mitigar la pérdida de calidad en la conversión a GGUF. El sufijo "DiM" no está explicado en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés.
- Modelo derivado de un modelo instruct, por lo que conserva la capacidad de seguir instrucciones, aunque las evaluaciones específicas tras la abliteration no están disponibles.
- Uso en llama.cpp y Ollama gracias al formato GGUF.
- Capacidad de "uncensored" / sin rechazos, resultado de la técnica de abliteration.
- Soporte de tool calling, agentes, visión o multimodalidad: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según los metadatos.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el efecto de la abliteration en las tasas de rechazo y en la calidad de las respuestas, comparándolo con el modelo base original.
- Evaluación local de modelos "uncensored": útil para probar en llama.cpp u Ollama cómo responde un modelo sin mecanismos de rechazo en escenarios controlados de laboratorio.
- Generación de texto creativo sin restricciones de censura en entornos de investigación: para estudiar sesgos, tono y estilo en contenido sensible bajo supervisión.
- Análisis de robustez de cuantizaciones GGUF con imatrix: permite comparar la degradación de calidad entre niveles de cuantización de un modelo de ~22 B.
- Experimentación con pipelines de generación de texto en inglés: integración mediante `text-generation` en flujos de trabajo de investigación con acceso restringido.
- Análisis comparativo de modelos derivados de Mistral Small: estudio de cómo las técnicas de modificación alteran comportamiento, seguridad y rendimiento respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye datos de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~22,2 B en GGUF, el tamaño del repositorio (71,0 GB) sugiere cuantizaciones de 4 a 8 bits, pero no se especifican los niveles individuales.
- GPU recomendadas: no disponible en la información proporcionada.
- Ajuste en GPU de consumo: no confirmado; dependerá del nivel de cuantización elegido, que no está detallado.
- Opciones de despliegue: llama.cpp y Ollama (según los tags); otras opciones como vLLM o TGI no están mencionadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-DiM-heretic-GGUF | ~22,2 B | no disponible | no disponible | mrl (`other`) | GGUF, gated |
| Mistral Small Instruct 2409 (original) | ~22,2 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Otros modelos GGUF "abliterated" de ~22 B | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos comparativos suficientes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido sensible, dañino o sesgado; debe usarse con cautela y en entornos controlados.
- Riesgo de alucinación: no hay evaluaciones disponibles tras la modificación, por lo que la calidad factual puede verse degradada respecto al modelo original.
- Idiomas: solo inglés según los metadatos; el uso en otros idiomas no está soportado oficialmente.
- Licencia "mrl" (`other`): las condiciones exactas no están claramente definidas en la información disponible; verificar antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Repositorio sin descargas ni "likes": sin validación comunitaria ni evidencia de uso en producción.
- El tamaño del repositorio (71,0 GB) implica requisitos de almacenamiento y descarga considerables.
- No se documentan niveles de cuantización concretos ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic
- Referencia arXiv: https://arxiv.org/abs/2611.17846
