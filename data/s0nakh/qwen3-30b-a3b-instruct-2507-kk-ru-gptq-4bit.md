# s0nakh/Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4bit

## Resumen

Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4bit es una cuantización de precisión mixta del modelo Qwen3-30B-A3B-Instruct-2507, publicada por el usuario s0nakh (DataRigLab) bajo el proyecto LinguaSqueeze. El objetivo no es solo reducir el tamaño para que quepa en hardware modesto, sino hacerlo de forma consciente del idioma: cada experto de la arquitectura Mixture-of-Experts se calibra únicamente con los tokens en kazajo y ruso que el router le asigna. El resultado comprime los 61,1 GB del original en 16 bits hasta 17,39 GB (factor 3,5×), manteniendo el modelo base intacto en arquitectura y número de parámetros (31.438.092.288 totales, con aproximadamente 3.000 millones activos por token).

El modelo hereda las capacidades del Qwen3-30B-A3B-Instruct-2507 original: generación de texto, razonamiento, código y soporte multilingüe, con especial atención a kazajo, ruso e inglés. La relevancia actual reside en que demuestra que es posible adaptar la compresión de un MoE a idiomas de bajos recursos sin degradar apenas la perplejidad, y que el archivo resultante cabe en una única GPU de 24 GB, algo imposible con los pesos originales.

Se distribuye como un artefacto de investigación ("research preview"), no como un modelo listo para producción: el único runtime medido por el autor es lento y no se han probado ejecuciones en una sola tarjeta. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (qwen3_moe) |
| Parámetros totales | 31.438.092.288 |
| Parámetros activos | Aproximadamente 3.000 millones (MoE, A3B) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-30B-A3B-Instruct-2507) |
| Tipos de cuantización | GPTQ 4 bits (group size 128) en expertos; 8 bits en capas de atención; embeddings y norms en 16 bits |
| Idiomas soportados | Kazajo (kk), ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers, GPTQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con 30.500 millones de parámetros totales y unos 3.000 millones activos por token. La cuantización aplicada por LinguaSqueeze no reentrena el modelo: cuantiza cada experto a 4 bits con GPTQ (group size 128), pero calibra cada experto exclusivamente con los tokens en kazajo y ruso que el router le envía durante la inferencia de calibración (64 + 64 artículos de Wikipedia por idioma). Las capas de atención se mantienen en 8 bits, y los embeddings y las capas de normalización permanecen en 16 bits. Esta estrategia de calibración por experto y por idioma es la innovación central: en lugar de calibrar con datos genéricos, se preserva la precisión en las rutas que el router activa para esos idiomas.

El pipeline se distribuye como herramienta de línea de comandos (`pip install linguasqueeze`), con subcomandos `compress` y `evaluate`, y el autor lo describe como un cuantizador consciente del idioma para modelos MoE. No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen3-30B-A3B-Instruct-2507 y no se reproducen aquí.

## Capacidades

- Generación de texto conversacional en kazajo, ruso e inglés, incluyendo preguntas y respuestas, resúmenes y redacción.
- Razonamiento y matemáticas heredados del modelo base Qwen3-30B-A3B-Instruct-2507.
- Generación de código y soporte de tool calling / function calling, según las capacidades del modelo base (no verificadas de forma independiente en esta cuantización).
- Capacidades multilingües limitadas a los tres idiomas declarados; el rendimiento en otros idiomas puede degradarse respecto al original.
- Modo de razonamiento del modelo base (etiquetas think), aunque la model card de esta cuantización no documenta pruebas específicas de dicho modo.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en kazajo y ruso: el modelo puede gestionar conversaciones multi-turno en estos idiomas en servidores con GPU de 24 GB, donde el original de 61 GB no cabe, manteniendo una perplejidad solo un 1,2–1,4 % superior a la del modelo en 16 bits.
- Resumen y redacción de documentos en kazajo: adecuado para equipos que trabajan con corpus en este idioma y necesitan un modelo desplegable en infraestructura modesta, con una precisión en KazMMLU de 61,0 % frente al 62,1 % del original.
- Traducción inglés → kazajo: la model card reporta una mejora de +5,5 puntos de chrF frente a una cuantización del mismo tamaño calibrada para inglés en 136 frases de FLORES-200, lo que lo hace útil para pipelines de traducción de bajo recursos.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar técnicas de cuantización consciente del idioma, ya que el autor publica los archivos y las puntuaciones por pregunta.
- Baseline para nuevos cuantizadores en kazajo y ruso: cualquier propuesta de compresión para lenguas de bajos recursos puede medirse contra este archivo con las mismas métricas (perplejidad en Belebele, KazMMLU).
- Despliegue en entornos con dos GPU T4 de 15 GB: el autor lo ejecutó en esa configuración, por lo que es viable en infraestructura de gama media para prototipos y pruebas internas.
- Evaluación comparativa de runtimes: permite comparar el rendimiento de GPTQ en PyTorch frente a GGUF en llama.cpp, ya que el autor advierte que parte de la degradación de los GGUF proviene del runtime y no de la cuantización.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y se midieron sobre el archivo escrito, no sobre una simulación. La perplejidad se evalúa en pasajes paralelos de Belebele (150 por idioma).

