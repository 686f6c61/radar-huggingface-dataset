# petrikoeur/NemoChonk-Nano-95B-A7B-Cocorico-GGUF

## Resumen
NemoChonk-Nano-95B-A7B « Cocorico » (REAP GGUF) es una versión podada y cuantizada del modelo Mistral `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario `petrikoeur` en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) con 512 expertos, top-10 por token y 28 capas MoE; el autor aplica un proceso REAP (poda de expertos) guiado por un corpus de calibración bilingüe francés/inglés especializado en francés, Python y JSON/XML/tool calling.

La versión publicada se ofrece en formato GGUF para ejecución con llama.cpp, con dos variantes de número de expertos (352 y 256) y dos niveles de cuantización (MXFP4 nativo e IQ3_XXS mixto). El modelo resultante está orientado a generación de texto en francés e inglés con énfasis en código Python y herramientas de llamada. Es relevante porque demuestra que la poda de expertos combinada con cuantización IQ3_XXS puede preservar una calidad razonable con rundown de tamaño significativo, leyendo el repositorio como un experimento reproducible con artefactos (matrices de importancia, selecciones de expertos y evaluaciones detalladas).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 28 capas MoE, top-10, 512 expertos en el modelo base |
| Parametros totales | No disponible (modelo base denominado "95B" en el nombre; no se especifica el conteo exacto) |
| Parametros activos | No disponible (denominación A7B en el nombre; no se especifica el conteo exacto) |
| Longitud de contexto | No disponible (en las pruebas se ejecuta con `-c 8192`, pero no se declara el máximo del modelo) |
| Tipos de cuantizacion | MXFP4 nativo (modelo base) e IQ3_XXS mixto (cuantización del repositorio); piezas no-expertas en q8_0, q6_k y f32 |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | No disponible (sujeta a la licencia del modelo base; consultar LICENSE.md del repositorio de origen) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un transformer MoE con 28 capas de mezcla de expertos, 512 expertos y routing top-10. Sus expertos están almacenados nativamente en MXFP4. El repositorio publica una variante podada mediante REAP (poda de expertos guiada por importancia) sin cuantización consciente del entrenamiento (sin QAT), guiada por un corpus de calibración denominado «Cocorico» de aproximadamente 508 KB transmitido en streaming.

El corpus de calibración combina un 70 % de francés (fineweb-2 fra_Latn, Claire-Dialogue-French y Luciole con fallback), un 15 % de Python y un 15 % de JSON/XML/tool calling. El proceso REAP elimina primero 33 expertos muertos (conteo de activación nulo sobre el corpus) y produce dos configuraciones: `e352` (352 de 512 expertos, −31,25 %, con 95,59 % de energía media conservada) y `e256` (256 de 512, −50 %, con 88,25 % de energía media conservada). Tras la poda se recalcula una matriz de importancia (imatrix) y se cuantifica en IQ3_XXS con precisión mixta: el esqueleto no-experto pesa aproximadamente 5B parámetros y usa `embed=q8_0`, `output=q6_k`, `attn=q6_k`, `ffn_latent=q6_k`, `ffn_shexp=q6_k`, `indexer=q6_k`, `indexer.proj=f32`, `ssm=q8_0`, con normas y routeers en F32.

## Capacidades
- Generación de texto en francés e inglés.
- Especialización declarada en Python y JSON/XML, incluido tool calling.
- Modo de razonamiento con etiquetas think nativas (`[Start thinking]`), lo que requiere presupuestos de tokens generosos (el autor recomienda `max_tokens` de 2048 a 3072 o superior).
- Ejecución con llama.cpp (`llama-server`), compatible con `--jinja` y decodificación con memoria clave-valor cuantizada (q8_0).
- Capacidades multilingües limitadas a los idiomas indicados (fr, en).
- No se declaran capacidades de visión, audio ni multimodales.

## Casos de uso
- Generación y revisión de código Python: el modelo se orienta específicamente a Python en el corpus de calibración y la variante `e352` conserva de forma notable el rendimiento en Python (11/15 frente a 5/15 en `e256`), lo que lo hace adecuado para asistentes de programación en entornos con presupuesto de VRAM moderado.
- Generación de JSON y XML estructural: la evaluación obtenida (10/10 en JSON/XML en todas las variantes) sugiere un uso fiable para transformaciones de datos, extracción de entidades y generación de respuestas estructuradas.
- Tool calling y agentes: el soporte de tool calling y `--jinja` en llama.cpp permite integrarlo en pipelines de agentes con funciones definidas, aunque el modo thinking exige gestionar el presupuesto de tokens.
- Asistencia en francés: el corpus de calibración prioriza francés (70 %), por lo que es una opción para tareas de redacción, resumen y atención al cliente en francés con ventanas cortas (los ensayos se hicieron con `-c 8192`).
- Prototipado en local con GPU de gama alta: con 28,02 GB (IQ3_XXS, e352) puede desplegarse en una GPU de ~27 GB de VRAM efectiva, útil para experimentos de poda y cuantización sin coste de API.
- Investigación reproducible sobre poda MoE: el repositorio incluye selecciones de expertos (`expert_selection_mistral5_fr_e352.json`, `expert_selection_mistral5_fr_e256.json`), matrices de importancia (`imatrix_e352.gguf`, `imatrix_e256.gguf`) y evaluaciones `eval_deep_*.json`/`.md`, lo que permite reproducir o extender el estudio.
- Inferencia de alta velocidad en Blackwell: con 156,9 tok/s de decodificación y 723,8 tok/s de prompt en la variante IQ3_XXS, puede usarse en escenarios de baja latencia con GPU NVIDIA RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento
Los datos disponibles provienen de evaluaciones publicadas por el autor en el propio repositorio, medidas en NVIDIA RTX PRO 6000 Blackwell (G4 96 GB) con `llama-server -c 8192 -ngl 99 -fa on --jinja -ctk q8_0 -ctv q8_0` y `max_tokens=3072`:

| Modelo | Tamaño (GB) | Expertos | VRAM (MiB) | Prompt (t/s) | Decode (t/s) | Truncados | FR (/12) | Python (/15) | JSON/XML (/10) | Trampas (/5) | Total (/42) | % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `mistral5-nano-cocorico-e352-mxfp4.gguf` | 38,35 | 352 | 36 847 | 767,0 | 148,6 | 0 | 11/12 | 14/15 | 10/10 | 4/5 | 39/42 | 92,9 % |
| `mistral5-nano-cocorico-e352-iq3_xxs.gguf` | 28,02 | 352 | 26 987 | 723,8 | 156,9 | 4 | 10/12 | 11/15 | 10/10 | 5/5 | 36/42 | 85,7 % |
| `mistral5-nano-cocorico-e256-mxfp4.gguf` | 29,34 | 256 | 28 237 | 806,5 | 159,0 | 11 | 10/12 | 5/15 | 10/10 | 5/5 | 30/42 | 71,4 % |
| `mistral5-nano-cocorico-e256-iq3_xxs.gguf` | 21,51 | 256 | 20 773 | 784,2 | 168,5 | 12 | 9/12 | 5/15 | 10/10 | 2/5 | 26/42 | 61,9 % |

Conclusión destacada por el autor: mantener 352 expertos y comprimir a IQ3_XXS (28,02 GB, 85,7 %) supera a recortar a 256 expertos en MXFP4 (29,34 GB, 71,4 %) en 14,3 puntos sobre 42 y duplica el rendimiento en Python (11/15 frente a 5/15). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia según los datos del autor: entre ~20 773 MiB (variante e256 IQ3_XXS, 21,51 GB) y ~36 847 MiB (variante e352 MXFP4, 38,35 GB), con contexto de 8192 y KV cache en q8_0.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (G4 96 GB) para las pruebas; por tamaño, las variantes e352 requieren GPUs de al menos ~40 GB (A100 40/80 GB, H100, RTX PRO 6000). Las variantes e256 pueden caber en GPUs de ~24 GB (RTX 4090 24 GB) con contexto reducido.
- Cabe en GPU de consumo: la variante e256 IQ3_XXS (21,51 GB) es la más cercana a los 24 GB de una RTX 4090; las variantes e352 no caben en 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), compatible con `--jinja`; no se confirma soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: en RTX PRO 6000 Blackwell, 723,8-806,5 tok/s en prompt y 148,6-168,5 tok/s en decodificación según la variante.

## Comparativa con modelos similares
| Modelo | Expertos | Tamaño (GB) | VRAM (MiB) | Total (/42) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `mistral5-nano-cocorico-e352-mxfp4.gguf` | 352 | 38,35 | 36 847 | 39/42 (92,9 %) | Sujeta a licencia del base | Hugging Face (petrikoeur) |
| `mistral5-nano-cocorico-e352-iq3_xxs.gguf` | 352 | 28,02 | 26 987 | 36/42 (85,7 %) | Sujeta a licencia del base | Hugging Face (petrikoeur) |
| `mistral5-nano-cocorico-e256-mxfp4.gguf` | 256 | 29,34 | 28 237 | 30/42 (71,4 %) | Sujeta a licencia del base | Hugging Face (petrikoeur) |
| `mistral5-nano-cocorico-e256-iq3_xxs.gguf` | 256 | 21,51 | 20 773 | 26/42 (61,9 %) | Sujeta a licencia del base | Hugging Face (petrikoeur) |

No se dispone de comparativas frente a otros modelos externos en la información proporcionada.

## Limitaciones y advertencias
- Licencia no disponible de forma explícita; el autor indica que se rige por la licencia del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, por lo que cualquier uso comercial requiere revisar el `LICENSE.md` del repositorio de origen.
- El modelo está especializado en francés, Python y JSON/XML; el rendimiento en otros idiomas o dominios no está respaldado por evaluaciones.
- La poda de expertos (especialmente en e256) degrada notablemente el rendimiento en Python (5/15 frente a 14/15 en e352 MXFP4), según los datos del autor.
- Las evaluaciones son reducidas (42 puntos, corpus de calibración de ~508 KB) y no equivalen a los benchmarks estándar; existe riesgo de sobreajuste a los criterios de evaluación del autor.
- El modo thinking ([Start thinking]) puede provocar respuestas truncadas si no se configura un `max_tokens` suficiente (se recomienda >= 2048-3072).
- Riesgo de alucinación y sesgos no evaluados de forma independiente; no hay informes de red teaming ni de evaluación de sesgos publicados.
- La cuantización IQ3_XXS introduce pérdida de precisión frente a MXFP4; en el caso e256 IQ3_XXS se observan 12 respuestas truncadas y una puntuación de trampas de 2/5.
- La longitud máxima de contexto real no está declarada; las pruebas se limitan a 8192 tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica falta de validación por parte de terceros.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/petrikoeur/NemoChonk-Nano-95B-A7B-Cocorico-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio llama.cpp (despliegue sugerido por el autor): https://github.com/ggml-org/llama.cpp
- Papers y blogs: no disponible.
