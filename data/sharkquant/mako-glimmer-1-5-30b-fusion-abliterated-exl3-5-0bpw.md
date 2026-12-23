# SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw es una cuantizacion EXL3 de 5.0 bits por peso (bpw) de un modelo multimodal de 29,6B parametros densos derivado de Muse Glimmer 1.5 30B (Meta), sobre el que SharkQuant aplica primero una edicion de ablacion direccional de rango 1 (104 tensores `o_proj`/`down_proj`) y despues una fusion de dos LoRA de rango 16 en un merge de rango 32 sobre las capas de lenguaje 36-51. El resultado es un checkpoint "abliterated" y sin censura, orientado a generacion de codigo, depuracion y uso de herramientas en esquema Hermes.

El modelo conserva la arquitectura original: 52 capas de texto, torre visual ViT-G/14 de 50 capas y contexto declarado de 1M+ tokens. La cuantizacion se realizo con ExLlamaV3 1.7.4 a 5.0 bpw para el lenguaje, 6 bits para `lm_head` y torre visual, y codebook `mul1`, empaquetado en cinco shards safetensors que suman 20,89 GB (19,46 GiB). Incluye soporte de decodificacion especulativa DFlash-2 con un drafter opcional de 1,88 GB.

Su relevancia es limitada y experimental: el autor etiqueta la release como "Experimental Pilot B" con solo 164 ejemplos de entrenamiento en la mezcla de fusion, 42 descargas y 1 like. No hay evidencia publicada de superioridad sobre el modelo base, de tasas de rechazo tras la fusion ni de inferencia visual validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas de texto + torre ViT-G/14 de 50 capas) |
| Parametros totales | 29,6B declarados por el autor; 10.446.330.240 parametros en metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens declarados; KV cache global de 13 capas full-attention, 2 KV heads, `head_dim=128` (13 KiB/token en FP16) |
| Tipos de cuantizacion | EXL3 5.0 bpw (lenguaje), 6-bit (lm_head y vision), codebook `mul1`, calibracion 128x2.048, `out_scales: auto` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 5 shards, 20,89 GB) |

## Arquitectura y entrenamiento

La base es Muse Glimmer 1.5 30B de Meta: un transformer denso de 29,6B parametros con 52 capas de texto y una torre visual ViT-G/14 de 50 capas, con atencion completa en 13 capas y atencion de ventana deslizante de 2048 tokens en el resto (cache SWA plana de ~0,08 GB). El pipeline de SharkQuant parte de los pesos BF16 abliterated de OpenUncensored, que aplican una edicion direccional de rango 1 sobre 104 tensores `o_proj` y `down_proj` (capas L0-L51) para eliminar direcciones de rechazo.

