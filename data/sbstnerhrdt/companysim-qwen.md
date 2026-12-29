# SbstnErhrdt/CompanySim-Qwen

## Resumen

CompanySim-Qwen es un adaptador LoRA de código abierto (licencia Apache-2.0) que convierte el modelo de embeddings `Qwen/Qwen3-Embedding-8B` en un recuperador especializado en empresas comparables. Lo desarrolla SbstnErhrdt como parte del trabajo "CompanySim: Beyond Industry Taxonomies with Open Embeddings for Comparable-Company Retrieval" (Erhardt, 2026), y su objetivo es sustituir la clasificación por taxonomías industriales (SIC, NAICS) a la hora de identificar empresas pares.

El adaptador se entrena con LoRA en BF16 (r=16, alpha=32, 15,3M de parámetros entrenables sobre las proyecciones `q/k/v/o_proj`) a partir de 82.137 grupos de consultas de entrenamiento procedentes de seis señales de supervisión pública. Incorpora Matryoshka Representation Learning, de modo que los embeddings pueden truncarse a 512, 1.024 o 4.096 dimensiones sin perder la estructura de similitud, lo que permite ajustar coste de almacenamiento y búsqueda.

Su relevancia actual es doble: por un lado, demuestra que un adaptador de solo 15,3M de parámetros puede mejorar de forma notable a modelos propietarios de embeddings en tareas financieras concretas; por otro, al publicarse bajo Apache-2.0 con el repositorio de código y los manifiestos de evaluación, permite reproducir y auditar un pipeline completo de recuperación de comparables sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32) sobre transformer Qwen3-Embedding-8B; pooling por último token y decodificación asimétrica con prefijo de instrucción |
| Parametros totales | 15,3M entrenables en el adaptador; el modelo base subyacente es Qwen3-Embedding-8B (tamaño completo no indicado en la información disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens según el código de ejemplo (`max_length=1024`) |
| Tipos de cuantizacion | No disponible (el autor usa BF16 en el adaptador y FP32 en el pooling; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | Apache-2.0 (coherente con Qwen/Qwen3-Embedding-8B) |
| Formato de pesos | safetensors (librería `peft`, tamaño del repo 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT/LoRA acoplado a `Qwen/Qwen3-Embedding-8B`. El adaptador se añade únicamente a las proyecciones `q/k/v/o_proj` de la atención, con rango 16 y alpha 32, lo que da 15,3M de parámetros entrenables frente a los miles de millones del modelo base. El pipeline de inferencia documentado emplea padding a izquierda, prefijo de instrucción asimétrico para la consulta ("Instruct: Given a company business description, retrieve direct competitors and comparable peer companies."), pooling del último token en FP32, truncado Matryoshka y normalización L2.

El entrenamiento se realizó sobre 82.137 grupos de consultas que combinan seis señales de supervisión públicas. El modelo integra Matryoshka Representation Learning para ofrecer tres dimensiones de embedding utilizables (512d, 1.024d y 4.096d), lo que permite truncar el vector final preservando la similitud coseno. No se detalla en la información disponible si hubo RLHF, DPO, composición exacta del dataset ni número total de tokens vistos.

## Capacidades

- Generación de embeddings de similitud semántica y extracción de características (pipeline `feature-extraction` y `sentence-similarity`).
- Recuperación de empresas comparables a partir de descripciones de negocio, sin depender de códigos de sector.
- Embeddings truncables vía Matryoshka en tres dimensiones (512, 1.024 y 4.096), pensados para ajustar coste y latencia.
- Evaluación sobre tareas financieras específicas: compensación ejecutiva, comovimientos de retornos FF5, valoración EV/Sales, opiniones de equidad en fusiones y adquisiciones y homogeneidad de márgenes operativos e I+D.
- Soporte multilingüe limitado al inglés y al alemán.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento ni visión.

## Casos de uso

- Identificación de comparables bursátiles: dada la descripción de negocio de una empresa, el modelo devuelve un ranking por similitud coseno que puede alimentar análisis de valoración relativa o primas de transacción. Su NDCG@10 en pares de compensación SEC retenidos es 32,8 frente a 21,5 del modelo base, lo que justifica su uso en esta tarea concreta.
- Benchmarking de compensación ejecutiva: se usa para construir grupos de pares que se emplean en informes de incentivos comparativos dentro de secuencias de retención SEC; el modelo supera al base en NDCG@10 tanto en el conjunto retenido (32,8 frente a 21,5) como en pares cruzados por SIC (19,1 frente a 13,2).
- Valoración por múltiplos EV/Sales: la salida de embeddings permite seleccionar comparables para modelos de valoración out-of-sample, donde reporta un R²_OOS del 53,5 % frente al 40,3 % del base.
- Opiniones de equidad en fusiones y adquisiciones: el modelo se puede desplegar en un pipeline de búsqueda para validar la identificación de compañías similares que respalda una opinión de equidad; en el conjunto retenido alcanza NDCG@10 de 30,4 (frente a 23,6 del base) y en el subconjunto no-SPAC auditado 35,6.
- Detección de homogeneidad operativa en peers: mediante la similitud entre descripciones de negocio y métricas de márgenes y de I+D, se agrupan compañías para análisis de reparto de riesgo y análisis de cohortes; el modelo reporta Pearson r² de 48,0 % en margen operativo y 76,3 % en I+D.
- Estudio de sectores y clasificación alternativa: en clasificación sectorial DBAG e INDUS con cobertura del 100 %, obtiene P@5 de 71,8 y puntuación de 3,35 en un juicio ciego de 4 criterios, útil para analistas que quieran validar si las taxonomías tradicionales siguen agrupando compañías correctamente.
- Selección de candidatos en cribado de salidas a bolsa: en IPOs estadounidenses iniciales de 2021-2025 evaluadas (N=108) alcanza 26,6 de NDCG@10 en el conjunto limpio de 59 frente a 18,2 del modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card con pipeline determinista y embeddings a 1.024 dimensiones:

| Tarea | OpenAI-3-L | Base-Q | ETNIC-3 | CompanySim-Qwen |
|---|---:|---:|---:|---:|
| Pares de compensación SEC retenidos (NDCG@10, N=356) | 18,6 | 21,5 | --- | 32,8 |
| Pares cruzados por SIC de compensación (NDCG@10, N=335) | 10,5 | 13,2 | --- | 19,1 |
| Comovimiento de retornos FF5 24m / 60m (%, N=293) | 15,9 / 15,5 | 17,1 / 16,8 | 16,8 / 16,7 | 19,1 / 18,8 |
| Valoración EV/Sales retenida (R²_OOS %, N=227) | 39,7 | 40,3 | 42,7 | 53,5 |
| Opiniones de equidad en M&A retenidas (N=120 / aud. no-SPAC 96) | 19,0 / 22,2 | 23,6 / 27,0 | 21,2 / 24,2 | 30,4 / 35,6 |
| Opiniones de equidad de buyouts PE (NDCG@10, N=23) | --- | 31,0 | 27,0 | 38,9 |
| Homogeneidad de margen operativo / I+D (Pearson r² %) | 25,6 / 41,9 | 23,1 / 43,3 | 16,8 / 46,3 | 48,0 / 76,3 |
| IPOs inaugurales EE. UU. 2021-2025 verificadas (N=108; PE limpio 59) | 15,6 / 14,5 | 18,2 / 17,4 | 0 % cobertura | 26,6 / 25,6 |
| Sector mapeado DBAG e INDUS P@5 (N=73) / juicio ciego 4 criterios (N=77) | 66,0 / 3,20 | 69,0 / --- | 0 % cobertura | 71,8 / 3,35 |

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-Embedding-8B en memoria; las estimaciones de VRAM dependen del modelo base, no del adaptador.
- En BF16, un modelo de ~8.000M de parámetros requiere aproximadamente 16 GB de pesos más memoria de activaciones y KV; cabe en GPUs de 24 GB como RTX 4090 o A5000 solo con secuencias y batch pequeños, y en A100/H100 de 40-80 GB con margen cómodo.
- No se publican cuantizaciones GGUF ni INT8 del adaptador; la cuantización de pesos del modelo base no está documentada por el autor.
- Opciones de despliegue: `transformers` + `peft` con `merge_and_unload()` según el ejemplo; también es compatible con servidores de embeddings que usen Sentence Transformers o TEI si se empaqueta con el modelo base, aunque no está verificado por el autor en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros efectivos | Contexto | Rendimiento ejemplo (NDCG@10 SEC Comp. Peers, N=356) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CompanySim-Qwen (este) | Adaptador 15,3M sobre Qwen3-Embedding-8B | 1.024 tokens | 32,8 | Apache-2.0 | Hugging Face, abierto |
| Base-Q (Qwen3-Embedding-8B sin adaptar) | 8B aprox. | 1.024 tokens | 21,5 | Apache-2.0 | Hugging Face, abierto |
| OpenAI-3-L (referencia en benchmarks, modelo de embeddings de OpenAI) | No disponible | No disponible | 18,6 | Propietaria | API |
| ETNIC-3 | No disponible | No disponible | No disponible en esa tarea (en EV/Sales 42,7) | Entidad propietaria en la economía salarial | Disponible como referencia de terceros según el paper |

## Limitaciones y advertencias

- El autor advierte que el modelo está especializado en recuperación de comparables; fuera de ese dominio financiero su comportamiento puede degradarse frente al base.
- Soporte lingüístico limitado a inglés y alemán; no se evalúa rendimiento en otros idiomas.
- La longitud de contexto máxima documentada en el ejemplo es 1.024 tokens; descripciones de negocio más largas deben truncarse o resumirse.
- Los embeddings Matryoshka solo son válidos si se truncan tras la normalización L2 y respetando el pipeline del autor (padding a izquierda, prefijo de instrucción exclusivo para consultas, pooling del último token en FP32). Usarlo como un modelo de embeddings estándar sin ese pipeline produce degradación.
- Riesgo de alucinación bajo en tareas de similitud al no generar texto, pero las similitudes pueden reflejar sesgos de composición del dataset de entrenamiento, que proviene de supervisión pública probablemente dominada por empresas cotizadas estadounidenses.
- Evaluar en el entorno de destino antes de usarlo en producción: los conjuntos son pequeños (varios con N < 250) y los saltos relevantes entre modelos rondan 2-10 puntos de NDCG@10 o 10-13 puntos de R² según la tarea.
- La licencia Apache-2.0 permite uso comercial sin restricciones; no obstante, los pesos requieren descargar el modelo base con su propia licencia (Apache-2.0 igualmente).
- Las comparativas con OpenAI-3-L y ETNIC-3 reproducen las cifras del paper; no se ha verificado de forma independiente en esta ficha.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SbstnErhrdt/CompanySim-Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Adaptador compañero: https://huggingface.co/SbstnErhrdt/CompanySim
- Código, manifiestos de particiones y benchmarks: https://github.com/SbstnErhrdt/companysim
