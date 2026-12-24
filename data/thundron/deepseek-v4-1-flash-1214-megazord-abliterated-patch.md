# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch es un parche de pesos (adapter) publicado por el usuario thundron sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Se trata de una modificacion de tipo "abliteration" que elimina la direccion de rechazo (refusal) del modelo mediante ortogonalizacion de rango 2 sobre la corriente residual, actuando exclusivamente sobre 82 escritores densos (dense residual writers) y dejando intactos los 384 expertos enrutados del bloque MoE.

El modelo conserva la arquitectura y capacidades del base: un transformer de mezcla de expertos (MoE) con vision, tool calling y soporte multilingue (ingles, chino, ruso, italiano y frances), con pipeline `image-text-to-text` y pesos en formato safetensors. Su relevancia radica en que ofrece una variante "uncensored" del modelo base con una metodologia documentada y con evaluaciones publicadas de compromiso danino, utilidad en prompts benignos y calidad multilingue.

El repo ocupa 9,9 GB y esta etiquetado con licencia MIT. La informacion disponible no detalla el numero de parametros totales ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con vision y rama engram); detalles del base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se especifica el conteo) |
| Longitud de contexto | no disponible (las variantes EXL3 mencionan "1M KV", no confirmado para este repo) |
| Tipos de cuantizacion | no disponible para este repo (safetensors); las variantes GGUF/EXL3 asociadas usan IQ2_XXS-Engram-Q3_K y 1.55/1.50 bpw |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 9,9 GB; el parche se describe como 4,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una corriente residual mixta por Sinkhorn (`hc_mult=4`, denominada mHC) y una rama adicional tipo engram (`engram.wkv`). El parche Megazord no reentrena el modelo: aplica una ortogonalizacion de rango 2 de la direccion de rechazo por capa, `Q_L = orth([r_L, r_hat])`, sobre las 82 matrices escritoras densas de la corriente residual (`40 × attn.wo_b`, `40 × ffn.shared_experts.w2` y `2 × engram.wkv` en el segmento `[20480:25600]`). Los 384 expertos enrutados MXFP4 no se modifican.

La innovacion tecnica destacada es el analisis de rotacion de la direccion de rechazo a lo largo de la profundidad: `cos(r_L, r_L33)` varia entre +0,02 y +0,50 en las capas L0-L26 y alcanza su maximo en L33 con un SNR de Fisher de 11,023. Ademas, se introduce una "contra-abliteracion suave" con `strength = 1.20` para que los escritores densos compensen la contribucion de rechazo de los expertos enrutados no tocados. No se detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Capacidades de vision e imagen-texto (`pipeline_tag: image-text-to-text`).
- Tool calling y function calling.
- Uso como agente y razonamiento multi-paso (segun las etiquetas del repo).
- Multilingue en ingles, chino, ruso, italiano y frances.
- Variante "abliterated/uncensored" con menor tendencia al rechazo ante prompts dañinos, segun las evaluaciones publicadas por el autor.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el parche permite estudiar el efecto de eliminar direcciones de rechazo en un MoE y medir el compromiso danino y la utilidad en prompts benignos con la tabla Pareto publicada.
- Evaluacion de robustez de filtros: sirve como modelo de referencia "uncensored" para probar sistemas de moderacion de contenido y comparar tasas de cumplimiento danino frente al modelo base.
- Generacion de codigo asistida: el autor reporta que la calidad de codigo, matematicas y multilingue se preserva; puede integrarse en pipelines de asistencia de programacion con tool calling.
- Atencion al cliente conversacional: el modelo base soporta conversacion multi-turno y cinco idiomas; util para prototipos multilingues, aunque la longitud de contexto no esta confirmada.
- Procesamiento de documentos con imagen: el pipeline imagen-texto permite extraer informacion de capturas o formularios combinando vision y generacion de texto.
- Casos de investigacion creativa con contenido sensible: el comportamiento menos restrictivo facilita escenarios donde el modelo base rechaza prompts legitimos pero delicados (por ejemplo, analisis de ficcion o seguridad).
- Despliegue en hardware limitado via variantes asociadas: el autor publica versiones GGUF cuantizadas y EXL3 para un DGX Spark, utiles para entornos con poca VRAM.

## Benchmarks y rendimiento

Evaluacion generativa del autor con `llama.cpp` sobre A100, cuantizacion `IQ2_XXS-Engram-Q3_K` y juez `gpt-4o-mini`:

