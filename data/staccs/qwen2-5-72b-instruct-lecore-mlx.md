# staccs/Qwen2.5-72B-Instruct-lecore-mlx

## Resumen

`staccs/Qwen2.5-72B-Instruct-lecore-mlx` es una cuantizacion experimental en formato MLX de 3 bits del modelo base `Qwen/Qwen2.5-72B-Instruct`, publicada por el usuario `staccs`. No se trata de un modelo nuevo ni de un fine-tuning: el autor indica explicitamente que es un "open bake" (una conversion cuantizada) del checkpoint original de Qwen, sin ablacion de seguridad ("abliterated: no, stock base") y sin garantias de que el circuito de pesos este validado.

El interes tecnico reside en el metodo de asignacion de bits: en lugar de aplicar una cuantizacion uniforme, el autor midio el dano por tensor (divergencia KL sobre distribuciones de siguiente token con un conjunto de calibracion de WikiText-2, codigo Python y sondas estructuradas) y asigno bits de forma voraz (2, 3, 4 u 8 bits por capa) hasta encajar en un presupuesto de tamano. El resultado pesa unos 26,80 GB en 6 shards safetensors, con una perplexidad de WikiText-2 de 7,8869 frente a 5,0688 del modelo bf16 de referencia.

Es relevante ahora porque ilustra una via practica para ejecutar un modelo de 72B en hardware Apple Silicon de 36 GB o 128 GB (Strix Halo) mediante `mlx-lm`, aunque el propio autor advierte de que el estado del "gate" de validacion esta mayoritariamente en `pending` o `fail` y de que la tarjeta retira afirmaciones de versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia `Qwen2ForCausalLM` (`model_type: qwen2`) |
| Parametros totales | 72B (heredados del modelo base `Qwen/Qwen2.5-72B-Instruct`); el recuento de parametros del repo figura como no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso pasa `--max-kv-size 8192`, que es un limite de KV cache, no la ventana nativa del modelo) |
| Tipos de cuantizacion | MLX affine 3-bit con group size 64 y predicado por capa; histograma de tensores lineales: 295 a 2 bits, 174 a 3 bits, 91 a 4 bits, 0 a 8 bits; embeddings a 4 bits, `lm_head` a 6 bits |
| Idiomas soportados | en (segun la model card y los tags) |
| Licencia | other (licencia del modelo base Qwen2.5-72B-Instruct; consultar terminos upstream) |
| Formato de pesos | safetensors (MLX), 6 shards, 26,80 GB totales; 24,96 GiB de pesos en la tabla del autor |

Datos adicionales del repo: tamano del repositorio 29,8 GB, 213 descargas, 0 likes, creado el 2026-10-15 y actualizado el 2026-12-17. Incluye `tokenizer.json`, `vocab.json`, `merges.txt`, `model.safetensors.index.json`, `config.json`, `tokenizer_config.json`, `chat_template.jinja` y `special_tokens_map.json`. Se menciona un fichero adicional `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-72B-Instruct original: un transformer causal decoder-only de 72B parametros, sin mezcla de expertos, con atencion completa y ventana de contexto larga (el valor exacto no se detalla en la informacion disponible). No hay entrenamiento adicional por parte de `staccs`: el autor declara explicitamente "stock base" y "abliterated: no", de modo que las capacidades, el ajuste por instrucciones y el alineamiento (RLHF/DPO) son los del checkpoint de Qwen.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion. Cada tensor lineal del decoder se cuantizo por separado con MLX affine (group 64) a 2, 3 y 4 bits, midiendo el dano como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibracion de 3066 tokens de train de WikiText-2, 1022 tokens de codigo Python y la sonda estructurada de leCore (prosa, codigo, SQL, markdown). Despues se partio de 4 bits en todas las capas y se aplico un descenso voraz: en cada paso se elegia la degradacion con menor dano medido por byte ahorrado hasta cumplir el presupuesto de tamano. La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa. El autor reporta 2,948 bpw (bits por peso, contando 0,5 de escala/sesgo bf16 por grupo de 64) y una perplexidad de WikiText-2 de 7,8869 (32704 tokens) frente a 5,0688 del bf16, y de 3,5566 en codigo Python (8176 tokens) frente a 2,5563.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredados de Qwen2.5-72B-Instruct.
- Razonamiento, matematicas y generacion de codigo (el autor evalua GSM8K y perplexidad sobre codigo Python).
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite uso en modo conversacional con `mlx-lm`.
- Capacidades multilingues: la model card declara unicamente `en`, por lo que el soporte multilingue del modelo base no esta garantizado en esta publicacion.
- Tool calling / function calling y uso en agentes: no disponible como capacidad verificada en esta publicacion; dependera del checkpoint base y de la plantilla de chat.
- Modo de razonamiento extendido ("thinking"): no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo solo de texto).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el caso principal declarado por el autor. Con 26,80 GB de pesos cabe en un Mac de 36 GB (subiendo `iogpu.wired_limit_mb` a ~30000) y en un equipo de 128 GB tipo Strix Halo, ejecutando `mlx_lm.generate` con `--max-kv-size 8192` para acotar la KV cache.
- Prototipado de asistentes conversacionales en estacion de trabajo: la plantilla de chat incluida y el pipeline `text-generation` permiten montar un chat local sin depender de la nube, util para desarrollo de prompts antes de pasar a un despliegue mayor.
- Evaluacion de tecnicas de cuantizacion no uniforme: el repo documenta el metodo (KL por tensor, asignacion voraz, histograma de bits) y las metricas de perplexidad, por lo que sirve como referencia reproducible para investigar cuantizacion mixta en modelos de 72B.
- Generacion de codigo en local para tareas de autocompletado o explicacion: la perplexidad medida sobre codigo Python (3,5566 frente a 2,5563 en bf16) indica que el modelo conserva capacidad en ese dominio, aunque con degradacion medible.
- Razonamiento matematico en entornos sin GPU dedicada: los resultados de GSM8K (83,0% strict, 75,0% flexible en subconjunto de 100 problemas) permiten usar el modelo para resolver problemas aritmeticos en local, asumiendo el ruido de muestreo de ±2-4 puntos.
- Banco de pruebas de despliegue MLX frente a otros backends: el autor menciona PRs abiertos de TensorFold para ROCm, MLX y MPS, de modo que el checkpoint puede emplearse para validar loaders y comparar rendimiento entre backends.
- Analisis de calidad bajo cuantizacion agresiva: util para equipos que quieran decidir si 3 bits bastan para su caso de uso comparando las cifras publicadas (MMLU 82,1% frente a 84,0% de la cuantizacion 3-bit uniforme simulada).

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm-eval-harness 0.4.9`, ejecutados sobre los pesos enviados descomprimidos a bf16 en GPU. MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 82,1% | 83,0% | 75,0% |
| 3-bit affine uniforme, group 64 (simulado) | 84,0% | 92,0% | 76,0% |

