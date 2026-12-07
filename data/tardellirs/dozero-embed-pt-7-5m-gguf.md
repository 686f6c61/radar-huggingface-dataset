# tardellirs/DoZero-Embed-PT-7.5M-GGUF

## Resumen

DoZero-Embed-PT-7.5M-GGUF es la versión en formato GGUF del modelo de embeddings DoZero-Embed-PT-7.5M, desarrollado por el usuario tardellirs. Se trata de un modelo de embeddings de texto en portugués entrenado desde cero (de ahí el nombre "DoZero", que en portugués significa "desde cero"), diseñado específicamente para tareas de similitud semántica y recuperación de información en dicho idioma. Su reducido tamaño, en torno a 10,6 millones de parámetros, lo sitúa en la categoría de modelos ultraligeros, pensados para entornos con recursos limitados o para despliegues de alto rendimiento donde la latencia y el coste computacional son críticos.

Esta variante GGUF está empaquetada para su uso con llama.cpp, lo que permite su ejecución en CPU y en hardware modesto sin necesidad de GPU. El modelo produce embeddings de un solo vector mediante mean pooling sobre las representaciones del tokenizador, y según el autor alcanza una puntuación de 48,7 en MTEB-BR como vector único. Es importante señalar que la arquitectura "dozero" no está integrada en la versión oficial de llama.cpp, por lo que requiere una compilación parcheada del motor, lo que limita su uso directo en herramientas como Ollama o LM Studio.

