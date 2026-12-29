# Xylolabs/LingDT-Decision-Fast-1.1-GGUF

## Resumen

LingDT-Decision-Fast-1.1-GGUF es la cuantización en formato GGUF de LingDT-Decision-Fast-1.1, un modelo de decisión desarrollado originalmente por antdigital-ai y reempaquetado por Xylolabs para su uso con llama.cpp. Con 7.909.123.619 parámetros, el modelo está especializado en dos tareas de extracción de información: elegir entre opciones (selección única o múltiple) y extraer fragmentos con nombre de textos en inglés y chino. No dispone de modo conversacional: no es un modelo de chat, sino un componente de decisión que se invoca mediante una API específica con campos `task`, `state`, `options`, `content` y `fields`.

Su relevancia radica en que antdigital-ai cerró los repositorios de la versión 1.1, por lo que esta cuantización de Xylolabs es una de las pocas formas de desplegar el modelo localmente. El repositorio incluye un fork de llama.cpp (`lingdt`) con cabezales de decisión propios, ausentes en llama.cpp oficial, y ofrece seis niveles de cuantización con métricas de fidelidad frente a los pesos BF16 originales en FP32: desde Q8_0 (8,64 GB, KL de 0,0035 en tarea single) hasta IQ3_M (3,98 GB, KL de 0,0379).