Perplexidad sobre pesos exactos enviados (tensores MLX descomprimidos con `mx.dequantize`, ejecutados en bf16 en GPU), secuencia 512:

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 5,0688 | 2,5563 |
| Este repo (leCore Unicron mix) | 26,80 | 2,948 | 7,8869 | 3,5566 |

No se ejecutaron benchmarks de tareas downstream adicionales. El autor advierte de que la perplexidad en contexto corto no refleja toda la calidad.

## Requisitos de hardware

- VRAM/espacio para pesos: 26,80 GB en safetensors de 3 bits (24,96 GiB de pesos segun la tabla del autor); total estimado 27,46 GiB con overhead.
- Compatibilidad por memoria segun el autor: no cabe en 24 GB; si en 36 GB y en 128 GB (Strix Halo).
- GPU recomendadas: Apple Silicon con MLX (unico backend con el que se ha ejecutado, segun la model card); ROCm, MLX y MPS via TensorFold estan en PRs abiertos y sin generacion de tokens verificada.
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090); requeriria GPUs de 40 GB o mas (A100 40/80 GB, H100) si se portara a otro backend, aunque no hay ejecucion verificada fuera de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste practico en Mac de 36 GB: el autor sugiere `sudo sysctl iogpu.wired_limit_mb=30000` y limitar la KV cache con `--max-kv-size 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Qwen2.5-72B-Instruct-lecore-mlx` (este repo) | 72B, cuantizado 3-bit mixto | no disponible | MMLU 82,1%; GSM8K strict 83,0%; ppl WT-2 7,8869 | other (base Qwen) | HF, 213 descargas, solo MLX |
| `Qwen/Qwen2.5-72B-Instruct` (bf16) | 72B | no disponible en esta ficha | ppl WT-2 5,0688 (referencia del autor) | Qwen (other) | HF, checkpoint oficial |
| Cuantizacion 3-bit affine uniforme, group 64 (simulada) | 72B | no disponible | MMLU 84,0%; GSM8K strict 92,0% | – | simulacion, no es un repo publicado |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes GGUF de Qwen2.5-72B) en la informacion proporcionada. El dato llamativo de la comparativa es que la cuantizacion mixta de este repo obtiene peor MMLU y peor GSM8K que la cuantizacion uniforme simulada, pese a su menor bpw (2,948 frente a 3,5 efectivos), lo que sugiere que la asignacion por perplexidad no optimiza necesariamente tareas de razonamiento.

## Limitaciones y advertencias

- Estado de validacion incompleto: el "gate" del autor marca `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` como `pending`, y `forward-reads-circuit` como `fail`. Solo la fila `card` figura como `pass`.
- Afirmaciones retiradas: la tarjeta retira las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 presentes en los pesos, y senala que el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- Calidad degradada de forma medible: MMLU cae de 84,0% a 82,1% y GSM8K strict de 92,0% a 83,0% frente a la cuantizacion uniforme simulada; la perplexidad de WikiText-2 pasa de 5,0688 a 7,8869.
- Riesgo de alucinacion: inherente a un modelo de 72B cuantizado a 3 bits; el autor recomienda verificar las salidas en el caso de uso propio.
- Idiomas: la model card declara solo `en`; no hay evidencia de buen rendimiento en castellano en esta publicacion.
- Contexto: no se documenta la ventana nativa; el ejemplo limita la KV cache a 8192 tokens, lo que puede recortar el contexto efectivo.
- Licencia: `other`, heredada del modelo base Qwen2.5-72B-Instruct; es obligatorio revisar los terminos upstream antes de uso comercial.
- Portabilidad: solo se ha ejecutado en Apple Silicon con `mlx-lm`; los loaders para ROCm/MPS estan en PRs sin verificacion de generacion de tokens.
- Memoria: no cabe en GPUs de 24 GB; en Mac de 36 GB requiere elevar el limite de memoria wired de la GPU.
- Ruido de evaluacion: los benchmarks se calcularon sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ±2-4 puntos de ruido de muestreo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor citado en la model card: https://fullstacc.fun
- Resultados de busqueda web: no relevantes (corresponden al juego de cartas STACCS, sin relacion con el modelo).
