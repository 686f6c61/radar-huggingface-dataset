# patrickbdevaney/Kimi-K3.1-Pro-24GB-Trunk-GGUF

## Resumen

Kimi-K3.1-Pro-24GB-Trunk-GGUF es un repositorio de cuantización comunitaria del modelo Kimi K3.1 Pro (desarrollado por Moonshot AI) publicado por el usuario patrickbdevaney. No contiene el modelo completo, sino únicamente el "trunk" (la parte no experta: atención, KDA/DSA, router, expertos compartidos, embeddings y cabeza de salida) recuantizado a unos 3 bits por peso mediante GPTQ con realimentación de error, en un único archivo GGUF de 21,09 GiB (22,64 GB). Los expertos enrutados (MoE) se obtienen por separado de la cuantización KLX-IQ1_S de KarLexAI y se fusionan con un script incluido.

El objetivo es de despliegue: permitir que el trunk completo quepa en una GPU de 24 GB (probado en una RTX 3090) junto con una ventana de contexto de 32.768 tokens y caché KV en q8_0, dejando los expertos mapeados en memoria desde CPU/NVMe mediante `-ot exps=CPU` en llama.cpp. Según los metadatos del Hub, el modelo base tiene 56.920.831.584 parámetros (56,9 mil millones) y el repositorio ocupa 22,6 GB. Es relevante porque demuestra una técnica de partición trunk/expertos que hace viable la inferencia local de un MoE grande en hardware de consumo, a costa de una velocidad de decodificación muy baja en llama.cpp estándar (0,28 tok/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer con atención KDA/DSA, router y expertos compartidos; pesos base de Moonshot AI Kimi K3.1 Pro |
| Parametros totales | 56.920.831.584 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración medida con caché KV q8_0 y flash attention) |
| Tipos de cuantizacion | Trunk: ~3 bits/peso con GPTQ (códigos IQ3_XXS en 606 tensores e IQ4_XS en 184 tensores); expertos: KLX-IQ1_S (1 bit aprox.) |
| Idiomas soportados | no disponibles |
| Licencia | kimi-k3.1-pro (etiquetada como "other" en el Hub, con enlace LICENSE) |
| Formato de pesos | GGUF (split GGUF tras fusión con `kimi_trunk_merge.py`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Moonshot AI con atención KDA/DSA (mecanismos de atención propios de la familia Kimi) y router de expertos. Este repositorio no entrena nada: recuantiza el trunk de la cuantización Q6_K de KarLexAI (45,8 GiB) a ~3 bits por peso mediante GPTQ con realimentación de error, partiendo de los tensores Q6_K de KLX y heredando su error. Los expertos enrutados son los de KLX-IQ1_S sin modificar, byte a byte, y no se alojan aquí. El script `kimi_trunk_merge.py` verifica los SHA256 de todos los shards, enlaza los shards 1-12 (solo expertos) y reescribe los shards 13-14 (unos 34,2 GB de archivos nuevos), produciendo un split GGUF que llama.cpp estándar carga de forma determinista (dos ejecuciones dieron el mismo SHA256 en los shards reescritos).

La innovación técnica es la separación trunk/expertos con offload selectivo: el trunk completo (94/94 capas) reside en VRAM (búfer de modelo de 21.162,64 MiB en CUDA0) y los expertos se mapean en memoria desde CPU/NVMe con `-ot exps=CPU`. El autor también publica un servidor CUDA propio que hace streaming y caché de expertos desde NVMe y RAM, varias veces más rápido que los page faults de llama.cpp estándar. No hay datos sobre tokens de entrenamiento, composición del dataset ni RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés (la prueba greedy con "The capital of France is" devuelve "Paris").
- Razonamiento y conversación multi-turno con ventana de 32.768 tokens (medido en llama.cpp con caché KV q8_0).
- Soporte de tool calling en el modelo base (la evaluación de calidad usa un transcript sintético de tool-call como fila difícil), aunque no hay documentación específica de la API en esta ficha.
- Capacidades multilingües: no disponibles (los idiomas del Hub figuran como no disponibles).
- Modo "thinking" o visión/audio: no disponible en la información proporcionada.
- Inferencia local en GPU de consumo de 24 GB: capacidad operativa demostrada con llama.cpp sin parches.

## Casos de uso

- Inferencia local de un MoE grande en una RTX 3090 de 24 GB: el trunk cabe en VRAM (22,09 GiB en pico a 32k de contexto) y los expertos se leen desde NVMe/RAM, permitiendo ejecutar el modelo sin servidor en la nube.
- Evaluación e investigación de cuantización: el repositorio incluye mediciones reproducibles de KL teacher-forced (0,4185 nats frente a 0,5921 de redondeo simple) que sirven para estudiar el impacto de GPTQ frente a round-to-nearest en cuantizaciones de 3 bits.
- Experimentación con offload trunk/expertos en llama.cpp: sirve como banco de pruebas para `-ot exps=CPU`, `--numa distribute` y cachés KV cuantizadas en q8_0.
- Prototipado de agentes y tool calling en local: el modelo base admite transcripciones de llamadas a herramientas, útil para validar pipelines de agentes antes de pasar a producción en GPU de datacenter.
- Generación de texto de baja latencia en modo batch offline: con decodificación de 0,28 tok/s en llama.cpp estándar, es adecuado para tareas asíncronas (resúmenes, clasificación, generación de documentos) más que para chat interactivo.
- Benchmarking de servidores de inferencia: el servidor CUDA del autor (1,4-1,5 tok/s de decodificación, 60-75 tok/s de prefill) permite comparar estrategias de streaming de expertos frente a page faults.
- Reproducción de mediciones de calidad: los scripts y datos de KL con intervalos de confianza por bootstrap permiten auditar el efecto de la realimentación de error en cuantizaciones IQ.

## Benchmarks y rendimiento

Calidad (KL teacher-forced sobre 4096 filas de 2 secuencias retenidas de 2048 tokens, vocabulario completo de 163.840 tokens, mismos expertos KLX-IQ1_S):

| Trunk (mismos tipos y bytes) | KL media | IC 95% | Mediana | p99 | Acuerdo top-1 |
|---|---|---|---|---|---|
| Este repo: GPTQ con realimentación de error | 0,4185 | 0,2484-0,6190 | 0,0521 | 7,31 | 0,820 |
| Round-to-nearest simple sobre las mismas escalas | 0,5921 | 0,3859-0,8328 | 0,1203 | 7,60 | 0,766 |

Diferencia pareada (round-to-nearest menos GPTQ): 0,1736 nats, IC 95% 0,1261-0,2274, ratio 1,41x. El control recodifica solo los 790 tensores con códigos GPTQ (606 IQ3_XXS, 184 IQ4_XS). Como referencia, un cambio casi sin pérdida (solo salidas de atención Q6_K a Q8_0) mide 0,27 nats en este conjunto, que es el suelo de la prueba.

Velocidad en el servidor CUDA propio del autor (RTX 3090 24 GB, 60 GB RAM, 12 núcleos lógicos, NVMe, arena de expertos de 22 GB):

| Prompt | Prefill tok/s | Decode tok/s |
|---|---|---|
| 4k tokens | 60,3-61,0 | 1,451-1,476 |
| 32k tokens | 73,8-74,9 | 1,395-1,404 |

Velocidad en llama.cpp estándar (commit 2e53a0bab751, `-ngl 99 -ot exps=CPU -c 32768 -b 16 -ub 16 -ctk q8_0 -ctv q8_0 -fit off -t 6 -tb 6 --temp 0 --top-k 1 --numa distribute`): prompt de 5 tokens a 0,17 tok/s, decodificación a 0,28 tok/s, tiempo total de 8:09,38 incluyendo la carga (lee ~590 GB de shards, unos 7 minutos). VRAM en pico a 32k: 22.620 MiB = 22,09 GiB (23,72 GB), con búferes de modelo 21.163 MiB, KV 561 MiB, estado recurrente 443 MiB y cómputo 56 MiB; quedan ~1,8 GiB libres de los 24 GiB.

## Requisitos de hardware

- VRAM: ~22,09 GiB (23,72 GB) en pico con contexto de 32k y caché KV q8_0; el búfer de modelo del trunk es de 21.162,64 MiB. Con contexto menor baja el consumo de KV (561 MiB a 32k).
- GPU recomendadas: RTX 3090 de 24 GB (medida por el autor); cualquier GPU con ≥24 GB de VRAM (RTX 4090, A5000, A6000, A100, H100) debería alojar el trunk, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB, con ~1,8 GiB libres a 32k de contexto.
- RAM y almacenamiento: se necesitan los 14 shards KLX-IQ1_S (592,7 GB) más el trunk (22,64 GB); el autor usó 60 GB de RAM y NVMe. La fusión genera ~34,2 GB de archivos nuevos.
- Opciones de despliegue: llama.cpp estándar (commit 2e53a0bab751, sin parches) con `-ot exps=CPU`; servidor CUDA propio del autor (github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server) con streaming y caché de expertos; no hay soporte documentado para vLLM, TGI u Ollama.
- Latencia y throughput: llama.cpp estándar 0,17 tok/s de prefill y 0,28 tok/s de decode (5 tokens); servidor CUDA propio 60-75 tok/s de prefill y 1,4-1,5 tok/s de decode. La carga inicial tarda ~7 minutos por la lectura completa de shards.
- Nota de memoria: con `--numa distribute` se desactiva el prefetch del mapeo de 552 GB; sin límites de memoria se recomienda no usar ese flag. El servidor CUDA requiere una arena de expertos de 22 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Kimi K3.1 Pro 24GB Trunk GGUF) | 56,9 mil millones (base) | 32.768 | KL 0,4185 nats frente a trunk Q6_K; 0,28 tok/s en llama.cpp, 1,45 tok/s en servidor CUDA | kimi-k3.1-pro | Hugging Face, 572 descargas |
| KarLexAI KLX-IQ1_S (mismo modelo, trunk Q6_K) | 56,9 mil millones (base) | no disponible | Referencia de calidad; trunk de 45,8 GiB no cabe en 24 GB, estimado 0,36 tok/s con spill PCIe | no disponible | Hugging Face (592,7 GB) |
| Kimi K3.1 Pro original (moonshotai) | 56,9 mil millones (base) | no disponible | Modelo de referencia sin cuantizar; requisitos de hardware muy superiores | kimi-k3.1-pro | Hugging Face (modelo base) |

