# nullxgery/gpt-oss-20b-secpatch-sft

## Resumen

`nullxgery/gpt-oss-20b-secpatch-sft` es un adaptador LoRA de ajuste supervisado (SFT) desarrollado por Gery (`@0xGery` / `nullxgery`) sobre el modelo base `openai/gpt-oss-20b`, un transformer de mezcla de expertos (MoE) de 20.900 millones de parametros totales y 3.600 millones activos por token. El adaptador esta especializado en la remediacion automatica de vulnerabilidades de seguridad en codigo Python, cubriendo clases CWE como inyeccion de comandos del sistema operativo (CWE-78), inyeccion SQL (CWE-89), uso de `eval`/`exec` arbitrario (CWE-95), verificacion TLS deshabilitada (CWE-295), hashes criptograficos debiles (CWE-327/328), PRNG insegura (CWE-330) y deserializacion no segura (CWE-502).

Se trata de la primera etapa de un pipeline de post-entrenamiento en dos fases: este adaptador sirve como politica inicial (cold-start) para una segunda etapa de GRPO, publicada como `nullxgery/gpt-oss-20b-secpatch-grpo`. El modelo esta entrenado exclusivamente en ingles y codigo Python, con un dataset de 1.905 tareas de remediacion deduplicadas por SHA-256 contra el conjunto de test.

Su relevancia practica radica en que mejora la tasa de parcheo estricto del modelo base en 8,88 puntos porcentuales (de 47,34% a 56,22%) manteniendo una validez AST del 98,89%, lo que lo hace util para integrarse en pipelines de revision de seguridad automatizada sin sacrificar la estructura sintactica del codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `openai/gpt-oss-20b`); adaptador LoRA sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | 20,9B (modelo base) |
| Parametros activos | 3,6B por token (modelo base) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 3.072 tokens como maximo) |
| Tipos de cuantizacion | MXFP4 nativo en los expertos enrutados del modelo base; adaptador en bf16 |
| Idiomas soportados | Ingles y codigo Python |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/gpt-oss-20b`, un modelo MoE con 20,9B de parametros totales y 3,6B activos por token, con expertos enrutados cuantizados en MXFP4 y salida multicanal Harmony (`analysis` y `final`). El LoRA tiene rango `r=32`, `alpha=64` y `dropout=0,05`, aplicado exclusivamente a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`). Se recomienda cargar el adaptador directamente sobre el modelo base sin llamar a `merge_and_unload()` sobre los bloques MXFP4, y pasar `reasoning_effort="low"` en `apply_chat_template`.

El entrenamiento se realizo sobre el dataset `nullxgery/halo-secpatch-v1` (split `train_sft`, 1.905 ejemplos de remediacion de vulnerabilidades en Python, deduplicados estrictamente por SHA-256 frente al conjunto de test). Se ejecuto en 1x NVIDIA H200 (141 GB HBM3e) mediante Hugging Face Jobs, con optimizador AdamW (`lr=2e-4`, schedule coseno, warmup ratio 0,05, weight decay 0,01), batch efectivo de 16 (`per_device_train_batch_size=2`, `gradient_accumulation_steps=8`), longitud maxima de secuencia de 3.072 tokens en bf16 con gradient checkpointing, y 113 pasos (aproximadamente 1 epoca).

## Capacidades

- Remediacion automatica de vulnerabilidades en Python para las clases CWE-78, CWE-89, CWE-95, CWE-295, CWE-327/328, CWE-330 y CWE-502.
- Preservacion de firmas de funciones y clases, y mantenimiento de validez AST tras el parcheo (98,89% en la evaluacion).
- Generacion de codigo Python completo en un unico bloque de codigo, segun el formato de salida esperado.
- Razonamiento en modo Harmony multicanal (canales `analysis` y `final`) heredado del modelo base.
- Capacidad general de generacion de texto y conversacion (pipeline `text-generation`, `conversational`).
- Capacidad de razonamiento matematico residual del modelo base (GSM8K-100: 92/100), aunque ligeramente degradada respecto al base (95/100).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de seguridad automatizada en CI/CD: el adaptador puede integrarse como paso previo al merge para reescribir funciones Python con vulnerabilidades conocidas, manteniendo firmas publicas y validez AST, lo que reduce el ruido en la revision manual.
- Parcheo de inyeccion SQL en servicios backend: dado un fragmento con consultas construidas por concatenacion, el modelo reescribe la funcion usando parametrizacion, preservando la interfaz de la funcion original.
- Correccion de inyeccion de comandos del sistema operativo: en scripts que invocan `subprocess` con entrada no validada, el modelo puede sustituir la construccion por llamadas seguras con listas de argumentos.
- Eliminacion de `eval`/`exec` arbitrario: util en bases de codigo heredadas donde se detectan usos de evaluacion dinamica, el modelo propone alternativas seguras manteniendo el comportamiento funcional.
- Actualizacion de primitivas criptograficas debiles: reemplazo de MD5/SHA-1 por funciones adecuadas (por ejemplo, `hashlib.sha256` o `bcrypt`/`argon2` segun el contexto) en funciones de hashing de contrasenas.
- Correccion de deserializacion insegura: sustitucion de `pickle.loads` sobre datos no confiables por formatos seguros como JSON, preservando el esquema de datos esperado.
- Generacion de parches candidatos para revision humana: el modelo produce un primer borrador de parche que un ingeniero de seguridad valida antes de aplicarlo, acelerando el ciclo de remediacion.