La licencia Apache 2.0 facilita el uso comercial, y el formato GGUF permite ejecución tanto en GPU como en CPU, con el archivo Q8_0 cabiendo en una GPU de 12 GB con contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión con cabezales de decisión propios; requiere fork `lingdt` de llama.cpp) |
| Parametros totales | 7.909.123.619 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 1024` y recomienda subir `-c`, `-b` y `-ub` para peticiones superiores a 512 tokens; el Q8_0 se describe como apto para 32K de contexto en GPU de 12 GB |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, 5.18GB (etiqueta sin tipo explícito), IQ4_XS, IQ3_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp); también existen variantes MLX 8-bit, MLX 4-bit y NVFP4 en otros repositorios del mismo autor |

## Arquitectura y entrenamiento

La ficha del autor no detalla la arquitectura interna del modelo base, más allá de indicar que genera salidas de decisión y que necesita cabezales de decisión específicos que no están presentes en llama.cpp oficial. Esta circunstancia obliga a compilar el fork `lingdt` de Xylolabs, con los binarios `llama-lingdt` y `llama-server`, y a lanzar el servidor con opciones concretas (`--embeddings --pooling none`, `-ctk f32 -ctv f32`, `-fa off`). El modelo no tiene modo de chat y se consume mediante el endpoint `/v1/lingdt` con tres modos: `single` (elegir una opción), `multi` (elegir varias) y `extract` (extraer campos a partir de `content` y `fields`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card sí documenta el proceso de cuantización: se parte de los pesos BF16 en GGUF de antdigital-ai y se compara con las respuestas de los pesos BF16 originales en FP32 sobre 1.200 prompts (400 por tarea, mitad en inglés y mitad en chino).

## Capacidades

- Selección de opción única (`task: "single"`): elige una entre varias opciones dadas un estado o pregunta.
- Selección múltiple (`task: "multi"`): devuelve varias opciones seleccionadas.
- Extracción de campos nombrados (`task: "extract"`): extrae fragmentos exactos del texto de entrada según los campos indicados.
- Procesamiento bilingüe inglés y chino.
- Ejecución local con llama.cpp en GPU (CUDA) o CPU (`-ngl 0`).
- Compatible con endpoints (`endpoints_compatible` en metadatos del Hub).
- Sin modo conversacional ni chat: no está pensado para generación libre de texto.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutado de peticiones en un backend de agentes: usar `task: "single"` para decidir, entre las herramientas o intenciones disponibles, cuál corresponde a un mensaje del usuario antes de invocar el modelo grande.
- Clasificación de documentos bilingües: aplicar `task: "multi"` con etiquetas predefinidas para asignar categorías a textos en inglés o chino en pipelines de procesamiento por lotes.
- Extracción de entidades en contratos y facturas: usar `task: "extract"` con `fields` como partes, fechas o importes para obtener fragmentos exactos del texto, que el propio autor evalúa con F1 de carácter y F1 de span exacto.
- Moderación de contenido con listas de etiquetas: selección múltiple sobre opciones como categorías de incumplimiento, ejecutable en CPU gracias a las cuantizaciones de menor tamaño (IQ3_M, 3,98 GB).
- Desambiguación en pipelines de generación aumentada (RAG): tras recuperar fragmentos, preguntar al modelo qué opción es correcta según el contexto recuperado, reduciendo el coste de llamar a un LLM generalista.
- Procesamiento de despliegue en el borde: el Q6_K (6,79 GB) o el IQ4_XS (4,79 GB) caben en GPUs de consumo, permitiendo extracción de campos en aplicaciones on-premise sin conexión a servicios en la nube.
- Clasificación de tickets de soporte bilingües (en/zh): extracción de campos clave como producto o número de pedido y selección de la categoría de incidencia.

## Benchmarks y rendimiento

Datos publicados en la model card: 1.200 prompts (400 por tarea, mitad inglés y mitad chino), comparados con las salidas de los pesos BF16 originales en FP32. KL más bajo es mejor.

| Archivo | Tamano | Single KL | Multi KL | Acuerdo single | Acuerdo multi | F1 caracteres | F1 span exacto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 8,64 GB | 0,0035 | 0,0016 | 99,00 % | 93,50 % | 97,95 % | 84,83 % |
| Q6_K | 6,79 GB | 0,0065 | 0,0019 | 98,50 % | 92,25 % | 97,44 % | 82,66 % |
| Q5_K_M | 5,96 GB | 0,0085 | 0,0032 | 97,75 % | 92,00 % | 97,06 % | 79,59 % |
| 5.18GB | 5,18 GB | 0,0148 | 0,0053 | 98,00 % | 87,75 % | 95,97 % | 73,08 % |
| IQ4_XS | 4,79 GB | 0,0180 | 0,0056 | 96,00 % | 89,25 % | 96,05 % | 72,50 % |
| IQ3_M | 3,98 GB | 0,0379 | 0,0160 | 95,75 % | 82,00 % | 94,10 % | 63,03 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden fidelidad frente a los pesos originales de antdigital-ai, no calidad absoluta frente a otros modelos.

## Requisitos de hardware

- VRAM estimada según el archivo: Q8_0 8,64 GB de pesos (el autor indica que cabe en GPU de 12 GB con contexto de 32K); Q6_K 6,79 GB; Q5_K_M 5,96 GB; archivo de 5,18 GB; IQ4_XS 4,79 GB; IQ3_M 3,98 GB. A estos tamaños hay que sumar KV cache y buffers de ejecución.
- El ejemplo de la model card usa `-ngl 99 --no-op-offload --no-repack -fa off -ctk f32 -ctv f32`, es decir, descarga completa a GPU con KV cache en f32 y sin FlashAttention.
- Cabe en GPU de consumo: Q8_0 en tarjetas de 12 GB (por ejemplo, RTX 3060 de 12 GB o RTX 4070), IQ4_XS e IQ3_M en tarjetas de 6-8 GB.
- Ejecución en CPU documentada (`-ngl 0`), útil para las cuantizaciones más pequeñas.
- Despliegue: solo mediante el fork `lingdt` de llama.cpp de Xylolabs (principalmente `llama-server` y `llama-lingdt` sobre `llama-lingdt`); llama.cpp oficial no incluye los cabezales de decisión, por lo que vLLM, Ollama o TGI no están soportados según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos alternativos de decisión/extracción comparables en la información proporcionada. La comparación dentro de la familia es la siguiente:

| Variante | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LingDT-Decision-Fast-1.1-GGUF (Xylolabs) | 7.909.123.619 | no disponible (ejemplo con 1.024; Q8_0 admite 32K en 12 GB) | apache-2.0 | GGUF |
| LingDT-Decision-Fast-1.1-MLX-8bit (Xylolabs) | no disponible | no disponible | apache-2.0 (presumible, no confirmado) | MLX |
| LingDT-Decision-Fast-1.1-MLX-4bit (Xylolabs) | no disponible | no disponible | no disponible | MLX |
| LingDT-Decision-Fast-1.1-NVFP4 (Xylolabs) | no disponible | no disponible | no disponible | NVFP4 |
| LingDT-Decision-Fast-1.1 (antdigital-ai, BF16) | no disponible | no disponible | apache-2.0 según la cuantización; repositorios cerrados | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat ni de generación libre: su uso indebido como LLM generalista no está soportado.
- Los repositorios originales de version 1.1 de antdigital-ai están cerrados, lo que limita la trazabilidad y el mantenimiento upstream.
- Requiere un fork no oficial de llama.cpp; la actualización del binario depende de Xylolabs y no hay garantía de compatibilidad con versiones oficiales futuras.
- Solo inglés y chino; no se documenta soporte para castellano.
- La extracción de campos degrada notablemente con cuantizaciones bajas: el F1 de span exacto baja de 84,83 % en Q8_0 a 63,03 % en IQ3_M, y el acuerdo en tarea multi cae de 93,50 % a 82,00 %.
- Riesgo de alucinación no evaluado en la model card; al ser un modelo de selección, las salidas se restringen a las opciones o campos proporcionados, pero no se han publicado métricas de precisión absoluta.
- Restricciones de contexto: las peticiones superiores a 512 tokens exigen ajustar `-c`, `-b` y `-ub` simultáneamente.
- Licencia Apache 2.0 (permite uso comercial); hay que revisar el archivo NOTICE del repositorio para obligaciones de atribución.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
- Fork de llama.cpp: https://github.com/XylolabsInc/llama.cpp (rama `lingdt`)
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/lingdt-decision-fast-1.1-gguf/
- Detalles de benchmarks: BENCHMARKS.md en el propio repositorio de Hugging Face
- Licencia: LICENSE (Apache 2.0) y NOTICE en el repositorio de Hugging Face
