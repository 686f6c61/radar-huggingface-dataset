# V3sr/GLM-4.7-Flash-chonk-GGUF

## Resumen

GLM-4.7-Flash-chonk-GGUF es un paquete de cuantizaciones GGUF calibradas del modelo zai-org/GLM-4.7-Flash, publicado por el usuario V3sr. El modelo base es un transformer de tipo MoE con arquitectura `deepseek2` y Multi-head Latent Attention (MLA), con 29.943.393.920 parametros totales (aproximadamente 30B) y unos 3B parametros activos, distribuidos en 64 expertos enrutados mas 1 experto compartido. Esta pensado para inferencia local en GPU de consumo de 16 GB y 24 GB.

La relevancia de este paquete reside en su estrategia de cuantizacion: en lugar de convertir las proyecciones MLA a FP16 o Q8_0 como hace la cuantizacion GGUF estandar, mantiene en BF16 nativo todas las proyecciones de atencion MLA, la FFN densa de la capa 0, los expertos compartidos, los routers, los embeddings y la cabeza del modelo, y calibra los expertos enrutados con una importance matrix. Segun el autor, esto reduce la divergencia KL en WikiText 2 unas 3.4 veces respecto a un Q8_0 estandar.

El repositorio tiene un tamano de 33.9 GB e incluye un unico fichero GGUF verificado (`GLM-4.7-Flash-Q8_0-BF16p.gguf`), compatible con llama.cpp, LM Studio, Ollama y con el runtime chonk.cpp v2.0 del mismo autor. La licencia es MIT tanto para los pesos base como para la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-head Latent Attention (MLA), tipo `deepseek2` / `glm4` |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B (64 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de lanzamiento usan `--ctx 16384`) |
| Tipos de cuantizacion | Q8_0 en expertos enrutados con MLA, FFN densa de capa 0, expertos compartidos, routers, embeddings y LM head en BF16 nativo; calibracion con importance matrix |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (un unico fichero: `GLM-4.7-Flash-Q8_0-BF16p.gguf`, 33.862.223.168 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atencion Multi-head Latent Attention (MLA), la misma familia de mecanismos empleada en DeepSeek-V2/V3. Cuenta con 64 expertos enrutados mas un experto compartido y aproximadamente 3B parametros activos sobre un total de ~30B, lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta publicacion es la cuantizacion: el autor mantiene en BF16 nativo las proyecciones MLA (`attn_q_a`, `attn_q_b`, `attn_kv_a_mqa`, `attn_kv_b`, `attn_k_b`, `attn_v_b`, `attn_output`), la FFN densa de la capa 0, los expertos compartidos, los routers, los embeddings y la cabeza del modelo, y solo cuantiza a Q8_0 los expertos enrutados, calibrados con una importance matrix. El autor justifica esta decision argumentando que la cuantizacion estandar de MLA a FP16 o Q8_0 provoca recorte del rango dinamico de BF16 y degrada la calidad: reporta 0.0610 de KLD media para un Q8_0 estandar y 0.3051 para un Q5_K_M con proteccion FP16, frente a 0.018182 para este paquete.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables de la familia GLM-4.7-Flash, aunque la model card no las detalla explicitamente.
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Compatibilidad con endpoints tipo OpenAI a traves de llama-server (`--host`/`--port`).
- Ejecucion local en GPU de consumo mediante cache dinamico de expertos y offload de MoE a CPU.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU de 24 GB: el paquete esta disenado para ejecutarse con `llama-server` usando cache dinamico de expertos (`--moe-cache-mib 12288`) y offload parcial de MoE a CPU, lo que permite servir un modelo de ~30B en una RTX 4090 o similar.
- Despliegue en GPU de 16 GB: el autor etiqueta el paquete como apto para 16 GB y 24 GB, por lo que sirve para prototipado local en equipos de gama alta de consumo con cuantizacion Q8_0 y cache de expertos reducida.
- Servidor compatible con API OpenAI: al lanzarse con `llama-server --jinja`, el modelo expone un endpoint HTTP que puede conectarse a clientes que hablan el protocolo OpenAI, util para integrar en aplicaciones existentes sin reescribir el cliente.
- Evaluacion de calidad de cuantizacion: el repositorio incluye `glm47_receipt.json` y logs de `llama-perplexity`, lo que lo convierte en un caso practico para investigadores que quieran reproducir la comparativa KLD/PPL frente a BF16.
- Sustitucion de llama.cpp por chonk.cpp: el autor ofrece chonk.cpp v2.0 como reemplazo drop-in de llama.cpp con cache dinamica de VRAM para expertos, batching continuo y prestamo de buffers de computo, orientado a servir modelos MoE MLA en VRAM limitada.
- Experimentacion con modelos MoE de ~30B en local: util para desarrolladores que quieran probar un MoE de 64 expertos sin infraestructura de datacenter, aprovechando que solo ~3B parametros estan activos por token.
- Pipeline de generacion de texto por lotes: compatible con `llama.cpp`, LM Studio y Ollama, lo que facilita integrarlo en scripts de generacion offline.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WikiText 2 test, 8 x 512 tokens, frente a la conversion BF16 exacta del GGUF):

