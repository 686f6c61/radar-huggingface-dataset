# Xylolabs/Qwen3-30B-A3B-NVFP4

## Resumen

Qwen3-30B-A3B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo Qwen3-30B-A3B de Alibaba Qwen, publicada por Xylolabs. Se trata de una cuantización de pesos de 4 bits con activaciones de 16 bits (W4A16) realizada con la herramienta NVIDIA ModelOpt, aplicada sobre la arquitectura MoE original del modelo base. El resultado es un checkpoint de 18,094 GB que conserva los 30.532 millones de parámetros totales del modelo original, pero reduce sustancialmente el espacio en disco y, presumiblemente, los requisitos de memoria para inferencia.

El modelo hereda la arquitectura Mixture-of-Experts de Qwen3-30B-A3B, con 48 capas de decodificador MoE, 192 capas de atención y 18.432 capas lineales de expertos. La cuantización se aplica con OBS/GPTQ sobre todas las capas lineales de expertos y atención, mientras que los 48 routers (`mlp.gate`), los embeddings, las normas y `lm_head` permanecen en BF16 para preservar la precisión del enrutamiento y la cabeza de salida.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de 30B con licencia Apache 2.0 en hardware con menos memoria, manteniendo una divergencia KL media de 0,024896 frente al original en BF16 y un top-1 medio del 94,31% según los datos del autor. No obstante, al ser una cuantización de un modelo de terceros, la información sobre entrenamiento, idiomas y benchmarks de capacidad proviene del modelo base, no de esta publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas de decodificador MoE |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B es MoE; el numero exacto de activos no figura en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits); routers, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,094 GB), cuantizado con modelopt |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-30B-A3B: un transformer con mezcla de expertos (MoE) que distribuye el cómputo entre expertos especializados por capa. El checkpoint cuantizado conserva 48 capas de decodificador MoE, 192 capas de atención y 18.432 capas lineales de expertos, y aplica cuantización OBS/GPTQ sobre todas ellas. Los 48 routers (`mlp.gate`) se mantienen en BF16, lo que evita degradar la selección de expertos, un punto crítico en modelos MoE. Los embeddings, las capas de normalización y `lm_head` también permanecen en BF16.

No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada, ya que la model card de esta publicación se centra exclusivamente en el proceso de cuantización. La innovación técnica destacable de esta ficha es el uso de NVFP4 con ModelOpt y la evaluación de divergencia KL frente a BF16 en WikiText-2, chat y texto retenido, con una comparación explícita contra una línea base `Q4_K_M` (0,83x de KL media).

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-30B-A3B.
- Razonamiento y matemáticas: capacidades propias del modelo base; no se detallan en la model card de la cuantización.
- Generación de código: no se detalla en la información disponible, pero es una capacidad esperable del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no figuran en la ficha.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en servidores con GPUs NVIDIA de memoria limitada: al ocupar 18,094 GB en disco y usar pesos de 4 bits, permite servir un MoE de 30B en configuraciones donde un checkpoint BF16 completo no cabría, manteniendo una divergencia KL media de 0,024896 frente al original.
- Evaluación de cuantizaciones NVFP4 en pipelines de investigación: el checkpoint incluye métricas de KL y top-1, lo que facilita comparar el impacto de W4A16 frente a BF16 en tareas de chat y texto general.
- Prototipado de asistentes conversacionales: el modelo conserva la cabeza de salida y los routers en BF16, lo que reduce el riesgo de degradación en la selección de expertos durante diálogos multi-turno.
- Fine-tuning o adaptación posterior sobre la versión cuantizada: al mantener routers, embeddings y normas en BF16, es posible experimentar con adaptadores sin tocar las capas cuantizadas.
- Servicio de generación de texto en entornos con requisitos de huella de memoria ajustados: útil cuando el objetivo es maximizar el número de instancias por GPU manteniendo la licencia Apache 2.0.
- Benchmarking de herramientas de cuantización (ModelOpt, GPTQ, OBS): el repositorio incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST`, lo que lo convierte en una referencia para reproducir experimentos de cuantización.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en NVIDIA H200 con PyTorch y `transformers` en W4A16 frente a BF16:

| Metrica | Xylolabs NVFP4 |
|---|---:|
| Tamano | 18,094 GB |
| WikiText-2 KL | 0,026927 |
| Chat KL | 0,024612 |
| Held-out KL | 0,023149 |
| Mean KL | 0,024896 |
| Mean top-1 | 94,31% |
| Answer check | 32/33 + 7/7 |

El autor indica además que la línea base `Q4_K_M` obtiene 0,83x de KL media en comparación. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 18,094 GB en disco, por lo que se necesita al menos esa cantidad de memoria más overhead de activaciones y caché KV.
- GPU recomendadas: el autor reporta mediciones en NVIDIA H200; el soporte de NVFP4 depende de las capacidades del hardware y del runtime (las GPU con soporte nativo de FP4 son las más adecuadas).
- ¿Cabe en GPU de consumo? No disponible; depende del soporte de NVFP4 en la GPU y del runtime utilizado.
- Opciones de despliegue: `transformers` con PyTorch (probado por el autor); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-NVFP4 | 30.532.122.624 | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B (base) | 30.532.122.624 | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Linea base `Q4_K_M` (mencionada por el autor) | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La comparación principal es contra el modelo base en BF16, del que esta versión es una cuantización; el autor reporta una KL media de 0,024896 y un top-1 medio del 94,31% frente a BF16. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización de 4 bits, existe una pérdida de precisión respecto al modelo base en BF16; el autor reporta una KL media de 0,024896, no nula.
- Los sesgos conocidos del modelo base no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la model card; es una limitación heredada del modelo base.
- Limitaciones de contexto e idioma: no disponibles; la ficha no especifica ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache 2.0, heredada del modelo base, permite uso comercial con las obligaciones de la licencia (incluir aviso y licencia).
- El soporte de NVFP4 depende del hardware y del runtime; no se garantiza compatibilidad con todas las GPU ni con todos los frameworks de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-NVFP4/blob/main/MANIFEST
- Repositorio de la herramienta de cuantización (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
