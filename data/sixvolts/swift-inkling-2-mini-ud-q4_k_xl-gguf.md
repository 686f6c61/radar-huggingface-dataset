# SixVolts/Swift-Inkling-2-Mini-UD-Q4_K_XL-GGUF

## Resumen

Swift-Inkling-2-Mini-UD-Q4_K_XL-GGUF es un repack cuantizado en formato GGUF del modelo Swift-Inkling-2-Mini, desarrollado por UkisAI como destilado del Inkling 2 Mini original de Thinking Machines Lab. Este repositorio, mantenido por SixVolts, aplica la receta de cuantizacion por tensor `UD-Q4_K_XL` de Unsloth para llama.cpp, pero con una diferencia tecnica clave: en lugar de descomprimir los pesos nativos NVFP4 a BF16 y recuantizarlos a Q4_K (como hacen las cuantizaciones estandar), repackea directamente los expertos MoE de las capas 0 a 19 de forma sin perdida de NVFP4 a NVFP4.

El modelo base tiene 26.070.390.272 parametros totales y un backbone de 24 capas con arquitectura MoE (`inkling2_loop`) orientado a razonamiento con thinking eficiente en tokens. Segun las mediciones del autor con llama-perplexity sobre WikiText-2, este repack obtiene una perplejidad de 6.8018 ± 0.1677 frente a 6.8325 ± 0.1689 del `Q4_K_M` de UkisAI, con un tamano de 17.62 GB frente a 18.66 GB (1,04 GB menos). Incluye ademas un drafter especulativo opcional DSpark en Q8_0 (504 MB) que acelera la decodificacion aproximadamente 1,7 veces en Apple Silicon.

La relevancia actual radica en que demuestra una tecnica practica para evitar doble cuantizacion en modelos que se distribuyen con pesos nativos de baja precision (NVFP4, MXFP8), reduciendo prerrequisitos de VRAM sin degradar la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (backbone `inkling2_loop`, 24 capas; tokens de capa, routers y controladores de loop en F32) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo de llama-server usa `-c 65536`) |
| Tipos de cuantizacion | NVFP4 (40 tensores nativos, capas 0-19), Q8_0 (154 tensores), BF16 (32 tensores), F32 (518 tensores); drafter DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), 744 tensores en total |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 24 capas (`inkling2_loop`). El checkpoint original distribuido por Thinking Machines Lab y el destilado de UkisAI usan precision mixta nativa: las capas 0 a 19 contienen los expertos MoE (`w13`, `w2`) en NVFP4, las capas 20 a 23 en MXFP8, las proyecciones de atencion, embeddings y LM head en BF16, y routers, queries de atencion residual y controladores de loop en F32.

