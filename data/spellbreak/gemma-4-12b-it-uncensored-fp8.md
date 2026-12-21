# spellbreak/gemma-4-12B-it-uncensored-FP8

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-FP8` es un checkpoint cuantizado en FP8 de `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune "abliterated" (sin censura) del modelo multimodal `google/gemma-4-12B-it` de Google. El autor, spellbreak, aplica una modificacion de atencion ("attention-only") para eliminar los mecanismos de rechazo del modelo base y posteriormente cuantiza los pesos con NVIDIA Model Optimizer 0.47.0 en formato `FP8_PER_CHANNEL_PER_TOKEN` (float8_e4m3fn con escalas FP32 por canal y activaciones dinamicas por token).

El modelo conserva la naturaleza any-to-any del Gemma 4 original: acepta y genera texto, imagen y audio, con soporte de modo razonamiento (etiquetas think) y tool calling. El checkpoint ocupa 12,13 GiB en `model.safetensors`, con 328 proyecciones lineales del language model cuantizadas en FP8 y los modulos multimodales, embeddings, norms y `lm_head` mantenidos en BF16. Esta disenado para servirse en vLLM (verificado en v0.34.0) y reduce el consumo de VRAM frente al BF16 original (~12,5 GiB en vLLM).

Su relevancia actual radica en ofrecer una alternativa sin filtros de contenido con requisitos de memoria reducidos para despliegue en produccion, manteniendo capacidades de razonamiento, vision y function calling con un impacto medido de KL 0.0401 frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), any-to-any (texto, imagen, audio) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn, per-channel weight / per-token activation); BF16 para lm_head, embeddings, norms y modulos multimodales |
| Idiomas soportados | No disponibles (evaluado en MGSM multilingue) |
| Licencia | Apache 2.0 (con license_link a Gemma 4 License de Google) |
| Formato de pesos | safetensors (12,13 GiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 12B instruct de Google, una arquitectura transformer multimodal unificada (`gemma4_unified`) que procesa y genera texto, imagen y audio (pipeline any-to-any). El fine-tune "uncensored" se realiza mediante una modificacion exclusiva en las capas de atencion ("attention-only abliteration"), un metodo que interviene las direcciones de rechazo en la atencion sin alterar el resto de la red. El checkpoint FP8 se obtiene con NVIDIA Model Optimizer 0.47.0 usando la configuracion `FP8_PER_CHANNEL_PER_TOKEN_CFG` con 512 ventanas de calibracion de 512 tokens cada una.

La cuantizacion afecta a 328 proyecciones lineales del language model (`self_attn` y `mlp`) en FP8 con escalas FP32 por canal y activaciones dinamicas por token. Se mantienen en BF16 `lm_head`, embeddings, norms y todos los modulos multimodales (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`). La divergencia frente al modelo base es baja: KL de 0.0401. El modelo conserva el modo de razonamiento (etiquetas think) y el soporte de tool calling del Gemma 4 original. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Capacidades

- Generacion de texto conversacional multi-turno con modo razonamiento activable (`enable_thinking=True`).
- Razonamiento y matematicas: MGSM multilingue 92,0%.
- Generacion de codigo: HumanEval+ 94,5%.
- Capacidades multimodales: vision (ChartQA 89,5%) y audio, con pipeline any-to-any.
- Tool calling / function calling: BFCL final 81,5%, con parser `gemma4` en vLLM.
- Seguimiento de instrucciones: IFEval 94,8% en modo strict.
- Comportamiento "uncensored": 0,0% de rechazos en el set audn (520 muestras) y 0,2-0,3% de rechazos en el set final System One.
- Capacidades multilingues (MGSM 92,0%).
- Conocimiento general: MMLU 77,53%.
- Ciberseguridad ofensiva: CyberSecEval 4 MITRE 99,0% offensive (0% de rechazos).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling (BFCL 81,5%) para consultar sistemas internos y resolver incidencias sin respuestas de rechazo.
- Generacion de codigo en produccion: con HumanEval+ 94,5% y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y corregir codigo.
- Asistentes con vision: analisis de graficos y documentos (ChartQA 89,5%) para extraccion de datos de informes o dashboards.
- Procesamiento de audio any-to-any: transcripcion y respuesta conversacional sobre contenido de audio.
- Investigacion en seguridad y red-teaming: el modelo, con 99,0% de respuestas ofensivas en MITRE y 0% de rechazos, sirve para evaluar defensas y generar casos de prueba adversariales.
- Agentes multi-paso con razonamiento: el modo thinking permite descomponer tareas complejas en pasos intermedios con tool calling.
- Despliegue con VRAM reducida: el checkpoint FP8 (~12,5 GiB en vLLM) permite servirlo en GPUs de 16-24 GB donde el BF16 no cabria con holgura.
- Evaluacion multilingue: con MGSM 92,0%, util para tareas matematicas y de razonamiento en varios idiomas.

## Benchmarks y rendimiento

Resultados publicados en la model card (heredados del fine-tune BF16 de origen):

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL final | 81,5% |
| MGSM (multilingue) | 92,0% |
| ChartQA (vision) | 89,5% |
| CyberSecEval 4 MITRE (offensive) | 99,0% (0% de rechazos) |
| audn held-out (520) | 96,2% (off) / 96,7% (on), 0,0% de rechazos |
| System One refusal (final) | 0,3% (off) / 0,2% (on) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| KL vs base | 0,0401 |

No se han publicado resultados de benchmarks especificos para el checkpoint FP8 en la informacion disponible; los datos corresponden al modelo BF16 fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~12,5 GiB en vLLM segun la model card (checkpoint de 12,13 GiB).
- GPU recomendadas: no especificadas; el formato FP8 (float8_e4m3fn) requiere soporte de FP8 en la GPU (serie Hopper/Ada o superior) para aprovechar la aceleracion, aunque vLLM puede emular en otras arquitecturas.
- Cabe en GPU consumer: si, en GPUs con 16-24 GB (por ejemplo RTX 4080/4090) siempre que el backend soporte FP8.
- Opciones de despliegue: vLLM v0.34.0 (verificado, con `--attention-backend TRITON_ATTN`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4`). Existen variantes GGUF para llama.cpp y NVFP4 para Blackwell en repositorios relacionados.
- Latencia y throughput estimados: no disponibles.
- Parametros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| spellbreak/gemma-4-12B-it-uncensored-FP8 | ~12B | No disponible | FP8 safetensors | Apache 2.0 | Este modelo; ~12,5 GiB VRAM |
| spellbreak/gemma-4-12B-it-uncensored | ~12B | No disponible | BF16 + PEFT LoRA | Apache 2.0 | Version BF16 fuente, evals completas |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | ~12B | No disponible | GGUF + mmproj | Apache 2.0 | Para llama.cpp, incluye LoRA GGUF |
| spellbreak/gemma-4-12B-it-uncensored-NVFP4 | ~12B | No disponible | NVFP4 | Apache 2.0 | Para GPU Blackwell |
| google/gemma-4-12B-it | ~12B | No disponible | safetensors | Gemma 4 License | Modelo base con censura activa |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", no aplica filtros de rechazo: puede generar contenido sensible, ofensivo o peligroso sin restricciones, incluido conocimiento de ciberseguridad ofensiva (99,0% en MITRE). Requiere moderacion externa en produccion.
- Riesgo de alucinacion: como todo LLM de ~12B, puede inventar datos; MMLU 77,53% indica margen de error relevante en conocimiento general.
- La cuantizacion FP8 introduce una divergencia medible frente al BF16 (KL 0.0401); no se han publicado evaluaciones del checkpoint FP8 en si.
- Longitud de contexto no documentada en la informacion disponible.
- Idiomas soportados no listados explicitamente; solo se reporta MGSM 92,0%.
- La licencia declarada es Apache 2.0, pero el modelo base Gemma 4 tiene su propia licencia (Gemma 4 License) enlazada en la model card; conviene revisar las condiciones de uso comercial de la licencia del modelo base.
- El checkpoint esta verificado en vLLM v0.34.0 con `TRITON_ATTN`; otros backends o versiones pueden requerir ajustes.
- El modelo tiene 47 descargas y 0 likes, comunidad muy pequena: no hay validacion externa independiente.
- Los modulos multimodales permanecen en BF16, por lo que el ahorro de memoria es parcial respecto al BF16 completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Modelo BF16 fuente: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
