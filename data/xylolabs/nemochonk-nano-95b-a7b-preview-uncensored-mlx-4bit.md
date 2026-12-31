# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo MistralAI NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Xylolabs. Se trata de una variante modificada mediante técnicas de abliteration y "uncensored" que elimina o reduce los mecanismos de rechazo del modelo original, orientada a casos de uso sin filtros de contenido. El modelo tiene capacidad multimodal image-text-to-text, lo que indica soporte de entrada de imágenes y texto.

La nomenclatura 95B-A7B sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, aunque estos datos no están verificados de forma oficial en la ficha del repositorio. El formato MLX lo hace específico para ejecución en hardware Apple Silicon (M1/M2/M3/M4), no para GPUs convencionales NVIDIA o AMD.

La relevancia actual radica en la combinación de una arquitectura MoE grande con cuantización de 4 bits para ejecución local en equipos Apple, junto con la eliminación de restricciones de contenido para aplicaciones de investigación sin censura. El acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face, y la licencia es la mistral-5-ecosystem-open-weight-license, con implicaciones comerciales que el usuario debe revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferido de la nomenclatura A7B; no verificado oficialmente) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No disponible (inferido ~7B por la nomenclatura A7B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, mxfp4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX, safetensors |

## Arquitectura y entrenamiento

La arquitectura se infiere como un transformer de mezcla de expertos (MoE) a partir de la nomenclatura 95B-A7B, que indica aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview. La ficha no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO durante el entrenamiento del modelo original.

La versión publicada por Xylolabs ha sido modificada mediante técnicas de abliteration para eliminar o reducir los mecanismos de rechazo del modelo base. Posteriormente se ha cuantizado a 4 bits en formato MLX con cuantización mxfp4, lo que reduce el peso del repositorio a 56,7 GB. El modelo mantiene capacidades multimodales image-text-to-text del modelo base.

## Capacidades

- Generación de texto y capacidades multimodales image-text-to-text (entrada de imágenes y texto).
- Razonamiento y generación de código (heredadas del modelo base Mistral de 95B).
- Respuestas sin filtros de contenido mediante abliteration (eliminación de mecanismos de rechazo).
- No se ha confirmado soporte de tool calling o function calling en la ficha disponible.
- No se ha confirmado soporte de agentes o razonamiento multi-paso.
- Capacidades multilingües no especificadas (idiomas soportados no disponibles).
- Ejecución optimizada para MLX en Apple Silicon.

## Casos de uso

- Investigación en alineación y safety: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el modelo base original en tareas de evaluación de contenido sensible.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativas que el modelo base rechazaría por sus mecanismos de seguridad, ejecutado localmente en equipos Apple.
- Desarrollo y prototipado en Apple Silicon: ejecución local de un modelo MoE de ~95B con cuantización 4-bit MLX en equipos con memoria unificada suficiente, para experimentación sin depender de la nube.
- Evaluación de capacidades multimodales: análisis de imágenes en entornos de investigación donde se requiere un modelo sin filtros de contenido.
- Generación de código en entornos aislados: uso en laboratorios de seguridad donde se necesita un modelo de código sin rechazos para pruebas de análisis estático o generación de pruebas.
- Estudio de cuantización mxfp4: comparación del impacto de la cuantización 4-bit MLX frente al modelo base en tareas de razonamiento y generación, para medir degradación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente para alojar el modelo cuantizado. El repositorio pesa 56,7 GB, por lo que se requiere un equipo con al menos 64 GB de memoria unificada para carga completa, aunque el consumo real puede variar.
- No es compatible con GPUs NVIDIA o AMD de forma nativa: el formato MLX es específico de Apple Silicon.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) en formato MLX.
- Opciones de despliegue: librería MLX (Apple), mlx-lm, sin soporte confirmado para vLLM, llama.cpp, Ollama o TGI en formato MLX.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | No disponible (~95B totales / ~7B activos inferidos) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | No disponible (~95B / ~7B inferidos) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas MoE similares (p. ej. Mixtral, Qwen MoE) | No se dispone de datos comparables en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteration y la marca "uncensored" eliminan o reducen los rechazos del modelo base, por lo que puede generar contenido sensible, ofensivo o potencialmente dañino. No es apto para producción con usuarios finales sin filtros externos.
- Riesgo de alucinación no cuantificado; no hay benchmarks disponibles.
- Idiomas soportados no especificados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no disponible; no se garantiza soporte de contextos largos.
- Licencia mistral-5-ecosystem-open-weight-license: revisar condiciones de uso comercial y redistribución antes de producción; es una licencia "other" con términos específicos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, y la redistribución está sujeta a dichas condiciones.
- Cuantización 4-bit (mxfp4): degradación de calidad esperada frente al modelo base en formato completo; el impacto no está medido en la información disponible.
- Formato MLX: no portable a GPUs convencionales; requiere Apple Silicon.
- La eliminación de filtros de seguridad puede incumplir los términos de uso del modelo base; verificar cumplimiento legal en cada jurisdicción.
- Tamaño de parámetros no verificado por la propia ficha: la nomenclatura 95B-A7B es una inferencia, no un dato oficial confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
