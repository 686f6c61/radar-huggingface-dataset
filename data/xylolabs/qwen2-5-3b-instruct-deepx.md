# Xylolabs/Qwen2.5-3B-Instruct-DEEPX

## Resumen

Qwen2.5-3B-Instruct-DEEPX es una adaptación cuantizada a 8 bits del modelo instructivo Qwen2.5-3B-Instruct, publicada por Xylolabs para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime` (librería `dxrt`). El repositorio no contiene pesos en safetensors ni GGUF, sino 134 grafos DXNN que permanecen residentes en 2,90 GiB de DRAM de la NPU; el host se encarga de las incrustaciones (embeddings), las normalizaciones, la atención, el muestreo y, en las capas 1 a 7, de las 8 entradas `down` más grandes de cada token.

El modelo base es el Qwen2.5-3B-Instruct de 3,09B parámetros (2,77B sin incrustaciones), con 36 capas, GQA (16 cabezas Q, 2 KV) y una ventana de contexto nativa de 32.768 tokens. La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un LLM de 3B en hardware de borde con NPU de bajo consumo, con una tasa de generación de 11,5 tok/s y una fidelidad de salida respecto a FP32 de 98,0% top-1 en WikiText-2.

Es un proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd., y hereda la licencia Qwen Research del modelo base, lo que limita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, sesgo QKV en atención y embeddings atados; empaquetado como 134 grafos DXNN de 8 bits |
| Parametros totales | 3,09B (2,77B sin incrustaciones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; tabla RoPE del despliegue cubre 4.096 posiciones |
| Tipos de cuantizacion | 8 bits (grafos DXNN); cuantización provista por el exportador `tensix-bfp-gptq` de Xylolabs |
| Idiomas soportados | No disponible en la ficha del modelo; el modelo base declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, entre otros) |
| Licencia | Qwen Research License (`other` / `qwen-research`) |
| Formato de pesos | Grafos DXNN (`graphs/`) más paquete de host (`pack/`); sin safetensors ni GGUF |

Datos adicionales del despliegue: 36 capas, 16 cabezas de atención para Q y 2 para KV (GQA), memoria de NPU 2,90 GiB para los 134 grafos con 1,9 s de carga, descarga total de 5,4 GB (de ellos 2,3 GB para el host en `pack/`) y tamaño del repositorio en Hugging Face de 9,1 GB.

## Arquitectura y entrenamiento

El modelo base Qwen2.5-3B-Instruct es un transformer causal denso con atención de consulta agrupada (GQA), RoPE, SwiGLU y RMSNorm, con embeddings atados. Se entrenó en dos fases, preentrenamiento y postentrenamiento, según la documentación de Qwen; la ficha no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, por lo que esos datos quedan como no disponibles. La model card sí atribuye las mejoras de la serie Qwen2.5 en código y matemáticas a modelos expertos especializados en esos dominios, y destaca mejoras en seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados y generación de JSON.

La innovación específica de esta publicación es el empaquetado para NPU: los pesos se exportan a grafos DXNN de 8 bits con el proyecto `tensix-bfp-gptq`, y el reparto de cómputo es híbrido. La NPU ejecuta las proyecciones lineales empaquetadas y el host ejecuta las incrustaciones, las normalizaciones, la atención completa (con la tabla RoPE) y el muestreo. En las capas 1 a 7 el host también procesa las 8 entradas `down` más grandes de cada token, lo que sugiere que esa porción del grafo se descarga a CPU por limitaciones de memoria o de forma de tensor. El prompt se lee token a token, de modo que las peticiones con prompts largos tardan más en arrancar: con 128 tokens de entrada el primer token tarda 10,1 s.

## Capacidades

- Generación de texto instructiva en el modelo base, con mejoras declaradas en seguimiento de instrucciones y generación de textos largos (más de 8K tokens).
- Razonamiento, matemáticas y generación de código reforzados respecto a Qwen2 mediante modelos expertos especializados.
- Generación de salidas estructuradas, en particular JSON, y comprensión de datos tabulares.
- Resistencia a la diversidad de system prompts, orientada a role-play y a chatbots con condiciones persistentes.
- Multilingüismo declarado en el modelo base: más de 29 idiomas, incluidos español, inglés, chino, francés, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés y árabe.
- Capacidad de conversación multi-turno mediante plantilla de chat (tokenizador en `pack/tokenizer.json`).
- Tool calling y function calling nativos: el modelo base Qwen2.5-Instruct los soporta; la ficha de este despliegue no documenta una capa de tool calling específica.
- Modo de razonamiento extendido y visión: no disponibles en este modelo (la variante 3B es solo texto).
- Inferencia exclusivamente en hardware DEEPX DX-M1 mediante `dx_open_llm`; no hay ruta de ejecución alternativa documentada.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo reside entero en 2,90 GiB de DRAM de una NPU DX-M1, lo que permite ejecutar un LLM instructivo en un equipo de bajo consumo sin GPU ni conexión a la nube, con 11,5 tok/s de generación.
- Chatbots de atención interna o asistencia en puesto de trabajo offline: el reparto híbrido CPU-NPU y la ventana de 4.096 posiciones utilizables hacen viable mantener conversaciones con contexto de varias páginas en una estación industrial o sanitaria aislada de red.
- Clasificación y extracción de información estructurada en texto: el modelo base genera JSON de forma fiable y comprende tablas, por lo que se puede usar para transformar informes o formularios en registros estructurados dentro de un pipeline local.
- Resumen y generación de textos largos en aplicaciones de documentación: el modelo base soporta más de 8K tokens de salida y 32.768 de contexto, aunque en este despliegue la tabla RoPE cubre 4.096 posiciones, así que el caso realista es resumir documentos de varias páginas respetando ese límite.
- Evaluación de hardware y prototipado de inferencia en NPU: el repositorio sirve de referencia para medir el impacto de la cuantización a 8 bits frente a FP32 (KI de 0,0017 y top-1 de 98,0% en WikiText-2), útil para ingenieros que comparan plataformas de borde.
- Procesado de datos sensibles con requisito de residencia: al ejecutarse en local sobre una PCIe 3.0 x4 sin salida a red, encaja en escenarios de cumplimiento normativo (datos personales, registros clínicos) donde no se puede enviar el texto a un servicio en la nube.
- Generación de código en entornos aislados: el base Qwen2.5-3B-Instruct tiene buenas prestaciones en código frente a modelos de su tamaño y puede integrarse en un editor o linter local para autocompletado en estaciones sin internet.

## Benchmarks y rendimiento

Los datos publicados se refieren al despliegue en NPU (DX-M1 M.2 con PCIe 3.0 x4, firmware 2.8.1, Ryzen 5 9600X, `dxm1-open 3.2.3`, `dx_open_llm` v0.5.0), con prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 6 ejecuciones iniciadas a 70 °C o menos. La comparación es contra PyTorch FP32 del mismo modelo base, no contra otros modelos.

| Metrica | Valor |
|---|---:|
| Decodificación | 11,5 tok/s (87,0 ms/token) |
| Primer token con prompt de 128 tokens | 10,1 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0017 / 98,0% |
| Chat KL / top-1 (444 filas) | 0,0111 / 94,8% |
| Respuestas correctas (33 ítems, inglés/coreano) | 27/33 (FP32: 27/33, sin pérdidas) |
| Memoria de NPU | 2,90 GiB (134 grafos, 1,9 s de carga) |
| Descarga | 5,4 GB, de los cuales 2,3 GB son del host (`pack/`) |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de calidad en la información disponible; los números anteriores miden fidelidad de cuantización y velocidad, no capacidad del modelo.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (versión M.2 con PCIe 3.0 x4 en el entorno de referencia). Consume 2,90 GiB de DRAM de la NPU para los 134 grafos.
- Software: Linux, driver `dxm1-open` y `dx-open-runtime` en la etiqueta `v0.5.0`, compilado con Cargo (`runtime/Cargo.toml`, binario `dx_open_llm`). El tokenizador requiere `pip install 'tokenizers<1'`.
- No cabe en GPU de consumo: no hay pesos en safetensors ni GGUF y no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La única ruta es dxrt con `dx_open_llm`.
- CPU host: el entorno de referencia usa un Ryzen 5 9600X; el host ejecuta atención, normalizaciones, incrustaciones, muestreo y parte de las capas 1 a 7, por lo que es sensible al rendimiento monohilo.
- VRAM estimada para GPU: no disponible (el modelo no está pensado para ejecutarse en GPU; el modelo base de 3,09B en BF16 ocuparía aproximadamente 6,2 GB, pero esa ruta no está soportada en este repositorio).
- Latencia y rendimiento conocidos: 11,5 tok/s de decodificación (87,0 ms por token), 10,1 s hasta el primer token con prompt de 128 tokens y carga de los 134 grafos en 1,9 s. Al leerse el prompt token a token, la latencia inicial crece linealmente con la longitud de la entrada.
- Almacenamiento: descarga de 5,4 GB (repositorio de 9,1 GB en Hugging Face); `pack/` y `graphs/` deben descargarse en la misma carpeta y funcionan de forma conjunta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Qwen2.5-3B-Instruct-DEEPX (este) | 3,09B | 4.096 en RoPE desplegada (32.768 en el base) | Qwen Research | Solo vía dxrt en DX-M1 | 11,5 tok/s, top-1 98,0% frente a FP32 en WikiText-2 |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | 32.768, generación 8.192 | Qwen Research | Transformers, BF16 | Referencia de calidad; requiere GPU/CPU y no tiene empaquetado NPU documentado en esta ficha |
| Alternativas de 3B en formato GGUF/Llama de la familia Qwen2.5 | 3,09B | 32.768 en el base | Qwen Research | llama.cpp, Ollama | No se dispone de datos de rendimiento en la información proporcionada |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No hay datos en la información suministrada para construir una comparativa adicional |

No se han publicado comparaciones frente a modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; cualquier despliegue empresarial debe revisar el archivo LICENSE y el NOTICE antes de integrarlo en producción.
- Atada al hardware DEEPX DX-M1: no hay ruta de ejecución en GPU ni CPU documentada, y el runtime depende de Linux, de la etiqueta `v0.5.0` de `dx-open-runtime` y del driver `dxm1-open`.
- El reparto de cómputo deja en el host atención, normalizaciones, incrustaciones, muestreo y, en las capas 1 a 7, parte de las proyecciones `down`, por lo que el rendimiento final depende también de la CPU y no solo de la NPU.
- Procesamiento de prompt token a token: 10,1 s para 128 tokens de entrada; los prompts largos penalizan la latencia inicial más que en decodificadores paralelos.
- Tabla RoPE limitada a 4.096 posiciones en el despliegue, frente a los 32.768 tokens del modelo base: no se puede aprovechar la ventana de contexto larga original sin reempaquetar.
- Sin métricas de calidad estándar (MMLU, HumanEval, GSM8K): los benchmarks publicados miden fidelidad frente a FP32 y velocidad, así que no acreditan rendimiento de tareas.
- Riesgo de alucinación habitual en modelos de 3B: el postentrenamiento instructivo reduce pero no elimina fabricación de hechos, por lo que conviene añadir verificación externa en usos de alto riesgo.
- Sesgos de idioma y dominio no evaluados: la ficha no reporta análisis de sesgo y el conjunto de evaluación de respuestas tiene solo 33 ítems en inglés y coreano.
- Repositorio sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, lo que implica ecosistema comunitario e incidencias poco contrastadas.
- Nombre comercial: DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.; este es un proyecto comunitario independiente, sin afiliación ni respaldo.
- Integridad de la descarga: `pack/` y `graphs/` solo funcionan juntos; descargar de forma incompleta en una carpeta con contenido previo puede romper la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct (revisión `aa8e72537993`)
- Runtime abierto dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Proyecto tensix-bfp-gptq (exportación a NPU): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de Qwen2 (referenciado en los tags del repo): https://arxiv.org/abs/2407.10671
- Benchmarks detallados del despliegue: archivo BENCHMARKS.md en el repositorio de Hugging Face
- Licencia y aviso: archivos LICENSE y NOTICE en el repositorio de Hugging Face
