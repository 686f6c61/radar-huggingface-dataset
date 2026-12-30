# ulmentflam/gpt2-124m-fineweb-muon-rotary-qknorm-mojo

## Resumen

GPT-2 124M fine-tuned sobre FineWeb con optimizador Muon, embeddings posicionales rotatorios (RoPE) y QK-norm, entrenado desde cero con la implementacion propia `llm.mojo` del autor ulmentflam. Se trata de un artefacto de ejecucion de entrenamiento y referencia de reproducibilidad, no de un modelo de lenguaje con capacidades avanzadas. La arquitectura es un transformer decoder-only clasico de 12 capas, 12 cabezas y 768 canales (123.653.376 parametros), entrenado sobre la muestra clasica de 10.000 millones de tokens del dataset FineWeb.

Su relevancia reside en que demuestra que un receta modificada respecto al GPT-2 estandar (rotary position embeddings y QK-norm, inspirada en la campana de adopcion de modded-nanogpt) alcanza una perdida de validacion de 3,2704 tras 2,99B tokens, superando a checkpoints AdamW de la misma familia que necesitaron 10,25B tokens para alcanzar 3,2784. El checkpoint se distribuye en dos formatos (safetensors y binario nativo de llm.mojo) y requiere el codigo de llm.mojo para cargarse correctamente, ya que un cargador estandar de GPT-2 calcula un modelo diferente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 modificado con RoPE y QK-norm) |
| Parametros totales | 123.653.376 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos en safetensors y binario nativo); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (license: other, con license_link a LICENSE) |
| Formato de pesos | safetensors (147 tensores, nombres HF GPT-2 con transposicion Conv1D) y binario nativo `model_5700.bin` (version 5, flags=5) |

Datos adicionales del repo: 106 descargas, 0 likes, tamano del repo 1,1 GB, creado el 2026-11-02 y actualizado el 2026-12-29. El safetensors tiene `wte` recortado a 50257 filas, no almacena `transformer.wpe.weight` (todo ceros e inutil bajo rotary) y no guarda `lm_head` (tied). El `config.json` declara `model_type: llm_mojo_gpt2`, `llm_mojo_arch_flags: 5`, `rotary`, `qk_norm`, `attn_scale` y dropout 0.0. Se incluye `state_5700_0.bin` con el estado del optimizador y del entrenador para reanudar.

## Arquitectura y entrenamiento

El modelo es un GPT-2 de 124M (12 capas, 12 cabezas, 768 canales) entrenado desde cero con el framework `llm.mojo` del mismo autor. Respecto al GPT-2 original introduce dos cambios estructurales: embeddings posicionales rotatorios (RoPE) en lugar de la tabla posicional aprendida `wpe`, y QK-norm sobre las proyecciones query y key. Ademas usa una escala de atencion configurable (`attn_scale`) y no implementa dropout (registrado como 0.0 en la configuracion). La receta de entrenamiento emplea el optimizador Muon en lugar de AdamW, siguiendo la receta de la campana de adopcion de modded-nanogpt mencionada por el autor.

El entrenamiento se realizo sobre la muestra clasica de 10.000 millones de tokens de FineWeb (dataset `HuggingFaceFW/fineweb`). El checkpoint publicado corresponde al paso 5700, tras 2,99B tokens procesados. El autor documenta que la run reanudo desde el paso 2000 de una run previa de 3800 pasos (que termino en 3,3249 tras 1,99B tokens) y que los pasos descartados 2001-3800 no se cuentan en el total de tokens. No se menciona RLHF, DPO ni instruccion tuning: es un modelo de preentrenamiento puro.

## Capacidades

- Generacion de texto autorregresiva en ingles.
- Licenciamiento nativo de continuacion de texto; no se documenta ajuste por instrucciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue limitado al ingles (idioma declarado: en).
- Capacidades especiales: no disponibles. El autor indica explicitamente que es un artefacto de entrenamiento y referencia de reproducibilidad, no un modelo de lenguaje capaz.
- No se documentan capacidades de vision ni audio.
- No se documenta modo de razonamiento (thinking mode).

