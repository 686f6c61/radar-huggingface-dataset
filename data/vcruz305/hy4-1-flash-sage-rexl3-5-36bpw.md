# vcruz305/Hy4.1-Flash-SAGE-REXL3-5.36bpw

## Resumen

Hy4.1-Flash-SAGE-REXL3-5.36bpw es una cuantización de 5,36 bits por peso (bpw) del modelo Tencent Hy4.1-flash, publicada por el usuario vcruz305 en Hugging Face. Se trata de una conversión post-entrenamiento en formato ExLlamaV3 (EXL3) con la variante de cuantización SAGE-REXL3, pensada para reducir el espacio de almacenamiento y la VRAM necesaria en inferencia sin reentrenar el modelo original. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 54.441.891.373 parámetros de pesos completos según los metadatos del Hub.

La relevancia de esta ficha es práctica: el repositorio ocupa 173,6 GB y está pensado para ejecutarse con la librería exllamav3, lo que permite cargar un MoE de unos 54.400 millones de parámetros en hardware con menos VRAM de la habitual en precisión nativa. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No hay descargas ni likes registrados en el momento de la consulta, ni información pública sobre benchmarks o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (base Tencent Hy4.1-flash) |
| Parametros totales | 54.441.891.373 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), ~5,36 bits por peso, variante SAGE-REXL3 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (tag `license:other`) |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

Metadatos adicionales: pipeline `text-generation`, tarea conversacional, librería exllamav3, tamaño del repositorio 173,6 GB, acceso restringido (gated), creado y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo subyacente, Tencent Hy4.1-flash, es un transformer con arquitectura Mixture of Experts según la información disponible en los tags (`moe`). Esta publicación no incluye el modelo original, sino una cuantización derivada: los pesos originales se han comprimido a aproximadamente 5,36 bits por parámetro mediante EXL3, un esquema de cuantización de la familia ExLlamaV3 orientado a GPU, con la variante SAGE-REXL3 etiquetada en el nombre del repositorio.

No hay información disponible sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens procesados ni las técnicas de alineamiento (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas propias del modelo base más allá de su condición de MoE y de la técnica de cuantización aplicada.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`.
- Conversación: tarea declarada `conversational`.
- Modelo base MoE: se espera un comportamiento de razonamiento y generación acorde al modelo original, aunque esta publicación no documenta capacidades específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas sin declarar).
- Capacidades especiales (visión, audio, modo de reflexión): no disponible.

## Casos de uso

- Inferencia local en GPU con ExLlamaV3: el formato EXL3 está optimizado para la librería exllamav3, por lo que el caso principal es cargar el modelo cuantizado en una o varias GPU para servicios de generación de texto interactiva.
- Despliegue de un MoE de ~54.400M de parámetros con VRAM reducida: la cuantización a 5,36 bpw recorta el requisito de memoria frente a pesos nativos, útil para entornos donde no cabe la versión full precision.
- Servicio conversacional de largo plazo: el pipeline conversacional permite integrarlo en backends de chat con gestión de historial.
- Evaluación y pruebas de calidad de cuantización: para desarrolladores que quieran comparar SAGE-REXL3 frente a otras cuantizaciones del mismo modelo base en tareas de texto.
- Integración en aplicaciones de texto en producción con requisitos de licencia controlados: el acceso gated y la licencia `tencent-hy-license` hacen que sea adecuado para proyectos que acepten dichas condiciones.
- Prototipado de pipelines de inferencia con exllamav3: sirve como banco de pruebas de la librería y de su soporte de cuantización EXL3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Como referencia de tamaño, el repositorio ocupa 173,6 GB en disco; la VRAM necesaria será del orden del tamaño de los pesos cuantizados más la caché KV y overhead de inferencia.
- GPU recomendadas: no disponibles (depende del tamaño real de pesos y del contexto de inferencia).
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio sugiere que no cabe de forma trivial en una única GPU de consumo.
- Opciones de despliegue: exllamav3 (librería declarada). Otras opciones (llama.cpp, vLLM, TGI) no están documentadas para este formato EXL3.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vcruz305/Hy4.1-Flash-SAGE-REXL3-5.36bpw | 54.441.891.373 | no disponible | EXL3 / safetensors | tencent-hy-license | gated |
| tencent/Hy4.1-flash | no disponible en la información | no disponible | no disponible en la información | tencent-hy-license | no disponible en la información |
| Otras cuantizaciones del modelo base | no disponible | no disponible | no disponible | tencent-hy-license | no disponible |

No se dispone de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está gated y exige aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia `tencent-hy-license`: deben revisarse las restricciones de uso comercial y atribución antes de desplegar en producción.
- Cuantización a 5,36 bpw: aunque EXL3 suele conservar calidad razonable a estos niveles, no hay benchmarks publicados que confirmen la degradación exacta frente a los pesos nativos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no documentado en esta publicación; debe asumirse el comportamiento del modelo base.
- Limitaciones de contexto o idioma: no disponible; no se declaran idiomas ni longitud de contexto.
- Compatibilidad: está pensado para exllamav3; no está claro su uso con otros motores.
- Mantenimiento: el repositorio tiene 0 descargas y 0 likes y fue subido y actualizado el mismo día; no hay garantías de soporte o actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/Hy4.1-Flash-SAGE-REXL3-5.36bpw
- Modelo base (referenciado): https://huggingface.co/tencent/Hy4.1-flash
