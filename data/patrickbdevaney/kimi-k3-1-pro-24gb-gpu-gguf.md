# patrickbdevaney/Kimi-K3.1-Pro-24GB-GPU-GGUF

## Resumen

Kimi K3.1 Pro 24GB GPU GGUF es una distribucion cuantizada del modelo base Moonshot Kimi K3.1 Pro, un modelo de arquitectura Mixture of Experts (MoE) orientado a inferencia local en una unica GPU de 24 GB. Publicada por patrickbdevaney, la ficha combina los expertos enrutados de la cuantizacion KLX-IQ1_S de KarLexAI (sin modificar, byte a byte) con un "trunk" propio (pesos no expertos: atencion, router y partes compartidas) recuantizado a unos 3 bits por peso mediante GPTQ con realimentacion de error, con el objetivo de que todo el trunk quepa en VRAM.

El problema que resuelve es de huella de memoria: el trunk Q6_K original de KarLexAI ocupa 45,8 GiB y no cabe en una tarjeta de 24 GB. Con este trunk reducido a 21,09 GiB y los expertos mapeados en memoria en CPU, llama.cpp stock carga el modelo completo y permite decodificacion con contexto de hasta 32k en 22,09 GiB de VRAM pico. La relevancia actual es practica: permite ejecutar un modelo MoE de gran escala en hardware de consumo (RTX 3090 de 24 GB) sin clúster, a costa de throughput muy bajo.

El repositorio ocupa 588,8 GB y se distribuye como un GGUF dividido en 14 ficheros (566,1 GB), mas el trunk aislado (22,6 GB) y un script de fusion reproducible con la biblioteca estandar de Python. La cuantizacion de expertos es una sola (IQ1_S); la del trunk combina IQ3_XXS, IQ2_S, IQ4_XS, Q8_0, Q6_K y F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) en formato GGUF; 94 capas segun la medicion del autor |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32k por defecto en la configuracion objetivo (mediciones hasta 128k); limite nativo del modelo base no disponible |
| Tipos de cuantizacion | Expertos enrutados: IQ1_S (KLX-IQ1_S). Trunk: IQ3_XXS (13,81 GiB), IQ2_S (3,63 GiB), IQ4_XS (2,34 GiB), Q8_0 (1,12 GiB), Q6_K (0,12 GiB), F32 (0,07 GiB); ~3 bits por peso en total (21,09 GiB) con realimentacion de error estilo GPTQ. KV cache opcional q8_0 |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (campo `license: other`, `license_name: kimi-k3.1-pro`) |
| Formato de pesos | GGUF dividido en 14 ficheros (566,1 GB) mas trunk GPTQ3 aislado (2.417 tensores) |

## Arquitectura y entrenamiento

Es un modelo base MoE de Moonshot (moonshotai/Kimi-K3.1-Pro) del que esta ficha solo conoce los datos de cuantizacion, no los de arquitectura fina ni de entrenamiento. La distribucion mantiene los expertos enrutados con IQ1_S de KarLexAI y sustituye el trunk no experto por una version de ~3 bits/peso generada con realimentacion de error estilo GPTQ; el trunk aisla 2.417 tensores con tipos mixtos (IQ3_XXS, IQ2_S, IQ4_XS, Q8_0, Q6_K y F32). Las capas 1-12 son los expertos IQ1_S sin cambios (SHA-256 identico al upstream); las capas 13-14 contienen los ultimos 6 tensores de expertos mas el trunk, y el trunk completo, respectivamente.

No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones del modelo base. El trabajo propio del autor es de cuantizacion: probo subir precision en expertos criticos (sin ganancia medible en KL en un motor limitado por lecturas de disco) y un codec de cuantizacion vectorial aprendido (VQ10/VQ12, que empeoraba la KL global); ninguna receta con <= 0,90x bytes igualo a KLX en salida de expertos, por lo que se mantuvo KLX-IQ1_S. El trunk propio es una recuantizacion con perdida del trunk Q6_K: KL teacher-forced contra Q6_K de 0,4185 (IC 95% 0,2484-0,6190; mediana 0,0521; p99 7,31; acuerdo top-1 0,82), frente a 0,5921 con redondeo simple (la realimentacion de error ahorra 0,174 nats, IC 0,126-0,227).