| Métrica | Original (16 bits) | Este modelo |
|---|---|---|
| Tamaño en disco | 61,1 GB | 17,39 GB (3,5×) |
| Cambio de perplejidad, kazajo / ruso / inglés | — | +1,2 % / +1,4 % / +2,3 % |
| KazMMLU completo (22.889 preguntas), kazajo / ruso (accuracy) | 62,1 % / 70,9 % | 61,0 % / 70,5 % |
| Belebele, kazajo / ruso / inglés (accuracy) | 77,3 % / 92,7 % / 92,7 % | 76,0 % / 92,7 % / 94,0 % |

Comparación con archivos GGUF populares del mismo modelo, evaluados en llama.cpp, con cambio de perplejidad relativo al 16 bits:

| Archivo | Tamaño | Kazajo | Ruso | Inglés |
|---|---|---|---|---|
| Q4_K_M | 18,56 GB | +2,2 % | +2,2 % | +2,1 % |
| UD-Q4_K_XL | 17,69 GB | +2,3 % | +2,3 % | +1,9 % |
| Este modelo | 17,39 GB | +1,2 % | +1,4 % | +2,3 % |

El autor advierte que los GGUF se puntuaron en llama.cpp y este modelo en PyTorch, y que el control de 6 bits (Q6_K) ya añade +0,6–0,8 % en llama.cpp, por lo que parte de la diferencia es atribuible al runtime. En inglés este modelo no supera a los GGUF populares.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 17,39 GB, por lo que cabe en una GPU de 24 GB; se necesita memoria adicional para el contexto y las activaciones.
- GPU recomendadas: el autor lo ejecutó en dos GPU T4 de 15 GB; no se han probado ejecuciones en una sola tarjeta. Una RTX 4090 (24 GB) o A100/H100 son opciones teóricas, pero no verificadas por el autor.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) según el tamaño de los pesos, aunque no hay pruebas publicadas.
- Opciones de despliegue: transformers con GPTQ (runtime medido por el autor); no se documentan pruebas con vLLM, llama.cpp, Ollama ni TGI para este archivo GPTQ.
- Latencia y throughput: no disponibles; el autor califica el único runtime medido como lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3-30B-A3B kk-ru GPTQ 4-bit) | 31,4 B totales / ~3 B activos | No disponible | Apache-2.0 | Hugging Face, 108 descargas | Cuantización consciente del idioma, 17,39 GB |
| Qwen3-30B-A3B-Instruct-2507 (original 16 bits) | 31,4 B totales / ~3 B activos | No disponible | Apache-2.0 | Hugging Face (oficial) | 61,1 GB, requiere GPU de servidor |
| GGUF Q4_K_M del mismo modelo | 31,4 B totales / ~3 B activos | No disponible | Apache-2.0 | Hugging Face (terceros) | 18,56 GB, perplejidad +2,2 % en kazajo |
| GGUF UD-Q4_K_XL del mismo modelo | 31,4 B totales / ~3 B activos | No disponible | Apache-2.0 | Hugging Face (terceros) | 17,69 GB, perplejidad +2,3 % en kazajo |

## Limitaciones y advertencias

- Estado de "research preview": el autor indica explícitamente que no está listo para producción y que el único runtime medido es lento.
- Solo se ha probado en dos GPU T4 de 15 GB; las ejecuciones en una sola tarjeta no están verificadas.
- La calibración está sesgada a kazajo y ruso: en inglés la perplejidad empeora (+2,3 %) frente a los GGUF populares (+1,9–2,1 %).
- El rendimiento en idiomas distintos de kk, ru y en no está documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente al modelo base Qwen3-30B-A3B-Instruct-2507; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Sesgos conocidos del modelo base no documentados en esta model card.
- La licencia Apache-2.0 permite uso comercial, pero el autor no garantiza la calidad del artefacto para producción.
- No se documentan pruebas de tool calling, agentes ni modo de razonamiento en esta cuantización concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s0nakh/Qwen3-30B-A3B-Instruct-2507-kk-ru-GPTQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio LinguaSqueeze: https://github.com/s0nakh/linguasqueeze
- Organización DataRigLab: https://datariglab.kz
- Artículo técnico de GPTQ: https://arxiv.org/abs/2210.17323
- Artículo técnico de Qwen3 (referencia en tags): https://arxiv.org/abs/2505.09388
- Referencia en tags: https://arxiv.org/abs/2308.16884
- Referencia en tags: https://arxiv.org/abs/2601.18306
- Referencia en tags: https://arxiv.org/abs/2611.07654