## Casos de uso

- Reproduccion y verificacion de recetas de entrenamiento: el checkpoint permite reproducir la perdida de validacion documentada (3,2704) sobre 320 lotes (10.485.760 tokens) de FineWeb val y comparar con checkpoints AdamW de la misma familia, algo util para investigacion en optimizadores y arquitecturas transformer pequenas.
- Desarrollo y validacion de kernels en Mojo: los kernels fusionados de rotary y QK-norm de `llm.mojo` se pueden probar contra este checkpoint, comparando la perdida entre generaciones de kernels (el autor documenta una diferencia de 3,2703533 a 3,2703578 por redondeo en punto flotante).
- Estudio de arquitecturas alternativas a GPT-2: sirve como referencia concreta de como afectan RoPE y QK-norm al entrenamiento de modelos de 124M, permitiendo comparar checkpoints con y sin estas modificaciones bajo la misma receta.
- Pruebas de infraestructura de inferencia en una GPU: con 123M de parametros en bf16 cabe en cualquier GPU NVIDIA moderna, lo que lo hace adecuado para bancos de pruebas de latencia y throughput en pipelines de `llm.mojo`.
- Verificacion de integridad de checkpoints: el repo documenta un error de flags corregido (de flags=1 a flags=5 en el byte 81 del modelo y 177 del estado), y el script `scripts/set_checkpoint_arch_flags.py` de `llm.mojo` sirve para corregir copias descargadas antes de la correccion.
- Generacion de texto de continuacion en entornos de investigacion: aunque el autor advierte que no es un modelo capaz, puede usarse para continuaciones cortas en ingles dentro de experimentos academicos que no requieran calidad de produccion.
- Referencia de reanudacion de entrenamiento: el archivo `state_5700_0.bin` permite continuar el entrenamiento desde el paso 5700 con el estado completo de optimizador y entrenador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, HellaSwag) en la informacion disponible. El autor indica explicitamente que HellaSwag no se evaluo en este checkpoint.

Los unicos datos de rendimiento disponibles son la perdida de validacion sobre FineWeb val (320 lotes, 10.485.760 tokens):

| Run | Tokens | Val loss |
|---|---:|---:|
| Primera evaluacion en o por debajo de 3,28 (paso 5600) | 2,94B | 3,2795 |
| Este checkpoint (paso 5700, Muon + rotary + QK-norm) | 2,99B | 3,2704 (3,2703578 re-medido con kernels fusionados) |
| AdamW, `gpt2-124m-fineweb-mojo` safetensors (7 GPUs, 458.752 tokens/paso) | 10,25B | 3,2784 |
| AdamW, mismo repo, `model_19552.bin` (524.288 tokens/paso) | 10,25B | 3,2900 |

