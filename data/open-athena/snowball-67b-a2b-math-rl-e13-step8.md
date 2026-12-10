# open-athena/Snowball-67B-A2B-Math-RL-E13-Step8

## Resumen

Snowball-67B-A2B-Math-RL-E13-Step8 es un checkpoint de investigación publicado por open-athena dentro de la campaña de experimentos Snowball, orientada al entrenamiento con aprendizaje por refuerzo (RL) de modelos de razonamiento matemático sobre la infraestructura Marin. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 67.078.876.160 parámetros totales y, según la nomenclatura A2B, aproximadamente 2.000 millones de parámetros activos por token, derivado de la familia Grug MoE empleada en Marin.

El artefacto corresponde exactamente al paso 8 del brazo de experimento E13 de un pipeline de RL con recompensas verificables (RLVR) sobre problemas de matemáticas, con un router congelado (frozen router bias). El autor advierte explícitamente de que repositorios de nombre similar de la serie `laion/rl-snowball-*` pueden contener exportaciones con router mutable que colapsan en inferencia, por lo que este checkpoint debe tratarse como un artefacto de investigación reproducible y no como un modelo de producción.

Su relevancia es doble: por un lado, documenta una fila concreta de resultados en benchmarks de matemáticas (AIME24, MATH-500, OlympiadBench) con trazabilidad completa hacia el artefacto de origen en S3 y el issue de experimento; por otro, sirve como referencia metodológica para quien investigue estabilidad de routers en MoE durante RL y quiera reproducir o auditar el entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Grug MoE sobre stack Marin; nomenclatura A2B (aproximadamente 2B parámetros activos) |
| Parametros totales | 67.078.876.160 |
| Parametros activos | aproximadamente 2.000 millones (según nomenclatura A2B; cifra exacta no disponible) |
| Longitud de contexto | no disponible (el identificador del run menciona `ctx1`, sin detalle de longitud) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, ver repositorio) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards; incluye `config.json` y tokenizer) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Grug MoE, desarrollada en el ecosistema Marin. Con 67.000 millones de parámetros totales y aproximadamente 2.000 millones activos por token, sigue el patrón de modelos dispersos que buscan un coste de inferencia cercano al de un modelo denso de 2B manteniendo la capacidad de uno de 67B. El checkpoint conserva el sesgo del router congelado, una decisión de diseño relevante porque evita el colapso de enrutamiento observado en exportaciones con router mutable de la misma campaña.

El entrenamiento corresponde a un pipeline de RL con recompensas verificables sobre problemas matemáticos (RLVR, variante DAPO según el identificador del run `rlvrmath-dapo`), ejecutado sobre SkyRL en la infraestructura Marin. El artefacto es el paso 8 del brazo E13, exportado desde `s3://marin-us-east-02a/marin/users/benjaminfeuer/skyrl/rl-snowball-e13-.../exports/global_step_8/policy/`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del RLVR matemático.

## Capacidades

- Generación de texto y razonamiento matemático: el modelo está entrenado específicamente con RL sobre problemas de matemáticas, lo que se refleja en sus resultados en AIME24, MATH-500 y OlympiadBench.
- Razonamiento multi-paso: el pipeline RLVR implica cadenas de razonamiento largas con verificación de la respuesta final.
- Resolución de problemas de competición: los benchmarks evaluados (AIME, OlympiadBench) corresponden a matemáticas de nivel olimpiada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se documentan idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible; el artefacto es un checkpoint de política para RL matemático, sin indicios de modalidades adicionales.

## Casos de uso