El repack de SixVolts convierte desde los safetensors de `ukisai/Swift-Inkling-2-Mini` con `convert_hf_to_gguf.py --outtype auto`, repackea de forma sin perdida los expertos NVFP4 -> NVFP4 (incluyendo sus tensores `.scale`) y cuantiza solo los pesos MXFP8/BF16 a Q8_0 mediante `llama-quantize` con la imatrix de Unsloth (`imatrix_unsloth.gguf`). El resultado reproduce tensor a tensor la distribucion de `unsloth/Inkling-2-Mini-GGUF UD-Q4_K_XL`. Adicionalmente se incluye el drafter especulativo DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`, 504 MB), procedente de `mtp.safetensors`, identico byte a byte entre UkisAI y Thinking Machines.

No se dispone de informacion publicada en el repositorio sobre composicion del dataset de entrenamiento, numero de tokens ni detalles de RLHF/DPO. El modelo apunta a un modo de razonamiento con thinking eficiente en tokens segun los tags del repositorio.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag `conversational`).
- Razonamiento con modo de pensamiento eficiente en tokens ("efficient-thinking", "token-efficient").
- Soporte multimodal de vision: el autor indica que es posible emparejarlo con `mmproj-Swift-Inkling-2-Mini-BF16.gguf` (disponible en `ukisai/Swift-Inkling-2-Mini-GGUF`) y pasarlo a llama-server con `--mmproj`.
- Decodificacion especulativa mediante el drafter DSpark incluido (mejora de velocidad, no capacidad nueva).
- Compatibilidad con llama.cpp mainline, incluyendo `--jinja` para plantillas de chat, `-fa on` (flash attention) y `-ngl 99` (offload completo).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles.
- Tool calling y function calling: no disponible (no se menciona en la informacion del repositorio, aunque el soporte `--jinja` de llama.cpp puede habilitarlo si la plantilla lo contempla).

## Casos de uso

- Inferencia local en equipos con GPU de 24 GB o superiores: el GGUF de 17,62 GB cabe en una RTX 4090 o, con offload parcial, en GPUs de 16 GB, permitiendo ejecutar un modelo de 26 B parametros en hardware de consumo.
- Servidores con llama-server para chat multiusuario: el modelo expone texto y razonamiento con plantilla Jinja (`--jinja`), y el drafter DSpark reduce la latencia de decodificacion (1,7 veces mas rapido en Apple Silicon), lo que lo hace viable para asistentes interactivos.
- Tareas de razonamiento con presupuesto de tokens ajustado: los tags indican thinking eficiente, mediante el cual el modelo puede responder sin cadenas de pensamiento largas, adecuado para aplicaciones sensibles a latencia o coste de tokens.
- Analisis de imagenes en local: emparejado con el `mmproj` en BF16, puede usarse en llama-server con `--mmproj` para tareas de comprension visual integradas en conversaciones multinivel.
- Despliegue en Apple Silicon: la receta de Unsloth y la cuantizacion UD-Q4_K_XL estan optimizadas para llama.cpp en macOS, y el uso con el drafter DSpark es especialmente ventajoso en ese entorno.
- Investigacion sobre cuantizacion de modelos con pesos nativos NVFP4: este repack sirve como referencia reproducible para comparar doble cuantizacion (Q4_K_M) frente a repack sin perdida (NVFP4 -> NVFP4), con datos de PPL y KLD publicados.
- Evaluacion de calidad mediante llama-perplexity: el autor documenta las comandos y resultados exactos (`-c 512 --chunks 40`, 10.240 tokens puntuados), util para validar otras cuantizaciones sobre el mismo modelo.

## Benchmarks y rendimiento

Calidad medida por el autor con `llama-perplexity` sobre `wikitext-2-raw/wiki.test.raw` (`-c 512 --chunks 40`, 10.240 tokens puntuados):

| Modelo | Tamano | WikiText-2 PPL | Delta PPL | Mean KLD | Mismo top-1 |
|---|---:|---:|---:|---:|---:|
| `Swift-Inkling-2-Mini-UD-Q4_K_XL.gguf` (este repo) | 17,62 GB | 6,8018 ± 0,1677 | base | base | base |
| `ukisai/Swift-Inkling-2-Mini-GGUF` `Q4_K_M` | 18,66 GB (+1,04 GB) | 6,8325 ± 0,1689 | +0,0307 ± 0,0103 | 0,00780 ± 0,00026 | 96,09% ± 0,19% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia con este GGUF: ~17,6 GB de pesos (16,41 GiB) mas overhead de contexto KV. El autor recomienda `-c 65536` en llama-server; el overhead de KV dependera de esa longitud y de la arquitectura, no cuantificado en la informacion disponible.
- GPU recomendadas: GPUs consumer o pro con 24 GB o mas (por ejemplo, RTX 4090, aunque no se confirma en la informacion); en Apple Silicon se ha medido el beneficio del drafter DSpark, sin especificar el chip concreto.
- Cabe en GPU consumer de 24 GB con offload completo (`-ngl 99`). En 16 GB requeriria offload parcial y/o reduccion de contexto; no hay datos publicados.
- Opciones de despliegue: llama.cpp mainline con soporte `inkling2_loop` y `draft-dspark` (imprescindible), llama-server con `--jinja`, `-fa on`; la model card no menciona vLLM, Ollama ni TGI para este repo.
- Latencia y throughput: el unico dato publicado es la mejora de aproximadamente 1,7 veces en velocidad de decodificacion con DSpark en Apple Silicon. No hay cifras absolutas de tokens/s.
- Drafter opcional `dspark-Inkling-2-Mini-Q8_0.gguf`: 504 MB adicionales (481 MiB).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Calidad (PPL WikiText-2) | Licencia | Observaciones |
|---|---|---:|---:|---|---|
| `SixVolts/Swift-Inkling-2-Mini-UD-Q4_K_XL-GGUF` (este) | GGUF (NVFP4 + Q8_0 + BF16 + F32) | 17,62 GB | 6,8018 ± 0,1677 | Apache 2.0 | Repack sin perdida NVFP4->NVFP4 |
| `ukisai/Swift-Inkling-2-Mini-GGUF` `Q4_K_M` | GGUF | 18,66 GB | 6,8325 ± 0,1689 | Apache 2.0 | Requantiza desde BF16; +1,04 GB; +0,0307 PPL |
| `ukisai/Swift-Inkling-2-Mini` (base) | safetensors (mixed precision) | no disponible | no disponible | Apache 2.0 | Checkpoint original en NVFP4/MXFP8/BF16/F32 |
| `thinkingmachines/Inkling-2-Mini` | safetensors | no disponible | no disponible | no disponible | Modelo original sin destilar; mismo `mtp.safetensors` |

No disponible: comparativas con modelos de la misma categoria fuera de la familia Inkling.

## Limitaciones y advertencias

- Requiere una build mainline de llama.cpp compatible con `inkling2_loop` y `draft-dspark`; builds antiguas o distribuciones empaquetadas (Ollama, interfaces sin actualizar) pueden no cargar el modelo.
- La cuantizacion a Q8_0 de los pesos MXFP8/BF16 y la retencion de F32 en routers/normas/controladores implica que el archivo pesa 17,62 GB; no es una cuantizacion agresiva tipo 4 bits.
- La perplejidad medida siendo la referencia del autor, no hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K).
- Riesgo de alucinacion y sesgos: no disponibles en la informacion publicada.
- Idiomas soportados: no disponibles; se desconoce si el modelo maneja bien el castellano u otras lenguas.
- El soporte de vision requiere descargar por separado `mmproj-Swift-Inkling-2-Mini-BF16.gguf` de otro repositorio; no esta incluido en este.
- El drafter DSpark acelera la decodificacion, pero con `--spec-draft-n-max 3` puede alterar ligeramente la distribucion de salida; conviene validar en tareas criticas.
- Licencia Apache 2.0: uso comercial permitido, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio base para atribuciones.
- Los tags incluyen `nvfp4`, pero puede que en ciertas GPUs que no soportan NVFP4 nativamente estos pesos se conviertan en runtime con coste de memoria o velocidad; no hay datos publicados al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SixVolts/Swift-Inkling-2-Mini-UD-Q4_K_XL-GGUF
- Modelo base destilado: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta e imatrix: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Drafter DSpark (Mainline Support): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF/tree/main/Mainline_Support
- `mmproj` de vision: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
