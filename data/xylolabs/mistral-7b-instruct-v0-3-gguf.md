# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Mistral-7B-Instruct-v0.3-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. No se trata de un modelo nuevo, sino de una conversión y cuantización del modelo original de Mistral AI, un transformer decoder-only de 7.248.023.552 parámetros con licencia Apache 2.0. El repositorio incluye cuatro variantes de cuantización (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) junto con una importance matrix de 10,04 MB generada por el autor.

La relevancia de esta publicación reside en la documentación cuantitativa que acompaña a los ficheros: el autor reporta métricas de divergencia (KL medio frente a BF16) y de coincidencia top-1 para cada cuantización, medidas sobre 16.288 posiciones de texto en inglés y coreano. Además, se incluyen mediciones de velocidad de generación en una NVIDIA H200 con llama-bench, lo que facilita la selección del fichero adecuado según el hardware disponible.

El modelo base está pensado para generación de texto conversacional y soporta una ventana de contexto de 32K tokens según la tabla de hardware de la model card. Los idiomas declarados son inglés y coreano. Esta ficha describe la versión cuantizada, por lo que las capacidades funcionales son las del modelo original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral 7B Instruct v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por cuantizacion) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 7B Instruct v0.3, un transformer decoder-only de 7.248.023.552 parámetros desarrollado por Mistral AI. La model card de esta publicación no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información corresponde a la documentación del modelo original, a la que el autor remite en la sección de citación. Tampoco se describen innovaciones arquitectónicas específicas más allá de las propias del modelo base.

