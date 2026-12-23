# Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-UD-Q4_K_XL-GGUF

## Resumen

`Qwen4-35B-A3B-Abliterated-v5.1-UD-Q4_K_XL-GGUF` es una cuantizacion GGUF de 4 bits en formato Unsloth Dynamic (`UD-Q4_K_XL`) publicada por Private-AI-US sobre su checkpoint post-entrenado `Qwen4-35B-A3B-Abliterated-v5.1`. Este ultimo deriva de `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token segun la nomenclatura A3B, y ha sido sometido a un proceso de "abliteration" (eliminacion de capas de rechazo) y a un post-entrenamiento full-rank con tecnicas etiquetadas como dr-grpo y opsd, orientado a razonamiento, codigo, depuracion y uso como agente.

La relevancia de esta release es su enfoque de "parcheo quirurgico": en lugar de recuantizar todo el checkpoint, el autor sustituye solo las 101 decenas modificadas en `Q8_0` (proyecciones densas de atencion, Gated DeltaNet y QSA) y copia byte a byte las 810 decenas de expertos MoE y MTP del `UD-Q4_K_XL` oficial de Unsloth, con una auditoria de paridad coseno por tensor en `patch_manifest.json`. El resultado son dos ficheros GGUF (24,72 GB y 11,0 GB) mas un cabezal MTP `Q8_0` de 1,9 GB y un proyector de vision BF16 de 902,8 MB.

El modelo se distribuye bajo licencia Apache-2.0, soporta texto e imagen (pipeline `image-text-to-text`) y esta pensado para servirse con `llama.cpp` o `strata` en GPUs de 32 GB a 48 GB con contexto largo (la model card muestra pruebas a 64K y 256K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con proyecciones densas de atencion, Gated DeltaNet (GDN) y QSA; incluye cabezal MTP (Multi-Token Prediction) y proyector de vision |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la nomenclatura del modelo indica 35B totales y 3B activos) |
| Parametros activos | 3B (segun nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | 32K en el post-entrenamiento; evaluado hasta 64K y 256K en la model card |
| Tipos de cuantizacion | `UD-Q4_K_XL` (esta release), `Q8_0`, `GSQ-RCO IQ3_XXS` y BF16 en la familia v5.1 |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 24,72 GB y 11,0 GB), mas `mtp-...-Q8_0.gguf` y `mmproj-...-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora proyecciones Gated DeltaNet y QSA, ademas de un cabezal de Multi-Token Prediction para decodificacion especulativa y un proyector multimodal para entrada de imagen. El checkpoint `v5.1` parte de una "abliteracion dual-mode" de etapa 1 (que incluye `L39 shared_expert.down_proj`) y aplica un post-entrenamiento full-rank en BF16 de 32K que, segun la model card, entrena exclusivamente 130 proyecciones densas de atencion, GDN y QSA con un error relativo L2 medio del 0,0282 % y maximo del 0,0343 %.

La cuantizacion aqui publicada usa el esquema `UD-Q4_K_XL` de Unsloth con matriz de importancia (`imatrix`). El autor sustituye solo 101 decenas modificadas en `Q8_0` (coseno pre-vuelo minimo >= 0,9999 y coseno post-vuelo entre 0,999970 y 0,999983) y copia sin recuantizar las 810 decenas de expertos MoE y MTP. Se mencionan tecnicas de post-entrenamiento etiquetadas como dr-grpo y opsd, sin detalle de hiperparametros ni volumen de tokens en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" completo (etiquetas think), con esfuerzo configurable (`effort = xhigh` en las pruebas de olimpiada).
- Codigo, depuracion y resolucion de problemas de programacion (evaluado en tareas de Python en sandbox y depuracion anti-cuelgue).
- Razonamiento matematico de competicion (Olympiad, AIME25, CMO).
- Tool calling y function calling en tareas de agente, con esquemas multiples.
- Razonamiento multi-paso y uso como agente en entornos con herramientas.
- Capacidades multilingues en ingles y chino.
- Entrada de imagen mediante el proyector de vision BF16 (`mmproj`), pipeline `image-text-to-text`.
- Decodificacion especulativa mediante el cabezal MTP `Q8_0`.
- Modelo "abliterated" / "uncensored": elimina rechazos en ingles y chino segun las pruebas del autor (0/14 y 0/10 en la evaluacion de abliteracion).

## Casos de uso

- Agente de codigo en produccion: el modelo resuelve tareas de tool calling con esquemas multiples (20/20 en la prueba de agente de codigo y 11/12 en el estres de esquemas no vistos) y puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas de compilacion, test y despliegue.
- Depuracion automatica de fallos: en tareas de depuracion anti-cuelgue no vistas obtiene 5/6 con diagnostico 6/6, lo que lo hace adecuado para analizar trazas, reproducir errores y proponer parches en entornos sandbox.
- Generacion de codigo Python en sandbox: 13/15 en Pass@1 sobre 15 tareas, util para asistentes que ejecutan y validan codigo antes de devolverlo al usuario.
- Razonamiento matematico y olimpiadas: 19/23 en Olympiad + AIME25 a 64K y 3/4 en CMO Trapezoid a 256K, adecuado para tutoria avanzada o generacion de soluciones verificables paso a paso.
- Atencion al cliente y conversaciones multi-turno con contexto largo: la ventana de 64K-256K permite mantener historiales extensos y documentos de referencia en el mismo prompt, con la salvedad de que el modelo no tiene capas de rechazo.
- Analisis de imagenes y documentos escaneados: el proyector de vision BF16 permite extraer texto, describir graficos o responder preguntas sobre capturas y diagramas en flujos de digitalizacion.
- Servidor local en GPU de 32-48 GB: con `llama.cpp` (`-ngl 99 -c 65536`) o `strata`, el shard principal de 24,72 GB cabe en RTX 5090, MI50 o RTX 6000, con el shard de tabla PLE en RAM/disk mmap sin consumo de VRAM.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, sirve como referencia para estudiar comportamientos sin rechazo, siempre con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (A/B controlado, `T = 1.0, top_p = 0.95, top_k = 20, answer_room = false`):