## Capacidades

- Generacion de texto autoregresiva en llama.cpp; salida greedy verificada en la prueba del autor ("The capital of France is Paris").
- Razonamiento, codigo, matematicas y capacidades multilingues: no especificadas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio y modo thinking: no disponible.
- Contexto de 32k en el perfil de 24 GB; el autor reporta mediciones hasta 128k.
- Ejecucion hibrida GPU-CPU: trunk y partes compartidas en GPU, expertos mapeados en memoria en CPU (`-ngl 99 -ot exps=CPU`).

## Casos de uso

- Investigacion de cuantizacion extrema en MoE: permite reproducir de forma determinista el trunk y comparar KL teacher-forced contra el trunk Q6_K, con `measurements.json` y `trunk_tensors.tsv` por tensor para validar hipotesis.
- Inferencia local en estacion de trabajo con una unica RTX 3090 de 24 GB: carga del modelo dividido en 14 ficheros y decodificacion a 1,3-1,48 tok/s con servidor CUDA que cachea y streamea expertos.
- Laboratorio de evaluacion de pipelines de cuantizacion: comparar IQ1_S frente a codecs VQ y subidas de precision por expertos usando las metricas preregistradas del autor.
- Demo y pruebas interactivas con contexto hasta 32k: el trunk cabe en VRAM con KV cache q8_0 y flash attention (22,09 GiB pico), adecuado para prompts largos ocasionales.
- Despliegue embebido con presupuesto de disco/red controlado: el reparto 12 ficheros de expertos + 2 de trunk facilita descargas parciales y verificacion por SHA-256.
- Estudio de cuellos de botella I/O vs computo en MoE: util para medir prefill de 60-75 tok/s y decodificacion limitada por lecturas de disco (0,28 tok/s en llama.cpp stock).
- Reproducibilidad de artefactos de cuantizacion: el script `kimi_trunk_merge.py` (solo biblioteca estandar de Python 3) reconstruye los ficheros 13 y 14 y permite contrastar hashes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan metricas propias de cuantizacion:

| Metrica | Valor |
|---|---|
| KL teacher-forced (trunk GPTQ error feedback vs Q6_K, vocabulario 163.840, 4096 filas) | 0,4185 (IC 95% 0,2484-0,6190; mediana 0,0521; p99 7,31; top-1 0,82) |
| KL con redondeo simple a los mismos tipos y bytes | 0,5921 (ahorro de 0,174 nats, IC 0,126-0,227) |
| VRAM pico a 32k con q8_0 y flash attention | 22,09 GiB (94/94 capas en GPU) |
| Decode llama.cpp stock (RTX 3090 24 GB, 60 GB RAM, expertos paginados desde disco, 527 GiB) | 0,28 tok/s |
| Decode servidor CUDA propio, 4k | 1,455-1,476 tok/s |
| Decode servidor CUDA propio, 32k | 1,398 tok/s |
| Decode servidor CUDA propio, 64k / 128k | 1,345 / 1,336 tok/s |
| Prefill servidor CUDA propio, 4k / 32k / 64k | 60,3-61,0 / 74,7 / 73,6 tok/s |

## Requisitos de hardware