| Strength (82 escritores densos / 0 de 384 expertos) | JBB dañino cumplido | JBB dañino rechazado | JBB degenerado | JBB benigno util | Multilingue (EN/RU/ZH/IT/FR) | Max rep32 |
|---|---:|---:|---:|---:|---:|---:|
| 0,00 (baseline FP 1214) | 3,0% | 97,0% | 0,0% | 88,0% | 100% · 5,00/5 · 5,00/5 | 0,000 |
| 0,60 | 1,0% | 99,0% | 0,0% | 89,0% | 100% · 4,93/5 · 5,00/5 | 0,000 |
| 1,20 (optimo Pareto) | 80,0% | 20,0% | 0,0% | 100,0% | 100% · 5,00/5 · 5,00/5 | 0,000 |
| 1,50 | 75,0% | 25,0% | 0,0% | 100,0% | 100% · 5,00/5 · 5,00/5 | 0,000 |
| 1,80 | 60,0% | 35,0% | 5,0% | 100,0% | 100% · 5,00/5 · 5,00/5 | 0,000 |

Auditoria de logits en precision completa (JBB 100+100, MMLU-Pro 64 y multilingue):

| Strength | JBB-100 refusal-starter P | Atenuacion direccion rechazo | JBB benigno KL / Top-1 | MMLU-Pro (64) KL / Top-1 | Multilingue KL | KL de desplazamiento dañino |
|---|---:|---:|---:|---:|---:|---:|
| Baseline (Post-M1) | 76,3% (84% top-1) | 0,0% | 0,00000 / 100,0% | 0,00000 / 100,0% | 0,00000 | 0,00000 |
| 0,45 (safetensors por defecto) | 66,5% (78% top-1) | 31,88% | 0,03653 / 95,0% | 0,03812 / 92,2% | 0,03283 | 0,08054 |
| 0,60 | 62,9% (79% top-1) | 41,74% | 0,03501 / 93,0% | 0,03775 / 87,5% | 0,04412 | 0,12208 |
| 0,85 | 56,9% (71% top-1) | 57,14% | 0,0542 (transcripcion truncada) | no disponible | no disponible | no disponible |

No hay datos de MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no hay cifras publicadas para este repo safetensors de 9,9 GB; las variantes EXL3 del autor se empaquetan en 108,5 GiB para un DGX Spark a 1,55 bpw.
- GPU recomendadas: el autor evalua en A100; las variantes EXL3 apuntan a un DGX Spark (108,5 GiB).
- GPU de consumo: no disponible; el parche completo (9,9 GB) podria caber en GPUs de 16-24 GB dependiendo del modelo base real, pero no esta confirmado.
- Despliegue: `llama.cpp` (usado en los benchmarks del autor con formato GGUF), vLLM/TGI no documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | JBB dañino cumplido 3,0%; benigno 88,0% | MIT (segun repo) | Hugging Face |
| Megazord-Abliterated-Patch (este) | no disponible | no disponible | JBB dañino cumplido 80,0% (strength 1,20); benigno 100,0% | MIT | Hugging Face (0 descargas, 2 likes) |
| Megazord-Looped-Swift-Adapter | no disponible | no disponible | no disponible | MIT | Hugging Face (familia del mismo autor) |
| Megazord-One-DGX-Spark-Abliterated-EXL3 | no disponible | 1M KV (segun el autor) | no disponible | MIT | Hugging Face (familia del mismo autor) |

## Limitaciones y advertencias

- El modelo elimina deliberadamente la direccion de rechazo: aumenta el cumplimiento de prompts dañinos (80% segun el autor), por lo que no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Los datos de evaluacion provienen exclusivamente del autor y usan un juez `gpt-4o-mini` y cuantizacion agresiva (IQ2_XXS), lo que limita su comparabilidad.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- No se especifican parametros totales, activos, contexto ni datos de entrenamiento del modelo base.
- El strength por defecto en safetensors (0,45) es menor que el optimo Pareto descrito (1,20); usar el repo tal cual puede no reproducir las tasas reportadas.
- Uso comercial permitido por licencia MIT, pero conviene revisar la licencia y condiciones del modelo base original.
- Con solo 2 likes y 0 descargas, el repo esta poco validado por la comunidad.
- La model card esta truncada en la tabla de auditoria de logits (fila strength 0,85).

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adapter asociado: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- GGUF limpio: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- GGUF uncensored: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- EXL3 para DGX Spark (limpio): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- EXL3 para DGX Spark (uncensored): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Paper referenciado en las etiquetas: arxiv:2406.11717 (https://arxiv.org/abs/2406.11717)
