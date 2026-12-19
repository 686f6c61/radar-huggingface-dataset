# underlotus/Qwen3.8-Flash-Next-Heretic-ARA-oQ3e-ngram-mtp

## Resumen

`underlotus/Qwen3.8-Flash-Next-Heretic-ARA-oQ3e-ngram-mtp` es una cuantizacion de precision mixta `oQ3e` del modelo `Luni/Qwen3.8-Flash-Next-Heretic-ARA`, que a su vez es una variante "decensored" (Heretic 2.0 ARA) del `Qwen/Qwen3.8-Flash-Next` original de Qwen. El autor, `underlotus`, ha generado el checkpoint con la herramienta oMLX (`v0.8.6rc2`) y lo distribuye en formato MLX/safetensors, orientado a Apple Silicon.

El modelo subyacente es un MoE de 125B parametros totales y 6B activos, con 512 expertos (10 enrutados + 1 compartido), arquitectura hibrida Gated DeltaNet + Qwen Sparse Attention, tabla de embeddings N-gram de 51B parametros y una cabeza MTP de una capa, con 262K tokens de contexto nativo. La cuantizacion oQ3e reduce el backbone a unos 3,762 bits por peso de media (excluyendo la tabla N-gram), pero mantiene la tabla N-gram, la torre de vision y la cabeza MTP en BF16, lo que da un checkpoint total de 151,78 GiB (162,97 GB).

Su relevancia radica en que permite ejecutar en Apple Silicon un MoE de 125B con capacidad multimodal (image-text-to-text) y contexto de 262K, aplicando una cuantizacion agresiva en el backbone pero preservando en precision completa los modulos mas sensibles (vision, N-gram y MTP). La variante Heretic 2.0 ARA reduce los rechazos del modelo base (6/100 frente a 40/100) mediante un LoRA de rango 50 fusionado en capas 16-47.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, 512 expertos (10 enrutados + 1 compartido), 1 capa MTP, tabla de embeddings N-gram |
| Parametros totales | 125,744B en el backbone de lenguaje (180,000B incluyendo N-gram, vision y MTP) |
| Parametros activos | 6B |
| Longitud de contexto | 262K nativo |
| Tipos de cuantizacion | Precision mixta oQ3e: affine 3-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16; media efectiva 3,762 bits/peso (sin N-gram) y 7,243 bits/peso (checkpoint completo) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | qwen-community-1.0 (heredada de Qwen/Qwen3.8-Flash-Next) |
| Formato de pesos | MLX / safetensors |
| Tamano del repo | 163,0 GB |
| Biblioteca | mlx |
| Pipeline | image-text-to-text |
| Modelo base | Luni/Qwen3.8-Flash-Next-Heretic-ARA |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 512 expertos, de los cuales 10 estan enrutados y 1 es compartido, con 125,744B parametros totales y 6B activos. La arquitectura combina Gated DeltaNet (mecanismo de atencion lineal/SSM) con Qwen Sparse Attention, lo que permite manejar el contexto nativo de 262K tokens con un coste computacional inferior al de atencion densa. Ademas, incorpora una tabla de embeddings N-gram de 51,2B parametros, una cabeza MTP (Multi-Token Prediction) de una capa y una torre de vision de 0,449B parametros.

El proceso de cuantizacion se calibro con `oqe_code_multilingual` (768 x 512 tokens adaptativos, 940 entradas de imatrix, 99,97% de cobertura de expertos). La distribucion de bits es: 120,796B en 3-bit affine grupo 64 (67,1% del total), 2,517B en 4-bit grupo 64, 0,241B en 8-bit grupo 128, 4,731B en 8-bit grupo 64 y 51,716B en BF16 (28,7%). La tabla N-gram (51,2B parametros, 102,40 GB) se mantiene integramente en BF16, igual que la torre de vision y la cabeza MTP.

