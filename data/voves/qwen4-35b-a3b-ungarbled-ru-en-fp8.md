# voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8

## Resumen

Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario voves en Hugging Face. Se trata de una variante orientada a los idiomas ruso e inglés, presumiblemente destinada a corregir o mejorar la calidad de generación en ruso (el sufijo "Ungarbled" sugiere una limpieza de texto corrupto o mal codificado). El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors con cuantización FP8.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parámetros totales y 3B activos por token, según la nomenclatura del ID. Sin embargo, el recuento real de parámetros en los archivos safetensors es de 56.823.261.843 (aproximadamente 56,8B), lo que indica que el nombre comercial "35B" no coincide con el número real de parámetros almacenados, posiblemente debido a la inclusión de capas de atención, embeddings o expertos adicionales. El repositorio ocupa 60,2 GB.

La relevancia de este modelo es limitada: se publicó el 11 de diciembre de 2026, no tiene descargas ni likes, y la model card es extremadamente escasa (solo metadatos de licencia e idiomas). No se dispone de información sobre el proceso de entrenamiento, los datos utilizados ni los benchmarks. Es un modelo de nicho para experimentación con texto ruso e inglés, no recomendado para producción sin una evaluación previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basado en Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (el modelo se distribuye ya cuantizado en FP8) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), heredada del modelo base Qwen/Qwen4-35B-A3B-FP8. El nombre "A3B" indica que se activan aproximadamente 3 mil millones de parámetros por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamaño total. El modelo se distribuye en precisión FP8, lo que reduce el uso de memoria y acelera la inferencia en GPUs compatibles (por ejemplo, H100, L40S, RTX 4090 con soporte FP8).

No se dispone de información sobre los datos de entrenamiento del fine-tune: no se especifica el número de tokens, la composición del dataset, ni si se utilizaron técnicas de RLHF, DPO o ajuste supervisado. El sufijo "Ungarbled" sugiere que el fine-tune se centró en corregir texto corrupto o mal codificado en ruso, pero no hay documentación que lo confirme. Tampoco se detallan innovaciones técnicas adicionales más allá de las propias del modelo base (MoE y cuantización FP8).

## Capacidades

- Generación de texto en ruso e inglés, con especial énfasis en la corrección de texto corrupto o mal codificado (según el nombre "Ungarbled").
- Razonamiento y generación de código: heredadas del modelo base Qwen4, aunque no hay evaluación específica para este fine-tune.
- Soporte de tool calling / function calling: presumiblemente heredado del modelo base, pero no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas a ruso e inglés según los metadatos.
- No se mencionan capacidades de visión, audio ni modo "thinking" (etiquetas think) en la información disponible.

## Casos de uso

- Corrección de texto ruso corrupto: el modelo puede emplearse para limpiar y normalizar textos con codificación defectuosa (mojibake) o errores de transmisión, gracias a su especialización "Ungarbled". Adecuado para pipelines de preprocesamiento de datos.
- Traducción ruso-inglés y inglés-ruso: aunque no se documenta explícitamente, el fine-tune sobre ambos idiomas sugiere utilidad en traducción automática, especialmente en dominios con texto ruidoso.
- Generación de contenido en ruso para blogs o documentación técnica: el modelo puede redactar textos en ruso con mayor fluidez que el base, si el fine-tune ha mejorado la calidad lingüística.
- Procesamiento de documentos históricos o digitalizados: útil para recuperar texto ruso mal codificado de archivos antiguos o escaneos OCR defectuosos.
- Chatbots de atención al cliente en ruso: con la ventana de contexto del modelo base (no disponible), podría gestionar conversaciones multi-turno, aunque la falta de benchmarks lo hace arriesgado para producción.
- Experimentación e investigación: modelo de nicho para estudiar el efecto de fine-tunes correctivos en modelos MoE cuantizados a FP8, especialmente en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8, por lo que se necesitan al menos 64 GB de VRAM para cargar los pesos completos. Con cuantizaciones adicionales (por ejemplo, a 4 bits) podría reducirse a ~30 GB, pero no se proporcionan versiones GGUF ni GPTQ.
- GPU recomendadas: NVIDIA H100 (80 GB), A100 (80 GB), L40S (48 GB no suficiente para FP8 completo), o múltiples RTX 4090 (24 GB cada una, necesitarías al menos 3 para FP8).
- ¿Cabe en consumer GPU? No en una sola RTX 4090 (24 GB) con FP8. Sería necesario usar cuantización a 4 bits (no disponible en el repo) o repartir el modelo en varias GPUs.
- Opciones de despliegue: vLLM (soporta FP8 y MoE), TensorRT-LLM, o llama.cpp (si se generan versiones GGUF, no incluidas). Ollama no soporta FP8 directamente.
- Latencia y throughput estimados: no disponibles. Al ser MoE con 3B activos, la latencia por token debería ser relativamente baja en comparación con un modelo denso de 56B, pero no hay mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-RU-EN-FP8 | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B (según nombre) / 3B activos | no disponible | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otros fine-tunes de Qwen4 en ruso | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (fine-tunes correctivos en ruso sobre MoE). Se recomienda consultar el modelo base para evaluaciones de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un fine-tune sobre Qwen4, podría heredar sesgos del modelo base, pero no hay evaluación.
- Riesgo de alucinación: alto en ausencia de benchmarks y de documentación sobre el entrenamiento. No se recomienda su uso en producción sin validación.
- Limitaciones de contexto o idioma: solo se declaran ruso e inglés; el contexto máximo no se especifica. El fine-tune podría degradar el rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales (no verificados). Se recomienda revisar la licencia del modelo base.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. La model card es prácticamente vacía. El nombre "Ungarbled" no está respaldado por documentación técnica. El recuento real de parámetros (56,8B) difiere del nombre comercial (35B), lo que puede afectar a la planificación de recursos. No se proporcionan versiones cuantizadas adicionales (GGUF, GPTQ) para facilitar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/voves/Qwen4-35B-A3B-Ungarbled-RU-EN-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
