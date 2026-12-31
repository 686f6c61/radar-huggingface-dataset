# SixVolts/Inkling-2-Mini-Q4_K_XL-Swift-Repack-GGUF

## Resumen

Inkling-2-Mini-Q4_K_XL-Swift-Repack-GGUF es un repack cuantizado en formato GGUF del modelo Swift-Inkling-2-Mini de UkisAI, que a su vez es una destilación de Inkling 2 Mini de Thinking Machines Lab. El modelo base es un transformer MoE de 26.070.390.272 parámetros totales distribuido en un checkpoint de precisión mixta: expertos MoE en NVFP4 (capas 0 a 19) y MXFP8 (capas 20 a 23), proyecciones de atención, embeddings y LM head en BF16, y routers, queries de atención residual y controladores de bucle en F32.

La aportación de este repack es evitar la doble cuantización que sufren los cuantizados GGUF estándar como Q4_K_M. En lugar de de-cuantizar los pesos NVFP4 a BF16 y volver a cuantizarlos a Q4_K, repackea las capas 0 a 19 de forma sin pérdida (NVFP4 a NVFP4, incluyendo sus tensores `.scale`) y cuantiza solo los pesos MXFP8/BF16 a Q8_0 con la imatrix de Unsloth. El resultado es un archivo de 17,62 GB frente a los 18,66 GB del Q4_K_M, con una perplejidad algo menor en WikiText-2 (6,8018 frente a 6,8325).

Es relevante porque demuestra una vía práctica para preservar pesos nativos de baja precisión (NVFP4) en el ecosistema llama.cpp sin degradar la calidad, y porque el modelo incluye un drafter especulativo DSpark opcional que acelera la decodificación aproximadamente 1,7 veces en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`inkling2_loop`), atención residual y controladores de bucle |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (según el ejemplo de despliegue con `-c 65536`; no confirmado como máximo oficial) |
| Tipos de cuantizacion | NVFP4 (lossless en capas 0 a 19), Q8_0, BF16, F32; archivo principal etiquetado UD-Q4_K_XL; drafter DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como origen base) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una arquitectura denominada `inkling2_loop`, que incorpora mecanismos de bucle (loop controllers) y consultas de atención residual. Los 24 bloques se distribuyen así: las capas 0 a 19 contienen expertos MoE (`w13`, `w2`) en NVFP4 nativo; las capas 20 a 23 en MXFP8; las proyecciones de atención (q, k, v, output, gate, rel), los embeddings y el LM head están en BF16; y los routers (`ffn_gate_inp`), las normas, las convoluciones, los clips, los controladores de bucle y los tensores `.scale` están en F32. Hay además tensores `attn_sink_proj` en las 24 capas y proyecciones convolucionales de k y v en las capas 5, 11, 17 y 23.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF o DPO. UkisAI realizó una destilación del modelo original de Thinking Machines Lab mejora en el proceso de razonamiento (etiquetas think), según indica la model card. El repack de SixVolts no reentrena: usa `convert_hf_to_gguf.py --outtype auto` y `llama-quantize` con `imatrix_unsloth.gguf`, repackeando 744 tensores en total. El drafter DSpark opcional proviene de `mtp.safetensors`, idéntico byte a byte entre el modelo de UkisAI y el original de Thinking Machines.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repo).
- Razonamiento con modo de pensamiento eficiente en tokens (tags `reasoning`, `efficient-thinking`, `token-efficient`; etiquetas think en el modelo base).
- Capacidad multimodal de visión si se empareja con `mmproj-Swift-Inkling-2-Mini-BF16.gguf` mediante `--mmproj`.
- Decodificación especulativa con el drafter DSpark (`--spec-type draft-dspark`).
- Soporte de plantillas de chat vía `--jinja` en llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Idiomas concretos: no disponible.

## Casos de uso