La aportación técnica de esta publicación es el proceso de cuantización. El autor generó una importance matrix (`Mistral-7B-Instruct-v0.3.imatrix`, 10,04 MB) y la empleó para producir la variante IQ4_XS-imat. Cada fichero GGUF contiene el modelo de lenguaje completo junto con el tokenizer original y la plantilla de chat. Las métricas de fidelidad reportadas frente a una pasada BF16 de referencia en transformers, sobre 16.288 posiciones de texto inglés y coreano, son las siguientes: Q5_K_M con KL medio de 0,0079 y 95,84% de coincidencia top-1; Q4_K_M con KL de 0,0224 y 93,39% top-1; IQ4_XS con KL de 0,0291 y 92,14% top-1; e IQ4_XS-imat con KL de 0,0226 y 93,22% top-1. La matriz de importancia mejora la fidelidad de IQ4_XS a costa de reducir ligeramente el tamaño (3,91 GB frente a 3,95 GB).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct original.
- Plantilla de chat incluida en cada fichero GGUF, compatible con `--jinja` en llama.cpp.
- Soporte de contexto largo de hasta 32K tokens según la configuración documentada.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del modelo.
- Ejecución en CPU, CUDA y Metal mediante llama.cpp, con servidor compatible (`llama-server`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documentan en esta publicación capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: con el fichero Q4_K_M (4,37 GB) el modelo cabe holgadamente en una RTX 4090 o RTX 3090 de 24 GB, permitiendo contextos de 32K con `-ngl 99` y flash attention.
- Prototipado local de asistentes conversacionales: la plantilla de chat incluida y el soporte de `llama-server` permiten levantar un endpoint compatible con la API de chat en minutos, útil para validar flujos antes de migrar a infraestructura mayor.
- Inferencia en CPU o Apple Silicon: las cuantizaciones IQ4_XS (3,95 GB) e IQ4_XS-imat (3,91 GB) están pensadas para equipos con memoria unificada (Mac Studio M5 Max/Ultra) o servidores sin GPU dedicada, manteniendo una fidelidad top-1 superior al 92% frente a BF16.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten a un equipo investigador elegir el punto de equilibrio entre tamaño y fidelidad para su caso concreto, por ejemplo priorizando Q5_K_M cuando la precisión es crítica.
- Procesamiento de documentos en inglés y coreano: el modelo declara soporte para ambos idiomas, lo que lo hace adecuado para tareas de resumen o extracción sobre corpus bilingües en esos idiomas.
- Servicio de generación a alta velocidad en datacenter: las mediciones en H200 con Q4_K_M reportan 283,48 tok/s a profundidad 0 y 264,17 tok/s a profundidad 4096, cifras que permiten dimensionar un servicio de generación con baja latencia por petición.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de esta conversión facilita la integración en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de fidelidad de cuantización y velocidad de inferencia.

| Metrica | Q5_K_M | Q4_K_M | IQ4_XS | IQ4_XS-imat |
|---|---|---|---|---|
| Tamano | 5,14 GB | 4,37 GB | 3,95 GB | 3,91 GB |
| KL medio vs BF16 | 0,0079 | 0,0224 | 0,0291 | 0,0226 |
| Coincidencia top-1 vs BF16 | 95,84% | 93,39% | 92,14% | 93,22% |

| Hardware | Runtime | Fichero | Generacion | Contexto de prueba |
|---|---|---|---|---|
| NVIDIA H200, 141 GB, 1 GPU | llama-bench b12360, CUDA 12.8 | Q4_K_M | 283,48 ± 1,63 tok/s | profundidad 0, batch 1, 8 hilos CPU, flash attention, KV f16, `-ngl 99` |
| NVIDIA H200, 141 GB, 1 GPU | llama-bench b12360, CUDA 12.8 | Q4_K_M | 264,17 ± 1,48 tok/s | profundidad 4096, batch 1, 8 hilos CPU, flash attention, KV f16, `-ngl 99` |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5,5 GB para los pesos según cuantización, más la memoria del KV cache para el contexto configurado (f16 por defecto).
- GPU recomendadas según la model card: RTX 4090 o RTX 3090 (24 GB) con Q5_K_M y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); DGX Spark (128 GB unificada); Mac Studio M5 Max (128 GB unificada); H200 (141 GB); B200 (192 GB); Mac Studio M5 Ultra (256 GB y 512 GB unificadas); B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090 con las cuantizaciones Q5_K_M y Q4_K_M, e incluso en equipos con menos VRAM usando IQ4_XS.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` y `llama-server`; compilación con `-DGGML_CUDA=ON` para NVIDIA. No se mencionan otros runtimes en la model card, aunque el formato GGUF es compatible con otros motores que lo soporten.
- Latencia y throughput: 283,48 tok/s de generación en H200 con Q4_K_M a profundidad 0 y 264,17 tok/s a profundidad 4096 (batch 1). No se reportan mediciones de prompt processing ni de otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7.248.023.552 | 32K | GGUF (4 cuantizaciones) | Apache 2.0 | Hugging Face, 972 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7.248.023.552 | 32K | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF de Mistral 7B Instruct v0.3 | 7.248.023.552 | 32K | GGUF | Apache 2.0 | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de calidad que permitan comparar esta cuantización con alternativas de la misma categoría. La comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo no se documentan en esta publicación; deben consultarse en la model card de mistralai/Mistral-7B-Instruct-v0.3.
- Riesgo de alucinación inherente a los modelos de lenguaje de 7B; no se reportan evaluaciones de factualidad en esta ficha.
- Idiomas soportados limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado.
- Las cuantizaciones introducen pérdida de fidelidad respecto a BF16: incluso Q5_K_M presenta un 4,16% de discrepancias top-1, y IQ4_XS alcanza un 7,86%. Para tareas sensibles a la precisión conviene validar con el fichero elegido.
- La ventana de contexto de 32K requiere memoria KV adicional; en GPU de 24 GB con contexto completo puede ser necesario ajustar el tipo de KV cache o reducir el contexto.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la documentación del modelo original para cualquier obligación adicional.
- El repositorio tiene 972 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada; conviene verificar la integridad de los ficheros antes de usarlos en producción.
- El commit de llama.cpp indicado es obligatorio o posterior; versiones anteriores pueden no cargar correctamente la plantilla de chat o las cuantizaciones IQ.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Licencia en el repositorio: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/LICENSE
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Gráfico de KL y top-1: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/resolve/main/kl-dark.png
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