- Investigación en RL para razonamiento: el checkpoint permite reproducir y auditar el paso 8 del brazo E13, comparando la evolución del rendimiento matemático a lo largo del entrenamiento y validando la estabilidad del router congelado frente a exportaciones con router mutable.
- Evaluación de estabilidad de routers en MoE: sirve como referencia controlada para estudiar por qué las exportaciones con router mutable colapsan en inferencia y qué condiciones preservan la integridad del enrutamiento.
- Generación de soluciones matemáticas de nivel competición: adecuado para experimentos de generación de demostraciones en problemas tipo AIME u OlympiadBench, con la cautela de que los resultados reportados son de un único checkpoint evaluado.
- Baseline para comparativas de RLVR: al estar documentado con métricas held-out concretas (15,00 / 69,60 / 13,67), puede usarse como punto de comparación frente a otros brazos o pasos de la campaña Snowball.
- Estudio de metodología DAPO: el identificador del run indica variante DAPO; el checkpoint permite analizar el efecto de esta variante de optimización sobre el comportamiento del modelo.
- Auditoría de artefactos de investigación: útil para equipos que necesitan verificar la trazabilidad entre un resultado publicado, su checkpoint y el artefacto de origen en S3, incluyendo la preservación conjunta de `config.json`, tokenizer y shards.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor para este checkpoint (brazo E13, paso 8):

| Benchmark | Resultado |
|---|---|
| AIME24 | 15,00 |
| MATH-500 | 69,60 |
| OlympiadBench | 13,67 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni desgloses adicionales. Las advertencias de evaluación están recogidas en `MATH_EVALS.md` dentro del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia: con 67.078.876.160 parámetros, en bf16/fp16 se requieren aproximadamente 134 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a unos 67 GB y en 4 bits a unos 34 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: para bf16 se necesitan múltiples aceleradores de 80 GB (A100, H100, H200) o un nodo con suficiente memoria agregada; en cuantización de 4 bits podría caber en configuraciones de 2x RTX 4090 (48 GB) o una RTX 6000 Ada de 48 GB, con margen ajustado.
- Cabe en GPU de consumo: solo con cuantización agresiva y reparto entre varias GPU; en una única GPU de consumo no es viable en precisión completa.
- Opciones de despliegue: al ser un MoE con safetensors, los candidatos habituales son vLLM, TGI y SGLang para serving en GPU; llama.cpp y Ollama requerirían conversión a GGUF no documentada por el autor.
- Latencia y throughput estimados: no disponibles; al ser un checkpoint de investigación con router congelado, el autor no garantiza comportamiento estable fuera del entorno de evaluación original.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E13-Step8 | 67,08B | aproximadamente 2B | no disponible | other | Hugging Face (checkpoint de investigación) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con datos verificables de parámetros, contexto y rendimiento; no se inventan cifras.

## Limitaciones y advertencias

- Artefacto de investigación, no de producción: el autor indica explícitamente que la utilidad del modelo es limitada salvo que se preserve la integridad del router congelado o se repare el sesgo del router.
- Riesgo de sustitución: repositorios de nombre similar de la serie `laion/rl-snowball-*` pueden contener exportaciones con router mutable que colapsan en inferencia; no deben usarse como sustituto de este artefacto.
- Evaluación limitada: solo se evaluó este checkpoint de E13, por lo que no hay curva de aprendizaje ni comparación entre pasos dentro de la información disponible.
- Sesgos conocidos: no documentados; al entrenarse con RLVR sobre matemáticas, el dominio fuera de ese ámbito no está caracterizado.
- Riesgo de alucinación: no cuantificado; los benchmarks reportados son de respuesta verificable, no de fidelidad factual general.
- Limitaciones de contexto e idioma: no disponibles; el identificador del run menciona `ctx1` sin especificar longitud, y no se listan idiomas soportados.
- Restricciones de licencia: licencia "other" con términos personalizados; debe revisarse el repositorio antes de cualquier uso comercial.
- Integridad de artefactos: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`; una mezcla parcial puede invalidar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E13-Step8
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias (dataset): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Artefacto de origen: s3://marin-us-east-02a/marin/users/benjaminfeuer/skyrl/rl-snowball-e13-rno2a-rlvrmath-dapo-ctx1-20260821-100706-2e77f3/exports/global_step_8/policy/
