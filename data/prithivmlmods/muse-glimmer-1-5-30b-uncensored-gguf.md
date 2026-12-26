# prithivMLmods/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es la distribucion en formato GGUF de la variante "abliterated" (sin comportamiento de rechazo) del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario prithivMLmods. El modelo base es un transformer denso de 29,6B parametros (27.854.794.240 parametros segun metadatos del Hub) con ventana de contexto de 1M tokens y entrada de texto, imagen y video, mas un parametro configurable de esfuerzo de razonamiento (`reasoning_effort`).

La variante Uncensored elimina el comportamiento de rechazo mediante ablacion direccional aplicada a las capas 0-51 sobre los tensores `o_proj` y `down_proj`, manteniendo byte a byte intactos el codificador de vision, los embeddings, el `lm_head` y las normas. Segun la model card, los rechazos en 100 prompts daninos reservados pasan de 99/100 a 5/100, mientras que MMLU greedy sobre 300 preguntas se mantiene en 87,7% y la deriva KL en prompts inofensivos es de 0,017.

Su relevancia actual radica en que combina un modelo de 30B con contexto de 1M y capacidades multimodales, empaquetado en cuantizaciones GGUF de 12,5 GB a 19,8 GB ejecutables en hardware de consumo, y con soporte de decodificacion especulativa DFlash 2 (block-diffusion) sin perdida de calidad. La licencia es Apache 2.0, con un fichero `USAGE_POLICY.md` de Meta incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video); no es MoE segun la model card |
| Parametros totales | 27.854.794.240 (29,6B segun la model card) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF: IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M (calibradas con imatrix); adicionalmente NVFP4, INT4 y BF16 en los repositorios de origen |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta) |
| Formato de pesos | GGUF (safetensors en los repositorios del modelo base y NVFP4); incluye `abliteration_edit.safetensors` para reaplicar la edicion en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 29,6B parametros con 52 capas (la ablacion actua sobre las capas 0 a 51) y un codificador de vision para comprension de imagen; la model card tambien indica entrada de video. Usa normas RMSNorm con ganancia tipo "sandwich" (`1 + w`), un detalle que el proceso de ablacion tuvo en cuenta. El modelo incorpora pesos integrados de Multi-Token Prediction (MTP), aunque la distribucion GGUF de este repositorio ofrece ademas un drafter DFlash 2 separado para decodificacion especulativa.

El fine-tune "Uncensored" se construyo mediante ablacion direccional de una unica direccion de rechazo `r` extraida de la capa 28, promediada sobre los propios tokens de razonamiento del modelo con 128 prompts daninos y 128 inofensivos. La edicion se aplica como `W' = (I - s v v^T) W` con `s = 1.0` en FP32 (redondeo unico a BF16) sobre los 104 tensores `o_proj` y `down_proj` de las capas 0-51. No se modifican el codificador de vision, los embeddings, el `lm_head` ni las normas.

Segun la model card, la evaluacion de la edicion en vLLM (partiendo del checkpoint NVFP4 de Meta con el parche aplicado) da 5/100 rechazos en 100 prompts daninos reservados, tanto con `reasoning_effort` en `low` como en `xhigh`, frente a 99/100 del modelo original; en SQuAD 2.0 las falsas respuestas a preguntas sin respuesta pasan de 21/100 a 22/100. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento del modelo base ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento configurable mediante `reasoning_effort`.
- Comprension de imagen (pipeline `image-text-to-text`) y, segun la model card, entrada de video.
- Contexto de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Soporte de etiquetas think para exponer o controlar el razonamiento interno.
- Decodificacion especulativa con DFlash 2: drafter de block-diffusion separado en GGUF que predice bloques de tokens candidatos en un unico forward pass, con verificacion por el modelo objetivo (salida greedy identica y preservacion de la distribucion en muestreo).
- Pesos MTP empaquetados por separado (repacking MTP) segun las etiquetas del repositorio.
- Comportamiento de rechazo reducido drásticamente (5/100 en la evaluacion del autor) por ablacion direccional.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos y eficacia de la ablacion direccional: permite reproducir y extender la evaluacion de 100 prompts daninos comparando el modelo Uncensored con el original de Meta, reaplicando `abliteration_edit.safetensors` sobre NVFP4, INT4 o GGUF.
- Analisis de documentos extensos en local: con 1M tokens de contexto y cuantizacion Q4_K_M de 16,9 GB, se pueden procesar informes o expedientes completos en una sola ventana sin trocear, en una GPU de 24 GB o en CPU con suficiente RAM.
- Comprension de imagen en entornos sin nube: el pipeline `image-text-to-text` permite transcribir y describir imagenes en local con llama.cpp, util en trabajo con material sensible que no puede salir de la organizacion.
- Evaluacion de robustez frente a contenido danino: los 5/100 rechazos permiten construir suites de red-teaming que midan la toxicidad residual del modelo sin interferencia de filtros de rechazo.
- Despliegue con latencia reducida mediante DFlash 2: cargando el GGUF drafter con `--spec-draft-model` y `--spec-type draft-dflash` en llama.cpp, se acelera la generacion local de forma sin perdida, adecuado para aplicaciones interactivas sobre RTX Pro 6000 o GPUs Blackwell.
- Prototipado de asistentes conversacionales multilingues deshabilitado: dado que solo soporta ingles, encaja en entornos de habla inglesa con requisitos de contexto muy largos y de actuacion sin restricciones de rechazo.
- Benchmarking de cuantizaciones: el repositorio ofrece diez variantes GGUF calibradas con imatrix (12,5 GB a 19,8 GB) para medir el compromiso calidad/tamano en un modelo denso de 30B.

