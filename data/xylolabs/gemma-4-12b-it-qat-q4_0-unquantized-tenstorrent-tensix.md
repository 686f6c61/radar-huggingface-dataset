# Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Gemma 4 12B IT QAT para Tenstorrent Tensix es una redistribucion cuantizada del checkpoint `google/gemma-4-12B-it-qat-q4_0-unquantized`, publicada por Xylolabs y optimizada para las NPU Tensix de Tenstorrent mediante los formatos block-floating-point `bfloat4_b` y `bfloat8_b` del stack `tt-metal`/`ttnn`. El modelo base es un Gemma 4 de 12.000 millones de parametros en variante instruction-tuned con quantisation-aware training (QAT), de arquitectura multimodal any-to-any (texto, vision y audio) y pipeline `Gemma4UnifiedForConditionalGeneration`.

El aporte de Xylolabs no es un modelo nuevo, sino un empaquetado de pesos: el repositorio incluye dos carpetas, `bfp4-gateup/` (MLP gate y up en bfloat4_b con GPTQ y busqueda de exponente por bloque; atencion y MLP down en bfloat8_b) y `bfp8/` (atencion y MLP en bfloat8_b con GPTQ). Segun la model card, la variante `bfp4-gateup` ocupa 10,765 GB empaquetados y alcanza un Top-1 del 92,88 % frente al checkpoint BF16, con una divergencia KL media de 0,03348 sobre 8.048 posiciones evaluadas en textos de chat en ingles y coreano.

El interes practico es acotado pero claro: permite ejecutar un modelo de 12B multimodal sobre hardware Tenstorrent (no GPU NVIDIA/AMD) con una perdida de calidad medida y documentada, e incluye utilidades (`pack_tensix.py`, `verify_grid.py`) para empaquetar matrices y verificar el round-trip numerico en el dispositivo. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque conviene revisar los terminos de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (clase `Gemma4UnifiedForConditionalGeneration`), con torre de vision y audio |
| Parametros totales | 12B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4, GPTQ con busqueda de exponente por bloque) y bfloat8_b (BFP8, GPTQ); resto de tensores en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `model.safetensors.index.json`), mas metadatos `quant4.json` para el empaquetado Tensix |
| Tamano del repo | 47,8 GB (incluye ambas carpetas y BF16 de referencia) |
| Tamano empaquetado | 10,765 GB (`bfp4-gateup`), 13,596 GB (`bfp8`) |
| Libreria | transformers (probado con Transformers 5.23.0, PyTorch y `accelerate`) |
| Hardware objetivo | Tenstorrent Tensix (`tt-metal`, `ttnn`, `tt-forge`) |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 12B instruction-tuned entrenado con quantisation-aware training (QAT) sobre el checkpoint `q4_0`, lo que significa que los pesos originales ya fueron expuestos a ruido de cuantizacion de 4 bits durante el entrenamiento. La arquitectura es un transformer multimodal unificado con torres de vision y audio, gestionado en Transformers mediante `Gemma4UnifiedForConditionalGeneration`; la model card no detalla numero de capas, dimensiones ocultas ni composicion exacta del dataset de entrenamiento.

La innovacion tecnica de esta redistribucion es el esquema de cuantizacion block-floating-point para Tensix: en `bfp4-gateup` las proyecciones gate y up del MLP usan bfloat4_b con GPTQ y busqueda de exponente por bloque, mientras que atencion y down del MLP usan bfloat8_b con redondeo al mas cercano; en `bfp8` atencion y MLP emplean bfloat8_b con GPTQ. Embeddings, LM head atado, normas y tensores de vision y audio se mantienen en bf16. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar matrices al formato del dispositivo y verificar que el round-trip `ttnn.to_torch` reproduce los valores originales.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y coreano.
- Procesamiento multimodal any-to-any: la presencia de tensores de vision y audio en el checkpoint confirma soporte de entrada de imagen y audio.
- Razonamiento instruction-following, heredado del ajuste IT del modelo base.
- Generacion de codigo y matematicas (capacidad esperada de un Gemma 4 IT; no cuantificada en la informacion disponible).
- Tool calling y function calling: no documentado en la model card.
- Modo thinking con etiquetas think: no documentado en la model card.
- Ejecucion en NPU Tenstorrent Tensix ademas de PyTorch/Transformers en CPU/GPU.
- Capacidades multilingues limitadas a en y ko segun los metadatos del repositorio.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal. Permite servir un modelo de 12B multimodal en NPU Tensix sin GPU NVIDIA, usando `bfp4-gateup` (10,765 GB) cuando el presupuesto de memoria del dispositivo es ajustado y `bfp8` (13,596 GB) cuando prima la fidelidad numerica.
- Evaluacion de cuantizacion BFP4/BFP8: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el round-trip numerico y medir la divergencia KL frente a BF16, util para equipos que investigan formatos block-floating-point.
- Asistente conversacional en ingles y coreano: el checkpoint esta evaluado sobre WikiText-2 y Wikipedia coreana, lo que respalda su uso en chat bilingue en/ko con ventanas de contexto moderadas.
- Procesamiento de documentos con imagen: al conservar la torre de vision en bf16, el modelo puede recibir imagenes y responder preguntas sobre ellas, aunque la model card no detalla la resolucion soportada.
- Transcripcion y comprension de audio: la torre de audio en bf16 permite tareas de speech-to-text o QA sobre audio, siempre que se valide el pipeline any-to-any en el stack Tensix.
- Prototipado en entornos con PyTorch: la carga via `transformers` con `dtype="bfloat16"` y `device_map="auto"` permite probar el modelo en GPU convencional antes de portarlo a Tensix.
- Base para fine-tuning ligero: al ser Apache 2.0 y safetensors, puede servir como punto de partida para adaptaciones LoRA, aunque el formato BFP requiere reconstruir pesos en bf16 primero.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de cuantizacion de la model card, medidas sobre 8.048 posiciones de chat en ingles (WikiText-2 test) y coreano (Wikipedia coreana), cuatro fragmentos por idioma.

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 (%) |
|---|---:|---:|---:|
| `bfp4-gateup/` | 10,765 | 0,03348 | 92,88 |
| `bfp8/` | 13,596 | 0,001488625 | no disponible |
| BF16 (checkpoint Google) | 23,81 (GateUp) / 23,82 (BFP8) | 0 | 100 |
| Q4_0 (llama.cpp, referencia) | 6,976 | 0,03254 (GateUp) / 0,032543125 (BFP8) | 93,14 |

