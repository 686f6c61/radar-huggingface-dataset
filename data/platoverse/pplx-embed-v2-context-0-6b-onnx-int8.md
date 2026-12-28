# Platoverse/pplx-embed-v2-context-0.6b-onnx-int8

## Resumen

`pplx-embed-v2-context-0.6b` es un modelo de embeddings de 595,4 millones de parametros desarrollado por Perplexity AI, disenado para generar un unico vector por fragmento de texto teniendo en cuenta el contexto del documento completo que lo rodea, y para proyectar imagenes de paginas de documentos en el mismo espacio vectorial de 1.024 dimensiones. Esta ficha corresponde a `Platoverse/pplx-embed-v2-context-0.6b-onnx-int8`, una exportacion a ONNX Runtime con cuantizacion mixta INT8/FP16 publicada por Platoverse que permite ejecutar el modelo sin PyTorch ni codigo remoto en CPU, GPU消费 y WebGPU.

La relevancia de esta exportacion reside en que reproduce, en hardware modesto (una GPU de portatil de 6 GiB, una Tesla T4 o una CPU), resultados cercanos a los de servicios gestionados y modelos de 8.000 millones de parametros: 80,44 en ConTEB (frente a 80,4 de `voyage-context-4`), 58,31 en ViDoRe-V3 Markdown (frente a 51,5 de `Qwen3-Embedding-8B`) y 60,28 en ViDoRe-V3 Image con ocho vectores por pagina (frente a 58,3 de `Qwen3-VL-Embedding-8B`), medidos de extremo a extremo sobre ONNX Runtime WebGPU.

