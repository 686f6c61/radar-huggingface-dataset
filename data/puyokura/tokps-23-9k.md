# puyokura/ToKpS-23.9K

## Resumen

ToKpS-23.9K es una edicion de la familia ToKpS-Min21, un conjunto de modelos GGUF minimos publicados por puyokura bajo licencia MIT y disenados como banco de pruebas de rendimiento (benchmark), no como modelos de lenguaje funcionales. En concreto, ToKpS-23.9K es una grafo LLaMA de una sola capa con 23.904 parametros (23,9K) que emite de forma determinista un unico token fijo (`toks`) en cualquier generacion. No realiza modelado de lenguaje: los pesos estan cableados a mano para medir tokens por segundo (tok/s) de forma aislada.

El modelo se distribuye en 33 ficheros GGUF cuantizados distintos (con nombres del tipo `ToKpS-23.9K-<quant>.gguf`) y usa un vocabulario `spm260` de tipo SentencePiece con 256 tokens de byte (`<0x00>`…`<0xFF>`), mas `<s>`, `</s>`, `<unk>` y la palabra de salida `toks`. Acepta cualquier prompt UTF-8 y una longitud de contexto de 1.024 tokens.

Su relevancia es practica: sirve para verificar y comparar el rendimiento bruto de compilaciones de `llama.cpp`, de `ik_llama.cpp` o de motores propios, ademas de servir como referencia heredada (LLaMA) frente a las ediciones Mamba2 mas recientes de la misma familia. Los resultados de `llama-bench` publicados lo usan como linea base: 64.565 tok/s en decode corto (tg1024), que cae a 21.084 tok/s en tg8192, a diferencia de las Mamba2 de la familia, que mantienen el rendimiento plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA de 1 capa, `d=32`, `n_ff=32`, embeddings no atados (untied), vocabulario `spm260` |
| Parametros totales | 23.904 (23,9K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | 33 ficheros GGUF con tipos de cuantizacion distintos (incluye Q8_0 y F16) |
| Idiomas soportados | en, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (33 ficheros `ToKpS-23.9K-<quant>.gguf`) |

## Arquitectura y entrenamiento

ToKpS-23.9K no se ha entrenado. Es un grafo de decodificacion LLaMA de una sola capa cuyos pesos estan fijados a mano: `token_embd.weight` tiene `1.0` en todas las filas salvo en la del token objetivo, los pesos internos de la capa son constantes disenadas para no alterar la residual y la salida queda dominada por la fila del token `toks`. El resultado es que, con independencia del prompt, la generacion emite `toks` de forma repetida y pura, lo que permite aislar el coste del bucle de decode (muestreo, matmul de salida y gestion de estado) sin que la logica del modelo interfiera.

El objetivo es estrictamente instrumental. Esta edicion LLaMA existe como alternativa compatible con compilaciones antiguas de `llama.cpp` y con `ik_llama.cpp`, donde las ediciones Mamba2 de la familia pueden no estar soportadas. Al tener atencion con KV cache, su rendimiento decrece al crecer el contexto (de 64.565 a 21.084 tok/s entre tg1024 y tg8192), lo que la convierte en una referencia util para medir penalizaciones de cache de contexto frente al estado O(1) de Mamba2.

## Capacidades

- Generacion de texto trivial: emite de forma determinista el token fijo `toks` repetido, sin modelado de lenguaje.
- Acepta cualquier prompt UTF-8 gracias al vocabulario `spm260` de 256 tokens de byte.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidad multilingue real; los campos `en` y `ja` son metadatos de la ficha, no capacidades del modelo.
- Uso previsto como benchmark de throughput (tok/s) y de pureza de salida; tambien como prueba de integracion de compilaciones y backends de GPU/CPU.

## Casos de uso

- Medicion de throughput en `llama.cpp`: ejecutar `llama-cli -m ToKpS-23.9K-Q8_0.gguf -p hi -n 20000 -st --no-warmup --perf -t 1 -fa off --samplers temperature --temp 0` para obtener tok/s puros sin coste de muestreo.
- Comparacion de compilaciones y flags: sirve para aislar el efecto de `-t`, `-fa off`, `-ub`/`-b` y de la especulacion `ngram-mod` (que en esta familia lleva de 31.756 a 68.691 tok/s en el caso F16 con n_max=768).
- Validacion de motores propios: al ser un grafo minimo y determinista, permite comprobar la correccion de una implementacion de LLaMA (embeddings, RMSNorm, matmul de salida) comparando la salida exacta.
- Referencia heredada para `ik_llama.cpp` y builds antiguas de `llama.cpp`, donde las Mamba2 de la familia no estan soportadas.
- Estudio de la penalizacion por KV cache: sus datos de `llama-bench` (tg1024 64.565 tok/s frente a tg8192 21.084 tok/s) permiten cuantificar como escala el decode con atencion frente a modelos de estado O(1).
- Pruebas de estabilidad y estres de servidor: con `llama-server` y `n-predict` elevado se puede medir la latencia de extremo a extremo por HTTP y detectar cuellos de botella en el bucle de muestreo.

## Benchmarks y rendimiento

Datos de `llama-bench` (3 ejecuciones, media, decode puro sin especulacion, `-t 1 -fa off`) sobre CachyOS Linux, AMD Ryzen 7 5700X y NVIDIA GeForce RTX 5060 Ti 8 GB:

| Modelo | tg1024 | tg8192 | tg32768 |
|---|---:|---:|---:|
| `ToKpS-23.9K-F16` (LLaMA) | 64.565 tok/s | 21.084 tok/s | no disponible |
| `ToKpS-2027-11.7K-F16` (Mamba2) | 163.598 tok/s | 170.550 tok/s | 167.873 tok/s |
| `ToKpS-2027-11.7K-Q8_0` (Mamba2) | 156.812 tok/s | 166.685 tok/s | 172.760 tok/s |
| `ToKpS-2027-Turbo` (Mamba2) | 228.452 tok/s | 243.726 tok/s | 247.422 tok/s |

Datos de `llama-server` con `ngram-mod` (mediana de 5 ejecuciones, HTTP completo, pureza de salida verificada, `-t 1 -fa off`):

| Modelo | Config | `n_predict` | Wall tok/s | Engine tok/s |
|---|---|---:|---:|---:|
| `ToKpS-23.9K-F16` | base | 900 | 31.756 | 32.874 |
| `ToKpS-23.9K-F16` | `ngram-mod` n_max=768 | 900 | 68.691 | 75.205 |
| `ToKpS-2027-11.7K-F16` | base | 4.000 | 52.710 | 53.457 |
| `ToKpS-2027-11.7K-F16` | `ngram-mod` n_match=1, n_max=1024 | 16.000 | 347.170 | 365.316 |
| `ToKpS-2027-Turbo` | base | 4.000 | 68.472 | 69.631 |
| `ToKpS-2027-Turbo` | `ngram-mod` n_match=1, n_max=1024 | 16.000 | 1.056.374 | 1.258.872 |
| `ToKpS-2027-Turbo` | `ngram-mod` n_match=1, n_max=1024 | 32.000 | 1.086.009 | 1.233.958 |
| `ToKpS-2027-Min21` | `ngram-mod` `-t 1 -tb 4`, n_match=1, n_max=1024 | 60.000 | 1.295.520 | 1.487.517 |
| `ToKpS-2027-Min21` | `ngram-mod` `-t 1 -tb 8`, n_match=1, n_max=1024 | 16.000 | 1.240.327 | 1.502.112 |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) porque el modelo no realiza ninguna tarea de evaluacion de capacidad.