| Metrica | Valor |
|---|---|
| Fichero | `GLM-4.7-Flash-Q8_0-BF16p.gguf` |
| Tamano | 31.54 GiB |
| KLD media vs BF16 | 0.018182 +/- 0.005525 |
| WikiText 2 PPL | 14.3559 (base BF16: 14.1114) |
| Same Top 1 | 96.86% |
| KLD Q8_0 estandar (referencia del autor) | 0.0610 |
| KLD Q5_K_M con proteccion FP16 (referencia del autor) | 0.3051 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 31.54 GiB (33.862.223.168 bytes). En GPU de 32 GB o mas puede residir completamente en VRAM. En GPU de 24 GB requiere offload parcial de MoE a CPU con `-cmoe --moe-cache-mib 12288`. En GPU de 16 GB el autor lo etiqueta como soportado, presumiblemente con cache de expertos mas reducida y mayor offload.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de 32 GB+ para ejecucion completamente en VRAM; RTX 4090 (24 GB) con cache dinamico de expertos y offload parcial.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con offload parcial y en GPUs de 32 GB o mas sin offload.
- Opciones de despliegue: llama.cpp (stock), chonk.cpp v2.0, LM Studio, Ollama, llama-server con `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona batching continuo en chonk.cpp v2.0, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-chonk-GGUF (este) | ~30B totales, ~3B activos | No disponible | MIT | GGUF en HF | Cuantizacion Q8_0 con MLA en BF16 nativo |
| GLM-4.7-Flash (base) | ~30B totales, ~3B activos | No disponible | MIT | Pesos originales en HF | Modelo base sin cuantizar |
| Q8_0 estandar de GLM-4.7-Flash | ~30B totales, ~3B activos | No disponible | MIT | GGUF en HF | KLD 0.0610 segun el autor, 3.4x peor que este paquete |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Los idiomas soportados no estan disponibles; no se puede asumir cobertura multilingue sin verificar el modelo base.
- La licencia MIT del paquete y del modelo base permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion.
- El fichero GGUF ocupa 31.54 GiB, por lo que en GPU de 24 GB o menos es obligatorio el offload parcial de MoE a CPU, con la penalizacion de latencia correspondiente.
- La cuantizacion solo se ha verificado con un unico fichero (Q8_0-BF16p); no hay otras variantes en el repositorio a pesar del titulo "chonk-GGUF".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- El runtime chonk.cpp v2.0 es un proyecto del mismo autor; su compatibilidad con llama.cpp stock se afirma en la model card, pero no hay verificacion independiente en la informacion disponible.
- La arquitectura `deepseek2`/MLA con MoE puede no estar soportada en todas las versiones de llama.cpp, LM Studio u Ollama; conviene verificar la version antes de desplegar.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), solo metricas de perplejidad y KLD.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/V3sr/GLM-4.7-Flash-chonk-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Licencia de chonk.cpp: https://github.com/V3sr/chonk.cpp/blob/main/LICENSE
- Catalogo del autor en Hugging Face: https://huggingface.co/V3sr
- NemoChonk 95B Pack: https://huggingface.co/V3sr/NemoChonk-Nano-95B-A7B-chonk-GGUF
- Cascade 3 30B Pack: https://huggingface.co/V3sr/Nemotron-Labs-Cascade-3-30B-A3B-chonk-GGUF
- Ornith 1.5 35B Pack: https://huggingface.co/V3sr/Ornith-1.5-35B-A3B-chonk-GGUF