- Despliegue local de razonamiento en estación de trabajo: con 17,62 GB el modelo cabe en GPU consumer de 24 GB (RTX 4090) o en Apple Silicon unificado, y su modo de pensamiento eficiente en tokens reduce el coste por consulta.
- Servidor de chat multi-turno: llama-server con `--jinja` y ventana de 65.536 tokens permite conversaciones largas con historial extenso y plantillas de chat.
- Aceleración de la decodificación en Apple Silicon: el drafter DSpark Q8_0 (504 MB) ofrece aproximadamente 1,7 veces más velocidad de decodificación según la model card, útil en asistentes interactivos locales.
- Integración con llama.cpp en pipelines de texto: al estar en formato GGUF compatible con llama.cpp mainline (`inkling2_loop`), puede insertarse en flujos existentes sin conversión adicional.
- Evaluación de cuantización: el repositorio sirve como referencia para comparar la calidad de un repack NVFP4 nativo frente a Q4_K_M (perplejidad y KLD medidos).
- Aplicaciones con entrada de imagen: emparejado con el mmproj BF16 de UkisAI, permite tareas de visión-lenguaje en local.
- Investigación sobre destilación y razonamiento token-eficiente: el modelo base de UkisAI está pensado para reducir tokens de pensamiento, útil en estudios de eficiencia.

## Benchmarks y rendimiento

Mediciones de `llama-perplexity` sobre `wikitext-2-raw/wiki.test.raw` (`-c 512 --chunks 40`, 10.240 tokens puntuados):

| Modelo | Tamano | PPL WikiText-2 | ΔPPL | KLD medio | Top-1 coincidente |
|---|---:|---:|---:|---:|---:|
| Swift-Inkling-2-Mini-UD-Q4_K_XL.gguf (este repo) | 17,62 GB | 6,8018 ± 0,1677 | base | base | base |
| ukisai/Swift-Inkling-2-Mini-GGUF Q4_K_M | 18,66 GB | 6,8325 ± 0,1689 | +0,0307 ± 0,0103 | 0,00780 ± 0,00026 | 96,09% ± 0,19% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 17,62 GB (16,41 GiB); añadir 504 MB si se usa el drafter DSpark. Con overhead de contexto (65.536 tokens) se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o superior; A100/H100 sobran para este tamaño.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090) y en Apple Silicon con memoria unificada de 32 GB o más; con 24 GB unificados puede quedar justo con contexto largo.
- Opciones de despliegue: llama.cpp mainline (requiere soporte `inkling2_loop` y `draft-dspark`), llama-server, llama-quantize; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: solo se indica aproximadamente 1,7 veces más velocidad de decodificación con DSpark en Apple Silicon; no hay cifras absolutas de tokens por segundo.
- Opciones de llama-server en la model card: `-ngl 99 -fa on -c 65536 --temp 1.0 --top-p 1.0 --top-k 0 --min-p 0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repack (UD-Q4_K_XL) | 26.070.390.272 | 65.536 (según uso) | GGUF | Apache 2.0 | NVFP4 lossless en capas 0-19; 17,62 GB |
| ukisai/Swift-Inkling-2-Mini-GGUF Q4_K_M | 26.070.390.272 | no disponible | GGUF | Apache 2.0 | Doble cuantización; 18,66 GB; PPL 6,8325 |
| ukisai/Swift-Inkling-2-Mini | 26.070.390.272 | no disponible | safetensors (mixto NVFP4/MXFP8/BF16/F32) | Apache 2.0 | Modelo base de la destilación |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors mixto | no disponible en la información | Modelo original de Thinking Machines Lab |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF | no disponible en la información | Receta UD-Q4_K_XL e imatrix de referencia |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación de seguridad.
- Riesgo de alucinación no cuantificado; como cualquier modelo de razonamiento con modo de pensamiento, puede generar cadenas de razonamiento incorrectas.
- Requiere una versión de llama.cpp mainline con soporte específico para `inkling2_loop` y `draft-dspark`; no funcionará en builds antiguas.
- La visión requiere descargar un mmproj separado (`mmproj-Swift-Inkling-2-Mini-BF16.gguf`); no está incluida en este repo.
- El drafter DSpark está etiquetado como opcional y solo tiene mediciones de velocidad en Apple Silicon.
- Los parámetros activos del MoE no están disponibles, por lo que no se puede estimar el coste computacional real por token.
- La longitud máxima de contexto oficial no está confirmada; el valor de 65.536 proviene del ejemplo de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE y las condiciones del modelo base de Thinking Machines.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del repack.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SixVolts/Inkling-2-Mini-Q4_K_XL-Swift-Repack-GGUF
- Modelo base (destilación): https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repo GGUF de UkisAI: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Repo GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
