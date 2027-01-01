# SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw es un checkpoint cuantizado del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario SergiioB bajo el metodo propio KroQ v1.0 (Kronecker-Fisher Quantization, formato `KRQ1`). El modelo base es un Transformer causal denso de aproximadamente 29,6B de parametros con un codificador de vision completo; la cuantizacion reduce el peso en disco de 55,46 GiB en BF16 a 20,32 GiB, un factor de 2,73x, manteniendo el 99,41 % de la perplejidad del profesor BF16 (PPL 9,9267 frente a 9,8683) y un 95,01 % de coincidencia top-1.

La relevancia practica del checkpoint es que permite ejecutar un modelo multimodal de ~30B en una unica GPU de 24-32 GB (por ejemplo, Intel Arc Pro B70) con margen para la caché KV, algo inviable con los pesos BF16 originales. El empaquetado emplea una asignacion fraccionaria de bits de 3,9999 bpw efectivos sobre 416 proyecciones lineales del modelo de lenguaje, mientras que los 1.020 tensores no lineales (codificador de vision, embeddings, normalizaciones y cabeza LM) se conservan byte a byte en BF16.

El checkpoint esta pensado para su uso con el runtime `xe-serve v0.20.0` del mismo autor, que incluye soporte para GPU Intel Arc Battlemage y tensor parallelism en dos GPU. La licencia es Apache-2.0, heredada del modelo base. El repositorio tiene 67 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal (modelo de lenguaje + codificador de vision Perception) |
| Parametros totales | ~29,6B segun la model card (10.910.253.344 parametros en metadatos del Hub; cifra no coincidente con la model card, no se aclara la discrepancia) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | KroQ v1.0 (`KRQ1`), 4,0 bpw objetivo, 3,9999 bpw efectivos; existe version hermana de 3,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, 6 shards, 21.820.917.896 B (20,322 GiB); wire format `KRQ1` |

## Arquitectura y entrenamiento

El modelo base es un Transformer causal denso de unos 29,6B de parametros que incorpora un codificador de vision Perception completo para tareas de imagen-texto a texto. La cuantizacion KroQ se aplica solo a las 416 proyecciones lineales del modelo de lenguaje; el resto de tensores (1.020 en total, 9.225.799.680 B) se copian sin modificacion desde BF16. El checkpoint resultante mantiene por tanto la arquitectura original y la ruta multimodal intacta, con un unico cambio en la precision de los pesos lineales del decodificador.

El procedimiento de cuantizacion combina una Fisher bidireccional de Kronecker (cabeza `H_128` y ponderacion `D_y`) con estadisticos Fisher `sealed6` extraidos de seis dominios (chat_instruct, code, math_stem, multilingual, structured_json y wiki); una asignacion fraccionaria de bits mediante un problema de mochila MCKP con 13 escalones de 0,125 bpw en el rango 3,5-5,0 bpw; trellis con `mode=7` (K=256/512/1024, 0-ULP) y refinamiento de signo de Lever F. Despues se aplica un post-heal por capa (52/52 capas mejoradas, 8 pasos por capa) y dos pasos de Forward-KL en streaming con plegado en las escalas `Svh` del formato `KRQ1` (reduccion de KL de 11,75 a 8,58 mnat, -26,9 %, sin coste de bytes adicional).

No se indica en la model card el numero de tokens de entrenamiento del modelo base, la composicion del corpus ni si hubo RLHF o DPO; esos datos corresponden al modelo original de `meta-models` y no se detallan aqui. La cuantizacion se realizo nativamente en 2 GPU Intel Arc Pro B70 con un kernel OpenCL `bmg_g31` de trellis 0-ULP.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instructivo.
- Comprension de imagen y texto (`image-text-to-text`), con soporte de entrada de imagen y video segun la model card.
- Integracion con la API `/v1/chat/completions` compatible con OpenAI a traves de `xe-serve`.
- Interfaz web incorporada (`/ui`) en `xe-serve v0.20.0`.
- Soporte de prompt de sistema y plantillas de chat en el modelo base (capacidad inferida de la familia, no verificada en la model card).
- Multilingue: no se confirma la lista de idiomas; el metodo de cuantizacion usa estadisticos Fisher de un dominio `multilingual`, pero la card no detalla el conjunto.
- Capacidad de vision con tensores byte-exactos respecto al modelo BF16, lo que deberia mantener la calidad multimodal del original sin degradacion por cuantizacion.

## Casos de uso

- Asistente multimodal en local: despliegue en una estacion con una sola GPU Arc Pro B70 de 32 GB para responder preguntas sobre imagenes o documentos escaneados, aprovechando que el codificador de vision mantiene la precision BF16 original.
- Atencion al cliente con contexto conversacional: el modelo conserva el 99,41 % de la perplejidad BF16, lo que permite mantener calidad cercana al modelo original en dialogos multi-turno con entrada de imagenes (capturas, tickets).
- Analisis de documentos tecnicos con imagenes y texto: uso de la ruta `image-text-to-text` en pipelines de extraccion de informacion sobre fichas y diagramas, con la ventaja de un peso en disco de 20,32 GiB que cabe en disco y en memoria de GPU.
- Desarrollo sobre Intel Arc / Battlemage: el repositorio incluye pruebas de ABI en C++20 y C11 (`CPP20_XESERVE_ABI_OK`), lo que facilita integrarlo en aplicaciones nativas que ejecutan el modelo en HPU/GPU Intel.
- Servidor de inferencia con tensor parallelism en 2 GPU: despliegue con `xe-serve serve ... --tp 2` en dos Arc Pro B70 para mayor concurrencia o menor latencia en cargas con imagenes.
- Prototipado y evaluacion academica: el checkpoint con 3,9999 bpw efectivos y verificacion de 0-ULP permite estudiar el efecto de la cuantizacion Fisher en calidad comparado con el profesor BF16, con metricas publicadas (PPL, KL, SQNR, top-1).
- Pruebas de despliegue en entornos con VRAM limitada (24 GB): como alternativa al modelo base de 55,46 GiB que no entra en tarjetas de consumo de gama alta.

