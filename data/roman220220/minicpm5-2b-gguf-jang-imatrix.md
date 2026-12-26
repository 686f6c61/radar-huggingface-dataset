# roman220220/MiniCPM5-2B-GGUF-jang-imatrix

## Resumen
`roman220220/MiniCPM5-2B-GGUF-jang-imatrix` es una conversión cuantizada en GGUF del modelo `openbmb/MiniCPM5-2B` de OpenBMB, publicada por el usuario roman220220 el 25 de diciembre de 2026. Se trata de una serie de ficheros optimizados para llama.cpp (formato `Q8_0`, `Q6_K-jang`, `Q5_K-jang`, `Q4_K-jang` y `Q4_K-small`) generados con una matriz de importancia (`imatrix-MiniCPM5-2B.gguf`) calculada sobre texto y código en varios idiomas, siguiendo la metodología del repositorio `quant-ternary`.

El modelo base es un transformer de 2.516.756.480 parámetros orientado a generación de texto, con ventana de contexto de 128 000 tokens y soporte opcional de modo thinking y tool calling. La relevancia de esta conversión reside en que comprime los pesos BF16 originales (5,04 GB) hasta 1,54-2,30 GB con pérdidas de perplejidad declaradas inferiores al 6 % y permite ejecutar el modelo con 32K de contexto en apenas 2,5-3 GB de VRAM, incluso en GPU de gama doméstica.

Las métricas publicadas son un autocontrol del autor de la cuantización, no benchmarks oficiales; las puntuaciones de referencia corresponden a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base MiniCPM5-2B; sin detalle de transformer/MoE en la model card) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (no indicado como MoE) |
| Longitud de contexto | 128K tokens (modelo base); el autor valida 32K con cuantización Q5_K-jang |
| Tipos de cuantizacion | Q8_0, Q6_K-jang, Q5_K-jang, Q4_K-jang, Q4_K-small |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors originales no incluidos en este repo) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base más allá de indicar que es un modelo pequeño de texto con modo thinking opcional, tool calling y 128K de contexto. El repositorio publicado es una cuantización, no un entrenamiento: los pesos de `openbmb/MiniCPM5-2B` se convirtieron a GGUF y se comprimieron usando una matriz de importancia (`imatrix-MiniCPM5-2B.gguf`) calculada sobre el modelo BF16 con una composición de 25 % wikitext-2, 25 % código Python y 50 % prompts y respuestas humanas del dataset Aya (CohereLabs), en inglés, ruso, chino, japonés y cinco idiomas europeos, en el formato de chat del propio modelo.

La metodología `jang` conserva en Q8_0 la atención, el embedding y la matriz de salida, y reduce únicamente las capas MLP; en `Q4_K-jang` el `ffn_down` del MLP se queda en Q5_K. La variante `Q4_K-small` baja el embedding a Q4_K, sube la matriz de salida a Q6_K y deja la atención en Q5_K. Todo el pipeline se apoya en `quant-ternary` (rromenskyi). No consta información sobre datos de entrenamiento ni técnicas de RLHF/DPO del modelo base.

