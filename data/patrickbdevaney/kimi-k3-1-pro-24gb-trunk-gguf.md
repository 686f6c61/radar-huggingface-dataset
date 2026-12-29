# patrickbdevaney/Kimi-K3.1-Pro-24GB-Trunk-GGUF

## Resumen

Kimi-K3.1-Pro-24GB-Trunk-GGUF es un repositorio de cuantizaciones GGUF para llama.cpp que empaqueta el modelo Kimi K3.1 Pro de Moonshot AI en un formato ejecutable sobre una unica GPU de 24 GB. El autor principal, patrickbdevaney, combina los pesos de expertos enrutados cuantizados en KLX-IQ1_S (creditados a KarLexAI) con un "trunk" propio —los pesos no expertos: atencion, router y componentes compartidos— requantizado a unos 3 bits por peso (21,09 GiB) mediante retroalimentacion de error de estilo GPTQ. El resultado es un split GGUF de 14 ficheros y 566,1 GB que carga directamente con llama.cpp sin paso de fusion.

El modelo base es un transformer MoE de Kimi; el repositorio no documenta su numero total de parametros ni su contexto nativo, y la info de Hugging Face advierte explicitamente que el recuento de parametros del repo no esta verificado. La propuesta practica es la ejecucion hibrida: con `-ngl 99 -ot exps=CPU`, todo el trunk reside en la VRAM de una RTX 3090 de 24 GB con contexto de 32k, mientras los expertos enrutados permanecen mapeados en memoria en el lado CPU (527 GiB, sobre NVMe).

Es relevante ahora porque demuestra una via de ejecucion de un MoE de cientos de GB en hardware de consumo a finales de 2026, documentando con mediciones pre-registradas que ninguna cuantizacion alternativa supero a KLX-IQ1_S para expertos, y midiendo el coste de calidad del trunk propio frente al Q6_K original (KL 0,4185, IC 95% 0,2484-0,6190).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso/MoE con capas de atencion, router y expertos enrutados (concreto no disponible) |
| Parametros totales | no disponible (recuento del repo sin verificar) |
| Parametros activos | no disponible (es MoE) |
| Longitud de contexto | 32768 tokens (64k/128k medidos hasta 128k con el servidor CUDA del autor) |
| Tipos de cuantizacion | Expertos: KLX-IQ1_S. Trunk: IQ3_XXS 13,81 GiB, IQ2_S 3,63 GiB, IQ4_XS 2,34 GiB, Q8_0 1,12 GiB, Q6_K 0,12 GiB, F32 0,07 GiB (sobre ~21,09 GiB). KV cache: q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | kimi-k3.1-pro (campo `license: other`) |
| Formato de pesos | GGUF (split de 14 ficheros, 566,1 GB en total); trunk suelto en `trunk-only/` |

| Dato adicional | Valor |
|---|---|
| Tamano del repo | 588,8 GB |
| Modelo base | moonshotai/Kimi-K3.1-Pro |
| Capas indicadas en la medicion | 94/94 en GPU |
| Vocabulario | 163.840 tokens |
| Exitos en descargas | 2230 |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Kimi K3.1 Pro: los pesos se dividen en un "trunk" (atencion, router, partes compartidas y, probablemente, embeddings y capas densas) y un gran bloque de expertos enrutados. El repositorio es una cuantizacion posterior al entrenamiento, no un reentrenamiento. Los expertos se toman sin cambios del cuant KLX-IQ1_S de KarLexAI, con SHA-256 identico bit a bit; los ficheros 13 y 14 contienen el trunk propio, requantizado con retroalimentacion de error de estilo GPTQ desde el trunk Q6_K de 45,8 GiB del mismo autor, que no cabe en 24 GB.

El trabajo experimental del autor se centro en superar KLX-IQ1_S para expertos, sin exito: ni subir la precision de los expertos mas importantes ni un codec de cuantizacion vectorial aprendido (VQ10/VQ12) mejoraron la KL de extremo a extremo. El trunk propio es una requantizacion con perdidas; frente al Q6_K de referencia, la KL con teacher forcing es 0,4185 (IC 95% 0,2484-0,6190, mediana 0,0521, p99 7,31, acuerdo top-1 de 0,82), y el redondeo simple en los mismos tipos da 0,5921, por lo que la retroalimentacion de error ahorra 0,174 nats (IC 0,126-0,227). No se documentan datos de entrenamiento del modelo base, ni composicion del dataset, ni tecnicas de RLHF/DPO. Los ficheros 13 y 14 se generan de forma determinista con `kimi_trunk_merge.py` a partir de los shards de KarLexAI y el trunk, lo que permite reconstruirlos y comparar hashes.

