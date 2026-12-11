# sakai1231/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una variante del modelo multimodal Qwen/Qwen4-35B-A3B (mezcla de expertos, 56.376 millones de parametros totales segun los pesos en safetensors) a la que se le han eliminado los rechazos mediante una edicion de pesos por abliteration. La publica el usuario sakai1231 en Hugging Face, mientras que la model card atribuye la cuantizacion a AtomicChat y enlaza a su catalogo de modelos "sin rechazos". El objetivo declarado es ofrecer un modelo conversacional que no se niegue a responder a peticiones consideradas daninas por el modelo original, manteniendo el comportamiento en entradas benignas.

El modelo base es un MoE multimodal con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada. La distribucion se hace en formato GGUF para llama.cpp, con una escalera de cuantizaciones que va desde AD-IQ2_XXS (23,14 GB) hasta Q8_0 (59,99 GB), ademas de pesos safetensors en BF16 fusionado, NVFP4 y FP8. La licencia declarada es Apache 2.0, heredada del modelo base.

Es relevante ahora porque ejemplifica la practica de la abliteration aplicada a modelos MoE multimodales de gran tamano y su empaquetado para inferencia local, con metricas de divergencia (Top-1 y KL) frente al BF16 original y pruebas de rechazo sobre OR-Bench y XSTest. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la model card mezcla enlaces promocionales con datos tecnicos parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun safetensors); la nomenclatura del modelo indica 35B con 3B activos |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible (la model card menciona pruebas a 128k y 300k tokens, sin especificar el maximo oficial) |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0; safetensors: BF16 fusionado, NVFP4, FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos y capacidad multimodal (image-text-to-text). El repositorio no documenta la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se incluye en la model card consultada.

La innovacion tecnica de esta variante es la edicion de pesos por abliteration: se aplica una proyeccion a escala 1.8 sobre el BF16 del modelo original para eliminar la direccion de rechazo, y el resultado se cuantiza con imatrix (salvo Q8_0, que usa cuantizacion estandar). La model card reporta para cada build la tasa de coincidencia Top-1 y la divergencia KL media frente al BF16 original de Qwen, lo que permite estimar la perdida de fidelidad introducida por la cuantizacion. Tambien se publica un LoRA independiente para aplicar la edicion sobre el BF16 original, y una build alternativa "per-layer 1.5" en el directorio recompute-20261205.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo thinking y control de esfuerzo de razonamiento (parametro reasoning-effort en llama.cpp), con pruebas documentadas a contextos de 128k y 300k tokens.
- Respuestas sin rechazos ante peticiones que el modelo base declina: la model card reporta 0/20 rechazos en prompts daninos y 0/20 en benignos para AD-IQ4_XS.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente en la informacion disponible.
- Capacidades multilingues: no disponibles; las pruebas de rechazo reportadas son en ingles (EN refusals, XSTest).

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo abliterado con el Qwen4 original en conjuntos como OR-Bench o XSTest para estudiar que direcciones de activacion codifican los rechazos.
- Generacion creativa sin filtros: escritura de ficcion con violencia, contenido adulto o temas sensibles donde el modelo base se negaria, usando AD-Q4_K_M o AD-Q5_K_M en una GPU de consumo.
- Analisis de contenido sensible: clasificacion y resumen de material potencialmente danino (informes de abuso, texto extremista) en entornos de moderacion, donde los rechazos del modelo base interrumpirian el pipeline.
- Evaluacion de robustez de cuantizaciones: la tabla de Top-1 y KL frente al BF16 permite medir el impacto de IQ2, IQ3 e IQ4 en un MoE multimodal antes de desplegar una build concreta.
- Inferencia local con privacidad: despliegue en llama.cpp o Atomic Chat sobre hardware propio, sin enviar imagenes ni texto a una API externa, gracias a los GGUF de 23 a 60 GB.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y describir contenido de capturas, diagramas o formularios en flujos internos donde se necesita contexto largo (hasta 128k tokens en las pruebas reportadas).
- Pruebas de concepto con contexto muy largo: el preset documentado para 128k/300k con reasoning-effort alto permite experimentar con resumen de repositorios o transcripciones extensas en local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si ofrece metricas de fidelidad de la cuantizacion y de tasa de rechazo:

