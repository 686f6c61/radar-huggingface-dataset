# Pro100Easy/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una redistribución en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Pro100Easy y cuantizada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) y cuantización con tablas de importancia (imatrix), orientada a su ejecución local con llama.cpp y Atomic Chat. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (texto e imagen).

El modelo base es un Qwen4 de la familia 35B-A3B, es decir, un modelo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la convención de nomenclatura de Qwen. La relevancia de esta ficha radica en que ofrece pesos cuantizados en múltiples niveles (desde IQ2_XXS hasta Q4_K_M) para ejecución en hardware de consumo, además de una versión v6 con un LoRA de reparación separado que, según el autor, reduce el uso de tokens de salida y el tiempo de generación frente a la versión 1.8.

El repositorio ocupa 517,5 GB e incluye shards GGUF en dos versiones (v1.8 y v6), además de pesos Safetensors en BF16, FP8 y NVFP4 en la versión 1.8. La licencia declarada es Apache 2.0. No obstante, no se dispone de información detallada sobre la longitud de contexto, idiomas soportados, datos de entrenamiento ni benchmarks verificables en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; modelo base Qwen/Qwen4-35B-A3B (detalles internos no disponibles) |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (versiones v1.8 y v6); Safetensors: BF16, FP8, NVFP4 (solo v1.8); MLX 4-bit (repositorio separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad de representación de un modelo de 35B. El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidad multimodal de entrada de imagen y texto.

Esta redistribución concreta no ha sido entrenada desde cero: es una cuantización y modificación del modelo base. La variante "uncensored" se obtiene mediante abliteration, una técnica que identifica y elimina las direcciones de activación asociadas al rechazo de peticiones. La cuantización utiliza tablas de importancia (imatrix) para preservar mejor los pesos relevantes en niveles bajos de bits. La versión v6 incorpora un LoRA de reparación separado (Repair LoRA) que, según el autor, en 2.400 ejecuciones emparejadas redujo el número de tokens de salida un 19,1% y el tiempo de generación un 17,1% respecto a la versión 1.8. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades específicas no detalladas en la información disponible).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text declarado).
- Ejecución local mediante llama.cpp y Atomic Chat.
- Variante uncensored con menor tendencia al rechazo de peticiones gracias a la abliteration.
- Soporte de cuantización agresiva (hasta IQ2_XXS) para hardware con poca VRAM.
- Compatibilidad con LoRA de reparación (v6) para mejorar eficiencia de generación.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2_XXS e IQ3_S permiten cargar el modelo en GPUs con 12-16 GB de VRAM, útil para desarrolladores que quieren probar un MoE de 35B sin infraestructura de servidor.
- Investigación sobre abliteration y alineación: el modelo sirve como caso de estudio para evaluar cómo la eliminación de direcciones de rechazo afecta a la calidad y la seguridad de las respuestas en un MoE de gran tamaño.
- Generación de texto sin filtros en entornos controlados: adecuado para tareas creativas o de análisis donde las restricciones de contenido del modelo base resultan limitantes, siempre que el usuario asuma la responsabilidad sobre el contenido generado.
- Despliegue en pipelines de llama.cpp: al estar en formato GGUF con shards, se integra directamente en servidores llama.cpp para inferencia local con control total de los datos.
- Experimentación con cuantización imatrix: los distintos niveles (IQ2 a Q4_K_M) permiten comparar la degradación de calidad frente al ahorro de memoria en un mismo modelo.
- Evaluación de LoRA de reparación: la versión v6 con Repair LoRA permite medir el impacto de un adaptador externo en la eficiencia de generación (menos tokens y menos tiempo según el autor).
- Procesamiento de entradas imagen-texto en local: el pipeline multimodal permite tareas de descripción o análisis de imágenes sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una comparación de eficiencia entre v6 con Repair LoRA y v1.8 (19,1% menos tokens de salida y 17,1% menos tiempo en 2.400 ejecuciones emparejadas), pero no se incluyen métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia orientativa basada en el tamaño del modelo (35B totales, ~3B activos), las cuantizaciones IQ2_XXS/IQ2_XS podrían requerir del orden de 10-14 GB, IQ3_S en torno a 15-18 GB, IQ4_XS alrededor de 20-22 GB y Q4_K_M en torno a 22-25 GB; estas cifras son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio (517,5 GB con todos los formatos) y el tamaño del modelo, se requiere almacenamiento considerable además de la VRAM.
- GPU de consumo: plausible en RTX 4090 (24 GB) con cuantizaciones IQ4_XS o Q4_K_M, y en GPUs de 12-16 GB con IQ2/IQ3; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Atomic Chat (mencionados explícitamente); MLX 4-bit en repositorio separado; vLLM, Ollama o TGI no mencionados.
- Latencia y throughput: no disponible, salvo la mejora relativa del 17,1% en tiempo de v6 con Repair frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, Safetensors, MLX | Variante uncensored con abliteration e imatrix |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Safetensors | Modelo original con alineación estándar |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit | Misma variante uncensored para Apple Silicon |
| Modelos MoE de ~30-40B de otras familias | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado; debe usarse con supervisión y en entornos controlados.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados para esta variante.
- La cuantización agresiva (IQ2_XXS, IQ2_XS) puede degradar notablemente la calidad respecto a BF16; no se han publicado evaluaciones de la pérdida de rendimiento.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta su uso en producción multilingüe o con contextos largos.
- La licencia Apache 2.0 del modelo base no exime del cumplimiento de normativas locales sobre contenido generado; el autor no ofrece garantías sobre el uso comercial de la variante uncensored.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; la fiabilidad de la redistribución no está contrastada por la comunidad.
- Las versiones v1.8 y v6 comparten nombres de archivo, por lo que deben mantenerse en carpetas separadas para evitar confusiones.
- El tamaño del repositorio (517,5 GB) exige almacenamiento considerable y ancho de banda para su descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pro100Easy/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía del autor: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- Versión MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