No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para comparar frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una recuantización con pérdida: el trunk parte de los tensores Q6_K de KLX y hereda su error; el autor lo declara explícitamente ("no es mejor que KLX").
- Calidad degradada frente al trunk Q6_K: KL media de 0,4185 nats, con colas pesadas (p99 de 7,31) dominadas por filas caóticas; la mediana es 0,0521.
- Velocidad muy baja en llama.cpp estándar (0,28 tok/s de decode), inviable para uso interactivo; requiere el servidor CUDA del autor para 1,4-1,5 tok/s.
- Dependencia de terceros: hay que descargar 592,7 GB de shards de KarLexAI en una revisión concreta y ejecutar un script de fusión; los expertos no se alojan en este repositorio.
- Restricciones de licencia: licencia "kimi-k3.1-pro" etiquetada como "other"; no se detallan términos de uso comercial en la información disponible, por lo que hay que revisar el archivo LICENSE antes de producción.
- Idiomas soportados no disponibles; no hay garantía documentada de rendimiento multilingüe.
- Riesgo de alucinación: no hay evaluaciones de seguridad, sesgos ni tasas de alucinación publicadas para esta cuantización.
- Requisitos de memoria: el flag `--numa distribute` fue necesario en un equipo de 60 GB para evitar que el OOM killer matara el proceso; sin límites de memoria, se recomienda no usarlo.
- La fusión es determinista pero requiere verificar SHA256; el autor indica que los shards 1-12 se enlazan y los 13-14 se reescriben.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/Kimi-K3.1-Pro-24GB-Trunk-GGUF
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Expertos KLX-IQ1_S (KarLexAI): https://huggingface.co/KarLexAI/Kimi-K3.1-Pro-GGUF (revisión 0f362b9a0f7072f21571972189142a9ad219811b)
- Servidor CUDA del autor: https://github.com/patrickbdevaney/kimi-k3.1-3090-cuda-server
- Script de fusión: `kimi_trunk_merge.py` incluido en el repositorio
- llama.cpp (commit de referencia): 2e53a0bab751