## Capacidades

- Generacion de texto autoregresiva en llama.cpp, validada con salida greedy correcta ("The capital of France is Paris").
- Inferencia con contexto largo: 32k en 22,09 GiB de VRAM pico con KV q8_0 y flash attention; el servidor CUDA del autor documenta hasta 128k.
- Arquitectura MoE con expertos enrutados que pueden permanecer en memoria CPU/NVMe mientras el trunk reside en GPU (`-ngl 99 -ot exps=CPU`).
- Compatibilidad con llama.cpp estandar sin parches en el punto de commit 2e53a0bab751.
- Capacidades de codigo, razonamiento, tool calling o agentes: no documentadas en la informacion disponible.
- Capacidades multimodales o de audio: no documentadas.
- Idiomas adicionales al ingles: no disponibles.

## Casos de uso

- Inferencia de un MoE de cientos de GB en una sola GPU de consumo: la configuracion documentada permite cargar un split GGUF de 566,1 GB en una RTX 3090 de 24 GB con 60 GB de RAM y NVMe, con el trunk en VRAM y los expertos por memoria mapeada. Sirve como banco de pruebas para cuantizaciones extremas de MoE.
- Servidor local de baja concurrencia para experimentacion: con el servidor CUDA del autor (streaming y cache de expertos) se miden 1,398 tok/s decodificando a 32k y 74,7 tok/s de prefill; util para prototipos de una peticion a la vez en estacion de trabajo.
- Evaluacion comparativa de cuantizaciones: los ficheros `trunk_tensors.tsv` y `measurements.json` contienen por tensor el error de pesos y el error de salida en calibracion y en retencion, lo que permite reproducir la metodologia KL teacher-forced frente al trunk Q6_K.
- Investigacion de cuantizacion vectorial: el repositorio documenta intentos VQ10/VQ12 y subidas de precision en expertos con sus numeros y CI pre-registrados, como referencia negativa para diseno de codecs.
- Reproduccion y auditoria de cuantizaciones: al generar los ficheros 13 y 14 de forma determinista con `kimi_trunk_merge.py` y publicar sumas SHA-256 de todos los ficheros, se puede auditar que los expertos coinciden con el upstream de KarLexAI.
- Despliegue híbrido CPU/GPU con llama.cpp: `llama-cli -m ... -ngl 99 -ot exps=CPU -c 32768 -ctk q8_0 -ctv q8_0` como receta reutilizable para otros MoE mas grandes que la VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si hay mediciones propias de calidad y rendimiento:

| Metrica | Valor | Condiciones |
|---|---|---|
| KL trunk propio vs trunk Q6_K (teacher-forced) | 0,4185 (IC 95% 0,2484-0,6190; mediana 0,0521; p99 7,31) | Vocabulario 163.840, 4096 filas (2 secuencias retenidas x 2048 tokens), mismos expertos KLX-IQ1_S, mismo motor |
| Acuerdo top-1 | 0,82 | Mismas condiciones |
| KL con redondeo simple equivalentes | 0,5921 | En mismos tipos y bytes; la retroalimentacion de error ahorra 0,174 nats (IC 0,126-0,227) |
| VRAM pico | 22,09 GiB | RTX 3090 24 GB, 32k de contexto, KV q8_0, flash attention, 94/94 capas en GPU |
| Decode (servidor CUDA, perfil escritorio) | 1,455-1,476 tok/s @4k; 1,398 @32k; 1,345 @64k; 1,336 @128k | RTX 3090, 60 GB RAM, 12 nucleos logicos, NVMe |
| Prefill (servidor CUDA) | 60,3-61,0 tok/s @4k; 74,7 @32k; 73,6 @64k | Mismas condiciones |
| Decode con llama.cpp estandar | 0,28 tok/s | Paginacion de 527 GiB de expertos desde disco, caja de 60 GB RAM |

## Requisitos de hardware

