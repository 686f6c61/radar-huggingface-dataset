# piskle/Qwen4-35B-A3B-PLE-GGUF

## Resumen

Qwen4-35B-A3B-PLE-GGUF es una colección de cuantizaciones GGUF de la tabla de embeddings por capa (per-layer embeddings, PLE) del modelo Qwen4-35B-A3B de Alibaba. El modelo base incorpora una tabla de embeddings de aproximadamente 20.000 millones de parámetros que aporta capacidad de retención de calidad sin disparar el coste computacional, pero cuya estructura interna es especialmente sensible a la cuantización. Por eso el autor, piskle, publica cuantizaciones específicas de esa tabla en lugar de las cuantizaciones globales habituales (I-quants o K-quants), que degradan el modelo.

El repositorio no redistribuye el modelo completo: contiene las variantes cuantizadas de la tabla PLE, desde Q1_0 (1,125 BPW, 2,88 GB) hasta BF16 (16 BPW, 41,0 GB), pensadas para combinarse con los pesos del modelo base. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

Es relevante para quienes despliegan Qwen4-35B-A3B en entornos con VRAM o RAM limitada y necesitan elegir una cuantización de la tabla PLE que equilibre tamaño y calidad, algo que las cuantizaciones estándar no resuelven correctamente en este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tabla de embeddings por capa (PLE); detalles completos de la arquitectura del modelo base no disponibles |
| Parametros totales | 20.480.458.752 (dato real de safetensors del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q1_0, Q2_0, MXFP4, Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, BF16 (aplicados a la tabla PLE) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones de la tabla PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de Alibaba que incluye una tabla de embeddings por capa de unos 20.000 millones de parámetros. Esta tabla ayuda al modelo a mantener calidad sin incrementar proporcionalmente el cómputo, pero su estructura la hace especialmente estricta frente a la cuantización, motivo por el que no se publican I-quants ni K-quants del modelo completo en Hugging Face.

Este repositorio no entrena ni modifica el modelo: genera cuantizaciones específicas de esa tabla PLE en formato GGUF, con distintos niveles de bits por peso (BPW). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones técnicas adicionales del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B (capacidades detalladas del modelo base no disponibles en la información proporcionada).
- Soporte multilingüe limitado a inglés y chino según los metadatos del repositorio.
- Cuantización selectiva de la tabla PLE para ajustar el modelo a distintos presupuestos de memoria.
- No se dispone de información sobre tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con 24 GB de VRAM o menos: usar la cuantización Q4_0 (11,5 GB) de la tabla PLE junto con los pesos del modelo base para ajustar el conjunto al presupuesto de memoria, manteniendo una calidad indistinguible de MXFP4 según el autor.
- Servidores con 48 GB de VRAM o RAM: emplear Q5_1 (15,4 GB), recomendada explícitamente por el autor para este rango de memoria, equilibrando velocidad y calidad.
- Flujos que exigen máxima fidelidad: usar Q8_0 (21,8 GB) o BF16 (41,0 GB) cuando el pipeline requiera calidad prácticamente sin pérdida y haya memoria suficiente.
- Experimentación con presupuestos muy reducidos: Q1_0 (2,88 GB) o Q2_0 (5,76 GB) permiten probar el modelo en hardware limitado, aunque el autor no las recomienda para uso real.
- Inferencia local con llama.cpp u Ollama: al estar en formato GGUF, las cuantizaciones se integran en los runners habituales de CPU/GPU híbrida.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir el impacto de cada nivel de BPW en la calidad del modelo base, útil para investigar la sensibilidad de las tablas PLE a la cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para la tabla PLE según cuantización: Q1_0 2,88 GB; Q2_0 5,76 GB; MXFP4 10,9 GB; Q4_0 11,5 GB; Q4_1 12,8 GB; Q5_0 14,1 GB; Q5_1 15,4 GB; Q8_0 21,8 GB; BF16 41,0 GB. A esto hay que sumar los pesos restantes del modelo base.
- El autor recomienda Q4_0 para sistemas con 24 GB o menos de VRAM/RAM y Q5_1 para sistemas con 48 GB o menos.
- GPU recomendadas: no disponibles en la información proporcionada; la viabilidad depende del tamaño total del modelo base más la tabla PLE cuantizada.
- Cabe en GPU de consumo solo si la suma de pesos del modelo base y la tabla PLE cuantizada entra en la VRAM disponible; el autor no especifica modelos concretos de GPU.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PLE-GGUF (este) | 20.480.458.752 (tabla PLE cuantizada) | no disponible | apache-2.0 | GGUF | Cuantizaciones específicas de la tabla PLE |
| Qwen/Qwen4-35B-A3B (base) | 20.480.458.752 | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del modelo base | no disponible | no disponible | apache-2.0 | GGUF | El autor indica que las cuantizaciones globales (I/K-quants) no se publican por la sensibilidad de la tabla PLE |

## Limitaciones y advertencias

- El repositorio contiene únicamente la tabla PLE cuantizada, no el modelo completo; es necesario combinar con los pesos del modelo base.
- Las cuantizaciones Q1_0 y Q2_0 no las recomienda el propio autor por la pérdida de calidad.
- La tabla PLE es especialmente sensible a la cuantización; cuantizaciones globales estándar pueden degradar el modelo de forma notable.
- Idiomas limitados a inglés y chino según los metadatos; no hay soporte declarado de castellano.
- No se dispone de información sobre sesgos, riesgo de alucinación ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del resultado de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/piskle/Qwen4-35B-A3B-PLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