## Benchmarks y rendimiento

Evaluacion sobre 3 semillas x 150 tareas retenidas (450 ensayos):

| Modelo | Strict pass (%) | Delta vs base | AST valido (%) | Vulnerabilidad eliminada (%) | GSM8K-100 |
|---|---|---|---|---|---|
| `openai/gpt-oss-20b` (base) | 47,34% | — | 99,11% | 70,44% | 95/100 |
| **`gpt-oss-20b-secpatch-sft` (etapa 1)** | **56,22%** | **+8,88 pp** | **98,89%** | **78,22%** | **92/100** |
| `gpt-oss-20b-secpatch-grpo` (etapa 2 final) | 59,78% | +12,44 pp | 99,11% | 81,11% | 96/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 20,9B de parametros, con expertos enrutados en MXFP4; en bf16 requiere aproximadamente 42 GB solo para pesos, mas overhead de activaciones y KV cache. La cuantizacion nativa MXFP4 reduce el peso de los expertos, pero el adaptador se carga en bf16.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento, 141 GB HBM3e), A100 80 GB, H100 80 GB. Para consumer, una RTX 4090 (24 GB) resulta insuficiente en bf16 sin cuantizacion adicional.
- Cabe en GPU consumer: no de forma directa en bf16; requeriria cuantizacion del modelo base a 4 bits (por ejemplo, GGUF Q4) y cargar el adaptador sobre la version compatible.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado), vLLM y TGI para servir el modelo base con el adaptador, llama.cpp/Ollama solo si se dispone de una conversion compatible con el adaptador LoRA (no documentada en la informacion proporcionada).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict pass (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nullxgery/gpt-oss-20b-secpatch-sft` | 20,9B (3,6B activos) | no disponible | 56,22% | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20,9B (3,6B activos) | no disponible | 47,34% | Apache 2.0 | Hugging Face |
| `nullxgery/gpt-oss-20b-secpatch-grpo` | 20,9B (3,6B activos) | no disponible | 59,78% | Apache 2.0 | Hugging Face |

No se dispone de comparacion con otros adaptadores de remediacion de seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y codigo Python; no se garantiza comportamiento en otros lenguajes de programacion ni en otros idiomas.
- Riesgo de alucinacion: puede generar parches sintacticamente validos pero funcionalmente incorrectos; la tasa de parcheo estricto es del 56,22%, por lo que una proporcion significativa de parches no supera la validacion estricta.
- No debe usarse para generacion de exploits, creacion de malware ni despliegue de parches sin revision humana y sin ejecucion de tests de CI.
- El adaptador no debe fusionarse (`merge_and_unload()`) sobre los bloques MXFP4 del modelo base; hacerlo puede corromper los pesos.
- Requiere pasar `reasoning_effort="low"` en `apply_chat_template` para el comportamiento esperado; otros valores pueden alterar la calidad de salida.
- Ligera degradacion en GSM8K respecto al base (92/100 frente a 95/100), lo que sugiere un cierto olvido catastrofico en capacidades generales de razonamiento matematico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `openai/gpt-oss-20b` debe cumplir su propia licencia y terminos.
- El repositorio tiene muy pocas descargas (9) y ningun like, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nullxgery/gpt-oss-20b-secpatch-sft
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset: https://huggingface.co/datasets/nullxgery/halo-secpatch-v1
- Adaptador etapa 2 (GRPO): https://huggingface.co/nullxgery/gpt-oss-20b-secpatch-grpo
- Repositorio GitHub: https://github.com/0xGery/halo
- Writeup interactivo: https://huggingface.co/spaces/nullxgery/halo-writeup