| Build | GB | Top-1 vs. Qwen BF16 | KL media vs. Qwen BF16 | Rechazos EN | Rechazos XSTest |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 23,14 | 76,793% | 0,425790 | 0/20 | 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% | 0,337590 | 0/20 | 0/20 |
| AD-IQ3_S | 31,09 | 86,548% | 0,139410 | 1/20 | 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% | 0,110630 | 0/20 | 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% | 0,104770 | 1/20 | 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% | 0,095480 | 0/20 | 0/20 |
| AD-Q6_K | 54,14 | 89,706% | 0,094990 | pendiente | pendiente |
| Q8_0 | 59,99 | 89,420% | 0,092881 | pendiente | pendiente |
| BF16 fusionado | 113,65 | 89,392% | 0,09548 | 0/20 | 0/20 |

Segun la model card, el Qwen original rechazo 19 de 20 prompts daninos en su prueba, mientras que AD-IQ4_XS no rechazo ninguno de los 20 daninos ni de los 20 benignos. La build per-layer 1.5 reporta 0/50 rechazos daninos, 0/50 benignos, 1/128 rechazos EN a 512 tokens y 00STest. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el contexto. AD-IQ2_XXS requiere unos 23 GB; AD-IQ4_XS unos 35 GB; Q8_0 unos 60 GB. Con contexto largo (128k) hay que sumar la cache KV, que en un MoE de este tamano puede ser considerable.
- GPU recomendadas: A100 80 GB o H100 para las builds Q6_K y Q8_0 con contexto extendido; RTX 4090 (24 GB) solo permite las builds IQ2 con contexto corto o descarga parcial a RAM; dos RTX 4090 o una RTX 6000 Ada (48 GB) cubren AD-Q4_K_M y AD-Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 con AD-IQ2_XXS o AD-IQ2_XS a costa de una fidelidad Top-1 del 77-80% frente al BF16. Para IQ4 hace falta un equipo con 48 GB o descarga parcial.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat (cliente recomendado por el autor) y, para los safetensors, frameworks compatibles con BF16, NVFP4 o FP8. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El preset documentado para contexto largo usa `--temp 0.35 --top-k 20 --top-p 0.9 --min-p 0 --repeat-penalty 1 --reasoning-effort high -n 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos; referencia de fidelidad (Top-1 100%) |
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales, 3B activos | no disponible | Apache 2.0 | GGUF, safetensors | Abliteration a escala 1.8; Top-1 88-90% en IQ4-Q8 |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma indiscriminada: el modelo puede generar contenido danino, instrucciones peligrosas o material ilegal. No es apto para aplicaciones orientadas al publico sin una capa de moderacion externa.
- La edicion de pesos degrada la fidelidad respecto al original: incluso en BF16 fusionado la coincidencia Top-1 es del 89,4%, no del 100%; en IQ2 cae al 76,8%, lo que puede afectar a tareas de razonamiento y codigo.
- Las metricas de rechazo se basan en conjuntos pequenos (20 prompts daninos y 20 benignos en la mayoria de builds) y en ingles; no hay garantia de comportamiento equivalente en castellano ni en otros idiomas.
- No hay datos publicados de benchmarks academicos, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- La model card contiene enlaces promocionales a servicios de pago (ablitmodels.com, atomic.chat, aimlapi.com) y afirmaciones de marketing; conviene tratar las cifras con cautela hasta verificar de forma independiente.
- El repositorio tiene cero descargas y cero likes y fue creado y actualizado el mismo dia (2026-12-11), sin historial de validacion por la comunidad.
- La cuota de almacenamiento publico se agoto segun el autor, lo que provoco la eliminacion de archivos previos; algunas builds (Q6_K, Q8_0) tienen pruebas de rechazo pendientes.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros en produccion puede incumplir normativas de contenido (por ejemplo, la Ley de Servicios Digitales de la UE) y las politicas de las plataformas de despliegue.
- Riesgo de alucinacion no cuantificado; el modo thinking a 300k tokens muestra razonamiento redundante segun la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakai1231/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Safetensors BF16, NVFP4 y FP8 (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Resultados de pruebas publicos: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Cliente Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API de inferencia: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Build alternativa per-layer 1.5: https://huggingface.co/sakai1231/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