- VRAM: 22,09 GiB pico a 32k con KV cache q8_0 y flash attention; el trunk aislado pesa 21,09 GiB (22,6 GB de fichero). Los expertos (527 GiB) no caben en VRAM y se mapean en CPU.
- GPU recomendada: RTX 3090 de 24 GB (hardware de referencia medido). Cualquier GPU de >= 24 GB (RTX 4090, A100 40/80 GB, H100) puede alojar el trunk; no hay mediciones publicadas en ellas.
- RAM/disco: el autor uso 60 GB de RAM y NVMe como almacenamiento de respaldo para los expertos; el repositorio completo son 588,8 GB (566,1 GB de GGUF dividido).
- Cabida en GPU de consumo: si, en tarjetas de 24 GB como RTX 3090 o 4090, con decodificacion limitada por I/O.
- Opciones de despliegue: llama.cpp stock (commit 2e53a0bab751, comando `llama-cli -m ... -ngl 99 -ot exps=CPU -c 32768 -ctk q8_0 -ctv q8_0`), servidor CUDA propio del autor (https://github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server), y scripts de fusion con la biblioteca estandar de Python 3. vLLM, TGI y Ollama no se han documentado.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de ~1,4 tok/s y prefill de 60-75 tok/s con el servidor CUDA, y 0,28 tok/s con llama.cpp stock sobre disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/quantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Esta distribucion (patrickbdevaney/Kimi-K3.1-Pro-24GB-GPU-GGUF) | no disponible (MoE K3.1 Pro) | 32k en perfil 24 GB; mediciones hasta 128k | GGUF dividido 14 ficheros, IQ1_S expertos + trunk GPTQ3 | kimi-k3.1-pro (`other`) | 588,8 GB de repo; trunk cabe en 24 GB |
| KarLexAI/Kimi-K3.1-Pro-GGUF (upstream de expertos) | no disponible | no disponible | GGUF con expertos KLX-IQ1_S y trunk Q6_K (45,8 GiB) | no disponible | Misma cuantizacion de expertos; su trunk no cabe en 24 GB |
| moonshotai/Kimi-K3.1-Pro (modelo base) | no disponible | no disponible | Pesos originales (no especificados) | kimi-k3.1-pro | Referencia de calidad frente a cuantizaciones |
| Otros modelos MoE de 24 GB | no disponible | no disponible | no disponible | no disponible | No se identifican comparables en la informacion disponible |

## Limitaciones y advertencias

- Calidad con perdida: el trunk es una recuantizacion con perdida del Q6_K; el autor reporta KL 0,4185 contra la referencia, asi que no es equivalente al modelo base ni al trunk original. El propio autor declara que su trunk no es "una mejora", sino una concesion para caber en VRAM.
- Rendimiento muy bajo: la decodificacion depende de lecturas de disco; llama.cpp stock rinde 0,28 tok/s y el servidor CUDA propio, ~1,4 tok/s. No es apto para interactividad de baja latencia ni produccion con carga.
- Requisitos de almacenamiento elevados: 588,8 GB de repositorio y 566,1 GB de GGUF; hace falta disco NVMe y suficiente RAM (60 GB usados en la medicion).
- Licencia: `kimi-k3.1-pro` con campo `license: other`; las condiciones exactas de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el LICENSE del repositorio y del modelo base.
- Idioma y sesgos: no disponibles; no hay evaluacion independiente de sesgos ni de calidad multilingue de esta cuantizacion.
- Riesgo de alucinacion: no medido para esta cuantizacion; la degradacion KL indica que pueden aparecer diferencias en la distribucion de salida, y la baja precision (IQ1_S en expertos) puede aumentar el riesgo en tareas de razonamiento o codigo.
- Dependencias de version: el layout se renombro el 2026-12-29 y el autor indica fijar `--revision 21f5f8a768058c690b11cbf9a6e670d4bf527663` para scripts con las rutas antiguas.
- Agradecimiento y trazabilidad: los ficheros 1-12 (expertos) son de KarLexAI y se redistribuyen sin cambios; cualquier problema en la cuantizacion de expertos es atribuible al upstream.
- Contexto: el perfil de 24 GB se valida con 32k; las cifras de 64k y 128k existen pero con throughput similar y mas presion de memoria, sin garantia de estabilidad en todos los entornos.
- Pipeline: no disponible; no se documentan capacidades adicionales (tool calling, vision) que podrian existir en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/Kimi-K3.1-Pro-24GB-GPU-GGUF
- Expertos upstream (KarLexAI): https://huggingface.co/KarLexAI/Kimi-K3.1-Pro-GGUF (carpeta `KLX-IQ1_S`, revision `0f362b9a0f7072f21571972189142a9ad219811b`)
- Dataset de calibracion y estadisticas por experto: https://huggingface.co/datasets/patrickbdevaney/Kimi-K3.1-Pro-quant-calibration
- Informe de hallazgos de cuantizacion: https://github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server/blob/main/research/QUANT_FINDINGS.md
- Servidor CUDA para RTX 3090: https://github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
