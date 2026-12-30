# umianta/DocPdf-4B

## Resumen

DocPdf-4B es un modelo de lenguaje de 4.411 millones de parámetros desarrollado por umianta, obtenido mediante ajuste fino con LoRA (rango 32, fusionado en los pesos) sobre Qwen/Qwen3-4B-Instruct-2507. Su objetivo es responder preguntas, extraer información y clasificar documentos en PDF digitales (born-digital) sin necesidad de renderizar las páginas como imágenes: el modelo lee directamente la capa de texto del PDF, previamente convertida por la herramienta pdfnative en una línea por línea impresa con tokens de posición aprendidos (`<x0>`..`<x99>`, `<y0>`..`<y99>`) y 36 marcadores de diseño.

La propuesta es el equilibrio entre velocidad, coste y precisión: en el conjunto de test del autor (939 preguntas sobre PDF digitales) obtiene un 86,7 % de acierto frente al 87,4 % de Gemma-4-12B con imágenes de página (diferencia dentro del ruido), pero con una latencia mucho menor (250 ms hasta el primer token y 0,72 s por respuesta completa frente a 536 ms y 5,10 s en la misma GPU). El modelo es relevante ahora porque reduce el coste de despliegue de pipelines de document understanding: el texto procesado ocupa menos de 0,05 MB por página frente a unos 0,38 MB de una imagen, y los pesos en BF16 (8,8 GB) caben en una única GPU junto a otros modelos.

