# sproyzz/Agent-Venus-35BA3B-Heretic-GGUF

## Resumen
Agent-Venus-35BA3B-Heretic-GGUF es una familia de cuantizaciones GGUF de dos shards del modelo inclusiónAI Agent-Venus-35BA3B, publicada por el usuario sproyzz. El modelo base es un MoE de 55.518.065.792 parámetros totales con 3B activos por token, 40 capas y 256 expertos enrutados, además de una tabla PLE (n-gram) por capa. Esta versión aplica una ablación selectiva ("heretic") para reducir el rechazo a peticiones y redistribuye los pesos en GGUF compatibles con llama.cpp y Strata.

La relevancia de esta publicación es práctica: ofrece el modelo en formatos cuantizados de 31,45 GB a 40,51 GB, con cuantización mixta por tipo de tensor y un proyector de visión BF16 separado de 0,90 GB. El modelo base está orientado a tareas conversacionales y de imagen-texto, con soporte de idiomas inglés y chino, y se distribuye bajo licencia Apache 2.0. La model card documenta métricas de la ablación (tasa de rechazo de 98/100 a 2/100 con divergencia KL de 0,62728) y el recetario de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp) con 40 capas, 256 expertos enrutados, expertos compartidos, hyper-connections, proyecciones SSM y tabla PLE n-gram por capa |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 3B (aproximadamente) + tabla PLE n-gram |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de llama-server (`-c 65536`) |
| Tipos de cuantizacion | UD-Q3_K_XL, UD-Q4_K_XL, UD-Q5_K_XL; en el recetario mixto: Q8_0 (atención, expertos compartidos, hyper-connections, proyecciones SSM), BF16 (indexers y PLE key/value), IQ4_NL (token_embd, per_layer_token_embd y tabla PLE n-gram), Q6_K (output.weight), expertos enrutados con niveles dinámicos por capa |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por cuantización + proyector de visión BF16) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia `qwen4exp`, con 40 capas, 256 expertos enrutados y aproximadamente 3B de parámetros activos por token, complementados por una tabla PLE n-gram por capa. La arquitectura combina atención con proyecciones, expertos compartidos, hyper-connections y proyecciones SSM, lo que la sitúa en una categoría híbrida MoE. Los parámetros activos reducidos frente a los 55,5B totales permiten un coste de inferencia más cercano al de un modelo de 3B que al de un modelo denso del mismo tamaño total.

Sobre el modelo base, el autor aplica un proceso de abliteración con Heretic mediante una búsqueda Optuna de 100 pruebas en BF16. La prueba final (trial 52) modifica únicamente `attn.o_proj` y `mlp.down_proj` de los expertos compartidos en las capas 7–26, sin tocar los expertos MoE enrutados ni los pesos de la tabla PLE n-gram. La cuantización se realiza con una matriz de importancia de 96 fragmentos (prosa general, código y tool calling). Las cuantizaciones se empaquetan en dos shards: el primero contiene el tronco con 881 tensores y el segundo la tabla PLE n-gram en IQ4_NL, con el tokenizador `qwen4` de 247.587 fusiones y la plantilla Jinja.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Entrada de imagen-texto (pipeline `image-text-to-text`), con proyector de visión BF16 separado.
- Razonamiento y resolución de problemas de varios pasos, según la orientación del modelo base (Agent-Venus).
- Soporte de tool calling y function calling, citado en el recetario de calibración (calibración de código y tool calling).
- Uso en agentes, con etiquetas del repositorio que indican orientación a flujos agénticos.
- Contexto largo de hasta 65.536 tokens en configuración de llama-server.
- Modo conversacional con plantilla Jinja (`--jinja`).
- Modelo con ablación de seguridad ("uncensored", "abliterated"): reduce la tasa de rechazo de 98/100 a 2/100, con divergencia KL de 0,62728 frente al modelo base.

## Casos de uso
- Atención al cliente multilingüe: el modelo gestiona conversaciones multi-turno con contexto de hasta 65.536 tokens y atiende en inglés y chino, ambos idiomas etiquetados en la model card. La cuantización UD-Q4_K_XL de 35,63 GB permite despliegue en un servidor con GPU de 40–48 GB.
- Generación de código y tool calling en pipelines: la calibración de la matriz de importancia incluye código y tool calling, y la plantilla Jinja está pensada para integrarse en `llama-server`, donde puede actuar como endpoint compatible con APIs de chat.
- Análisis de imágenes y documentos: el proyector de visión BF16 de 0,90 GB y el pipeline `image-text-to-text` permiten procesar imágenes junto a texto, útil para extracción de datos o descripción de documentos.
- Automatización de agentes: la orientación a agentes del modelo base y el soporte de function calling permiten construir flujos de varios pasos con herramientas externas.
- Investigación en seguridad de modelos: la model card documenta las métricas de abliteración (tasa de rechazo, KL, alcance de los tensores modificados), lo que convierte esta ficha en una referencia para estudiar el efecto de la ablación sobre el comportamiento.
- Despliegue local en entornos Windows o Linux: el formato GGUF de dos shards es compatible con llama.cpp y con Strata, que incluye un instalador con familia `qwen4-35b-a3b`.
- Experimentación con cuantización mixta: la receta mixta (Q8_0 para atención y SSM, BF16 para indexers y PLE, IQ4_NL para embeddings y tabla PLE, Q6_K para la capa de salida) sirve como caso práctico de cuantización por sensibilidad de tensor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas cuantitativas documentadas son las de la ablación y cuantización:

| Metrica | Valor |
|---|---|
| Tasa de rechazo del modelo base | 98/100 |
| Tasa de rechazo tras Heretic (trial 52) | 2/100 (2 %) |
| Divergencia KL frente al modelo base | 0,62728 |
| Pruebas Optuna | 100 |
| Fragmentos de calibración de la matriz de importancia | 96 |
| Tensores en el shard del tronco | 881 |
| Fusiones del tokenizador qwen4 | 247.587 |

## Requisitos de hardware
- VRAM estimada para inferencia: UD-Q3_K_XL ocupa 31,45 GB (19,93 GB shard 1 + 11,52 GB shard 2), UD-Q4_K_XL 35,63 GB y UD-Q5_K_XL 40,51 GB; hay que añadir 0,90 GB del proyector de visión si se usa visión y el overhead de contexto, que con 65.536 tokens puede ser de varios GB de KV cache.
- GPU recomendadas: por tamaño, UD-Q3_K_XL y UD-Q4_K_XL encajan en tarjetas de 40–48 GB (A100 40 GB, L40S, RTX A6000) con margen ajustado; UD-Q5_K_XL requiere una tarjeta de 48 GB o más (A100 80 GB, H100 80 GB).
- GPU de consumo: no cabe en ninguna tarjeta de consumo estándar (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en las cuantizaciones publicadas; en esas tarjetas habría que recurrir a offload parcial a CPU o a split entre varias GPU.
- Opciones de despliegue: llama.cpp (`llama-server`) y Strata. La model card ofrece la orden exacta para llama-server con `-m` apuntando al shard 1 (`-00001-of-00002.gguf`), `--mmproj` para el proyector de visión, `-ngl 99` para volcar todas las capas a GPU, `-fa on` para flash attention, `-c 65536` y `--jinja`.
- Latencia y throughput: no disponibles. La arquitectura MoE con 3B activos sugiere que el coste computacional por token será menor que el de una inferencia densa de 55,5B, pero no hay mediciones publicadas.
- Ajustes de muestreo recomendados en la model card: `--temp 1.0 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Heretic-GGUF (este) | 55,5B / ~3B | Hasta 65.536 tokens (ejemplo llama-server) | Apache 2.0 | GGUF (2 shards + mmproj) | Abliterated, MoE qwen4exp, 256 expertos |
| inclusionAI/Agent-Venus-35BA3B | 55,5B / ~3B (mismo modelo base) | No disponible en la información proporcionada | Apache 2.0 | No disponible en la información proporcionada | Modelo base sin ablación; tasa de rechazo 98/100 |
| Alternativas de la misma categoría | No disponibles | No disponibles | No disponibles | No disponibles | No se han identificado modelos comparables en la información proporcionada |

## Limitaciones y advertencias
- Sesgos: no disponibles. No hay datos publicados sobre sesgos del modelo base ni de la versión ablacionada.
- Riesgo de alucinación: no se han documentado mediciones de fidelidad factual; la ablación puede alterar el comportamiento de seguridad y, con una divergencia KL de 0,62728 frente al modelo base, los cambios de comportamiento son medibles.
- Limitación de idiomas: solo inglés y chino. El español no está listado como idioma soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe evaluar por cuenta propia las implicaciones de la ablación de seguridad en su caso de uso. La guía de seguridad original del modelo base no se conserva en esta versión.
- Modificación del modelo: la tasa de rechazo pasa de 98/100 a 2/100; el modelo no aplica las salvaguardas habituales del modelo base. Debe considerarse un riesgo para despliegues orientados al público general.
- Formato de dos shards: llama-server debe apuntar al primer shard (`-00001-of-00002.gguf`) y ambos shards deben residir en la misma carpeta para que el segundo se cargue automáticamente; un descuadre de rutas provoca un fallo de carga.
- Repositorio recién publicado: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la calidad de las cuantizaciones.
- La precisión del modelo cuantizado no está cuantificada (no hay benchmarks publicados), por lo que la degradación respecto al BF16 no puede determinarse a partir de la fichas.
- Proyecto personal de terceros (`sproyzz`): no hay mantenimiento declarado ni soporte oficial por parte de inclusionAI.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/sproyzz/Agent-Venus-35BA3B-Heretic-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Herramienta de abliteración Heretic: https://github.com/p-e-w/heretic
