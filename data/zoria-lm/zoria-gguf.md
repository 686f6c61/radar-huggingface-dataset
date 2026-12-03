# zoria-lm/Zoria-GGUF

## Resumen

Zoria es un modelo de lenguaje de 31.000 millones de parámetros con capacidad de razonamiento (reasoning) y entrada multimodal imagen-texto, afinado específicamente para el ucraniano. Lo desarrolla el equipo zoria-lm como un fine-tuning de google/gemma-4-31B-it, y esta ficha cubre la distribución en formato GGUF cuantizado por mradermacher para su ejecución local. Su relevancia radica en ser una de las pocas propuestas abiertas de alto rendimiento centradas en ucraniano, con licencia Apache 2.0 y pesos ejecutables en GPU de consumo.

Según la model card, el modelo alcanza un rango medio de 1,41 en el Ukrainian LLM Leaderboard y el mejor resultado en 14 de las 17 columnas evaluadas (resultados pendientes de confirmación en el leaderboard). Hereda la arquitectura de Gemma 4 con una ventana de contexto máxima de 256K tokens, y en esta distribución GGUF se ofrecen cuantizaciones desde IQ2_XXS (8,7 GB) hasta Q8_0 (32,6 GB), además de un proyector multimodal opcional de 1,2 GB.

El paquete está pensado para despliegue sin servidor mediante LM Studio, Ollama o llama.cpp, con un template de chat Gemma 4 embebido y compatibilidad con la API de OpenAI a través de llama-server. La combinación de razonamiento, capacidades multilingües ucraniano-inglés y licencia permisiva lo sitúa como opción práctica para aplicaciones en producción orientadas al mercado ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en google/gemma-4-31B-it (Gemma 4); detalles internos de atención y capas no disponibles |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens; se recomienda un mínimo de 16K por el consumo de los tokens de razonamiento |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ3_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (las variantes IQ2, IQ3_M, Q4_K_M, Q5_K_M y Q6_K son imatrix) |
| Idiomas soportados | ucraniano (principal), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); original BF16 en zoria-lm/Zoria-BF16 y FP8 para vLLM en zoria-lm/Zoria |

## Arquitectura y entrenamiento

Zoria es un fine-tuning de google/gemma-4-31B-it, por lo que conserva la arquitectura transformer decoder-only de la familia Gemma 4 con soporte multimodal imagen-texto (pipeline image-text-to-text). El modelo incorpora un modo de razonamiento que genera tokens de pensamiento antes de la respuesta final, lo que justifica la recomendación de reservar al menos 16K tokens de contexto para que el razonamiento no consuma toda la ventana disponible. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La distribución GGUF ha sido generada por mradermacher a partir de los pesos originales de zoria-lm/Zoria. Varias cuantizaciones (IQ2_XXS, IQ2_M, IQ3_M, Q4_K_M, Q5_K_M, Q6_K) emplean matrices de importancia (imatrix), que mejoran la calidad respecto a cuantizaciones estándar del mismo tamaño. El template de chat de Gemma 4 va embebido en el GGUF y requiere la opción `--jinja` en llama.cpp para funcionar correctamente. El paquete incluye además un proyector multimodal separado (mmproj-Zoria-f16.gguf, 1,2 GB) para habilitar la entrada de imágenes.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento previo a la respuesta.
- Comprensión de imágenes (image-text-to-text) mediante el proyector mmproj opcional.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y pruebas de matemáticas del ZNO).
- Conocimiento factual y cultural sobre Ucrania: historia, literatura, geografía y matemáticas del examen ZNO, además de MMLU y TriviaQA.
- Comprensión lectora y respuesta a preguntas sobre texto (Belebele, SQuAD).
- Seguimiento de instrucciones (IFEval) y resumen de artículos (XLSum).
- Capacidades multilingües limitadas a ucraniano e inglés.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el modo de razonamiento está documentado, pero no se detalla integración con frameworks de agentes.
- Compatibilidad con endpoints OpenAI a través de llama-server.

## Casos de uso

- Atención al cliente en ucraniano: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens y un modo de razonamiento que mejora la precisión en consultas complejas; su fine-tuning específico en ucraniano reduce los errores idiomáticos frente a modelos genéricos.
- Procesamiento de documentación administrativa y legal ucraniana: con 256K de contexto puede ingerir contratos o expedientes extensos y resumirlos o extraer información, apoyándose en sus buenos resultados en SQuAD y XLSum.
- Educación y preparación de exámenes ZNO: el modelo destaca en las pruebas de historia, literatura, geografía y matemáticas del examen ucraniano, por lo que sirve para generar preguntas de práctica, explicaciones y correcciones.
- Análisis de imágenes con texto (OCR y descripción): añadiendo el proyector mmproj, puede procesar capturas, documentos escaneados o fotografías y responder preguntas sobre su contenido.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (18,7 GB) cabe en una RTX 4090 de 24 GB o en un Mac con 32 GB de RAM unificada, lo que permite ejecutar el modelo sin conexión y sin costes de API.
- Generación de contenido editorial en ucraniano: redacción, resumen y reescritura de artículos con control de tono mediante temperature 0,7 y top_p 0,95, valores con los que el modelo fue evaluado.
- Integración en pipelines internos mediante API compatible con OpenAI: llama-server expone un endpoint `/v1` que permite sustituir llamadas a servicios en la nube por inferencia local sin cambiar el código cliente.