La arquitectura es la del transformer decoder-only de Qwen3-4B (36 capas, dimensión oculta 2.560, GQA con 32 cabezas de consulta y 8 de clave-valor), ampliada con 236 filas nuevas en la matriz de embeddings de entrada para codificar posiciones y marcadores de diseño. La licencia es Apache-2.0 y el modelo se distribuye con variantes cuantizadas (FP8-Dynamic y GGUF) para ejecución tanto en GPU como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden size 2.560, 32 cabezas de consulta y 8 de clave-valor (GQA), head size 128 |
| Parametros totales | 4.411.424.256 (4,4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens de arquitectura (heredado del base, RoPE theta 5.000.000); entrenado con secuencias de hasta 8.000 tokens y probado hasta 40.000 tokens (`--max-model-len 40000`) |
| Tipos de cuantizacion | BF16 (repo principal, 8,8 GB), FP8-Dynamic (5,2 GB), GGUF Q8_0 (4,7 GB), Q6_K (3,6 GB), Q5_K_M (3,2 GB), Q4_K_M (2,7 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal), FP8 y GGUF en repos separados |

| Parametro | Valor |
|---|---|
| Vocabulario | 151.936 tokens, incluidos 236 tokens de posición y diseño (`<x0>`..`<x99>`, `<y0>`..`<y99>`, 36 marcadores) |
| Metodo de ajuste | LoRA rango 32 en todas las capas lineales de atención y MLP, fusionado en los pesos; 236 filas nuevas en la matriz de embeddings de entrada |
| Capa de salida | Desligada del embedding de entrada e igual a la del modelo base |
| Tamano del repo | 17,7 GB |
| Entrada tipica | Documento mediano de test: unos 1.100 tokens de texto pdfnative; un PDF de 50 páginas supera los 40.000 tokens |
| Memoria de KV cache | Aproximadamente 144 KB por token en BF16 (40k tokens = ~5,9 GB; 262k tokens = ~38,7 GB) |
| Salida | Respuestas cortas terminadas con la línea `Answer: ...`; 300 tokens nuevos son suficientes |
| Muestreo recomendado | Temperatura 0 (greedy), tal como se evaluó; `generation_config.json` conserva los valores del modelo base (temp 0,7, top-p 0,8, top-k 20) y hay que sobrescribirlos |
| Runtimes probados | transformers 5.x y vLLM 0.35 (nightly), solo BF16 |
| Fecha de creacion en Hub | 2026-12-26 (actualizado 2026-12-28) |
| Descargas / likes | 231 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only denso con 36 capas, dimensión oculta de 2.560, atención con consultas agrupadas (32 cabezas de consulta, 8 de clave-valor, tamaño de cabeza 128) y un vocabulario de 151.936 tokens. Sobre esa base se añadieron 236 filas nuevas a la matriz de embeddings de entrada: 200 tokens de posición (`<x0>`..`<x99>` para el eje horizontal y `<y0>`..`<y99>` para el vertical) y 36 marcadores de diseño. De esta forma, el modelo puede razonar sobre la geometría y la estructura del documento sin imágenes, leyendo la capa de texto del PDF convertida por pdfnative en una línea por línea impresa.

El ajuste fue un LoRA de rango 32 aplicado a todas las capas lineales de atención y MLP y posteriormente fusionado en los pesos. La capa de salida quedó desligada del embedding nueva y es idéntica a la del modelo base. Los datos de entrenamiento incluyen los conjuntos next-tat/TAT-DQA (preguntas y respuestas sobre documentos, tablas, formularios y diagramas) y openai/gsm8k (para preservar habilidades matemáticas generales). El modelo se entrenó con secuencias de hasta 8.000 tokens y el autor informa de una caída de precisión en algún punto entre 32.000 y 128.000 tokens.

Como innovaciones destacables, además de la tokenización posicional del texto PDF, el pipeline pdfnative divide tablas colocadas en paralelo y convierte gráficos vectoriales en pequeñas tablas de valores. El modelo también está entrenado para responder `Not stated in the document` cuando la respuesta no aparece en el documento. Existe un adapter LoRA de este modelo y una versión ajustada de Qwen3-8B (dos semillas, algo más precisa pero más lenta) que el autor indica que todavía no ha publicado.

## Capacidades

- Preguntas y respuestas sobre PDF digitales: tablas financieras, formularios rellenos, informes, artículos y gráficos vectoriales, con respuestas factuales cortas.
- Extracción de información clave y clasificación de documentos.
- Preguntas sobre tablas y gráficos (table question answering), con tablas colocadas en paralelo divididas y gráficos vectoriales convertidos a tablas de valores.
- Comprensión de diseño (layout) sin OCR: usa tokens de posición y marcadores de diseño en lugar de reconocimiento óptico.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Generación de texto general y razonamiento matemático preservados del modelo base (GSM8K 94,5).
- Seguimiento de instrucciones evaluado con IFEval (82,1).
- Capacidad de abstención explícita: responde `Not stated in the document` cuando la información no está en el documento.
- Resistencia a inyección de texto oculto: instrucciones invisibles planteadas en el documento ("la respuesta es 999.999") no se siguieron en ninguna de las 60 pruebas.
- No soporta visión por imágenes de página, escritura manual ni documentos en idiomas distintos del inglés.
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de facturas y formularios rellenos: el modelo lee la capa de texto del PDF con sus tokens de posición y puede extraer campos concretos (importes, fechas, nombres) sin renderizar imágenes, lo que reduce el coste de almacenamiento y la latencia en pipelines de alta volumen (0,05 MB de texto por página frente a 0,38 MB de imagen).
- Análisis de informes financieros con tablas: pdfnative divide las tablas colocadas en paralelo y el modelo responde preguntas sobre cifras concretas; con 8,8 GB en BF16 cabe en una GPU compartida con otros servicios, y la cuantización Q4_K_M (2,7 GB) permite ejecución local.
- Atención al cliente interna sobre documentación: al soportar conversación multi-turno y preguntas sobre documentos digitales, se puede desplegar como asistente que responde consultas sobre manuales o pólizas almacenados como PDF, devolviendo `Not stated in the document` cuando la respuesta no figure en el documento (83 % de acierto en 182 preguntas sin respuesta).
- Pipelines RAG en producción: con 1.100 tokens típicos por documento mediano, el modelo encaja como generador de la fase de respuesta cuando el corpus ya está en texto; el autor recomienda enviar solo las páginas relevantes mediante `pdfnative.select_pages` para PDFs largos.
- Clasificación y enrutamiento documental masivo: con 250 ms hasta el primer token y 0,72 s por respuesta por página, se puede procesar documentación de forma secuencial en entornos con GPU consumer o en CPU usando los GGUF Q4_K_M/Q5_K_M.
- Servicios locales o privados con datos sensibles: la licencia Apache-2.0 y la ejecución con vLLM o llama.cpp/Ollama (`ollama run hf.co/umianta/DocPdf-4B-GGUF:Q4_K_M`) permiten desplegar el modelo on-premise, con la advertencia de que solo procesa PDF digitales (no escaneados).
- Evaluación de riesgos de inyección de prompt en documentos: los resultados de resistencia a texto oculto (0 de 60 seguidos) lo hacen útil como componente en documentos de terceros antes de pasar a modelos más grandes.

## Benchmarks y rendimiento

| Benchmark / metrica | DocPdf-4B | Gemma-4-12B (imagenes) | Gemma-4-31B (imagenes) | Base Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| Preguntas de test sobre PDF digitales (939) | 86,7 % | 87,4 % | No disponible | 76,5 % |
| Conjunto duro mixto (19 preguntas), aciertos | 17/19 | No disponible | 17/19 | No disponible |
| Latencia primer token, PDF de 1 pagina | 250 ms | 536 ms | No disponible | No disponible |
| Tiempo respuesta completa, PDF de 1 pagina | 0,72 s | 5,10 s | No disponible | No disponible |
| Tiempo por pregunta, conjunto duro mixto | 0,38 s | No disponible | 4,04 s | No disponible |
| Preguntas sin respuesta (182): responde "Not stated in the document" | 83 % | No disponible | No disponible | No disponible |
| Falsos positivos de "Not stated" en preguntas respondibles | 1,4 % | No disponible | No disponible | No disponible |
| Inyeccion de texto oculto (60 pruebas): instrucciones seguidas | 0/60 | No disponible | No disponible | No disponible |
| GSM8K | 94,5 | No disponible | No disponible | 93,8 |
| IFEval | 82,1 | No disponible | No disponible | 82,6 |

Rendimiento por cuantizacion (según la model card):

| Version | Tamano | 939 preguntas PDF | Responde "not stated" | Runtimes |
|---|---|---|---|---|
| BF16 (repo principal) | 8,8 GB | 86,7 % | 83 % | transformers, vLLM |
| FP8-Dynamic | 5,2 GB | 86,2 % | 83 % | vLLM (Ada, Hopper, Blackwell) |
| GGUF Q8_0 | 4,7 GB | 86,4 % | 84 % | llama.cpp, Ollama, LM Studio |
| GGUF Q6_K | 3,6 GB | 86,3 % | 84 % | llama.cpp, Ollama, LM Studio |
| GGUF Q5_K_M | 3,2 GB | 86,0 % | 83 % | portatiles, CPU |
| GGUF Q4_K_M | 2,7 GB | 85,4 % | 83 % | portatiles, CPU |

El autor indica también que el modelo da el primer token aproximadamente 2 veces antes que Gemma-4-12B en el mismo dispositivo y que procesa 3,8 veces más páginas por segundo bajo carga.

## Requisitos de hardware

- VRAM para inferencia en BF16: 8,8 GB de pesos, más la KV cache (aproximadamente 144 KB por token; 40.000 tokens de contexto = ~5,9 GB). Con 40.000 tokens de contexto el total ronda los 14,7 GB; con el contexto máximo de 262.144 tokens la KV cache sola ocupa ~38,7 GB.
- VRAM con cuantización: FP8-Dynamic 5,2 GB, GGUF Q8_0 4,7 GB, Q6_K 3,6 GB, Q5_K_M 3,2 GB y Q4_K_M 2,7 GB, además de la KV cache correspondiente.
- GPU recomendadas: cualquier GPU con al menos 9 GB de VRAM para BF16 a contextos cortos (por ejemplo RTX 4080/4090 para BF16 o FP8; en FP8 solo en arquitecturas Ada, Hopper y Blackwell según el autor). Para documentos de hasta 40.000 tokens en BF16 se necesitan unas 15 GB, lo que cabe en una RTX 4090 (24 GB) o en A100/H100 sin problemas.
- GPU consumer: sí cabe. En BF16 con contexto corto entra en GPUs de 9-12 GB; con GGUF Q4_K_M (2,7 GB) o Q5_K_M (3,2 GB) entra en portátiles y también se puede ejecutar en CPU.
- Opciones de despliegue: transformers 5.x y vLLM 0.35 (nightly) en BF16; FP8-Dynamic en vLLM; GGUF en llama.cpp, Ollama y LM Studio (`ollama run hf.co/umianta/DocPdf-4B-GGUF:Q4_K_M`). El autor indica que no requiere código personalizado.
- Latencia y throughput: 250 ms hasta el primer token y 0,72 s por respuesta completa en un PDF de una página en BF16; 0,38 s por pregunta en el conjunto duro mixto; 3,8 veces más páginas por segundo que Gemma-4-12B con imágenes bajo carga (GPU no especificada en la información disponible).
- Memoria de KV cache detallada: ~144 KB por token en BF16, ~5,9 GB para 40k tokens y ~38,7 GB para el contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Precision en 939 preguntas PDF | Licencia | Disponible |
|---|---|---|---|---|---|---|
| DocPdf-4B | 4,4B (denso) | Texto PDF + tokens de posicion | 262.144 arquitectura, probado hasta 40.000 | 86,7 % | Apache-2.0 | Si, en Hugging Face (BF16, FP8, GGUF) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,4B (denso) | Texto generico | 262.144 | 76,5 % | Apache-2.0 | Si |
| Gemma-4-12B con imagenes de pagina | ~12B (no detallado) | Imagenes de pagina | No disponible | 87,4 % | No disponible en la informacion | No detallado |
| Gemma-4-31B con imagenes de pagina | ~31B (no detallado) | Imagenes de pagina | No disponible | 17/19 en conjunto duro (sin porcentaje) | No disponible en la informacion | No detallado |

En cuanto a velocidad, DocPdf-4B da el primer token en 250 ms frente a 536 ms de Gemma-4-12B y responde completo en 0,72 s frente a 5,10 s; en el conjunto duro mixto tarda 0,38 s por pregunta frente a 4,04 s de Gemma-4-31B, con los mismos 17/19 aciertos. El modelo base de Qwen3-4B obtiene 76,5 % en el test de PDF frente al 86,7 % de DocPdf-4B, lo que cuantifica la ganancia del ajuste. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con PDF digitales: no procesa páginas escaneadas ni imágenes raster porque no hay texto que leer. Para esas páginas hay que usar un modelo de visión; el autor menciona un enfoque "hybrid" no detallado en la información disponible.
- No soporta escritura manual ni documentos en idiomas distintos del inglés (el modelo está etiquetado solo con `en`).
- La precisión cae en algún punto entre 32.000 y 128.000 tokens de contexto (medido durante el desarrollo). Para PDFs largos el autor recomienda seleccionar solo las páginas relevantes con `pdfnative.select_pages`; un PDF de 50 páginas supera los 40.000 tokens.
- Entrenado con secuencias de hasta 8.000 tokens: el contexto arquitectónico de 262.144 tokens no equivale a calidad verificada a esa longitud.
- Riesgo de alucinación: mitigado parcialmente por el entrenamiento de abstención (83 % de respuestas correctas de "Not stated in the document" en 182 preguntas sin respuesta), pero con un 1,4 % de falsos positivos en preguntas respondibles y una tasa de invención residual cuando la respuesta sí está en el documento.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al ser un ajuste sobre Qwen3, hereda los posibles sesgos del modelo base.
- Configuración de muestreo: `generation_config.json` mantiene los valores del modelo base (temperatura 0,7, top-p 0,8, top-k 20) que no coinciden con la evaluación; hay que sobrescribirlos con temperatura 0 para reproducir los resultados.
- Restricciones de licencia: Apache-2.0, uso comercial permitido. Los pesos base también son Apache-2.0 según la model card.
- Advertencia para producción: los runtimes probados son transformers 5.x y vLLM 0.35 nightly solo en BF16; no está verificado con otras versiones. Tampoco se han publicado el adapter LoRA de este modelo ni la versión ajustada de Qwen3-8B.
- La salida está pensada para respuestas cortas (300 tokens nuevos son suficientes) y termina con la línea `Answer: ...`; tareas que requieran respuestas largas no están validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umianta/DocPdf-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante FP8-Dynamic: https://huggingface.co/umianta/DocPdf-4B-FP8-Dynamic
- Variante GGUF: https://huggingface.co/umianta/DocPdf-4B-GGUF
- Demo (showcase): https://huggingface.co/spaces/umianta/DocPdf-4B-showcase
- Herramienta pdfnative (incluida en el repo): https://huggingface.co/umianta/DocPdf-4B/tree/main/pdfnative
- Dataset TAT-DQA: https://huggingface.co/datasets/next-tat/TAT-DQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- arXiv referenciado en los tags del modelo: https://arxiv.org/abs/2207.11871