El autor senala como limites de este resultado: una unica semilla (solo existe confirmacion de tres semillas a 600 pasos y 131k tokens/paso); la cifra pertenece a esta receta y horizonte concretos (la misma receta con horizonte de 3800 pasos termino en 3,3249 tras 1,99B tokens); y la run reanudo desde el paso 2000 de esa run de 3800 pasos, con los pasos 2001-3800 descartados no contabilizados en los tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: con 123,65M de parametros en bf16 (aproximadamente 247 MB de pesos), cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM; no se documentan cifras exactas de consumo.
- GPU recomendadas: el autor indica NVIDIA GPU y reporta que los comandos de generacion se ejecutaron en una unica NVIDIA GB10. Cualquier GPU NVIDIA moderna (RTX 4090, A100, H100) es suficiente por margen amplio.
- Cabe en consumer GPU: si, en cualquier GPU consumer NVIDIA con soporte bf16; no se documentan requisitos para GPUs sin CUDA.
- Opciones de despliegue: `llm.mojo` (unico runtime documentado que carga correctamente el checkpoint). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. `AutoConfig`, `AutoModelForCausalLM` y `pipeline` de Transformers rechazan este checkpoint por diseno; `GPT2LMHeadModel.from_pretrained` lo carga pero calcula un modelo incorrecto.
- Latencia y throughput estimados: no disponibles. No se publican numeros de latencia ni tokens por segundo para inferencia.
- El entrenamiento se realizo con `pixi` y requiere compilar con `make build-infer-bf16 INFER_BIN_BF16=... MOJO_DEFINES="-D LLMM_ROTARY=1 -D LLMM_QK_NORM=1"`; ambos flags son obligatorios para cargar los archivos con flags=5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gpt2-124m-fineweb-muon-rotary-qknorm-mojo`) | 123,65M | no disponible | val loss 3,2704 tras 2,99B tokens (FineWeb val) | mitnc-1.0 | Hugging Face, requiere `llm.mojo` |
| `ulmentflam/gpt2-124m-fineweb-mojo` (AdamW, mismo autor) | 123,65M | no disponible | val loss 3,2784 tras 10,25B tokens (FineWeb val) | no disponible | Hugging Face |
| GPT-2 124M original (OpenAI) | 124M | 1024 tokens | benchmarks estandar publicados, no disponibles en esta ficha | MIT | ampliamente disponible |

La comparativa con el GPT-2 original no se puede completar con numeros porque no se dispone de resultados de benchmarks de este checkpoint. El contraste directo mas relevante es frente al checkpoint AdamW del mismo autor: este modelo iguala y supera su perdida de validacion con aproximadamente 3,4 veces menos tokens consumidos.

## Limitaciones y advertencias

- El autor lo declara explicitamente: es un artefacto de entrenamiento y referencia de reproducibilidad, no un modelo de lenguaje capaz. No debe usarse como base para aplicaciones de produccion.
- Riesgo de alucinacion: alto, como corresponde a un modelo de 124M entrenado con 2,99B tokens y sin ajuste por instrucciones.
- Restriccion de carga: un cargador estandar de GPT-2 produce un modelo incorrecto (perdida de aproximadamente 8,55 en el lote de comprobacion en lugar de 3,29 en el caso de un cargador solo rotary). Solo `llm.mojo` con los flags `LLMM_ROTARY=1` y `LLMM_QK_NORM=1` carga correctamente los pesos.
- Advertencia sobre versiones antiguas: la primera subida de `model_5700.bin` (sha256 `9ab731c3073e9ef2`) y `state_5700_0.bin` (`067a41fd93a0e966`) tenia flags=1 en lugar de flags=5. Si se descargaron esas versiones, hay que sustituirlas o corregirlas con `scripts/set_checkpoint_arch_flags.py`. El historial del repo se aplano el 2026-11-02 para eliminar esas versiones.
- Idioma: solo ingles; no hay soporte multilingue.
- Longitud de contexto: no documentada; no se debe asumir la ventana de 1024 tokens del GPT-2 estandar.
- Licencia: `mitnc-1.0` con `license: other`; las condiciones exactas estan en el archivo LICENSE del repo y no se detallan en la informacion disponible. Verificar antes de cualquier uso comercial.
- Resultado de validacion con una unica semilla y un horizonte concreto; la generalidad de la mejora frente a AdamW no esta confirmada mas alla de esos ajustes.
- HellaSwag no evaluado en este checkpoint; el autor tampoco midio los puntos de cruce de las runs AdamW en el mismo conjunto de validacion.
- Dependencia de `pixi` y de `gpt2_tokenizer.bin` (obtenido con `make gpt2_tokenizer.bin`) para la generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulmentflam/gpt2-124m-fineweb-muon-rotary-qknorm-mojo
- Repositorio `llm.mojo`: https://github.com/ulmentflam/llm.mojo
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Checkpoint AdamW de la misma familia: https://huggingface.co/ulmentflam/gpt2-124m-fineweb-mojo
- Pixi (gestor de entornos usado en las instrucciones de generacion): https://pixi.sh