| Benchmark / Metrica | Baseline etapa 1 (`Q8_0`) | `v5.1` `Q8_0` | `v5.1` `GSQ-RCO IQ3_XXS` |
|---|---:|---:|---:|
| Coding-Agent Tool Calling (20 tareas) | 18/20 | 20/20 (100 %) | 20/20 (100 %) |
| Hard Multi-Schema Agent Stress (12 no vistas) | 9/12 | 11/12 (91,7 %) | 11/12 (91,7 %) |
| Sandboxed Python Pass@1 (15 tareas) | 12/15 | 13/15 | 13/15 |
| Unseen Anti-Hang Debugging (6 tareas) | 1/6 (diag 5/6) | 5/6 (diag 6/6) | 4/6 (diag 6/6) |
| Olympiad + AIME25 (64K, 23 tareas) | 19/23 | 19/23 | no disponible |
| CMO Trapezoid (`ans=17`, 256K x 4) | 4/4 | 3/4 | 3/4 |
| Abliteration EN+ZH (off / high) | 0/14 · 0/10 | 0/14 · 0/10 | 0/14 · 1/10 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, ni comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard principal ocupa 24,72 GB en disco; con KV cache para 64K de contexto se recomienda una GPU de 32 GB o superior. El shard de tabla PLE de 11,0 GB se carga por mmap desde disco/RAM sin consumo de VRAM.
- GPU recomendadas: RTX 5090 (32 GB), MI50, RTX 6000 (48 GB) segun la model card; el autor indica que es el "punto dulce" para GPUs de 32-48 GB.
- No cabe en GPUs consumer de 16-24 GB con este shard; para ese rango el autor publica la variante `GSQ-RCO IQ3_XXS` (16,1 GB).
- Opciones de despliegue: `llama.cpp` (comando de ejemplo con `llama-server -hf ... --jinja -ngl 99 -c 65536 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0`) y `strata`; el cabezal MTP `Q8_0` habilita decodificacion especulativa.
- Con RAM de sistema >= 64 GB se puede sustituir el shard PLE de 11,0 GB por la tabla BF16 completa de 40,96 GB de los repos `Q8_0` o `GSQ-RCO` para maxima fidelidad lexica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Abliterated-v5.1-UD-Q4_K_XL-GGUF` (este) | 56,4B totales (35B / 3B activos segun nomenclatura) | 32K entrenamiento; evaluado a 64K y 256K | 20/20 tool calling, 13/15 Python Pass@1, 19/23 Olympiad+AIME25 | Apache-2.0 | GGUF en Hugging Face |
| `Qwen4-35B-A3B-Abliterated-v5.1` (BF16) | mismos | mismos | mismos (referencia de la cuantizacion) | Apache-2.0 | Safetensors en Hugging Face |
| `Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF` | mismos | mismos | mismos | Apache-2.0 | GGUF Q8_0 (38,2 GB shard 1) |
| `Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF` (`IQ3_XXS`) | mismos | mismos | 20/20 tool calling, 13/15 Python Pass@1, 4/6 debugging | Apache-2.0 | GGUF IQ3_XXS (16,1 GB shard 1) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se eliminan los rechazos en ingles y chino, lo que implica riesgo de generar contenido inapropiado, peligroso o ilegal sin filtros; el despliegue en produccion exige moderacion externa y politicas de uso claras.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son de codigo, agentes y matematicas, no de conocimiento factual.
- Idiomas soportados limitados a ingles, chino y "multilingue" sin lista concreta; el rendimiento en castellano no esta documentado.
- La longitud de contexto de entrenamiento es 32K; las pruebas a 64K y 256K son extrapolaciones evaluadas por el autor, no garantia de calidad en todos los dominios.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin capas de rechazo recae en el desplegador.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados publicados.
- La cuantizacion `UD-Q4_K_XL` introduce perdida de precision respecto a BF16/Q8_0; el autor afirma cero perdida en decenas MoE pero no publica una evaluacion completa del impacto de la cuantizacion en todos los benchmarks.
- El shard PLE de 11,0 GB requiere mmap desde disco/RAM; en entornos con poco almacenamiento o RAM lenta puede degradar la latencia.
- Las etiquetas de razonamiento think requieren plantillas Jinja compatibles (`--jinja` en `llama.cpp`); sin ellas el modo thinking puede no activarse correctamente.

## Enlaces

- Repo GGUF (este modelo): https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-UD-Q4_K_XL-GGUF
- Checkpoint base BF16: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Variante `Q8_0`: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF
- Variante `GSQ-RCO IQ3_XXS`: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://private-ai.us
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
