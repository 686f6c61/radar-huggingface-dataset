# netprojects/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por NetProjects el 5 de diciembre de 2026 para su uso con llama.cpp. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica su denominación, y con capacidad de entrada de imagen y texto (pipeline image-text-to-text).

La aportación principal de esta ficha es la cuantización dinámica por tensor: cada tensor recibe un tipo de cuantización distinto según su sensibilidad, con una matriz de importancia (imatrix) propia calculada sobre texto de calibración general (300 × 512 tokens). El autor publica mediciones de divergencia KL (KLD) frente a la build estándar de llama-quantize del mismo tipo, mostrando reducciones de KLD de entre el 16 % y el 93 % según el archivo. La build recomendada es Q4_K_XL (38,8 GB, KLD 0,0236, 93,8 % de coincidencia en el token más probable).

Es relevante porque permite ejecutar un modelo MoE de 35B con visión en hardware de consumo y estaciones de trabajo, con archivos desde 27,1 GB (IQ2_M) hasta 60,0 GB (Q8_0), y porque incorpora los pesos de la cabeza MTP (multi-token prediction) publicados por Qwen el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); el autor menciona además atención lineal, expertos compartidos y hyper-connections en la descripción de la cuantización |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | 3B (según la denominación A3B del modelo) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de ejecución usa `-c 32768` |
| Tipos de cuantizacion | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_0; proyector multimodal mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: de los 56.376.690.560 parámetros totales registrados en los metadatos del Hub, solo se activan aproximadamente 3.000 millones por token según la nomenclatura A3B. La model card de la cuantización menciona explícitamente atención, atención lineal, expertos compartidos y hyper-connections como componentes cuyos pesos se mantienen en Q8_0 en las builds de 2 y 3 bits (IQ2_M, Q2_K_XL, Q3_K_XL) por ser los que atraviesan todos los tokens. El modelo incluye una cabeza MTP (multi-token prediction), cuyos pesos fueron actualizados el 8 de diciembre de 2026 con la versión publicada por Qwen el 7 de diciembre de 2026 (commit e45bb95).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base Qwen/Qwen4-35B-A3B, que no se incluye en la información proporcionada. La innovación técnica destacable de esta publicación es la cuantización dinámica por tensor con imatrix propia: los tipos por tensor siguen el esquema dinámico de Unsloth para este modelo, leídos de las cabeceras de sus archivos y aplicados sobre el BF16 e imatrix propios de NetProjects con llama.cpp estándar. Cada archivo se midió contra una build estándar de llama-quantize del mismo tipo, generada desde los mismos pesos BF16 y la misma imatrix, y solo se publica si queda más cerca del modelo original.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en el repositorio).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y se distribuye un proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` de 0,9 GB compatible con todos los archivos.
- Tool calling / function calling: el autor indica que cada archivo pasó una comprobación con llama-server que incluye una llamada a herramienta, y el ejemplo de ejecución usa `--jinja`.
- Razonamiento multi-paso y agentes: no se detalla en la información disponible; la presencia de tool calling y de la cabeza MTP es compatible con flujos agénticos, pero no se documenta explícitamente.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: no se menciona en la información disponible.
- Decodificación especulativa mediante cabeza MTP: los pesos MTP están incluidos en todos los archivos.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con Q4_K_XL (38,8 GB) y el proyector mmproj BF16 se puede servir un endpoint de imagen-texto con llama-server y 32.768 tokens de contexto, adecuado para describir capturas, diagramas o documentos escaneados sin salir de la máquina.
- Automatización de atención al cliente con contexto largo: la ventana de 32.768 tokens del ejemplo de ejecución permite mantener conversaciones multi-turno con historial extenso; el MoE con 3B activos reduce el coste por token frente a un denso de 35B.
- Generación de código asistida con tool calling: el soporte de `--jinja` y la llamada a herramienta verificada permiten integrar el modelo en un servidor compatible con la API de OpenAI (tag `endpoints_compatible`) para autocompletado, revisión de código y ejecución de herramientas.
- Despliegue en hardware de consumo con cuantizaciones agresivas: las builds IQ2_M (27,1 GB) y Q2_K_XL (28,0 GB) caben en GPUs de 32 GB o en configuraciones con offload parcial, manteniendo un 87,5-87,7 % de coincidencia en el token más probable frente a Q8_0.
- Análisis de documentos con imágenes en pipelines de extracción: el pipeline image-text-to-text permite procesar páginas escaneadas y extraer texto estructurado, combinando la entrada de imagen con la generación de texto del modelo.
- Evaluación y benchmarking de cuantizaciones: la tabla de KLD y de coincidencia del token más probable permite a un equipo elegir el archivo con el mejor compromiso tamaño/fidelidad para su presupuesto de VRAM sin reentrenar ni recalibrar.
- Servidor de inferencia en clúster con vLLM o llama.cpp: el formato GGUF y el tag `endpoints_compatible` facilitan exponer el modelo como servicio interno para múltiples aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente a Q8_0 (KLD media y coincidencia del token más probable):

| Archivo | Tamano | KLD | Mismo token top | Build estandar (tipo: tamano, KLD) | KLD vs estandar |
|---|---|---|---|---|---|
| IQ2_M | 27,1 GB | 0,0964 | 87,5 % | IQ2_M: 23,8 GB, 0,3892 | 75 % menor |
| Q2_K_XL | 28,0 GB | 0,0879 | 87,7 % | Q2_K: 25,2 GB, 1,1871 | 93 % menor |
| IQ3_XXS | 28,7 GB | 0,0673 | 89,1 % | IQ3_XXS: 25,8 GB, 0,2075 | 68 % menor |
| Q3_K_XL | 30,9 GB | 0,0514 | 91,0 % | Q3_K_M: 29,0 GB, 0,7454 | 93 % menor |
| Q4_K_M | 37,7 GB | 0,0275 | 93,6 % | Q4_K_M: 36,0 GB, 0,0579 | 53 % menor |
| Q4_K_XL (recomendado) | 38,8 GB | 0,0236 | 93,8 % | Q4_K_M: 36,0 GB, 0,0581 | 59 % menor |
| Q5_K_XL | 41,9 GB | 0,0183 | 94,8 % | Q5_K_M: 40,9 GB, 0,0292 | 37 % menor |
| Q6_K_XL | 44,5 GB | 0,0157 | 95,4 % | Q6_K: 51,1 GB, 0,0187 | 16 % menor |
| Q8_0 | 60,0 GB | 0,0124 | 95,4 % | build estándar | — |

Las métricas se obtuvieron con llama-perplexity sobre 16 × 512 tokens de texto de calibración reservado. La model card cita además una evaluación independiente en QuantMark: Q6_K_XL obtiene un 97,33 % de fidelidad y es la mejor opción en la clase de 48 GB; Q8_0 obtiene un 97,58 %, en línea con el Q8_0 de Unsloth (97,56 %).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 27,1 GB (IQ2_M) y 60,0 GB (Q8_0) solo para los pesos; hay que sumar 0,9 GB del proyector mmproj BF16, la caché KV para el contexto elegido y overhead de llama.cpp. Con `-c 32768` y Q4_K_XL, el requisito práctico se sitúa por encima de los 40 GB.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S 48 GB para las builds Q4_K_XL, Q5_K_XL y Q6_K_XL; A100 80 GB o H100 para Q8_0.
- GPU de consumo: Q4_K_XL (38,8 GB) no cabe en una RTX 4090 de 24 GB sin offload a RAM; las builds IQ2_M y Q2_K_XL (27-28 GB) quedan por encima de 24 GB, por lo que también requieren offload parcial o GPUs de 32 GB. En Apple Silicon, el autor publica builds MLX LayerFit de 2,5 a 8 bits como alternativa para memoria unificada.
- Opciones de despliegue: llama.cpp (llama-server, probado con la build b12974), Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints estilo OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-GGUF | 56.376.690.560 totales (MoE, ~3B activos según nombre) | No disponible (ejemplo con 32.768) | Apache 2.0 | GGUF, 9 builds + mmproj |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | Apache 2.0 | Safetensors (modelo base) |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | Apache 2.0 | GGUF con esquema dinámico; Q8_0 con 97,56 % de fidelidad en QuantMark |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-* | No disponible | No disponible | Apache 2.0 | MLX, builds de 2,5 a 8 bits para Apple Silicon |

La comparativa con modelos de otros desarrolladores de la misma categoría (MoE de ~35B con visión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; las builds de 2 y 3 bits tienen KLD de 0,05 a 0,10 y coincidencia del token más probable del 87,5-91,0 %, por lo que degradan la fidelidad respecto a Q8_0.
- Limitaciones de contexto e idioma: la longitud de contexto oficial del modelo base y los idiomas soportados no se indican; el valor de 32.768 tokens aparece solo como parámetro de ejemplo en el comando de llama-server.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el autor aclara que no está afiliado a Alibaba Group, al equipo Qwen ni a Unsloth, y que LayerFit es una marca registrada de NetProjects.
- Caveats para producción: las cuantizaciones de 2 y 3 bits mantienen en Q8_0 los pesos de atención, atención lineal, expertos compartidos y hyper-connections, lo que explica que ocupen más que las builds estándar equivalentes (por ejemplo, Q2_K_XL 28,0 GB frente a Q2_K 25,2 GB); hay que prever ese margen de VRAM. Los archivos se probaron con llama.cpp b12974 y conviene fijar esa versión o superior. El repositorio ocupa 338,7 GB en total, por lo que descargar todos los archivos no es necesario ni recomendable.
- La cabeza MTP solo está presente en los archivos actualizados el 8 de diciembre de 2026; builds anteriores no la incluyen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb952
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- QuantMark (evaluación independiente): https://kindlingai.github.io/quantmark/models/qwen4/
- Builds MLX LayerFit 2,5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Builds MLX LayerFit 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Builds MLX LayerFit 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Builds MLX LayerFit 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Builds MLX LayerFit 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Builds MLX LayerFit 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- NetProjects: https://netprojects.com