## Capacidades
- Generación de texto y conversación multi-turno compatibles con el pipeline `text-generation` y con `endpoints_compatible`.
- Modo thinking opcional: activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}` en la petición; el autor advierte que el modelo es sensiblemente más débil sin él.
- Tool calling / function calling nativo: requiere `--jinja` en llama-server para activar la plantilla de chat del modelo.
- Escritura, revisión y ejecución mental de código; el autor verificó correctamente prompts de código Python, SQL y JSON.
- Razonamiento aritmético y factual: en las 18 pruebas del autor acertó en aritmética, resumen y cinco hechos.
- Multilingüe en inglés y chino como idiomas propios; el comportamiento en ruso es débil ya en BF16 y las cuantizaciones pueden mezclar palabras de inglés o chino.
- Soporte de decodificación con KV cache en 8 bits (`-ctk q8_0 -ctv q8_0`) y flash attention (`-fa on`) en llama.cpp.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K tokens en cuantización Q5_K-jang y soporta tool calling para consultar sistemas externos (pedidos, incidencias, CRM) sin salir de 3 GB de VRAM.
- Autocompletado y revisión de código en local: apto para escribir, revisar y traducir prompts de Python, SQL y JSON en un portátil con GPU discreta; la variante Q4_K-jang ocupa 1,95 GB y cabe en cualquier portátil moderno.
- Agente local con herramientas en llamada a API: con `--jinja` y `Q5_K-jang` se puede exponer por llama-server como API compatible con OpenAI y conectar el modelo a herramientas (búsqueda, ejecución, consulta de BD) en entornos sin salida a Internet.
- Enrutamiento y clasificación de prompts: el tamaño reducido (1,5-2,3 GB) permite usar el modelo como clasificador o desambiguador de intenciones antes de delegar en un modelo mayor, con latencia muy baja en GPU doméstica.
- Asistente de desarrollo offline en entornos Linux/Windows: integrable en herramientas como LLMTray (stack de IPSupport) o IPSupport Code para analizar, corregir y documentar repositorios locales.
- Generación y resumen de textos técnicos en inglés y chino: la ventana de 128K del modelo base permite resumir documentación extensa una vez que se ajusta la configuración a la ventana disponible en VRAM.
- Pruebas de cuantización y ajuste fino de imatrix: el repositorio incluye `imatrix-MiniCPM5-2B.gguf`, útil para reproducir o mejorar las cuantizaciones con la metodología `quant-ternary`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks MMLU/HumanEval/GSM8K en la información disponible. El autor publica métricas de degradación de perplejidad (PPL change) y divergencia KL frente al GGUF BF16 (5,04 GB), medidas con `llama-perplexity --kl-divergence` sobre 20 × 1024 tokens de wikitext-2, código de la librería estándar de Python y WMT24++ en ruso, chino, alemán, español, francés y japonés:

| Fichero | Tamano | PPL text / code / langs | KL text / code / langs |
|---|---|---|---|
| Q8_0 | 2,68 GB | +0,1 % / 0,0 % / +0,3 % | 0,002 / 0,002 / 0,002 |
| Q6_K-jang | 2,30 GB | +0,2 % / +0,8 % / +0,4 % | 0,004 / 0,006 / 0,004 |
| Q5_K-jang | 2,09 GB | +1,3 % / +1,0 % / +1,2 % | 0,011 / 0,019 / 0,013 |
| Q4_K-jang | 1,95 GB | +1,8 % / +3,1 % / +3,3 % | 0,029 / 0,052 / 0,036 |
| Q4_K-small | 1,54 GB | +2,4 % / +4,3 % / +5,9 % | 0,046 / 0,082 / 0,061 |

Todos los datos son autocontrol del autor sobre 18 prompts con thinking activado; no equivalen a benchmarks estandarizados.

## Requisitos de hardware
- VRAM estimada (buffers de llama-server con todas las capas en GPU y KV cache en 8 bits, contexto 32K): 2,63 GB para Q5_K-jang y 2,50 GB para Q4_K-jang; el driver GPU necesita memoria adicional.
- Con reparto GPU+CPU (offload parcial): 2,97 GB (Q5_K-jang) y 2,84 GB (Q4_K-jang).
- Cabría en GPUs domésticas de 4 GB o más (RTX 3050 4GB, RTX 4060, RTX 4070, RTX 4090) siempre que se respete el presupuesto de VRAM y se deje margen para el driver; GPU profesionales como A100/H100 no aportan ventaja a este tamaño.
- Opciones de despliegue: llama.cpp (verificado con b13642), llama-server con `--jinja`, `-ngl 99 -c 32768 -fa on -ctk q8_0 -ctv q8_0 --temp 1.0 --top-p 0.95`; compatible con endpoints OpenAI por el tag `endpoints_compatible`; integrable en LLMTray (macOS y Windows).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos de comparación con modelos equivalentes en la información proporcionada. Dentro del propio repositorio, la comparativa relevante es entre cuantizaciones del mismo modelo base (ver tabla de benchmarks): el autor recomienda Q5_K-jang como equilibrio entre 2,09 GB y una degradación (PPL +1,3 % en texto) claramente inferior a la de los ficheros Q4.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF-jang-imatrix | 2.516.756.480 | 128K | Apache 2.0 | GGUF | Hub (repo roman220220) |
| openbmb/MiniCPM5-2B | 2.516.756.480 | 128K | Apache 2.0 | safetensors | Hub (repo oficial) |
| Alternativas de ~2B con tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Errores cualitativos detectados por el autor: reescritura de mensajes con tono cortés, precisión en detalles SQL (Q5_K-jang omitió el último día del año; Q4_K-small escribió sintaxis de SQLite para una petición de PostgreSQL).
- Multilingüismo restringido a inglés y chino; en ruso el modelo ya es débil en BF16 y las cuantizaciones pueden contaminar la salida con palabras de inglés o chino.
- El modo thinking está pensado para permanecer activo; desactivarlo degrada notablemente la calidad.
- Riesgo de alucinación estándar en modelos de 2B: no se han publicado benchmarks que cuantifiquen su fiabilidad factual ni su resistencia a la alucinación.
- Las métricas del repositorio son un autocontrol del autor (18 prompts), no una evaluación estandarizada ni reproducible frente a benchmarks públicos.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales; el autor declara que el repositorio se ofrece "tal cual", sin garantía, y que no se responsabiliza del contenido, salidas o daño derivado del uso.
- Cualquier integración requiere `--jinja` en llama-server para activar la plantilla de chat del modelo; sin ella no funcionan las llamadas a herramientas.
- Limitación de contexto práctica: aunque el modelo base admite 128K, las pruebas del autor cubren 32K con Q5_K-jang; el uso de ventanas mayores exige más VRAM o cuantizaciones más agresivas.

## Enlaces
- Repositorio de la cuantización: https://huggingface.co/roman220220/MiniCPM5-2B-GGUF-jang-imatrix
- Modelo base (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset Aya utilizado para la imatrix: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary
- LLMTray (stack local de IPSupport): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