El modelo se publica bajo licencia Apache-2.0, lo que facilita su adopción tanto en proyectos comerciales como de investigación. Su relevancia actual radica en la escasez de modelos de embeddings ligeros y especializados en portugués, un idioma con menor cobertura en el ecosistema de modelos abiertos en comparación con el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dozero (arquitectura propia no integrada en llama.cpp upstream) |
| Parametros totales | 10.600.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (según ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | F16, Q8_0 |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su nombre, "dozero", que corresponde a un diseño propio del autor y que no forma parte de la implementación oficial de llama.cpp. El modelo está entrenado desde cero, es decir, sin partir de un modelo preexistente, lo que implica un proceso de entrenamiento específico para portugués. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La variante GGUF implementa una vista de vector único mediante mean pooling, lo que significa que agrega las representaciones de todos los tokens en un único vector de embedding normalizado. El autor menciona que existe una vista multi-vector (MaxSim) disponible en el paquete `dozero` y en sentence-transformers, pero que no está incluida en estos archivos GGUF. La tokenización parcheada reproduce el tokenizador de Hugging Face en 1209 de 1212 textos reales, con diferencias debidas a la normalización de comillas (`` `` `` y `''` a `"`).

## Capacidades

- Generación de embeddings de texto para similitud semántica en portugués.
- Recuperación de información y búsqueda semántica mediante representaciones vectoriales.
- Extracción de características (feature-extraction) para pipelines de NLP.
- Soporte de agrupamiento (clustering) y deduplicación de textos.
- Funcionamiento en CPU mediante llama.cpp, sin requerir GPU.
- Compatibilidad con endpoints OpenAI a través de `llama-server` con la opción `--embeddings`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al ser un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en portugués: el modelo permite indexar documentos y consultas en portugués y recuperar los más relevantes mediante similitud de coseno, gracias a su capacidad de generar embeddings normalizados con mean pooling.
- Deduplicación de contenidos: en pipelines de ingesta de datos, se pueden calcular embeddings de documentos y detectar duplicados o near-duplicates comparando distancias vectoriales, con un coste computacional muy bajo dado el tamaño del modelo.
- Clasificación de textos por similitud: se pueden construir clasificadores zero-shot comparando el embedding de un texto con embeddings de prototipos de cada categoría, útil para moderación o etiquetado automático en portugués.
- Sistemas de recomendación de contenido: el modelo puede generar representaciones de artículos o productos en portugués para calcular similitud entre ítems y sugerir contenidos relacionados.
- Enriquecimiento de bases de datos vectoriales: al ser un modelo ultraligero, se puede utilizar para generar embeddings de grandes volúmenes de texto en portugués e integrarlos en bases de datos vectoriales como FAISS, Qdrant o Milvus sin necesidad de infraestructura GPU.
- Procesamiento por lotes en entornos con recursos limitados: su reducido tamaño (11,7 MB en Q8_0) y su capacidad de ejecutarse en CPU lo hacen adecuado para tareas de embedding en dispositivos de borde o servidores sin aceleradores hardware, con un rendimiento de aproximadamente 76 pasajes por segundo en 4 vCPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| MTEB-BR (vector único) | 48,7 | Según el autor, misma calidad que la vista original de vector único en PyTorch |
| Similitud de coseno con PyTorch (F16) | 0,999996 | Respecto a la implementación en PyTorch con mean pooling |
| Similitud de coseno con PyTorch (Q8_0) | 0,99986 | Respecto a la implementación en PyTorch con mean pooling |
| Throughput (4 vCPU AMD EPYC 7B12) | ~76 pasajes/s | 4 contextos monohilo, batch 1, ~130 tokens por pasaje |
| Throughput PyTorch v1.1 | 63 pasajes/s | Batches de 32 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; funciona en CPU. En caso de usar GPU, el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria.
- GPU recomendadas: no aplica; cualquier GPU consumer (GTX 1050, RTX 3060, etc.) podría ejecutarlo, pero no es necesario.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp con parche específico para la arquitectura dozero; `llama-embedding` para generación por lotes y `llama-server` para endpoint compatible con OpenAI. No es compatible con Ollama ni LM Studio en sus versiones estándar.
- Latencia y throughput estimados: aproximadamente 76 pasajes por segundo en 4 vCPU AMD EPYC 7B12 con 4 contextos monohilo y batch 1, para pasajes de ~130 tokens. La cuantización reduce el tamaño del archivo pero no acelera la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DoZero-Embed-PT-7.5M-GGUF | 10,6 M | 8192 | Apache-2.0 | GGUF | Requiere llama.cpp parcheado; solo portugués |
| DoZero-Embed-PT-7.5M (original) | 10,6 M | no disponible | Apache-2.0 | safetensors (presumiblemente) | Vista multi-vector disponible; requiere PyTorch |
| Otros modelos de embeddings para portugués | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (embeddings ligeros para portugués) en la documentación aportada.

## Limitaciones y advertencias

- Requiere una compilación parcheada de llama.cpp: la arquitectura dozero no está integrada en la versión oficial, por lo que las herramientas estándar como Ollama o LM Studio no pueden cargar estos archivos.
- Solo soporta portugués: no está entrenado para otros idiomas, por lo que su uso en inglés u otras lenguas producirá resultados de baja calidad.
- Calidad limitada: la puntuación de 48,7 en MTEB-BR es modesta en comparación con modelos de embeddings más grandes; es adecuado para tareas donde la eficiencia prima sobre la precisión máxima.
- Vista de vector único: los archivos GGUF solo incluyen la vista de mean pooling; para la vista multi-vector (MaxSim), que ofrece mejor calidad de búsqueda, es necesario usar el paquete `dozero` o sentence-transformers.
- Tokenizador con diferencias menores: la normalización de comillas puede provocar discrepancias en 3 de 1212 textos reales, lo que puede afectar a la paridad exacta con la implementación en PyTorch.
- La cuantización no acelera la inferencia: Q8_0 reduce el tamaño pero no mejora el rendimiento, por lo que no hay ventaja de velocidad frente a F16.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los vectores generados pueden no capturar matices semánticos complejos debido a su reducido tamaño.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero se recomienda verificar la procedencia de los datos de entrenamiento, no detallada en la información disponible.

## Enlaces

- [Hugging Face: tardellirs/DoZero-Embed-PT-7.5M-GGUF](https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M-GGUF)
- [Modelo base: tardellirs/DoZero-Embed-PT-7.5M](https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M)
- [Repositorio GitHub con el parche para llama.cpp](https://github.com/tardellirs/dozero-embed/tree/main/gguf)
- [Repositorio GitHub del paquete dozero-embed](https://github.com/tardellirs/dozero-embed)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
