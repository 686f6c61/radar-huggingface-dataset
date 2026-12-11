# tfjack/Qwen3.8-27B-oQ6e-fp16-mtp

## Resumen

Qwen3.8-27B-oQ6e-fp16-mtp es una cuantización comunitaria del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario tfjack y distribuida en formato MLX para Apple Silicon. El modelo base lo desarrolla el equipo Qwen (Alibaba) y combina un transformer denso de aproximadamente 27.800 millones de parámetros con una torre de visión, lo que permite entrada de imagen y texto y salida de texto. Esta build concreta aplica el esquema oQe de oMLX: cuantización dinámica de precisión mixta guiada por imatrix y asignación de bits por sensibilidad, con un peso efectivo de unos 6,9 bits por parámetro.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de la familia Qwen3.8 con ventana nativa de 262.144 tokens, ampliable a 1.000.000 mediante escalado YaRN, y con cabezas de predicción multi-token (MTP) preservadas, lo que habilita decodificación especulativa en local. Por otro, advierte de un detalle importante: la model card marca esta build como obsoleta, porque se convirtió antes de la mejora de oQ en oMLX 0.7.3, que según el autor reduce la KL hasta un 73 % con el mismo nivel de cuantización. Los pesos han sido retirados del repositorio y la tarjeta se conserva solo como puntero al reemplazo oficial mantenido por Jundot.

En la práctica, quien quiera ejecutar Qwen3.8-27B en un Mac debería acudir a la build oficial de oMLX en lugar de a esta. Esta ficha sigue siendo útil para entender las características técnicas del cuantizado, los parámetros de muestreo recomendados y los requisitos de hardware asociados a un modelo multimodal de casi 28.000 millones de parámetros en 6,9 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), con cabezas de predicción multi-token (MTP); tag de arquitectura `qwen3_5_text` |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con escalado YaRN (RoPE) |
| Tipos de cuantizacion | oQe enhanced: precisión mixta dinámica guiada por imatrix, ~6,9 bpw (oQ6e); pesos no cuantizados en float16; torre de visión preservada en float32 (la model card indica float16 en la descripción general y float32 en el detalle del encoder) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (compatible con oMLX, mlx-lm, mlx-vlm y LM Studio con motor MLX) |
| Tamano del repo | 24,7 GB (fichero de salida declarado: 22,95 GiB / 24,64 GB) |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con un codificador de visión acoplado, lo que lo sitúa en la categoría de modelos vision-language conversacionales. La cuantización conserva las cabezas MTP del modelo original, pensadas para decodificación especulativa: el modelo predice varios tokens por paso y un verificador acepta o rechaza las propuestas, lo que reduce la latencia en inferencia autoregresiva. El esquema oQe combina una matriz de importancia (imatrix) con asignación de bits dependiente de la sensibilidad de cada capa, de modo que las capas críticas reciben más precisión y las menos sensibles se comprimen más, manteniendo una media de ~6,9 bpw.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada; esos datos corresponden a la model card del modelo base, que no se ha incluido aquí. La model card sí documenta que el modo thinking está activado por defecto y que la profundidad de razonamiento se puede ajustar mediante el parámetro `reasoning_effort` con valores `xhigh` (por defecto), `medium` y `low`. También se indica que la torre de visión se mantiene sin cuantizar para preservar la comprensión de imagen y vídeo.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto nativa de 262.144 tokens.
- Comprensión de imagen y vídeo mediante la torre de visión preservada en alta precisión.
- Razonamiento explícito en modo thinking, con profundidad ajustable (`xhigh`, `medium`, `low`).
- Decodificación especulativa mediante cabezas MTP, que acelera la generación en runtimes compatibles (oMLX).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.8-27B, según la orientación de la familia hacia tareas de coding y cowork.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la model card menciona tareas agénticas y presupuestos de salida separados para razonamiento y respuesta final.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo puede mantener conversaciones largas sobre un repositorio gracias a los 262.144 tokens de contexto y generar parches o explicaciones, con la ventaja de que los datos no salen del equipo.
- Análisis de documentos extensos con imágenes: informes escaneados, capturas de dashboards o diagramas técnicos se pueden procesar combinando la torre de visión con el contexto largo para extraer conclusiones y resúmenes estructurados.
- Automatización de tareas agénticas: la model card recomienda reservar hasta 262.144 tokens para razonamiento y 131.072 para la respuesta final en frameworks que permiten límites separados, lo que encaja con pipelines de varios pasos que planifican, ejecutan y verifican.
- Prototipado de asistentes multimodales en LM Studio: al cargarse con el motor MLX nativo, permite a un desarrollador probar interacciones imagen-texto sin infraestructura de servidor.
- Investigación en cuantización: sirve como caso de estudio de un esquema de precisión mixta guiada por imatrix a ~6,9 bpw, útil para comparar calidad frente a otras asignaciones de bits.
- Transcripción y descripción de material visual para accesibilidad: descripción de imágenes y vídeos con contexto conversacional, útil en herramientas internas de documentación.
- Evaluación comparativa de runtimes MLX: permite medir throughput y latencia de decodificación especulativa con MTP frente a ejecución sin cabezas MTP en mlx-lm y oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el fichero de pesos ocupa 22,95 GiB (24,64 GB), por lo que se necesita al menos esa cantidad de memoria unificada más el espacio para caché KV. Con 32 GB de memoria unificada el margen es ajustado; 48 GB o 64 GB son recomendables para contexto largo.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX). La model card menciona optimización para M1/M2 con float16 y bfloat16 nativo en M3 y posteriores. No es compatible con CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 32 GB o superior; en 24 GB no cabe con comodidad.
- Opciones de despliegue: oMLX (soporte nativo de MTP y caché KV en SSD), mlx-lm y mlx-vlm (este último para entrada de imagen), y LM Studio con motor MLX.
- Latencia y throughput: no disponibles. La model card solo indica que float16 ofrece un prefill aproximadamente un 20 % más rápido en M1/M2.
- Contexto extendido: la ventana de 1.000.000 tokens con YaRN no está expuesta en oMLX; requiere frameworks de serving como vLLM, SGLang o TokenSpeed, que no ejecutan pesos MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tfjack/Qwen3.8-27B-oQ6e-fp16-mtp | 27,78 mil millones | 262.144 nativo; 1M con YaRN | MLX safetensors, ~6,9 bpw | Apache 2.0 | Pesos retirados; tarjeta como puntero |
| Jundot/Qwen3.8-27B-oQ4e-fp16-mtp | 27,78 mil millones (base) | 262.144 nativo; 1M con YaRN | MLX safetensors, oQ4e | Apache 2.0 | Activo, mantenido oficialmente por oMLX |
| Qwen/Qwen3.8-27B | 27,78 mil millones | 262.144 nativo; 1M con YaRN | Safetensors sin cuantizar | Apache 2.0 | Disponible en Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de rendimiento que permitan contrastarlo con modelos de otros desarrolladores. La diferencia principal entre las tres entradas es el nivel de cuantización y el mantenimiento: la build de Jundot incorpora la mejora de oQ de oMLX 0.7.3 y es la recomendada por el propio autor de esta tarjeta.

