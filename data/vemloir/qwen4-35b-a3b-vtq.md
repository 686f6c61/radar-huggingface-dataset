# Vemloir/Qwen4-35B-A3B-VTQ

## Resumen

Qwen4-35B-A3B-VTQ es un conjunto de checkpoints cuantizados del modelo Qwen4-35B-A3B (Qwen), publicados por el usuario Vemloir. No se trata de un modelo entrenado desde cero, sino de una reempaquetadura del modelo base en el formato propietario `.vtq` v2, una variante de cuantizacion por trellis (trellis quantization) con codebooks de 22 formatos y rotacion Kronecker Inner-DCT. El autor lo distribuye en nueve ramas de bits por peso (bpw) entre 2,50 y 6,00, cada una con su propio fichero autocontenido, recipe y manifest.

El modelo base declarado tiene 35,04 mil millones de parametros en el cuerpo central (core body) mas 21,79 mil millones en parametros auxiliares, lo que sugiere una arquitectura MoE con componentes adicionales como vision, MTP y PLE. La cuantizacion se aplica sobre el cuerpo de texto (embed_tokens, lm_head y las 40 capas del decodificador), mientras que las secciones auxiliares se mantienen en INT8 simetrico por fila con un tamano fijo de 23,23 GB por fichero.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantizacion poco comun (VTQ con GPTQ-2D de dos lados y asignacion DP por slice segun distorsion Row-Fisher); por otro, permite evaluar el coste real de desplegar un modelo de ~35B con contexto muy largo (hasta 200.064 tokens en calibracion) en hardware modesto, aunque el tamano minimo del fichero (34,19 GB) sigue siendo elevado por las secciones auxiliares en INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida del nombre A3B y de la presencia de router, GDN y MTP); detalles exactos no disponibles |
| Parametros totales | 35,04 B en cuerpo central + 21,79 B auxiliares (total ~56,83 B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3 B activos, sin confirmar) |
| Longitud de contexto | no disponible en la model card; la calibracion uso secuencias de hasta 200.064 tokens |
| Tipos de cuantizacion | VTQ `.vtq` v2 trellis con codebooks VTQ_225 a VTQ_600; INT8 simetrico por fila para secciones auxiliares; BF16 para tensores de politica (normas, routers, GDN conv1d/scalars, hyper_connection_mixer, indexer.index_qk_proj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vtq` v2 autocontenido (84.067 tensores, 22 formatos de codebook), acompanado de `*-recipe.json` y `*-vtq-manifest.json`; no hay safetensors ni GGUF publicados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) segun la nomenclatura A3B, con 40 capas de decodificador en el cuerpo central. La model card del cuantizador menciona componentes especificos que confirman una arquitectura hibrida: `attn_hyper_connection`, `mlp_hyper_connection`, `hyper_connection_mixer`, `indexer.index_qk_proj`, `GDN conv1d/scalars` (probablemente Gated Delta Net) y `mtp.*` (multi-token prediction). Tambien incluye un modulo de vision (`model.visual.*`) y una PLE (probablemente positional/language embedding) con matriz `[160003584, 128]`.

El proceso de cuantizacion, no de entrenamiento, es lo relevante aqui. Se uso VTQ + YAQA Sketch-A (`vtq-sketcha-2d`): GPTQ-2D de dos lados con 5 salidas, mezcla KL-ponderada de `H_in`, y asignacion DP por slice segun perfil de distorsion Row-Fisher. La calibracion empleo 2.069.209 tokens en 344 secuencias de hasta 200.064 tokens, extraidas del corpus de auto-calibracion Qwen3.8-Flash-Next (agents, chat, multimodal) y re-tokenizadas con el tokenizer de Qwen4. Los tensores de politica (normas, routers, proyecciones QK del indexer, conv1d de GDN) se preservan en BF16 para no degradar el enrutamiento ni la estabilidad numerica. No hay informacion sobre el entrenamiento original del modelo base (tokens, RLHF, DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones especificas tras la cuantizacion.
- Codigo y matematicas: presumiblemente soportadas por el modelo base; sin benchmarks publicados en esta ficha.
- Vision: el checkpoint incluye el modulo `model.visual.*` en INT8, por lo que se espera soporte multimodal de imagen, aunque no se detalla en la model card.
- Tool calling / function calling: no documentado explicitamente en la model card; depende del modelo base.
- Agentes y razonamiento multi-paso: el corpus de calibracion incluye datos de tipo "agents", lo que sugiere que el modelo base esta orientado a uso agentico.
- Capacidades multilingues: no disponibles.
- Modo thinking: no se menciona en la documentacion; no se confirma.
- Multi-token prediction (MTP): presente en el checkpoint (`mtp.*` en INT8), lo que puede habilitar decodificacion especulativa si el runtime lo soporta.

## Casos de uso

- Despliegue de un modelo de ~35B en una sola GPU de 48 GB: la rama `2.50bpw` ocupa 34,19 GB en disco, por lo que cabe en una A6000, L40S o RTX 6000 Ada con margen para KV cache corta. Util para prototipado e investigacion sin cluster.
- Investigacion en cuantizacion extrema: las nueve ramas (2,50 a 6,00 bpw) permiten estudiar la curva calidad-vs-bits de un mismo modelo con el mismo calibrado, algo poco habitual en el ecosistema abierto.
- Evaluacion de formatos `.vtq`: util para desarrolladores que quieran comparar trellis quantization frente a GGUF/AWQ/GPTQ en tareas de codigo y agentes, dado que el autor publica recipe y manifest por rama.
- Servicio de inferencia con contexto largo: la calibracion con secuencias de 200.064 tokens sugiere que el modelo base maneja ventanas muy grandes; util para resumen de documentos extensos, analisis de repositorios o conversaciones multi-turno largas, siempre que el runtime soporte el formato.
- Pipelines multimodales en produccion con presupuesto ajustado: al incluir vision en INT8 y mantener el cuerpo en bpw bajos, la rama `3.50bpw` (38,57 GB) puede servir para tareas de image captioning o VQA en una sola GPU de 48 GB.
- Reproducibilidad y auditoria: los SHA256 por rama y los ficheros `*-recipe.json` permiten verificar integridad y reconstruir el proceso, util en entornos regulados donde se exige trazabilidad del pipeline de cuantizacion.
- Fine-tuning ligero sobre el checkpoint cuantizado: no recomendado en general, pero posible si el runtime permite de-cuantizar a BF16, util para experimentos de investigacion sobre el efecto del ruido de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 34 GB (rama `2.50bpw`) y 50 GB (rama `6.00bpw`) solo para pesos; anadir KV cache segun longitud de contexto (no disponible el numero de cabezas ni dimensiones, por lo que no se puede calcular).
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB, A6000 48 GB. Para la rama `2.50bpw` podria intentarse en RTX 4090 24 GB solo si el runtime permite offload parcial a CPU/RAM, ya que los pesos superan la VRAM.
- Cabe en consumer GPU: no de forma completa en ninguna consumer actual (RTX 4090 24 GB, RTX 5090 32 GB) salvo con offload o con las secciones auxiliares movidas a RAM.
- Opciones de despliegue: el formato `.vtq` v2 no es estandar; requiere el runtime VTQ del autor (no enlazado en la model card). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI. Sin runtime compatible, el checkpoint no es utilizable directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VTQ (2.50-6.00 bpw) | 35,04 B cuerpo + 21,79 B aux | no disponible | `.vtq` v2 | Apache 2.0 | Hugging Face, runtime VTQ requerido |
| Qwen4-35B-A3B (base) | 35,04 B cuerpo + 21,79 B aux | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B (generacion anterior) | ~30 B totales, ~3 B activos | 128 K (tipico) | safetensors, GGUF, AWQ | Apache 2.0 | Amplia, multiples runtimes |
| Mixtral 8x7B | 46,7 B totales, 12,9 B activos | 32 K | safetensors, GGUF | Apache 2.0 | Amplia |

La comparativa es aproximada: no hay datos publicos de Qwen4 en la informacion proporcionada, y el formato `.vtq` limita la comparabilidad practica frente a GGUF/AWQ, que cuentan con ecosistema maduro.

## Limitaciones y advertencias

- Formato propietario: `.vtq` v2 no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estandar; sin el runtime VTQ del autor, el checkpoint es inutilizable.
- Tamano minimo elevado: incluso la rama `2.50bpw` ocupa 34,19 GB por las secciones auxiliares INT8 fijas de 23,23 GB, lo que anula parte del ahorro de la cuantizacion agresiva.
- Perdida de calidad no medida: el autor no publica benchmarks ni evaluaciones de perplejidad por rama; se desconoce el impacto real en tareas de codigo, matematicas o agentes.
- Riesgo de alucinacion: no evaluado en esta cuantizacion; se hereda del modelo base, sin datos publicos.
- Sesgos: no documentados; dependen del modelo base y del corpus de calibracion (Qwen3.8-Flash-Next), que puede introducir sesgos de dominio.
- Idiomas: no se especifican; no se puede garantizar soporte multilingue mas alla del ingles sin evaluacion.
- Licencia: Apache 2.0 permite uso comercial, pero el formato de empaquetado y la ausencia de runtime publico pueden impedir el despliegue en produccion.
- Fecha de creacion futura (2026-12-04): la model card parece generada de forma sintetica o anticipada; conviene verificar la autenticidad del checkpoint y del modelo base antes de usarlo.
- Rama de test archivadas (`3.00bpw-test`, `4.00bpw-test`): no usar en produccion segun el propio autor.
- Cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vemloir/Qwen4-35B-A3B-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama de ejemplo (4.00 bpw): https://huggingface.co/Vemloir/Qwen4-35B-A3B-VTQ/tree/4.00bpw
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