## Benchmarks y rendimiento

La model card no publica cifras numéricas por benchmark; solo indica posiciones relativas en el Ukrainian LLM Leaderboard. Los resultados se midieron sobre la versión FP8, no sobre los GGUF.

| Benchmark | Resultado |
|---|---|
| Ukrainian LLM Leaderboard (rango medio) | 1,41 (mejor en 14 de 17 columnas; pendiente de confirmación) |
| ZNO historia, literatura, geografía, matemáticas | mejor resultado según la model card, sin cifras |
| MMLU | sin cifra publicada |
| TriviaQA | sin cifra publicada |
| ARC | sin cifra publicada |
| Winogrande | sin cifra publicada |
| GSM8K | sin cifra publicada |
| Belebele | sin cifra publicada |
| SQuAD | sin cifra publicada |
| IFEval | sin cifra publicada |
| XLSum | sin cifra publicada |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo más 2-4 GB de contexto):
  - IQ2_XXS: 8,7 GB de pesos; GPU de 10-12 GB, calidad notablemente inferior.
  - IQ2_M: 10,9 GB; GPU de 12 GB con contexto corto.
  - IQ3_M: 14,4 GB; GPU de 16 GB con contexto corto.
  - Q4_K_M: 18,7 GB; recomendado para GPU de 24 GB o Mac con 32 GB.
  - Q5_K_M: 21,8 GB; GPU de 24 GB al límite.
  - Q6_K: 25,2 GB; GPU de 32 GB, prácticamente sin pérdida.
  - Q8_0: 32,6 GB; GPU de 48 GB, lo más cercano al original.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q6_K y Q8_0; GPUs de 10-16 GB para las cuantizaciones IQ2 e IQ3.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M, y en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3 a costa de calidad y contexto reducido.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/zoria-lm/Zoria-GGUF:Q4_K_M`), llama.cpp con llama-server y API compatible con OpenAI; para FP8 se indica vLLM sobre la versión zoria-lm/Zoria.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Zoria (GGUF) | 31B | 256K | uk, en | Apache 2.0 | GGUF | Fine-tuning de Gemma 4; rango 1,41 en Ukrainian LLM Leaderboard |
| MamayLM | no disponible | no disponible | uk, en | no disponible | no disponible | Mencionado como referencia en el leaderboard ucraniano |
| Lapa | no disponible | no disponible | uk, en | no disponible | no disponible | Mencionado como referencia en el leaderboard ucraniano |
| google/gemma-4-31B-it | 31B | no disponible | multilingüe | Gemma license (no confirmada) | safetensors | Modelo base sobre el que se construye Zoria |

Los datos de MamayLM y Lapa no se detallan en la información proporcionada; solo aparecen como comparadores en la gráfica de resultados del leaderboard ucraniano.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte que el modelo puede equivocarse e inventar hechos, especialmente sobre eventos raros, nombres y fechas; conviene verificar información crítica.
- Los resultados del leaderboard se midieron sobre la versión FP8, no sobre los GGUF; cuanto menor es el archivo, mayor puede ser la pérdida de calidad.
- Cobertura idiomática limitada a ucraniano e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- El modo de razonamiento consume tokens de contexto; con ventanas menores de 16K la respuesta final puede quedar truncada.
- La posición en el Ukrainian LLM Leaderboard está pendiente de confirmación, por lo que las cifras de rango deben tomarse como preliminares.
- Soporte de tool calling y de agentes no confirmado explícitamente en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 conviene revisar las condiciones de la licencia del modelo base por si imponen restricciones adicionales.
- El repositorio ocupa 133,6 GB, por lo que la descarga completa requiere espacio en disco considerable; se recomienda descargar solo el archivo de cuantización necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zoria-lm/Zoria-GGUF
- Modelo original: https://huggingface.co/zoria-lm/Zoria
- Pesos BF16: https://huggingface.co/zoria-lm/Zoria-BF16
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Ukrainian LLM Leaderboard: https://huggingface.co/spaces/lang-uk/ukrainian-llm-leaderboard
- Canal de Telegram: https://t.me/zoria_lm
- LM Studio: https://lmstudio.ai
- Perfil del cuantizador: https://huggingface.co/mradermacher
