# SourceHat-Labs/Ergo-EXL3-2.2bpw

## Resumen

Ergo-EXL3-2.2bpw es una conversión cuantizada del modelo Amazon-FMR/Ergo-bf16, publicada por SourceHat-Labs. No se trata de un modelo entrenado desde cero, sino de un checkpoint de pesos exclusivamente (weight-only) obtenido mediante EXL3, un esquema de cuantización de pesos con precisión mixta. El resultado ocupa 304,5 GB en el repositorio, con un promedio efectivo de 2,203696 bits por peso incluyendo escalas y metadatos, frente a los aproximadamente 304 GB en bf16 del modelo original de 152.132.747.008 parámetros.

El modelo base, Ergo, procede de Amazon-FMR y se distribuye bajo la Amazon Ergo Open-Weights License. Su arquitectura es de tipo mezcla de expertos (MoE), a juzgar por la presencia de proyecciones de expertos enrutados y expertos compartidos, con atención local y global diferenciadas y una FFN densa en la capa 0. La longitud máxima de posición configurada es de 1.048.576 tokens, aunque la propia model card advierte que esto no garantiza una longitud de servicio soportada.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras conversiones EXL3 de un modelo MoE de gran tamaño con atención híbrida; por otro, advierte de una limitación práctica importante, ya que el checkpoint no carga con TabbyAPI/ExLlamaV3 estándar y requiere un loader específico consciente de Ergo que no se incluye. Es, por tanto, material para experimentación con cuantización extrema más que para despliegue inmediato en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con expertos enrutados y compartidos, atención local y global, FFN densa en capa 0; detalles completos no disponibles |
| Parametros totales | 152.132.747.008 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens de límite de posición en configuración (no garantiza longitud de servicio soportada) |
| Tipos de cuantizacion | EXL3 con precisión mixta: 2,0 bpw en proyecciones up de expertos enrutados; 2,0 bpw (2,5 en capas 15, 19, 27 y 31) en proyecciones down; 8 bpw en expertos compartidos y proyecciones de atención local; BF16 en atención global, FFN densa de capa 0, embeddings, cabeza de salida y matrices de router; FP32 en normas, escalas de residuo y de salida de expertos y sesgos de router |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (otros) |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El checkpoint deriva de Amazon-FMR/Ergo-bf16 en la revisión f47e685ec4b5 y no ha recibido entrenamiento adicional: es una conversión de cuantización pura. La estructura que revela la tabla de precisión confirma un transformer MoE con enrutamiento por capas, expertos compartidos además de los enrutados, y un esquema de atención mixto en el que conviven proyecciones de atención local y global. La capa 0 contiene una FFN densa, patrón habitual en modelos MoE que reservan la primera capa para cómputo denso.