El suelo de KL del propio llama.cpp en BF16 sobre esos textos es 0,000184375. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia en GPU convencional: el checkpoint BF16 ocupa 23,81 GB, por lo que requiere al menos 24 GB de VRAM para cargarse completo en bf16; las carpetas cuantizadas BFP no son directamente consumibles por GPUs estandar, ya que estan pensadas para Tensix.
- GPU recomendadas para la ruta Transformers: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justo al limite en bf16).
- Hardware objetivo: NPU Tenstorrent Tensix mediante `tt-metal`/`ttnn`; el tamano empaquetado (10,765 GB en `bfp4-gateup`) condiciona que tarjetas Tensix pueden alojarlo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo en bf16 con `device_map="auto"` y posibles offloads; las variantes BFP no estan soportadas por CUDA.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch y `accelerate`; stack Tenstorrent (`ttnn`, `tt-forge`) para ejecucion en NPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix | 12B | no disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | BF16 safetensors; GPU/CPU | Apache 2.0 (segun base) | Hugging Face (modelo base) |
| Q4_0 llama.cpp del mismo checkpoint | 12B | no disponible | GGUF Q4_0; CPU/GPU | Apache 2.0 | Generado con llama.cpp v0.9.0 |
| Gemma 4 12B IT en bf16 (referencia de calidad) | 12B | no disponible | bf16; GPU | Apache 2.0 | Hugging Face |

La comparativa relevante es contra el propio checkpoint base y la cuantizacion Q4_0 de llama.cpp: `bfp4-gateup` queda ligeramente por debajo en Top-1 (92,88 % frente a 93,14 %) y con KL practicamente identica (0,03348 frente a 0,03254), pero ofrece la ventaja de ejecutarse en Tensix. `bfp8` reduce la KL en mas de un orden de magnitud (0,00149) a costa de 2,8 GB adicionales.

## Limitaciones y advertencias

- No es un modelo nuevo: es una redistribucion cuantizada; cualquier limitacion del checkpoint `google/gemma-4-12B-it-qat-q4_0-unquantized` se hereda.
- Idiomas limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta evaluado ni declarado.
- La cuantizacion BFP4 introduce una perdida medible: Top-1 del 92,88 % y KL de 0,03348 frente a BF16, lo que puede degradar tareas sensibles a la fidelidad numerica (matematicas, codigo, extraccion estructurada).
- Las metricas de fidelidad se han medido solo sobre 8.048 posiciones de chat en/ko; no hay evaluacion de tareas (MMLU, HumanEval, GSM8K) que respalde el rendimiento real.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes.
- Dependencia fuerte del stack Tenstorrent: los pesos BFP no son utilizables en CUDA ni en llama.cpp; la ruta Transformers requiere Transformers 5.23.0 y descargar la carpeta completa.
- El repo pesa 47,8 GB porque incluye BF16 de referencia; conviene descargar solo la carpeta necesaria con `--include`.
- Licencia Apache 2.0 declarada por el modelo base, pero conviene verificar los terminos de uso de Gemma 4 de Google antes de un despliegue comercial.
- No se documenta soporte de tool calling, modo thinking ni agentes multi-paso en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Checkpoint BF16 de referencia: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized/tree/b6ed86275a6a5735884e208bfed95b445a684ca2
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas en commit 5c52065: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711/tools
- Herramientas en v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/e889353de041209696cf4932339613b5ebe5daa6/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper referenciado en los tags: arxiv:2607.02770 (no verificado en la informacion disponible)
