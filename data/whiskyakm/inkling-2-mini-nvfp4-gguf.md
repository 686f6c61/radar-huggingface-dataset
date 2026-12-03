# WhiskyAKM/Inkling-2-Mini-NVFP4-GGUF

## Resumen

Inkling-2-Mini-NVFP4-GGUF es una cuantización en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.070 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos (5.400 efectivos, ya que 12 capas se ejecutan en bucle). Está diseñado para tareas de imagen-texto-a-texto, con soporte multilingüe y orientación conversacional.

Esta versión concreta, publicada por WhiskyAKM, resuelve el problema de ejecutar un modelo de 26B parámetros en hardware de consumo mediante cuantización mixta de precisión. El checkpoint original almacena las capas `ffn` 0-19 en NVFP4 y las capas 20-23 en MXFP8 (F8_E4M3); esta cuantización preserva esas capas de baja precisión y cuantiza el resto a Q2_K, Q3_K o Q4_K, logrando ficheros de entre 13,1 GB y 16,1 GB.

La relevancia actual radica en que permite desplegar un modelo multimodal MoE de 26B en GPUs de consumo y en GPUs Blackwell con soporte nativo de NVFP4, manteniendo una divergencia KL (KLD) tan baja como 0,0184 en la variante recomendada. El repositorio acumula más de 20.000 descargas y se actualiza con frecuencia con nuevas matrices de importancia (imatrix) y métodos de cuantización mejorados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con 12 capas en bucle |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B (5,4B efectivos por el bucle de capas) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de la model card; no se especifica el máximo oficial) |
| Tipos de cuantizacion | NVFP4, MXFP8 (F8_E4M3), Q4_K, Q3_K, Q2_K, IQ2_XS, BF16 (vision) |
| Idiomas soportados | Multilingüe (sin listado específico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 26,07B parámetros totales y 3,4B activos por token, con 5,4B efectivos debido a que 12 capas se ejecutan en bucle (looped layers). El checkpoint original emplea un esquema de precisión mixta poco habitual: las capas `ffn` 0-19 se almacenan en NVFP4 y las capas 20-23 en MXFP8 (F8_E4M3). Esta cuantización de WhiskyAKM respeta esa estructura y solo recomprime las capas restantes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los detalla. La innovación técnica destacable de esta ficha es el método de cuantización: la versión v2 de `q4_k-nvfp4` copia directamente las capas NVFP4 originales en lugar de pasar por un intermedio BF16, evitando errores de redondeo y logrando un KLD de 0,0184. Además, las cuantizaciones posteriores al 29.11.2026 usan la imatrix de bartowski, que según el autor ofrece mejores resultados que la original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto de entrada (image-text-to-text) mediante el proyector visual `mmproj.gguf` en BF16.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Soporte multilingüe (sin desglose de idiomas en la documentación).
- Compatibilidad con endpoints OpenAI a través de `llama-server`.
- Capacidad de ejecución en GPUs Blackwell con aceleración nativa NVFP4.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede recibir imágenes y texto y mantener diálogos multi-turno con 32.768 tokens de contexto, adecuado para análisis de documentos escaneados o capturas de pantalla en estaciones de trabajo sin conexión.
- Despliegue en GPU de consumo: con ficheros de 13-16 GB, cabe en GPUs como RTX 4090 (24 GB) o RTX 4080 (16 GB) usando la variante IQ2_XS o Q4_K, permitiendo inferencia local de un MoE de 26B.
- Servicio de API compatible con OpenAI: mediante `llama-server` con `--mmproj mmproj.gguf`, se puede exponer un endpoint local para integrarse en aplicaciones existentes que ya consumen la API de OpenAI.
- Procesamiento por lotes de imágenes con descripción textual: el pipeline image-text-to-text permite generar descripciones, resúmenes o extracción de información de imágenes en pipelines automatizados.
- Evaluación e investigación de cuantización: los distintos ficheros con KLD documentado (0,0184 a 0,110) permiten estudiar el impacto de la precisión mixta NVFP4/MXFP8 en la calidad del modelo.
- Prototipado de aplicaciones multilingües: el soporte multilingüe declarado permite construir demos de traducción o atención al cliente en varios idiomas, aunque sin garantías específicas por idioma.
- Inferencia en servidores Blackwell: la variante NVFP4 pura aprovecha la aceleración hardware de las GPUs Blackwell para maximizar throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de divergencia KL (KLD) por fichero de cuantización:

| Fichero | Tamano | Tipo | KLD |
|---|---|---|---|
| `inkling-2-mini-q4_k-nvfp4-v2.gguf` | 14,4G | NVFP4+Q4_K | 0,0184 |
| `inkling-2-mini-fp8-nvfp4-q4_k.gguf` | 16,1G | MXFP8+NVFP4+Q4_K | 0,020 |
| `inkling-2-mini-nvfp4.gguf` | 14,4G | NVFP4 | 0,0223 |
| `inkling-2-mini-q4_k-nvfp4.gguf` | 14,4G | NVFP4+Q4_K | 0,027 |
| `inkling-2-mini-fp8-nvfp4-q3_k.gguf` | 15,8G | MXFP8+NVFP4+Q3_K | 0,040 |
| `inkling-2-mini-iq2_xs-nvfp4.gguf` | 13,1G | IQ2_XS+NVFP4+Q3_K | 0,055 |
| `inkling-2-mini-fp8-nvfp4-q2_k.gguf` | 15,7G | MXFP8+NVFP4+Q2_K | 0,110 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,1 GB (IQ2_XS) y 16,1 GB (MXFP8+NVFP4+Q4_K), más 0,6 GB del proyector visual `mmproj.gguf` si se usa multimodalidad. Para contexto de 32.768 tokens hay que añadir la memoria de la KV cache.
- GPU recomendadas: NVIDIA Blackwell (por soporte nativo NVFP4) para la variante `inkling-2-mini-nvfp4.gguf`; A100 o H100 para despliegues de mayor throughput; RTX 4090 (24 GB) para la mayoría de variantes con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en RTX 4080 (16 GB) con las variantes de 13-14,4 GB, siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF. La model card no menciona vLLM, TGI ni Ollama explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta ficha) | 26,07B | 3,4B (5,4B efectivos) | 32.768 (usado en ejemplos) | Apache 2.0 | GGUF |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables directos con la información disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o alucinación para este modelo ni para su base.
- El riesgo de alucinación es inherente a los modelos generativos; no hay datos específicos de mitigación.
- La lista de idiomas soportados no está desglosada; el rendimiento por idioma es desconocido.
- La longitud máxima de contexto no está confirmada oficialmente; los 32.768 tokens son el valor usado en los ejemplos de la model card.
- Las cuantizaciones de baja precisión (Q2_K, IQ2_XS) presentan KLD elevados (0,110 y 0,055) que pueden degradar la calidad; se recomienda la variante v2 con KLD 0,0184 para producción.
- El uso de la imatrix de un tercero (bartowski) introduce una dependencia externa en el proceso de cuantización.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original en `thinkingmachines/Inkling-2-Mini`.
- El repositorio tiene solo 2 likes frente a más de 20.000 descargas, lo que sugiere adopción sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WhiskyAKM/Inkling-2-Mini-NVFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Imatrix de bartowski: https://huggingface.co/bartowski
