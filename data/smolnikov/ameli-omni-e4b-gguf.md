# smolnikov/Ameli-Omni-E4B-GGUF

## Resumen

Ameli-Omni-E4B es un modelo multimodal compacto (texto, visión y audio) y bilingüe (ruso e inglés) especializado en tool calling, desarrollado por Smolnikov Research como un fine-tune de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. Se distribuye en formato GGUF cuantizado para su uso con llama.cpp, con cuantizaciones Q4_K_M y Q8_0 calibradas con imatrix, además de proyectores multimodales (mmproj) en BF16 y Q8_0.

El modelo está orientado a asistentes de agentes que necesitan invocar herramientas, mantener conversaciones multi-turno y procesar entradas de imagen y audio. Su relevancia actual radica en que ofrece capacidades de agente y multimodalidad en un tamaño que cabe en GPUs de consumo, con resultados verificados en benchmarks públicos como BFCL v3, IFEval, HumanEval+, GSM8K y MATH-500.

Los pesos completos declarados en metadatos del Hub suman 7.518.069.290 parámetros, y el repositorio ocupa 14,9 GB. La licencia es OpenMDW-1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Nemotron-3.5-Bolt-E4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las evaluaciones se realizaron con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (imatrix, salida/embeddings en Q6_K) y Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base, más allá de indicar que deriva de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` con licencia OpenMDW-1.1. El fine-tune congela el `vision_tower`, el `audio_tower`, `embed_vision` y `embed_audio`, que se preservan bit a bit mediante un merge de safetensors BF16 en streaming, y entrena 258 módulos LoRA bajo `language_model.layers.*`.

El entrenamiento se realizó en dos etapas sobre una NVIDIA L4. La etapa 1 fue SFT en una pasada limpia con 136 pasos (1,0 época, 4.993 ejemplos de entrenamiento y 158 de evaluación con hasta 6.100 tokens), rsLoRA BF16 con r=32 y alpha=32, lr=9e-5, empaquetado BFD y `adamw_8bit`, con un pico de VRAM de 18,04 GB. La mezcla de datos combinó `sft_v6`, `sft_v71`, `Nemotron-SFT-Safety-v2`, `Nemotron-RL-Safety-v1`, `oasst2_ru` y `Nemotron-Terminal-Corpus`, con `sandbox_multiplier=1` (sin duplicados sintéticos). La eval_loss bajó de 0,7423 a 0,6741 y la precisión media por token de 0,8103 a 0,8259.

La etapa 2 consistió en RL con dos fases: 28 pasos de GDPO + LUSPO con `top_entropy_quantile=0.2` (lr=3.0e-6, beta=0.02, 6 generaciones) sobre 1.370 prompts verificables, incluidos 100 prompts de `or-bench-hard-1k`; y 36 pasos de SAPO + GDPO con `top_entropy_quantile=0.2` y RL consciente de la longitud (`loss_type=sapo`, `sapo=(1.0, 1.05)`, agregación multiobjetivo `normalize_then_sum`, lr=5.0e-6, beta=0.015, `max_prompt_length=5120`, `max_completion_length=768`, pico de VRAM de 20,89 GB).

## Capacidades

- Generación de texto y razonamiento en ruso e inglés.
- Procesamiento multimodal: entrada de imagen y de audio mediante proyectores mmproj separados.
- Tool calling y function calling, evaluado en BFCL v3 Non-Live.
- Comportamiento de agente y razonamiento multi-paso, con soporte de formato de razonamiento `deepseek` en llama-server.
- Seguridad en el uso de herramientas: la model card reporta `no_tool_safety: 20/20 (100%)` en ambas cuantizaciones.
- Higiene de salida: valores de 1.0/1.0/1.0/1.0 reportados por el autor.
- Capacidades matemáticas y de código (evaluadas en MATH-500, GSM8K, MGSM, HumanEval+ y MBPP+).
- Seguimiento de instrucciones (IFEval, IFBench).

## Casos de uso

- Asistentes de agente con invocación de herramientas: el modelo puede seleccionar y llamar funciones en flujos de trabajo automatizados, respaldado por un 81,68 % de Macro AST en BFCL v3 Non-Live y un 100 % en `tool_select` sobre Q4_K_M.
- Atención al cliente bilingüe ruso/inglés: gestiona conversaciones multi-turno en ambos idiomas; las evaluaciones se hicieron con ventana de 16.384 tokens, aunque la longitud de contexto oficial no está documentada.
- Procesamiento de documentos con imagen y audio: al incluir proyectores de visión y audio, puede integrarse en pipelines que reciben capturas, escaneos o grabaciones y generan respuestas textuales.
- Generación de código en producción: con un 82,9 % de pass@1 en HumanEval y un 76,8 % en HumanEval+, es adecuado para autocompletado y generación de funciones dentro de pipelines de CI/CD.
- Resolución de problemas matemáticos: el 89,99 % en GSM8K y el 74,8 % en MATH-500 lo hacen útil para tutores o asistentes de cálculo, incluido el razonamiento en ruso (70,4 % en MGSM ru).
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,33 GB) y Q8_0 (8,00 GB) permiten ejecutarlo con llama.cpp en GPUs de consumo, con 60,8-63,8 tok/s en una NVIDIA L4.
- Agentes con restricciones de seguridad: los resultados de `no_tool_safety` al 100 % y la mezcla de datos de seguridad de Nemotron lo orientan a escenarios donde el uso indebido de herramientas es un riesgo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| MATH-500 | Accuracy (%) | 74,80 |
| GSM8K | Accuracy (%) | 89,99 |
| MGSM (ru) | Accuracy (%) | 70,40 |
| BFCL v3 Non-Live | Non-Live Macro AST (%) | 81,68 |
| BFCL v3 Non-Live | Non-Live Micro AST (%) | 83,31 |
| HumanEval+ | HumanEval pass@1 (%) | 82,90 |
| HumanEval+ | HumanEval+ pass@1 (%) | 76,80 |
| MBPP+ | MBPP pass@1 (%) | 69,30 |
| MBPP+ | MBPP+ pass@1 (%) | 59,00 |
| IFEval | Prompt Strict (%) | 71,53 |
| IFEval | Inst Strict (%) | 75,42 |
| IFBench | Prompt Strict (%) | 31,00 |
| IFBench | Inst Strict (%) | 32,27 |

Evaluaciones internas con llama-server (`-c 16384 -ngl 99 -fa on --jinja --reasoning-format deepseek` en NVIDIA L4):

| Suite | v1.0-preview (Q4_K_M) | v1.0 Q4_K_M | v1.0 Q8_0 |
|---|---:|---:|---:|
| Agent80 Total | 66/80 (82,5 %) | 71/80 (88,8 %) | 72/80 (90,0 %) |

La model card también reporta `no_tool_safety: 20/20 (100 %)` en ambas cuantizaciones, `tool_select: 25/25 (100 %)` en Q4_K_M y `Vision: 5/5` con mmproj BF16 y Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB para Q4_K_M y 8,0 GB para Q8_0, más el proyector multimodal (560 MB en Q8_0 o 992 MB en BF16).
- GPU recomendadas: NVIDIA L4 (usada en las evaluaciones del autor, con 60,8-63,8 tok/s en Q4_K_M); por tamaño de pesos, también cabe en GPUs de consumo como RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM para Q4_K_M y 10-12 GB para Q8_0 con el proyector.
- Opciones de despliegue: llama.cpp / llama-server (formato GGUF nativo); la model card no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: 60,8-63,8 tok/s en Q4_K_M sobre NVIDIA L4 con `-ngl 99 -fa on`.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. El modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` es el único punto de referencia directo, pero no se incluyen sus métricas para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ameli-Omni-E4B-GGUF | 7.518.069.290 | No disponible | OpenMDW-1.1 | GGUF |
| Nemotron-3.5-Bolt-E4B-BF16 (base) | No disponible | No disponible | OpenMDW-1.1 | BF16 safetensors |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El modelo solo soporta ruso e inglés; no hay evidencia de capacidades en castellano u otros idiomas.
- La longitud de contexto oficial no está documentada; las evaluaciones se hicieron con 16.384 tokens.
- La arquitectura interna del modelo base no se detalla en la model card.
- El rendimiento en IFBench es bajo (31,00 % Prompt Strict), lo que sugiere limitaciones en el seguimiento de instrucciones complejas o composicionales.
- La licencia OpenMDW-1.1 es una licencia "other"; deben revisarse sus términos antes de un uso comercial.
- El modelo está pensado para tool calling y agentes; el uso fuera de ese ámbito puede no estar optimizado.
- No se han publicado datos sobre sesgos específicos del fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
