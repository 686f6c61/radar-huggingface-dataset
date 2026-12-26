# ThakiCloud/SKILLRET-Edge-109M-int3

## Resumen

SKILLRET-Edge-109M-int3 es un modelo bi-encoder de 109,5 millones de parámetros especializado en recuperación de habilidades (*skill retrieval*) para agentes. Lo desarrolla ThakiCloud y está destilado del modelo profesor `ThakiCloud/SKILLRET-Embedding-0.6B`, con el objetivo de seleccionar la habilidad adecuada de un catálogo ante una petición en lenguaje natural. Su orientación es *on-device*: está pensado para ejecutarse en CPU junto al agente, sin depender de GPU.

La variante publicada en este repositorio aplica cuantización de baja precisión (int3 con agrupación g16) y sustituye el artefacto fp16 original por pesos empaquetados (`model-int3-g16.bin`) más un cargador personalizado. Esto reduce la descarga por defecto de 219,7 MB a 69,4 MB y el uso de memoria a 68,5 MB con el cargador empaquetado, manteniendo calidad de recuperación prácticamente idéntica: 78,04 NDCG@10 frente a 79,18 del modelo fp16 de 109M y 78,48 del profesor de 0,6B, medidos sobre el split de test público de `ThakiCloud/SKILLRET` (4.392 consultas / 6.006 habilidades).