El ajuste Heretic 2.0 ARA (decensoring) se aplico con un LoRA de rango 50 fusionado en las proyecciones de salida de atencion (`self_attn.o_proj`, `linear_attn.out_proj`) y en `mlp.shared_expert.down_proj` de las capas 16 a 47. Segun la model card, este ajuste reduce los rechazos de 40/100 a 6/100 con una divergencia KL de 0,191 en prompts inofensivos. Los expertos enrutados, el router, la cabeza MTP, el codificador de vision, las tablas N-gram, los embeddings y la plantilla de chat no se modificaron.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo (`reasoning_effort`: `xhigh` por defecto, `medium`, `low`) y modo thinking activable mediante `enable_thinking` y `preserve_thinking` en la plantilla de chat oficial de Qwen3.8-Flash-Next.
- Capacidad multimodal image-text-to-text: la torre de vision se conserva en BF16 y el pipeline declarado es `image-text-to-text`.
- Razonamiento multi-paso y modo thinking con etiquetas think segun la plantilla oficial.
- Decodificacion especulativa mediante la cabeza MTP (Multi-Token Prediction) de una capa, preservada en BF16.
- Soporte multilingue: en, zh y multilingue (segun los tags del modelo).
- Capacidad de generacion de codigo y matematicas, heredada del modelo base Qwen3.8-Flash-Next (no se detallan benchmarks en la informacion disponible).
- Comportamiento "uncensored" / abliterated: la variante Heretic 2.0 ARA reduce los rechazos del modelo base (6/100 frente a 40/100).
- No se documenta explicitamente soporte de tool calling ni function calling en la model card; no disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles y chino: el modelo gestiona conversaciones multi-turno con hasta 262K tokens de contexto, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Analisis de documentos extensos con imagenes (image-text-to-text): al conservar la torre de vision en BF16, puede procesar capturas, diagramas o PDFs escaneados junto con texto de gran longitud en una sola ventana de 262K.
- Generacion de codigo en produccion: el modelo base Qwen3.8-Flash-Next esta orientado a codigo; esta cuantizacion permite ejecutarlo en Apple Silicon con un backbone de 3,762 bits/peso para tareas de autocompletado y generacion en local.
- Investigacion en seguridad y alineacion: la variante Heretic 2.0 ARA, con 6/100 rechazos frente a 40/100 del base, es util para estudiar comportamiento abliterated y medir divergencia KL en prompts inofensivos.
- Despliegue local en Apple Silicon para prototipado de agentes: la combinacion de MoE con 6B activos y cuantizacion oQ3e reduce el coste por token frente a un modelo denso equivalente, adecuado para entornos de desarrollo en Mac con memoria unificada alta.
- Evaluacion de decodificacion especulativa con MTP: la cabeza MTP preservada en BF16 permite medir aceleracion de generacion en runtimes que soporten `qwen4_exp`.
- Traduccion y generacion multilingue en/zh: el soporte multilingue y el contexto de 262K facilitan tareas de traduccion de documentos largos con terminologia consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 56,41 GiB (60,57 GB) para backbone de lenguaje + vision + MTP, mas 95,37 GiB (102,40 GB) para la tabla N-gram en BF16; total 151,78 GiB (162,97 GB). El checkpoint completo no cabe en GPUs consumer de 24 GB ni en configuraciones de 128 GB.
- GPU recomendadas: el modelo esta empaquetado para MLX (Apple Silicon), por lo que el hardware objetivo son Mac con memoria unificada de 192 GB o superior (Mac Studio M2 Ultra / M3 Ultra). No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no, dado el tamano total de 151,78 GiB; ni siquiera la parte de backbone (56,41 GiB) cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: requiere un runtime que soporte la arquitectura `qwen4_exp`, como oMLX `v0.8.6rc2+`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| underlotus/Qwen3.8-Flash-Next-Heretic-ARA-oQ3e-ngram-mtp | 180B (125,7B backbone) / 6B activos | 262K | MLX / safetensors, oQ3e (3,762 bits/peso sin N-gram) | qwen-community-1.0 | Variante decensored Heretic 2.0 ARA, vision + MTP en BF16 |
| Luni/Qwen3.8-Flash-Next-Heretic-ARA | 180B (125,7B backbone) / 6B activos | 262K | BF16 | qwen-community-1.0 | Modelo base de esta cuantizacion, sin cuantizar |
| Luni/Qwen3.8-Flash-Next-Heretic-ARA-EXL3 | 180B (125,7B backbone) / 6B activos | 262K | EXL3 | qwen-community-1.0 | Hermano cuantizado en EXL3, orientado a GPUs con ese runtime |
| Qwen/Qwen3.8-Flash-Next | 180B (125,7B backbone) / 6B activos | 262K | BF16 | qwen-community-1.0 | Modelo original de Qwen, sin decensoring |

## Limitaciones y advertencias

- El checkpoint total ocupa 151,78 GiB (162,97 GB), lo que lo hace inviable en la mayoria de equipos; solo es practico en Mac con memoria unificada de 192 GB o superior.
- Requiere un runtime especifico que soporte `qwen4_exp` (oMLX `v0.8.6rc2+`); no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- La variante Heretic 2.0 ARA es "abliterated" / uncensored: reduce los rechazos de 40/100 a 6/100, con una divergencia KL de 0,191 en prompts inofensivos, lo que implica un comportamiento menos alineado que el modelo base y mayor riesgo de generar contenido inapropiado.
- La cuantizacion oQ3e a 3,762 bits/peso de media puede degradar la calidad respecto al BF16 original, especialmente en tareas sensibles a precision; no se han publicado benchmarks que cuantifiquen esta perdida.
- La tabla N-gram de 51,2B parametros se mantiene en BF16 (102,40 GB), lo que domina el tamano del checkpoint y limita el ahorro efectivo de la cuantizacion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del base Qwen3.8-Flash-Next y los del proceso de decensoring.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Restricciones de licencia: la licencia qwen-community-1.0 puede imponer condiciones para uso comercial; debe revisarse el texto completo en el enlace de licencia antes de desplegar en produccion.
- El alcance del recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/underlotus/Qwen3.8-Flash-Next-Heretic-ARA-oQ3e-ngram-mtp
- Modelo base (Heretic ARA BF16): https://huggingface.co/Luni/Qwen3.8-Flash-Next-Heretic-ARA
- Hermano EXL3: https://huggingface.co/Luni/Qwen3.8-Flash-Next-Heretic-ARA-EXL3
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Herramienta oMLX: https://github.com/jundot/omlx