- VRAM minima: 22,09 GiB pico para trunk completo en GPU con 32k de contexto, KV cache q8_0 y flash attention; el trunk suelto ocupa 21,09 GiB (2.417 tensores) y 22,6 GB como fichero GGUF.
- RAM del sistema: 60 GB en la maquina medida; el repositorio declara 527 GiB de expertos que llama.cpp pagina bajo demanda. Con mas RAM y almacenamiento rapido mejora la lectura, pero no se publica curva de escalado.
- Almacenamiento: 566,1 GB para el split completo; el repositorio pesa 588,8 GB en total. Se recomienda NVMe por el perfil de lectura de expertos.
- GPU recomendadas segun la evidencia disponible: RTX 3090 de 24 GB es la unica GPU con mediciones publicadas. No hay datos para A100, H100 ni RTX 4090; por VRAM pico (22,09 GiB) las tarjetas de 24 GB o mas son el minimo plausible, pero no esta verificado.
- Cabe en GPU de consumo: si, en el limite de 24 GB con la configuracion documentada; en tarjetas de 16 GB con 32k no hay mediciones y el trunk de 22,6 GB no entra sin cuantizacion adicional.
- Opciones de despliegue: llama.cpp estandar (commit 2e53a0bab751 probado), servidor CUDA del autor (streaming y cache de expertos), llama-cli con `-ngl 99 -ot exps=CPU`. No hay informacion sobre vLLM, Ollama o TGI para estos ficheros.
- Latencia y throughput: 1,336-1,476 tok/s de decode y 60,3-74,7 tok/s de prefill con el servidor CUDA; 0,28 tok/s de decode con llama.cpp estandar en la misma caja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecucion en 24 GB | Rendimiento medido |
|---|---|---|---|---|---|---|
| patrickbdevaney/Kimi-K3.1-Pro-24GB-Trunk-GGUF | no disponible (MoE, 94 capas, vocabulario 163.840) | 32k (hasta 128k con servidor CUDA) | Split GGUF, KLX-IQ1_S expertos + trunk ~3 bits | kimi-k3.1-pro (`license: other`) | Si, 22,09 GiB pico | 1,336-1,476 tok/s decode, 60,3-74,7 tok/s prefill; KL 0,4185 vs Q6_K |
| KarLexAI/Kimi-K3.1-Pro-GGUF (KLX-IQ1_S, sin trunk modificado) | no disponible | no disponible | Expertos KLX-IQ1_S | kimi-k3.1-pro | No con su trunk Q6_K (45,8 GiB) | No disponible en la informacion suministrada |
| moonshotai/Kimi-K3.1-Pro (modelo base) | no disponible | no disponible | Pesos originales | kimi-k3.1-pro | No | No disponible en la informacion suministrada |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El trunk propio es una requantizacion con perdidas: la KL frente al Q6_K de referencia es 0,4185 con p99 de 7,31 y acuerdo top-1 de 0,82, lo que implica errores de distribucion apreciables en algunos tokens.
- Los expertos KLX-IQ1_S son cuantizacion de muy baja precision (IQ1_S); el autor no logro mejorarla sin aumentar los bytes, por lo que la calidad del modelo completo esta acotada por esa cuantizacion.
- Rendimiento muy bajo con llama.cpp estandar (0,28 tok/s) por paginacion de 527 GiB desde disco; en la practica requiere el servidor CUDA del autor o suficiente memoria/almacenamiento rapido.
- No se documentan idiomas soportados, datos de entrenamiento, sesgos ni comportamiento de tool calling; cualquier uso en produccion requiere evaluacion propia.
- La licencia es `other` con nombre `kimi-k3.1-pro`; las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el fichero LICENSE del repositorio y en el modelo base.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano o VRAM.
- El repositorio cambio de nombre y de estructura el 2026-12-29; los scripts con rutas antiguas deben fijar la revision 21f5f8a768058c690b11cbf9a6e670d4bf527663.
- Riesgo de alucinacion: no se documenta; al ser un modelo cuantizado agresivamente, el riesgo no es menor que en el modelo base.
- Los expertos proceden de terceros (KarLexAI); la reproducibilidad depende de mantener la revision 0f362b9a0f7072f21571972189142a9ad219811b indicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/Kimi-K3.1-Pro-24GB-Trunk-GGUF
- Expertos KLX-IQ1_S (KarLexAI): https://huggingface.co/KarLexAI/Kimi-K3.1-Pro-GGUF
- Dataset de calibracion y estadisticas por experto: https://huggingface.co/datasets/patrickbdevaney/Kimi-K3.1-Pro-quant-calibration
- Servidor CUDA del autor: https://github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server
- Hallazgos de cuantizacion: https://github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server/blob/main/research/QUANT_FINDINGS.md