## Benchmarks y rendimiento

Los datos provienen de evaluacion sobre `wikitext-2-raw-v1` (4.088 tokens de evaluacion), con comparativa frente al profesor BF16 y frente a la version pre-heal del mismo checkpoint.

| Variante | Tamano en disco | PPL (↓) | Delta PPL vs BF16 | Forward KL (↓) | Top-1 agree (↑) | SQNR medio de pesos |
|---|---:|---:|---:|---:|---:|---:|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 55,46 GiB | 9,8683 | 0,0000 | 0,00 mnat | 100,00 % | infinito |
| KroQ v1.0 4,0 bpw pre-FKL | 20,32 GiB | 9,9519 | +0,0836 | 12,90 mnat | 95,11 % | 22,93 dB |
| KroQ v1.0 4,0 bpw post-FKL (publicado) | 20,32 GiB | 9,9267 | +0,0584 | 13,10 mnat | 95,01 % | 22,93 dB |
| KroQ v1.0 3,0 bpw (hermano) | 17,39 GiB | 10,2355 | no disponible | no disponible | 91,10 % | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K ni otros).

Resultados de verificacion publicados por el autor:

| Prueba | Resultado |
|---|---|
| Roundtrip de de-cuantizacion 0-ULP | PASS (`max_wq_rel_err = 0.0`, 6 shards verificados por SHA-256) |
| Tensores passthrough (vision, embedding, normalizaciones, LM head) | PASS (1.020 tensores, 0 discrepancias de bytes) |
| ABI de `xe-serve` en C++20 y referencia en C11 | PASS (error en tile0 = 0.000e+00) |
| Sobrecoste de bytes por FKL heal | 0 B |

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 20,32 GiB; con margen para cache KV y activaciones, se recomienda al menos 24 GB, y 32 GB deja un margen holgado.
- GPU recomendadas segun el autor: 1x Intel Arc Pro B70 (32 GB) para inferencia en una sola tarjeta, o 2x Arc Pro B70 con `--tp 2` para tensor parallelism. En GPU de NVIDIA o AMD, el soporte queda condicionado a `xe-serve`, que se distribuye para Linux x86_64 y publica imagen en GHCR.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) siempre que el runtime utilice los pesos `KRQ1`; no se documenta el uso en llama.cpp u Ollama, ya que el formato es propietario.
- Formatos y predictores de inferencia: la model card solo documenta `xe-serve v0.20.0` (binario Linux x86_64, pack de kernels AOT y contenedor GHCR). No se menciona soporte en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles, no se han publicado mediciones.
- Evaluacion adicional necesaria: dado que el modelo usa un wire format propio (`KRQ1`), es imprescindible instalar `xe-serve` para desplegarlo; no se han publicado integraciones con servidores OpenAI alternativos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw (este) | ~29,6B | no disponible | 4,0 bpw KroQ v1.0 | Apache-2.0 | 67 descargas, 2 likes (HF) |
| Muse-Glimmer-1.5-30B-KroQ-v1-3.0bpw (hermano) | ~29,6B | no disponible | 3,0 bpw KroQ v1.0 | Apache-2.0 | Publicado por el mismo autor |
| meta-models/Muse-Glimmer-1.5-30B (BF16, base) | ~29,6B | no disponible | BF16 | Apache-2.0 | Publicado en HF |

No se dispone de otros modelos comparables en la informacion proporcionada; las alternativas fuera de la familia KroQ quedan fuera de esta ficha.

## Limitaciones y advertencias

- Formato propietario: los pesos usan el wire format `KRQ1` (no safetensors estandar en su interior), por lo que la mayoria de herramientas de inferencia (vLLM, llama.cpp, Ollama, TGI) no pueden cargarlos sin conversor.
- Runtime dependiente: la model card solo documenta `xe-serve v0.20.0`, con binario Linux x86_64 y soporte orientado a Intel Arc Battlemage; otros entornos no estan verificados.
- Discrepancia de parametros: los metadatos del Hub declaran 10.910.253.344 pesos, mientras que la model card anuncia ~29,6B; debe verificarse antes de planificar la memoria en produccion.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.); solo se muestran PPL en `wikitext-2-raw-v1`, lo que limita evaluar la calidad en tareas reales.
- Idiomas no declarados: la ficha del Hub indica "idiomas no disponibles"; no es posible evaluar rendimiento en castellano sin pruebas propias.
- Sesgos y alucinaciones: no se documenta estudio de sesgos en la model card; la cuantizacion puede introducir degradacion local en las 416 capas cuantizadas (PPL +0,0584, top-1 95,01 %), con efectos inciertos en tareas generativas abiertas.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, sin cambios por la cuantizacion. No se han detectado clausulas adicionales, pero los datos de entrenamiento y su licenciamiento original no se detallan.
- Reputacion del repositorio: el checkpoint lleva poco tiempo publicado (creado el 29 de diciembre de 2026) y tiene bajo uso (67 descargas, 2 likes); no hay validacion comunitaria ni pruebas independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version hermano 3,0 bpw: https://huggingface.co/SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-3.0bpw
- Especificacion del formato KroQ (Lean 4, 334 teoremas): https://github.com/SergiioB/kroq
- Runtime `xe-serve v0.20.0`: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
- Coleccion KroQ v1: https://huggingface.co/collections/SergiioB/kroq-v1-kronecker-fisher-quantized-models-6b33fa136dc0f5dcf309297b