El indice resultante es compacto: 1 KiB por fragmento de texto y 8 KiB por imagen de pagina con ocho bandas, con busqueda coseno estandar en `sqlite-vec`, `usearch` o FAISS. Todo el paquete (pesos de Perplexity y exportacion, cargador y suite de verificacion de Platoverse) se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y atencion completa, mas torre de vision (`pplx_contextual_qwen3_5`) |
| Parametros totales | 595,4 M |
| Parametros activos | No aplica (no es MoE); aproximadamente 240 M en computo por token de texto y 340 M por imagen de pagina |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: INT8 en la tabla de embeddings de vocabulario y proyecciones de atencion lineal; FP16 en atencion completa, capas MLP y capas de vision |
| Idiomas soportados | Multilingue (sin listado de idiomas en la informacion disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX (paquete de 0,9 GB; sin PyTorch ni codigo remoto) |
| Dimension de salida | 1.024 dimensiones, vectores `int8` |
| Modelo base | `perplexity-ai/pplx-embed-v2-context-0.6b` (revision `91073e9a1fa6f797033647ee7acc6ff27aad77fb`) |
| Tarea | `feature-extraction` / similitud de frases / recuperacion visual de documentos |

## Arquitectura y entrenamiento

El modelo subyacente, identificado en la model card como `pplx_contextual_qwen3_5`, combina capas de atencion lineal con capas de atencion completa y una torre de vision que se carga unicamente cuando se indexan imagenes de paginas. La distribucion de parametros es irregular: unos 254 M residen en la tabla de embeddings multilingue del vocabulario (consulta en tiempo constante, sin aritmetica por token), unos 100 M en la torre de vision y el resto en la pila transformer. En la exportacion ONNX, el pooling y la proyeccion estan integrados en el grafo, de modo que la salida es directamente el vector de 1.024 dimensiones.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el proceso de cuantizacion y verificacion de Platoverse: sobre la suite de paridad PyTorch FP64/FP32 (texto, torre de vision e imagenes encadenadas de pagina con ocho bandas), los embeddings coinciden con una similitud coseno de al menos 0,999955, y los resultados de extremo a extremo en ONNX Runtime WebGPU se mantienen dentro de 0,04 (ConTEB), 0,025 (ViDoRe-V3 Markdown) y 0,015 (ViDoRe-V3 Image) puntos de nDCG@10 respecto a las ejecuciones PyTorch FP32.

## Capacidades

- Generacion de embeddings de fragmentos de texto condicionados por la ventana de documento circundante (embeddings contextuales), no solo por el fragmento aislado.
- Proyeccion de imagenes de paginas de documentos al mismo espacio vectorial de 1.024 dimensiones, lo que habilita recuperacion visual de documentos.
- Similitud semantica e indexacion para busqueda de frases y recuperacion de informacion.
- Soporte multilingue segun la etiqueta `language: multilingual` de la model card (sin listado cerrado de idiomas).
- Inferencia offline completa en CPU, WebGPU y Direct3D 12, Vulkan y Metal, sin servidor de modelos ni dependencia de PyTorch.
- Consulta en tiempo constante de la tabla de vocabulario y bajo coste aritmetico por token, adecuado para entornos sin GPU dedicada.
- No es un modelo generativo: no produce texto, codigo ni razonamiento conversacional, y no documenta tool calling ni uso como agente.

## Casos de uso

- Recuperacion aumentada por generacion (RAG) en correlos academicos: indexar documentos con un vector por fragmento de 1 KiB y reindexar el corpus cada vez que se cambie la estrategia de troceado, gracias a que la inferencia es local y sin coste por token.
- Busqueda visual de documentos escaneados: proyectar paginas con la torre de vision y almacenar ocho vectores por pagina (8 KiB) para recuperar paginas por contenido visual y texto en el mismo indice coseno.
- Trabajo con material no publicado o sensible: manuscritos en revision, escaneos de archivo y correlos de laboratorio se procesan en la maquina local, sin enviar datos a una API externa.
- Prototipado en portatil o estacion de escritorio con GPU de consumo: ejecutar la recuperacion sobre una GPU de portatil de 6 GiB o una Tesla T4 con el paquete ONNX y `onnxruntime`, sin instalar PyTorch ni codigo remoto.
- Aplicaciones en navegador o cliente ligero: la exportacion esta preparada para ONNX Runtime WebGPU, lo que permite integrar la generacion de embeddings en una interfaz web con Direct3D 12, Vulkan o Metal.
- Experimentos de ablacion en recuperacion: repetir barridos de parametros (tamano de ventana, numero de bandas, chunking) sobre el mismo indice y hardware tantas veces como requiera el estudio, con registro de resultados por tarea en `benchmarks/`.
- Indexacion a escala media con herramientas estandar: cargar los vectores en `sqlite-vec`, `usearch` o FAISS y usar busqueda coseno convencional, con una huella por pagina muy inferior a la de alternativas como `granite-embedding-748m-vision-r2` (unos 147 KiB por pagina con MaxSim).
- Verificacion reproducible de despliegues: comprobar la integridad de los pesos con `SHA256SUMS` y repetir la verificacion del cargador con `verify_release.py` antes de fijar una version en produccion.

## Benchmarks y rendimiento

Resultados de extremo a extremo ejecutados a traves de los grafos ONNX en ONNX Runtime WebGPU, comparados con servicios y modelos de referencia:

| Benchmark | Resultado (ONNX) | Referencia | Observacion |
|---|---|---|---|
| ConTEB (8 tareas, 19.974 consultas) | 80,44 | `voyage-context-4`: 80,4 | Igualado con el servicio gestionado |
| ViDoRe-V3 Markdown (8 particiones, 6 idiomas, 14.514 consultas) | 58,31 | `Qwen3-Embedding-8B`: 51,5 | Superior con un modelo 13 veces menor |
| ViDoRe-V3 Image (8 particiones, 6 idiomas, 19.252 imagenes de pagina) | 60,28 (8 vectores por pagina) | `Qwen3-VL-Embedding-8B`: 58,3 | Coincide con la ejecucion PyTorch FP32 |

Fidelidad numerica de la cuantizacion frente a PyTorch FP64/FP32:

| Prueba | Metrica | Valor |
|---|---|---|
| Paridad texto | Similitud coseno | >= 0,999967 |
| Paridad vision (8 bandas) | Similitud coseno | >= 0,999955 |
| ConTEB | Diferencia nDCG@10 vs. FP32 | <= 0,04 |
| ViDoRe-V3 Markdown | Diferencia nDCG@10 vs. FP32 | <= 0,025 |
| ViDoRe-V3 Image | Diferencia nDCG@10 vs. FP32 | <= 0,015 |

En CPU, la model card indica un rendimiento 2,1 veces mas rapido que `pplx-embed-context-v1-0.6b`. No se publican resultados de MMLU, HumanEval ni GSM8K, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM: el paquete de pesos ocupa 0,9 GB; la model card indica ejecucion en una GPU de portatil de 6 GiB y en una Tesla T4 (16 GiB). El consumo activo por token es de aproximadamente 240 M de parametros para texto y 340 M para imagen de pagina.
- GPU recomendadas: Tesla T4 para servidor modesto y GPU de consumo de 6 GiB o mas; la model card no lista modelos concretos como RTX 4090 o H100 porque el modelo cabe en gamas muy inferiores.
- GPU de consumo: si, en GPU de portatil con 6 GiB, segun la informacion disponible.
- CPU: soportada, con inferencia 2,1 veces mas rapida que `pplx-embed-context-v1-0.6b` y sin GPU.
- Opciones de despliegue: ONNX Runtime 1.32.0 (un unico paquete para Windows Direct3D 12, Linux Vulkan, macOS Metal y CPU), con pooling y proyeccion integrados en el grafo; indice en `sqlite-vec`, `usearch` o FAISS. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la model card senala que otros ports en el Hub son solo de texto en GGUF o exclusivos de Apple Silicon (MLX, Core ML).
- Latencia y throughput: no disponible en cifras absolutas; solo la mejora relativa de 2,1 veces en CPU respecto a la version anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pplx-embed-v2-context-0.6b` (esta exportacion) | 595,4 M | No disponible | ConTEB 80,44; ViDoRe-V3 Markdown 58,31; ViDoRe-V3 Image 60,28 | MIT | ONNX INT8/FP16 en el Hub |
| `voyage-context-4` | No disponible | No disponible | ConTEB 80,4 | Servicio gestionado | Solo via API |
| `Qwen3-Embedding-8B` | 8 B | No disponible | ViDoRe-V3 Markdown 51,5 | No disponible en la informacion | No disponible |
| `Qwen3-VL-Embedding-8B` | 8 B | No disponible | ViDoRe-V3 Image 58,3 | No disponible en la informacion | No disponible |
| `granite-embedding-748m-vision-r2` | 748 M | No disponible | No disponible | No disponible en la informacion | No disponible; referencia de tamano de indice (~147 KiB por pagina) |
| `pplx-embed-context-v1-0.6b` | 0,6 B | No disponible | Superado en calidad; 2,1 veces mas lento en CPU | No disponible en la informacion | No disponible |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no mantiene conversaciones, no genera codigo ni responde preguntas directamente; su calidad depende de un indice externo de busqueda coseno.
- Riesgo de alucinacion en sentido estricto no aplica, pero los errores de recuperacion pueden propagarse al sistema que consume los embeddings; la model card no documenta tasas de error por dominio.
- La model card no lista los idiomas concretos mas alla de la etiqueta `multilingual`; conviene validar el rendimiento en los idiomas objetivo antes de produccion.
- La longitud de contexto y el tamano de ventana recomendado no estan publicados; los resultados comparativos dependen de "ventanas identicas" entre ejecuciones, por lo que el tamano de ventana elegido afecta a los puntajes.
- La cuantizacion INT8 introduce diferencias de hasta 0,04 puntos de nDCG@10 frente a FP32 segun la tarea; para investigacion que exija precision numerica maxima puede ser necesario usar los pesos originales.
- La arquitectura requiere `custom_code` en el modelo base; la exportacion ONNX elimina esa dependencia en inferencia, pero el repositorio declara la etiqueta `custom_code`, por lo que conviene usar el cargador suministrado.
- El despliegue fuera de CPU exige ONNX Runtime 1.32.0 con soporte de WebGPU/Direct3D 12/Vulkan/Metal; los ports de terceros existentes son de texto o exclusivos de Apple Silicon.
- La reparabilidad a largo plazo depende de conservar los pesos y los wheels de runtime fijados, segun advierte el propio autor.
- Licencia MIT tanto para los pesos como para la exportacion: el uso comercial esta permitido, sin restricciones adicionales documentadas.

## Enlaces

- Hugging Face (exportacion ONNX INT8): https://huggingface.co/Platoverse/pplx-embed-v2-context-0.6b-onnx-int8
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b
- Paper principal: https://arxiv.org/abs/2610.38854
- Paper adicional (etiqueta `arxiv:2610.29523`): https://arxiv.org/abs/2610.29523
- Repositorio del paquete: no disponible
- Demo: no disponible
