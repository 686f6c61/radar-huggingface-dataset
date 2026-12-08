# sartajbhuvaji/prism-ads-semantic-id-generative-retrieval-100m

## Resumen

prism-ads-semantic-id-generative-retrieval-100m es un modelo de recuperación generativa para recomendación de productos, desarrollado por sartajbhuvaji dentro del proyecto Prism. Aplica el paradigma TIGER (Rajput et al., 2023) al problema de la recomendación secuencial: cada artículo se representa mediante un identificador semántico (semantic ID) compuesto por cuatro códigos discretos más un quinto código de desambiguación, y el modelo genera los códigos del siguiente artículo a partir de los códigos de los artículos comprados previamente. La recuperación se realiza mediante beam search, donde cada haz completado corresponde a un artículo candidato.

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, pero entrenada desde pesos aleatorios (no reutiliza ningún peso de los modelos de lenguaje Qwen3). Cuenta con 104.194.304 parámetros, 16 capas, anchura 768, 12 cabezas de consulta y 4 cabezas clave-valor de 64 dimensiones, con una anchura feed-forward de 2.048. Se ha preentrenado sobre 125 millones de compras distribuidas en 21 categorías de Amazon y busca sobre un catálogo de 3,9 millones de artículos.

Su relevancia radica en que sirve como punto de partida para ajuste fino sobre logs de interacción propios: el autor indica que, reentrenado con los semantic IDs del tokenizador Prism correspondiente al catálogo del usuario, alcanza un modelo mejor que la misma red entrenada desde cero. Está publicado únicamente para uso educativo, ya que los datos de reseñas de Amazon empleados no declaran licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3, entrenado desde pesos aleatorios) |
| Parametros totales | 104.194.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 20 artículos de historial (más token de usuario y token de fin); sin longitud de contexto en tokens declarada |
| Tipos de cuantizacion | No disponible (pesos almacenados en float32) |
| Idiomas soportados | No disponible (modelo no lingüístico; opera sobre tokens de semantic ID) |
| Licencia | No disponible (el autor indica uso exclusivamente educativo, sin licencia formal) |
| Formato de pesos | safetensors (model.safetensors), más semantic_ids.npy, item_asins.txt.gz, item_categories.npy, prism_config.yaml |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con anchura 768, 12 cabezas de consulta y 4 cabezas clave-valor de 64 dimensiones (atención con grouped-query attention), y anchura feed-forward de 2.048. Se carga con `AutoModelForCausalLM` de Hugging Face y se entrenó desde pesos aleatorios sobre una arquitectura Qwen3, sin reutilizar nada de los modelos de lenguaje Qwen3. El vocabulario consta de 4.562 tokens: el token 0 es padding, el 1 es fin de secuencia, los tokens 2 a 2001 son cubos de usuario (el ID de usuario se hashea con BLAKE2b en 2.000 cubos) y a partir del 2002 hay un bloque de 512 tokens por nivel de código, de modo que el mismo código en niveles distintos es un token distinto.

Los semantic IDs provienen del tokenizador Prism v0.2 (k-means residual sobre embeddings de texto de artículos, 4 niveles de 256 códigos), más un quinto código que separa artículos que comparten los cuatro primeros, numerado en orden de catálogo. El 27 % de los artículos comparte sus cuatro códigos con otro, y el grupo mayor alcanza 335 artículos, por lo que el quinto código llega hasta 334. La entrada es el token de cubo de usuario, los códigos de hasta 20 artículos pasados (del más antiguo al más reciente) y el token de fin; el modelo genera 5 tokens de código y el token de fin. El preentrenamiento se realizó sobre 125 millones de compras en 21 categorías de Amazon Reviews 2023. No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación.

## Capacidades

- Generación de semantic IDs de artículos: dado un historial de compras, genera los códigos del siguiente artículo probable mediante beam search.
- Recuperación generativa: cada haz completado de beam search corresponde a un artículo candidato del catálogo.
- Modelado de historial secuencial: procesa hasta 20 artículos pasados en orden cronológico.
- Personalización por usuario: incorpora un token de cubo de usuario derivado de un hash BLAKE2b del ID de usuario.
- Cobertura multi-catálogo: preentrenado sobre 21 categorías de productos de Amazon y un catálogo de 3,9 millones de artículos.
- Punto de partida para ajuste fino: diseñado explícitamente para reentrenarse con los semantic IDs del catálogo propio del usuario.
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües: es un modelo especializado en recuperación de artículos, no un modelo de lenguaje general.

## Casos de uso