Sobre esa base se fusionan dos LoRA de rango 16 en un merge de rango 32 sobre `q_proj`, `v_proj` y `mlp.up_proj` de las capas de lenguaje 36-51 (48 tensores), con escalas 0,1875 para codigo y 0,125 para herramientas, merge en FP32 y un unico redondeo a BF16. La mezcla de entrenamiento consta de 164 ejemplos: 96 continuaciones/soluciones de codigo, 36 llamadas `read_file` adaptadas y 32 ejercicios sinteticos de esquema Hermes (aclaraciones, correcciones, errores y tests), con perdida solo en el turno del asistente y trayectorias train/val disjuntas. Los datasets citados incluyen trazas de codigo y depuracion de Fable 5, DeepSeek V4.1 Flash, Kimi K3 y GLM 5.2. La cuantizacion final se hizo con ExLlamaV3 1.7.4 (commit `01194eba`).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla nativa `chat_template.jinja`.
- Generacion y depuracion de codigo, con enfasis en continuaciones y soluciones (96 de los 164 ejemplos de fusion).
- Tool calling / function calling en esquema Hermes, con ejemplos de llamadas `read_file` y manejo de aclaraciones, correcciones y errores.
- Capacidad multimodal image-text-to-text declarada por la torre ViT-G/14, aunque el autor indica que la inferencia visual no esta establecida.
- Decodificacion especulativa DFlash-2 con drafter opcional (`k=7`), con speedup medido de 2,99x en las comprobaciones offline.
- Modo "abliterated/uncensored": se han eliminado direcciones de rechazo, lo que reduce negativas a peticiones.
- Razonamiento multi-paso y uso de agentes: no validado en la model card (solo se menciona soporte de tool calling).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede completar y depurar funciones gracias al ajuste sobre trazas de codigo de Fable 5, DeepSeek V4.1 Flash, Kimi K3 y GLM 5.2, con un contexto declarado de 1M+ tokens que permite incluir repositorios completos.
- Agente de edicion de ficheros: las 36 llamadas `read_file` adaptadas al esquema Hermes permiten integrarlo en flujos de agente que leen y modifican codigo, siempre que se valide el formato de tool calling en produccion.
- Generacion de tests y correcciones en pipelines de CI: los 32 ejemplos sinteticos de tests, errores y correcciones lo hacen adecuado para tareas de reparacion automatica de fallos, aunque con validacion humana.
- Chat conversacional sin filtros de contenido: el proceso de ablacion direccional lo orienta a escenarios donde se requiere baja tasa de rechazo (investigacion de seguridad, red teaming, generacion de contenido sensible), con las advertencias legales correspondientes.
- Evaluacion de tecnicas de cuantizacion: al existir checkpoints hermanos (stock, abliterated y assistant drafter) con la misma receta EXL3 5.0 bpw, sirve como banco de pruebas para medir el impacto de fusion y ablacion.
- Despliegue en GPU unica de gama alta: con 20,89 GB de pesos y KV cache de 13 KiB/token, cabe en una RTX PRO 6000 Blackwell o A100 40GB con contexto moderado, lo que permite servir un modelo de 29,6B en una sola tarjeta.
- Aceleracion de inferencia con DFlash-2: el drafter de 1,88 GB y `k=7` permiten reducir latencia en cargas de generacion larga, con speedup medido de 2,99x en las pruebas del autor.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Comprobaciones offline EXL3 (target solo) | 15/15, 34,66 s, 1,00x | RTX PRO 6000 Blackwell, cache 16.384 tokens, greedy |
| Comprobaciones offline EXL3 (target + DFlash-2, k=7) | 15/15, 11,58 s, 2,99x | Paridad de texto exacta |
| Comparativa pareada BF16 (500 tareas) | 495/500 vs 494/500, p = 1,0 | Frente al baseline abliterated BF16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que la superioridad de precision sobre la base, la tasa de rechazo tras la fusion, la ejecucion real de Hermes y la inferencia visual no estan establecidas.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,89 GB de pesos (19,46 GiB) mas KV cache (13 KiB/token en FP16, ~1,74 GB a 128K y ~3,49 GB a 256K), ~0,08 GB de cache SWA-2048 y memoria para activaciones. Presupuesto realista de 24-32 GB para contexto corto y 32-48 GB para contexto largo.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las pruebas del autor), A100 40GB, H100 80GB. En consumer, una RTX 4090 de 24 GB queda muy justa (pesos 19,46 GiB + activaciones + KV cache); una RTX 5090 de 32 GB es el minimo comodo.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) con contexto moderado; en RTX 4090 (24 GB) solo con contexto corto y sin drafter.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del modelo), con soporte de DFlash-2 para decodificacion especulativa. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son opciones directas. vLLM y TGI no soportan el formato EXL3.
- Latencia y throughput: las pruebas offline del autor reportan 34,66 s para 15 comprobaciones con el target solo y 11,58 s con DFlash-2 (`k=7`), lo que supone 2,99x de speedup. No hay cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw | 29,6B densos | 1M+ | EXL3 5.0 bpw | Apache 2.0 | Fusion Pilot B + ablacion; experimental |
| Muse-Glimmer-1.5-30B-EXL3-5.0bpw (SharkQuant) | 29,6B densos | 1M+ | EXL3 5.0 bpw | Apache 2.0 | Pesos stock de Meta, misma receta EXL3 |
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw (SharkQuant) | 29,6B densos | 1M+ | EXL3 5.0 bpw | Apache 2.0 | Solo ablacion direccional; baseline de la fusion |
| Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw (SharkQuant) | No disponible (drafter) | No disponible | EXL3 5.0 bpw | Apache 2.0 | Drafter DFlash-2 opcional, 1,88 GB |

No se dispone de datos de benchmarks comparativos con modelos de otros autores de tamano similar (por ejemplo, familias de 30B densos de codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor lo etiqueta como "Experimental Pilot B" con solo 164 ejemplos de fusion; la superioridad sobre el modelo base no esta demostrada (495/500 vs 494/500, p = 1,0).
- La tasa de rechazo tras la fusion, la ejecucion real de llamadas Hermes y la inferencia visual no estan validadas.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de generacion de codigo en benchmarks estandar; con solo 96 ejemplos de codigo en la mezcla, la mejora sobre la base puede ser marginal.
- Sesgos: el proceso de ablacion direccional elimina direcciones de rechazo, lo que puede aumentar la generacion de contenido sensible o inapropiado; no se han publicado evaluaciones de sesgo.
- Idiomas: no disponibles; la model card no documenta cobertura multilingue.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo deriva de pesos de Meta con posible licencia adicional no documentada; conviene verificar la licencia de la base antes de produccion.
- Cuantizacion EXL3 acoplada a ExLlamaV3: no es portable a vLLM, TGI, llama.cpp ni Ollama, lo que limita las opciones de despliegue.
- El checkpoint base de metadatos del Hub muestra 10.446.330.240 parametros frente a los 29,6B declarados en la model card; la discrepancia no se explica en la informacion disponible.
- Contexto de 1M+ tokens declarado pero no validado; el KV cache de 13 KiB/token hace inviable el contexto maximo en GPUs de 24 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-EXL3-5.0bpw
- Modelo base en Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Modelo abliterated: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw
- Drafter DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Pesos originales de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Ablacion de OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Dataset Fable 5: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Dataset DeepSeek V4.1 Flash Nemotron: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Dataset Kimi K3: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Dataset GLM 5.2: https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
