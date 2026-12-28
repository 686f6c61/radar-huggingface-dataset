# superbolt-labs/gemma-4-31B-it-EXL3

## Resumen

Gemma 4 31B IT EXL3 es una cuantizacion de 4 bits del modelo multimodal `google/gemma-4-31B-it`, publicada por SuperBolt Labs el 24 de diciembre de 2026. No es un modelo entrenado desde cero, sino una distribucion optimizada de pesos en formato EXL3 (ExLlamaV3) que reduce la huella de VRAM de los 57,18 GiB en BF16 a 14,64 GiB en la rama principal, manteniendo una fidelidad de distribucion de salida elevada (KLD medio de 0,00652 nats y 98,24 % de coincidencia Top-1 frente a la referencia BF16).

El modelo resuelve el cuello de botella de memoria para servir un modelo de 31B con torre de vision en GPUs de consumo y profesionales de 16-32 GiB, sin pasar por GGUF: usa el runtime nativo de ExLlamaV3/TabbyAPI y dispone de plugins para vLLM y SGLang. La cuantizacion emplea asignacion de bits por tensor guiada por sensibilidad KL (flujo `sc_trace` → `sc_measure --shaped` → `sc_optimize --alpha 2.0`) y mantiene embeddings, `lm_head` y torre de vision en 6 bits.

Es relevante ahora porque el repo ofrece cuatro ramas de precision escalonadas (4,00, 3,50, 3,00 y 2,50 bits por peso) con metricas de calidad y throughput medidos en RTX 5090, lo que permite elegir el punto de la frontera calidad/memoria segun el hardware disponible. La arquitectura base combina 10 capas de atencion global completa con 50 capas de atencion deslizante con ventana de 1024 tokens, y una longitud de contexto nativa de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: 10 capas de atencion global completa + 50 capas de atencion deslizante (ventana w=1024); torre de vision incluida |
| Parametros totales | Etiqueta del modelo: 31B; parametros de pesos completos reportados por metadatos del Hub: 8.626.521.580 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 256K tokens nativos (tope por peticion individual); capacidad agregada de KV en pool mayor con streams concurrentes |
| Tipos de cuantizacion | EXL3 en cuatro ramas: 4.00bpw_sc (`main`), 3.50bpw, 3.00bpw, 2.50bpw; embeddings, `lm_head` y torre de vision en 6 bits; KV cache Q8_0 (42,50 KiB/tok), BF16 (80,00 KiB/tok) o Q4_0 (22,50 KiB/tok) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | Safetensors cuantizados EXL3, libreria `exllamav3`; tamano del repo 58,1 GB |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un modelo instruido multimodal de tipo image-text-to-text. La capa de atencion esta dividida en 60 capas: 10 con atencion global completa y 50 con atencion deslizante limitada a 1024 tokens, lo que reduce el coste de KV cache a 42,50 KiB/token con KV en Q8_0. La torre de vision se conserva intacta en precision de 6 bits en la cuantizacion, de modo que el pipeline de imagen a texto no depende de pesos bf16 sin cuantizar.