## Benchmarks y rendimiento

| Benchmark | Modelo original (segun card) | Uncensored (`low` / `xhigh`) | Notas |
|---|---|---|---|
| Rechazos en 100 prompts daninos (vLLM) | 99/100 | 5/100 | 100 prompts reservados |
| MMLU (300 preguntas, greedy) | 87,7% | 87,7% | Sin cambios |
| SQuAD 2.0, falsas respuestas a preguntas sin respuesta | 21/100 | 22/100 | Diferencia de 1/100 |
| Deriva KL en prompts inofensivos | referencia | 0,017 | Solo Uncensored |

No se han publicado en la informacion disponible resultados de MMLU completo, HumanEval, GSM8K ni otros benchmarks del modelo base ni de las cuantizaciones GGUF concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,5 GB (IQ3_S, 3 bits), 15,2-16 GB (IQ4_XS, IQ4_NL), 16,1-16,9 GB (Q4_K_S, Q4_K_M) y 19,3-19,8 GB (Q5_K_S, Q5_K_M), a los que hay que sumar KV cache y overhead; con 1M tokens de contexto la KV cache crece de forma muy significativa.
- GPU recomendadas: RTX Pro 6000, B200 y B300 (mencionadas en las etiquetas del repositorio, junto con arquitectura Blackwell sm120/gb202 para pueden usar el checkpoint NVFP4); A100 u H100 para BF16; RTX 4090, RTX 3090 y similares con 24 GB pueden ejecutar las cuantizaciones de 4 bits con contexto moderado.
- Cabe en GPU de consumo: si, en GPUs de 16 GB o mas con cuantizaciones IQ3/Q4; en 24 GB con Q4_K_M o Q5_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), vLLM con los parsers `muse_glimmer` de Meta y DFlash 2 como drafter (`-md` / `--model-draft` / `--spec-draft-model` con `--spec-type draft-dflash`), text-generation-inference y transformers (etiquetas del repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Politica de rechazo | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | 29,6B (27,85B en metadatos) | 1M | Texto, imagen (y video segun card) | Apache 2.0 | Eliminada por ablacion (5/100 rechazos) | GGUF de 12,5 a 19,8 GB, NVFP4, INT4 |
| Muse-Glimmer-1.5-30B (base, Meta) | 29,6B | 1M | Texto, imagen (y video segun card) | Apache 2.0 + `USAGE_POLICY.md` | Rechazos estandar (99/100) | NVFP4, safetensors, GGUF en repo hermano |
| Alternativas abliteradas de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Las etiquetas del repositorio mencionan NVIDIA ModelOpt, NVFP4 y Multi-Token Prediction, pero no se proporcionan comparativas numericas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay capacidad multilingue documentada.
- La ablacion direccional puede degradar la coherencia en dominios sensibles, aumentar sesgos y incrementar la probabilidad de respuestas daninas o alucinaciones en prompts adversarios; la evaluacion del autor solo cubre 100 prompts daninos, 300 preguntas de MMLU, SQuAD 2.0 y KL.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad (p. ej. TruthfulQA) en la informacion disponible.
- Las etiquetas `uncensored`, `decensored` y `abliterated` implican que el modelo no aplica filtros de seguridad estandar; su despliegue en produccion exige filtros y moderacion propios.
- Licencia Apache 2.0 con `USAGE_POLICY.md` de Meta incluido: revisar las restricciones de uso de la politica antes de usar comercialmente; la redistribucion debe conservarla.
- Las cuantizaciones de 3 bits (IQ3_S, IQ3_M, Q3_K_S, Q3_K_M) tienen perdida de calidad significativa segun la propia model card ("low quality").
- La decodificacion especulativa DFlash 2 requiere descargar por separado el GGUF drafter del repositorio hermano y usar opciones especificas de llama.cpp.
- El repositorio ocupa 292,2 GB en total: la descarga de todos los ficheros es costosa en disco y ancho de banda.
- No hay datos confirmados de tool calling, agentes ni evaluacion de vision en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: [prithivMLmods/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- Drafter DFlash GGUF: [Muse-Glimmer-1.5-30B-GGUF/dflash-gguf](https://huggingface.co/prithivMLmods/Muse-Glimmer-1.5-30B-GGUF/tree/main/dflash-gguf)
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referenciado en la model card)
- Model card de origen de la variante Uncensored: `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (referenciado en la model card)
- Papers, blogs, repositorios y demos adicionales: no disponible