- Recomendación de siguiente compra en comercio electrónico: el modelo recibe los ASIN de los últimos artículos comprados por un usuario y devuelve los candidatos más probables mediante beam search, adecuado para poblar módulos de "también comprarás" o correos de recompra.
- Punto de partida para sistemas de recomendación propios: se ajusta fino sobre los logs de interacción de la empresa y los semantic IDs del tokenizador Prism aplicados al catálogo propio, con la ventaja declarada de superar a la misma red entrenada desde cero.
- Prototipado rápido de recuperación generativa: al ser un modelo de 100 millones de parámetros en float32, permite validar pipelines TIGER completos en entornos de investigación sin grandes presupuestos de cómputo.
- Investigación académica en recomendación secuencial: sirve como baseline reproducible sobre Amazon Reviews 2023 para comparar variantes de tokenización, beam search y arquitecturas.
- Sistemas de recomendación en frío con historial corto: la ventana de 20 artículos y la codificación por cubos de usuario permiten generar candidatos incluso con historiales reducidos.
- Enriquecimiento de catálogos con recuperación semántica: los semantic IDs y el mapeo a ASIN permiten construir índices de recuperación por códigos y auditar qué artículos comparten representación.
- Evaluación de infraestructura de serving: con 104 millones de parámetros cabe en GPU de consumo y permite medir latencia de beam search en despliegues reales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Amazon Reviews 2023, protocolo 5-core leave-last-out, media sobre 21 categorías:

| Metrica | Valor |
|---|---|
| Recall@10 | 0,0257 |
| NDCG@10 | 0,0140 |

No se han publicado otros resultados de benchmarks en la información disponible. Los valores son moderados y corresponden a un modelo de 100 millones de parámetros preentrenado multi-categoría, pensado como base para ajuste fino más que como sistema final.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en float32 ocupa aproximadamente 0,4 GB (104 millones de parámetros × 4 bytes), por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para throughput alto en beam search se recomiendan A100, H100 o L40S; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: transformers con PyTorch (uso documentado en la model card); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y con Inference Endpoints de Hugging Face. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El coste dominante es el beam search (por ejemplo, 20 haces y 10 secuencias devueltas en el ejemplo de la model card), no la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prism-ads-semantic-id-generative-retrieval-100m | 104 M | 20 artículos de historial | Recuperación generativa TIGER con semantic IDs | Sin licencia (uso educativo) | Hugging Face |
| TIGER (Rajput et al., 2023) | No disponible | No disponible | Recuperación generativa con semantic IDs | No disponible | Paper; implementaciones de terceros |
| Modelos de recomendación secuencial basados en transformers (SASRec, BERT4Rec) | Variable (decenas de millones) | Secuencias de interacción | Recuperación por similitud de embeddings | Variable según implementación | Repositorios públicos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada, ya que no se aportan resultados de TIGER ni de otros modelos sobre el mismo protocolo.

## Limitaciones y advertencias

- Sin licencia: el autor indica que el modelo se publica únicamente para uso educativo porque los datos de Amazon Reviews 2023 no declaran licencia; no se permite asumir uso comercial.
- Beam search no restringido a artículos reales: la model card advierte que la búsqueda no está limitada al catálogo, por lo que un haz puede terminar en códigos que no corresponden a ningún artículo (el ejemplo de uso imprime "(no item)" en ese caso).
- Rendimiento modesto: Recall@10 de 0,0257 y NDCG@10 de 0,0140 sobre la media de 21 categorías, valores bajos para producción sin ajuste fino.
- Ambigüedad de semantic IDs: el 27 % de los artículos comparte sus cuatro primeros códigos con otro, lo que exige el quinto código de desambiguación y puede introducir errores de recuperación.
- Datos no incluidos: no se distribuyen textos de artículos, reseñas ni IDs de usuario, lo que limita la reproducibilidad completa del preentrenamiento.
- Dependencia del tokenizador Prism: para usar el modelo con un catálogo propio es necesario generar semantic IDs con el tokenizador Prism correspondiente; no es un modelo de propósito general.
- Idiomas y sesgos: no se documentan idiomas soportados ni análisis de sesgos; al operar sobre códigos de artículos y cubos de usuario, los sesgos provendrían de la distribución de compras de Amazon Reviews 2023.
- Riesgo de alucinación en sentido estricto: el modelo puede generar combinaciones de códigos sin artículo asociado, lo que debe filtrarse contra el índice de semantic IDs antes de servir recomendaciones.
- Versión 0: el autor la etiqueta explícitamente como versión inicial, sujeta a cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/prism-ads-semantic-id-generative-retrieval-100m
- Tokenizador Prism: https://huggingface.co/sartajbhuvaji/prism-ads-semantic-id-tokenizer
- Paper TIGER: https://arxiv.org/abs/2305.05065
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Paper adicional referenciado (arXiv 2403.03952): https://arxiv.org/abs/2403.03952
- Código de Qwen3: https://github.com/QwenLM/Qwen3
- Dataset Amazon Reviews 2023: https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023