Su relevancia actual radica en que permite recuperación semántica de habilidades en entornos con recursos limitados (CPU, dispositivos edge) con una huella inferior a 70 MB, algo relevante para agentes que deben elegir herramientas de forma dinámica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT bi-encoder (sentence-transformers), con modulo custom `skillret_lowbit.py` |
| Parametros totales | 109,5 millones (recuento sin verificar por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens evaluados (el `tokenizer_config.json` anuncia 512; se recomienda `truncation=True, max_length=256`) |
| Tipos de cuantizacion | int3 con agrupacion g16 (5,01 bits por peso contados sobre los ficheros) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model-int3-g16.bin` (empaquetado) + `model-side-fp16.safetensors` (257 kB); requiere `trust_remote_code=True` |

Otros datos del repositorio: tamano del repo 0,3 GB, 55 descargas, 0 likes, pipeline `feature-extraction`, creado el 2026-09-11 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT de 109,5 millones de parámetros, encapsulado bajo la librería `sentence-transformers` con un módulo de carga personalizado (`skillret_lowbit.py`) que ejecuta los pesos empaquetados en int3 directamente. La destilación procede de `ThakiCloud/SKILLRET-Embedding-0.6B`, un modelo profesor de 0,6B. La cuantización aplicada es int3 con agrupación de 16 elementos (g16), lo que da lugar a 5,01 bits por peso contados sobre los ficheros.

Los datos de entrenamiento provienen del dataset `ThakiCloud/SKILLRET`, evaluado en su revisión `a050ad2` con 4.392 consultas y 6.006 habilidades en el split de test. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona experimentos pasados no reverificados bajo el contrato de evaluación actual (destilación desde profesor de 8B y *hard-negative mining*). Sí se documenta un contrato de inferencia relevante: las consultas deben codificarse sin prefijo de instrucción, a diferencia del profesor, que requiere su *instruction prompt*.

## Capacidades

- Generación de embeddings para recuperación (*feature-extraction*): convierte consultas en lenguaje natural y descripciones de habilidades en vectores comparables por similitud coseno.
- Recuperación de habilidades para agentes: selecciona la habilidad adecuada de un catálogo cerrado dado un enunciado de tarea.
- Ejecución en CPU y dispositivos edge: pensado para correr junto al agente con ~68,5 MB de pesos en memoria.
- Compatibilidad con el SDK de `sentence-transformers` (requiere `trust_remote_code=True`).
- Compatible con *endpoints* de Text Embeddings Inference.
- Monoidioma: solo inglés.
- No soporta *tool calling*, visión, audio ni agentes multi-paso por sí mismo (es un componente de recuperación, no un modelo generativo).
- Sin modo *thinking* ni etiquetas think.

## Casos de uso

- **Enrutado de habilidades en agentes locales**: el agente recibe una consulta en lenguaje natural, el modelo genera el embedding y devuelve las top-k habilidades de un catálogo fijo. La ventaja principal es ejecutarse en CPU con ~68,5 MB de memoria, sin requisitos de GPU.
- **Sistemas de recomendación de herramientas en dispositivos edge**: dispositivos con poca VRAM o solo CPU pueden resolver internamente la selección de herramienta sin enviar consultas a servicios externos.
- **Búsqueda semántica de documentación de habilidades / plugins**: indexar la documentación de cada habilidad y usar el bi-encoder para recuperar las más relevantes ante una petición del usuario.
- **Pipelines de agentes con presupuesto de memoria estricto**: en donde un modelo de 0,6B (1191,6 MB) es inviable, la variante int3 ocupa 68,4 MB en disco con una pérdida medida de 1,14 puntos NDCG@10 frente al 109M fp16.
- **Servicios de Text Embeddings Inference**: al declarar `endpoints_compatible`, puede exponerse como servicio de embeddings para recuperación en producción sin adaptaciones específicas.
- **Evaluación comparativa de recuperación de habilidades**: como referencia pública en el split `ThakiCloud/SKILLRET` (4.392 consultas / 6.006 habilidades) para experimentar con contratos de consulta y cuantizaciones.

## Benchmarks y rendimiento

Resultados de NDCG@10 sobre el split de test de `ThakiCloud/SKILLRET` (revisión `a050ad2`, 4.392 consultas / 6.006 habilidades):

| Variante | Tamano en disco | NDCG@10 | Relacion con profesor |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (profesor) | 1191,6 MB | 78,48 | — |
| fp16 (109M) | 219,0 MB | 79,18 ± 0,42 | 100,9% |
| int8 / g16 | 136,9 MB | 79,18 ± 0,42 | 100,9% |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 | 100,9% |
| **int3 / g16 (este modelo)** | **68,4 MB** | **78,04 ± 0,44** | **99,4%** |

Notas de la model card: la variante int3 queda 1,14 puntos por debajo del 109M fp16. No se realizó una prueba pareada frente al profesor ni frente a las cuantizaciones int8/int4, por lo que las diferencias no deben interpretarse como significativas. En la revisión `fp16-compat` el modelo int3 y el fp16 obtuvieron 78,05 NDCG@10, con embeddings con coseno ≥ 0,999999. La versión `fp16-compat` mantiene el layout anterior (descarga de 219,7 MB).

## Requisitos de hardware

- Memoria en inferencia: 68,5 MB de pesos en memoria con el cargador empaquetado int3; el `fp16-compat` requería 437,9 MB en fp32.
- Descarga por defecto: 69,4 MB totales medidos (`model-int3-g16.bin` 68,4 MB + `model-side-fp16.safetensors` 257 kB).
- Cabe en CPU, en dispositivos de bajo consumo y en cualquier GPU consumer; no se especifica VRAM mínima formal.
- GPU recomendadas: no disponible en la información proporcionada; el diseño está orientado explícitamente a CPU.
- Despliegue: `sentence-transformers` con `trust_remote_code=True`; endpoints compatibles con Text Embeddings Inference; `llama.cpp`/Ollama no aplican (no es un modelo GGUF).
- Latencia y throughput: no se publican cifras en la información disponible; la model card menciona que la latencia del profesor se reporta por separado con sus condiciones propias.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | NDCG@10 (SkillRet) | Licencia |
|---|---|---|---|---|
| SKILLRET-Edge-109M-int3 (este) | 109,5M | 68,4 MB | 78,04 ± 0,44 | Apache-2.0 |
| SKILLRET-Edge-109M (fp16) | 109,5M | 219,0 MB | 79,18 ± 0,42 | Apache-2.0 |
| SKILLRET-Embedding-0.6B (profesor) | 0,6B | 1191,6 MB | 78,48 | no disponible |
| Alternativas genéricas de embeddings (p. ej. sentence-transformers BERT-base) | ~110M | variable | no disponible en esta información | variable |

No se dispone de comparación con modelos de recuperación de habilidades alternativos en la información proporcionada.

## Limitaciones y advertencias

- **Breaking change de formato**: el repositorio raíz ya no contiene `model.safetensors` en fp16. `SentenceTransformer(...)` sin `trust_remote_code=True` falla con `ModuleNotFoundError`; `transformers.AutoModel.from_pretrained` falla con `OSError`. Para reproducir el comportamiento anterior hay que fijar `revision="fp16-compat"`.
- **Contrato de consulta**: las consultas deben codificarse sin prefijo (a diferencia del profesor, que usa *instruction prompt*); mezclar contratos altera los resultados.
- **Longitud de contexto efectiva**: 256 tokens evaluados; aunque `tokenizer_config.json` declare 512, no truncar a 256 cambia los embeddings.
- **Idioma**: solo inglés; no hay soporte multilingüe documentado.
- **Riesgo de alucinación**: no aplica como tal al ser un bi-encoder, pero puede recuperar habilidades irrelevantes si la consulta cae fuera de la distribución de entrenamiento del dataset.
- **Diferencia frente a fp16**: 1,14 puntos NDCG@10 por debajo (78,04 frente a 79,18), sin prueba pareada realizada.
- **Cuantización int3**: pérdida adicional frente a int4 (79,21) e int8 (79,18); recomendable validar en el dominio concreto antes de sustituir fp16 en producción.
- **Licencia**: Apache-2.0 permite uso comercial con las condiciones del estándar; no se documentan restricciones específicas adicionales.
- **Estado de las métricas**: la model card incluye una corrección de septiembre de 2026 sobre una puntuación previa de 80,82 del profesor; las cifras antiguas no son comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M-int3
- Modelo base (109M): https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog de ingeniería (EN): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (KO): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- arXiv 2605.05726: https://arxiv.org/abs/2605.05726
- arXiv 2609.16391: https://arxiv.org/abs/2609.16391
