# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal Qwen3-VL-4B-Instruct desarrollado por el equipo Qwen de Alibaba. Este repositorio, publicado por Xylolabs, empaqueta el modelo base en formatos optimizados para `llama.cpp`, desde `Q2_K` hasta `Q8_0`, incluyendo variantes propias de cuantizacion IQ (IQ1_M a IQ4_NL) calibradas con imatrix. El objetivo es permitir el despliegue del modelo en hardware de consumo y estaciones de trabajo sin GPU de datacenter.

El modelo base es un transformer de vision-lenguaje de aproximadamente 4.022 millones de parametros (4B) que combina un codificador visual con un decodificador de lenguaje de la familia Qwen3. Al estar cuantizado a GGUF, conserva las capacidades multimodales del original (texto e imagen) siempre que se cargue el proyector multimodal `mmproj` correspondiente.

La relevancia actual radica en que ofrece una via practica para ejecutar un VLM de 4B en local con `llama.cpp`, con tamanos de archivo que van desde 1,05 GB (IQ1_S) hasta 4,28 GB (Q8_0), y con evaluaciones de divergencia KL frente a la referencia BF16 publicadas por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K segun tabla de hardware del autor; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_S, IQ1_M; proyector mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); proyectores mmproj en GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza el checkpoint `Qwen/Qwen3-VL-4B-Instruct` (revision `ebb281ec`) al formato GGUF. La arquitectura subyacente es un transformer multimodal de la familia Qwen3-VL, con un codificador visual acoplado a un decodificador de lenguaje; el modelo base incorpora las innovaciones de la serie Qwen3-VL, aunque la model card de esta cuantizacion no detalla la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del original.

La aportacion tecnica del repositorio es la calibracion con imatrix de las cuantizaciones y la publicacion de metricas de fidelidad frente a la referencia BF16: divergencia KL media y acuerdo top-1 sobre WikiText-2 y un corpus de prosa reservado. Las variantes por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) se marcan como "pending" y estan pensadas para entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Comprension de imagenes combinada con texto (multimodal), requiriendo el archivo `mmproj` en BF16 o Q8_0.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-VL-4B-Instruct.
- Integracion con `llama.cpp` mediante `llama-cli`, `llama-mtmd-cli` y servidores compatibles con la API de endpoints.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de vision-lenguaje: con `llama-mtmd-cli` y el `mmproj` en Q8_0 (0,454 GB) o BF16 (0,839 GB), el modelo puede describir imagenes, responder preguntas sobre capturas o extraer texto de documentos en un portatil con GPU de consumo.
- Procesamiento de documentacion tecnica: usar la variante Q5_K_M (2,89 GB) para resumir manuales con imagenes intercaladas manteniendo un 95,5% de acuerdo top-1 frente a BF16.
- Clasificacion y etiquetado de imagenes en lotes: la variante Q4_K_M (2,50 GB) ofrece un equilibrio entre calidad (92,48% top-1 en WikiText-2) y huella de memoria para pipelines por lotes en una RTX 4090.
- Despliegue en entornos con memoria muy limitada: las variantes IQ1_S (1,05 GB) o IQ2_XXS (1,247 GB) permiten ejecutar el modelo en dispositivos con poca VRAM o RAM, asumiendo perdida de fidelidad.
- Prototipado de agentes multimodales: integrar el GGUF en `llama.cpp` como backend local para experimentar con flujos de razonamiento multi-paso sobre imagenes antes de pasar a un modelo mayor.
- Chat de atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, con contexto de hasta 32K segun la tabla de hardware del autor.
- Educacion y demostraciones offline: ejecutar el modelo en un Mac Studio o en una estacion sin conexion para demostraciones de IA multimodal sin dependencia de API externa.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a BF16) sobre WikiText-2 y un corpus reservado. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,336552 | 76,05% | 0,353277 | 75,66% |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50% | 0,107540 | 86,75% |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82% | 0,036905 | 91,78% |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94% | 0,037601 | 91,64% |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48% | 0,031710 | 92,32% |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50% | 0,012058 | 95,50% |
| Q6_K | 3,31 GB | 0,005376 | 96,76% | 0,005425 | 96,53% |
| Q8_0 | 4,28 GB | 0,001742 | 98,22% | 0,001975 | 98,19% |

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 1,05 GB (IQ1_S) hasta 4,28 GB (Q8_0) para los pesos; anadir el `mmproj` (0,454 GB en Q8_0 o 0,839 GB en BF16) si se usa entrada multimodal, mas la memoria del contexto KV.
- GPU recomendadas segun el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 6 GB o mas puede ejecutar Q4_K_M; las variantes IQ1/IQ2 apuntan a entornos con menos de 4 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli`), servidores compatibles con la API de endpoints; Ollama, vLLM o TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencia de categoria, este modelo se situa en el segmento de VLM de 4B cuantizados a GGUF para ejecucion local, comparable en tamano a otros modelos de vision-lenguaje de 3-4B, pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) estan marcadas como "pending" y degradan notablemente la fidelidad; Q2_K baja al 76% de acuerdo top-1 frente a BF16.
- La evaluacion publicada se limita a divergencia KL y top-1 sobre texto; no hay datos de rendimiento en tareas multimodales ni de razonamiento.
- El modelo base puede alucinar y arrastrar sesgos de sus datos de entrenamiento; la cuantizacion agrava este riesgo en formatos de baja precision.
- Para entrada multimodal es imprescindible cargar el archivo `mmproj` correspondiente; sin el, el modelo solo procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct.
- El contexto de 32K indicado en la tabla de hardware es una recomendacion del autor; el contexto nativo del modelo base no se detalla en la informacion proporcionada.
- No se dispone de informacion sobre idiomas soportados ni sobre tool calling verificado en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