La innovación técnica de esta publicación no está en el entrenamiento, del que no se aportan datos (número de tokens, composición del dataset, RLHF o DPO: no disponible), sino en la estrategia de cuantización. EXL3 asigna bits de forma no uniforme según la sensibilidad de cada tensor: comprime agresivamente las proyecciones de los expertos enrutados (2,0 bpw), mantiene los expertos compartidos y la atención local a 8 bpw, y preserva en BF16 la atención global, los embeddings, la cabeza de salida y los routers. Las normas y escalas quedan en FP32. El resultado es un promedio de 2,203696 bits por peso que reduce el almacenamiento hasta 304,5 GB, aunque la model card subraya que estas cifras describen únicamente el almacenamiento de pesos.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Ergo, sin evaluación específica publicada para esta conversión.
- Mezcla de expertos con enrutamiento: activa un subconjunto de expertos por token, lo que reduce el cómputo efectivo frente a un modelo denso del mismo tamaño.
- Ventana de contexto muy amplia: la configuración admite hasta 1.048.576 posiciones, sujeta a validación en el runtime de servicio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en cuantización extrema: el checkpoint sirve para estudiar la degradación de calidad de un MoE de 152.000 millones de parámetros a 2,2 bpw efectivos, comparando las capas comprimidas a 2,0 bpw con las preservadas en BF16.
- Desarrollo de loaders EXL3 personalizados: dado que TabbyAPI/ExLlamaV3 estándar no carga este checkpoint, es un caso de prueba realista para implementar soporte de arquitecturas MoE con atención híbrida en un motor de inferencia.
- Despliegue en hardware con memoria limitada: los 304,5 GB de pesos permiten evaluar el modelo en nodos multi-GPU que no podrían alojar la versión bf16 completa, siempre que se disponga del loader adecuado.
- Evaluación comparativa de precisión mixta: útil para medir qué componentes (routers, embeddings, atención global) deben mantenerse en alta precisión para preservar el comportamiento del modelo original.
- Reproducción de artefactos de cuantización: el repositorio documenta con precisión los bytes y los bits por peso, lo que facilita verificar pipelines de conversión y calcular presupuestos de almacenamiento.
- Archivo y distribución de pesos: el formato safetensors y la compresión permiten almacenar y transferir una variante del modelo con un coste de disco muy inferior al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K ni similares) para esta conversión ni para el modelo base, y no se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 304,5 GB solo para los pesos; hay que añadir la caché KV y los buffers de activación, cuyo tamaño depende de la longitud de contexto y del número de expertos activos, dato no disponible.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (A100 80 GB, H100 80 GB, H200) en número suficiente para superar los 304,5 GB de pesos; el número exacto de tarjetas no está especificado.
- GPU de consumo: no cabe en ninguna GPU de consumo individual (RTX 4090 con 24 GB, por ejemplo); requeriría un clúster de varias tarjetas y un runtime compatible.
- Opciones de despliegue: se requiere un loader EXL3 consciente de Ergo; TabbyAPI/ExLlamaV3 estándar no carga el checkpoint y no se incluye ningún runtime. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-EXL3-2.2bpw | 152.132.747.008 | 1.048.576 posiciones en configuración | EXL3, 2,203696 bpw efectivos | amazon-ergo-open-weight-license | Hugging Face, requiere loader específico |
| Amazon-FMR/Ergo-bf16 | 152.132.747.008 | 1.048.576 posiciones en configuración | BF16 | amazon-ergo-open-weight-license | Hugging Face |
| Otras conversiones EXL3 de Ergo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables de la misma categoría (MoE de más de 100.000 millones de parámetros con cuantización sub-3 bpw) en la documentación proporcionada.

## Limitaciones y advertencias

- Compatibilidad de runtime: el checkpoint no carga con TabbyAPI/ExLlamaV3 estándar y exige un loader EXL3 específico para Ergo que no se distribuye con el repositorio.
- Longitud de contexto: el límite de 1.048.576 posiciones está en la configuración, pero la model card aclara explícitamente que no establece una longitud de servicio soportada; hay que validarla empíricamente.
- Degradación por cuantización: las proyecciones de expertos enrutados a 2,0 bpw pueden introducir pérdida de calidad frente al modelo bf16; no se han publicado evaluaciones que lo cuantifiquen.
- Licencia: se rige por la Amazon Ergo Open-Weights License, que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE.md antes de cualquier despliegue productivo.
- Idiomas y sesgos: no se documentan los idiomas soportados ni los sesgos conocidos del modelo base, por lo que no pueden evaluarse con la información disponible.
- Riesgo de alucinación: no cuantificado para esta conversión; debe asumirse el comportamiento del modelo base, no evaluado aquí.
- Idiomas y datos de entrenamiento: al no publicarse la composición del dataset ni el proceso de alineación, no es posible valorar sesgos ni cobertura lingüística.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourceHat-Labs/Ergo-EXL3-2.2bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Revisión concreta del modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16/tree/f47e685ec4b5095a0880e05cc514a4026859f9ed
- Licencia (LICENSE.md en el repositorio del checkpoint): https://huggingface.co/SourceHat-Labs/Ergo-EXL3-2.2bpw/blob/main/LICENSE.md
- Papers, blogs, repositorios o demos adicionales: no disponibles en la información proporcionada.