## Requisitos de hardware

- No se ha publicado el tamano de pesos ni la VRAM necesaria; la model card advierte de que el recuento de parametros no verificado no debe usarse para inferir el tamano de los pesos. Los ficheros GGUF de la familia ocupan una fraccion pequena de megabyte (el repositorio completo figura con 0,0 GB).
- Cualquier GPU o CPU moderna puede ejecutarlo; las mediciones publicadas corresponden a AMD Ryzen 7 5700X (8C/16T, AVX2/FMA3/F16C) y NVIDIA GeForce RTX 5060 Ti 8 GB (Blackwell, CC 12.0, 36 SMs, CUDA 13.5).
- Cabe en cualquier GPU de consumo, incluso integradas, y en CPU; el cuello de botella es el propio bucle de decodificacion, no la memoria.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`, `llama-bench`), `ik_llama.cpp` y el motor independiente C11/AVX2/CUDA PTX `puyokura/tok-engine`.
- Latencia y throughput: 64.565 tok/s en tg1024 y 21.084 tok/s en tg8192 con `llama-bench` F16; 31.756 tok/s de extremo a extremo en `llama-server` base y 68.691 tok/s con `ngram-mod` n_max=768.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento (tg1024) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `ToKpS-23.9K` (este) | LLaMA 1 capa | 23.904 | 1.024 | 64.565 tok/s | MIT | GGUF, 33 cuantizaciones |
| `ToKpS-2027-11.7K` | Mamba2 1 capa | 11.689 | 65.536 | 163.598 tok/s | MIT | GGUF, 33 cuantizaciones |
| `ToKpS-2027-Turbo` | Mamba2 1 capa | 37 | 65.536 | 228.452 tok/s | MIT | GGUF, 1 fichero |
| `ToKpS-2027-Min21` | Mamba2 1 capa | 21 | 262.144 | no disponible en tg1024; 1.295.520 tok/s con `ngram-mod` | MIT | GGUF, 1 fichero |

Las alternativas de la misma categoria son, por diseno, las otras ediciones de la propia familia ToKpS-Min21; no se conocen modelos equivalentes de terceros orientados a benchmark puro de tok/s.

## Limitaciones y advertencias

- No modela lenguaje: la salida es siempre el token `toks`, asi que no es util para generacion, razonamiento ni ninguna tarea semantica.
- No debe interpretarse su licencia MIT o su disponibilidad en Hugging Face como una senal de capacidad; la propia ficha lo etiqueta como `toy` y `benchmark`.
- La ventana de contexto es de solo 1.024 tokens, muy inferior a la de las ediciones Mamba2 de la familia (65.536 y 262.144).
- La penalizacion por KV cache degrada el rendimiento con el contexto: de 64.565 a 21.084 tok/s entre tg1024 y tg8192.
- No se ha publicado el tamano real de los ficheros GGUF ni la VRAM requerida; no deben inferirse de los 23.904 parametros.
- El uso de `ngram-mod` en esta edicion ha de hacerse solo con `ngram-mod` (sin `ngram-cache` en prompts cortos) para evitar mediciones erroneas.
- Es un modelo heredado: su utilidad principal es de compatibilidad con `ik_llama.cpp` y compilaciones antiguas, no como linea principal de pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/puyokura/ToKpS-23.9K
- Motor de inferencia independiente `tok-engine`: https://github.com/puyokura/tok-engine