## Limitaciones y advertencias

- Build obsoleta: la model card la marca como deprecated y los pesos han sido eliminados del repositorio. No es apta para uso en producción; debe sustituirse por la build oficial de Jundot.
- Pérdida de calidad por cuantización: a ~6,9 bpw la degradación es menor que en cuantizaciones de 4 bits, pero no es nula; la mejora de oMLX 0.7.3 reduce la KL hasta un 73 % respecto a esta conversión.
- Riesgo de alucinación: inherente a los modelos generativos, especialmente en tareas de razonamiento largo y en descripciones de imágenes ambiguas.
- Sesgos: no se documentan sesgos específicos en la información disponible; se heredan los del modelo base, que no se detallan aquí.
- Limitaciones de contexto: la ventana de 1M tokens requiere YaRN y no está disponible en oMLX; en local el límite práctico es 262.144 tokens y la memoria unificada condiciona el contexto efectivo.
- Idiomas: no se especifican los idiomas soportados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de oMLX.
- Plataforma: exclusivo de Apple Silicon; no ejecutable en GPU NVIDIA o AMD sin reconversión de formato.
- Presupuesto de salida: los runtimes locales exponen un único `max_tokens`, por lo que no se pueden separar los límites de razonamiento y respuesta final recomendados por el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tfjack/Qwen3.8-27B-oQ6e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Reemplazo oficial recomendado: https://huggingface.co/Jundot/Qwen3.8-27B-oQ4e-fp16-mtp
- Pull request de mejora de oQ en oMLX: https://github.com/jundot/omlx/pull/4776
- Blog de Qwen3.8: https://qwen.ai/blog?id=qwen3.8