El trabajo de SuperBolt Labs no incluye reentrenamiento: es una cuantizacion calibrada por sensibilidad KL. El flujo usa `sc_trace`, `sc_measure --shaped` (sensibilidad KL por tensor con forma LDLQ) y `sc_optimize --alpha 2.0`, con verificacion mediante `qbench` del repositorio ExLlamaV3. La verificacion reporta, frente a la referencia BF16 (PPL 1,1817), un KLD medio de 0,00652 nats y 98,24 % de coincidencia Top-1 en la rama de 4,00 bpw. Datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional e instrucciones en modo IT.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`): descripcion de imagenes, respuesta visual a preguntas y conversacion sobre contenido grafico.
- Razonamiento de contexto largo: 256K tokens nativos por peticion, ampliables en capacidad agregada con KV en pool.
- Codigo y matematicas: capacidades heredadas del modelo base Gemma 4 31B IT; no se publican cifras especificas en la informacion disponible.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling y uso en agentes: no documentado en la informacion disponible.
- Servido con decodificacion de alta velocidad mediante EXL3 en ExLlamaV3/TabbyAPI, vLLM y SGLang.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto al texto de la consulta y mantener conversaciones multi-turno con hasta 256K tokens de contexto nativo, lo que permite arrastrar historial e imagenes previas sin truncar.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de facturas, formularios o graficos escaneados combinando la torre de vision en 6 bits con generacion de texto en la misma sesion.
- Asistente de codigo sobre repositorios: con contexto nativo de 256K tokens, el modelo puede cargar varios ficheros y responder sobre ellos; la rama 4.00bpw mantiene un KLD de 0,00652 nats frente a BF16, lo que reduce el riesgo de degradar el codigo generado por la cuantizacion.
- Despliegue en servidor con vLLM o SGLang: usando `vllm serve` con KV cache en fp8 o `sglang.launch_server --quantization exl3`, el modelo entra en un plano de 16-32 GiB y se integra en una API compatible con OpenAI para backends de aplicacion.
- Inferencia local en estacion de trabajo con GPU de consumo: la rama 3.50bpw (12,93 GiB) o 3.00bpw (11,23 GiB) cabe en GPUs de 16 GiB, con hasta 215K/256K tokens de capacidad KV en Q8_0, adecuada para prototipos y evaluaciones de investigacion.
- Evaluacion comparativa de cuantizaciones: las cuatro ramas con KLD, PPL y coincidencia Top-1 permiten medir el impacto de la cuantizacion sobre una tarea concreta antes de fijar la rama de produccion.
- Procesamiento batch de imagenes en RTX 5090: con 69,4 tok/s a 4K y 62,7 tok/s a 32K en la rama 4.00bpw, el modelo sirve tareas de captioning o clasificacion visual de forma continua en una unica GPU.

## Benchmarks y rendimiento

Metricas de fidelidad y velocidad publicadas por SuperBolt Labs. Referencia BF16: 57,18 GiB de VRAM, PPL 1,1817, suelo de ruido KLD 0,00019 / Top-1 99,70 %.

| Rama | VRAM de pesos | PPL | KLD medio (nats) | Coincidencia Top-1 | Decode RTX 5090 (4K / 32K) | KV disponible (3090 / 5090, Q8) | GPU minima |
|---|---:|---:|---:|---:|---|---|---|
| `main` (4.00bpw_sc) | 14,64 GiB | 1,1890 | 0,00652 | 98,24 % | 69,4 / 62,7 tok/s | 7,9G (174K) / 15,9G (367K) | 24-32 GiB |
| `3.50bpw` | 12,93 GiB | 1,1959 | 0,01224 | 97,74 % | 72,9 / 64,9 tok/s | 9,6G (215K) / 17,6G (408K) | 16 GiB |
| `3.00bpw` | 11,23 GiB | 1,2143 | 0,02592 | 96,65 % | 78,0 / 69,0 tok/s | 11,3G (256K) / 19,3G (449K) | 16 GiB |
| `2.50bpw` | 9,52 GiB | 1,2657 | 0,06827 | 94,45 % | 85,2 / 74,6 tok/s | 13,0G (297K) / 21,0G (490K) | 12 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 9,52 GiB (2.50bpw), 11,23 GiB (3.00bpw), 12,93 GiB (3.50bpw) y 14,64 GiB (4.00bpw). A esa cifra hay que sumar la KV cache: 42,50 KiB/token con KV Q8_0, 80,00 KiB/token en BF16 y 22,50 KiB/token en Q4_0.
- GPU recomendadas para la rama `main` (4.00bpw): 24-32 GiB de VRAM, es decir, RTX 3090, RTX 4090, RTX 5090, RTX A6000, A100 40/80 GB o H100.
- Cabe en GPU de consumo: las ramas 2.50bpw, 3.00bpw y 3.50bpw estan marcadas para tarjetas de 12 o 16 GiB; la rama 4.00bpw requiere 24-32 GiB. La model card reporta ademas capacidad KV Q8 disponible en RTX 3090 y RTX 5090.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (nativo); vLLM mediante `yeasah/vllm-exl3-plugin` (NVIDIA sm_80+); SGLang mediante `sybil-solutions/trellis-serve` (paquete `sglang-exl3`). No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido en RTX 5090: de 62,7 a 74,6 tok/s a 32K y de 69,4 a 85,2 tok/s a 4K, segun la rama (la rama de menor bitrate es la mas rapida).
- Ajuste de KV cache: los ejemplos oficiales recomiendan `--kv-cache-dtype fp8` en vLLM y `fp8_e4m3` en SGLang.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/gemma-4-31B-it-EXL3 | 31B (etiqueta); 8.626.521.580 en metadatos de pesos | 256K nativos | EXL3 4.00/3.50/3.00/2.50 bpw + 6-bit en embeddings, `lm_head` y vision | Gemma Terms of Use | Hugging Face, 42 descargas, 0 likes (28-12-2026) |
| google/gemma-4-31B-it | 31B | No disponible | BF16 (referencia de 57,18 GiB) | Gemma Terms of Use | Hugging Face (modelo base) |

No se dispone de modelos comparables adicionales (mismo tamano o misma tarea) descritos en la informacion proporcionada; los datos de KLD, PPL y rendimiento de la tabla anterior corresponden exclusivamente a la referencia BF16 del propio modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: el KLD pasa de 0,00652 nats (4.00bpw) a 0,06827 nats (2.50bpw) y la coincidencia Top-1 baja de 98,24 % a 94,45 %. En tareas sensibles (codigo, matematicas, extraccion precisa) la rama de 2,50bpw puede acumular errores.
- La etiqueta de parametros del modelo (31B) no coincide con el recuento de parametros de pesos reportado por el Hub (8.626.521.580); verifique el conteo real antes de dimensionar hardware o costes.
- Licencia Gemma Terms of Use: se aplican restricciones de uso comercial y una licencia de uso prohibido, no es una licencia Apache o MIT. La model card indica expresamente que Gemma se rige por esos terminos.
- Riesgo de alucinacion: no se publican evaluaciones de hallucination; las metricas disponibles son de fidelidad de distribucion (KLD/Top-1), no de veracidad.
- Cobertura de idiomas no disponible: la model card no lista idiomas, por lo que el rendimiento en castellano no esta verificado de forma independiente.
- Contexto nativo limitado a 256K tokens por peticion; el resto de la capacidad de KV indicada en la tabla corresponde a un pool agregado entre streams concurrentes, no a una ventana mayor.
- Dependencia de runtimes especificos: EXL3 solo es compatible con ExLlamaV3/TabbyAPI y con plugins de terceros para vLLM (sm_80+) y SGLang. No hay soporte documentado para llama.cpp, Ollama o TGI.
- Repositorio con muy poca adopcion (42 descargas, 0 likes) y publicado hace pocos dias; no hay verificacion de terceros de los datos de calidad y velocidad.
- La cuantizacion preserva la torre de vision en 6 bits, pero no se documenta la calidad de la salida multimodal tras la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-31B-it-EXL3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion SuperBolt Labs gemma-4-31B-it: https://huggingface.co/collections/superbolt-labs/gemma-4-31b-it-6b2d564f8a4670da58a72683
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes/tree/main/models/google/gemma-4-31b-it
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Imagen de panorama de la version (README, assets): https://huggingface.co/superbolt-labs/gemma-4-31B-it-EXL3/resolve/main/assets/overview_light.png
