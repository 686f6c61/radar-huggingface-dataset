# quantumaikr/max-1b-moe10-long

## Resumen

max-1b-moe10-long es un checkpoint de investigación publicado por quantumaikr dentro de la familia "max", consistente en un modelo de mezcla de expertos (MoE) de 1,12 mil millones de parámetros totales con 149 millones activos por token. No se trata de un modelo conversacional utilizable, sino de un punto de control de preentrenamiento continuado a tasa de aprendizaje constante, sin fase de enfriamiento (cooldown), sobre el modelo previo max-1b-moe10-r1. Los pesos "utilizables" se obtienen promediando uniformemente 12 instantáneas bf16 de los pasos 3625 a 3900, técnica que el autor presenta como una alternativa a un schedule de decaimiento del LR.

El modelo emplea una arquitectura transformer con 16 capas, dimensión oculta 1024, 16 cabezas de atención y 4 cabezas KV (dimensión de cabeza 128), con un FFN de experto de dimensión 320 y 64 expertos enrutados con top-2. El vocabulario es de 32 000 tokens con tokenizador BPE y la longitud de contexto es de solo 1024 tokens. Se ha entrenado sobre 2,005 mil millones de tokens con una mezcla centrada en coreano (60 % entre web y PDF) y en inglés educativo y matemáticas (40 % restante).

Su relevancia es metodológica más que de producto: documenta con detalle el efecto de promediar checkpoints frente a un decaimiento de LR, compara pérdidas held-out por dominio y reporta un experimento negativo con matmuls FP8 en las proyecciones de atención (un 3,3 % más lento que bf16 en ese hardware). La licencia Apache 2.0 y el formato de pesos en PyTorch crudo (no transformers) condicionan su uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 expertos, top-2), 16 capas, hidden 1024, 16 cabezas / 4 KV, head dim 128, FFN de experto 320 |
| Parametros totales | 1,12B |
| Parametros activos | 149M por token |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch crudo (`.pt`, `torch.load(..., weights_only=False)`), claves `model`; no es un modelo `transformers`; incluye `config.json` y `tokenizer.json` (BPE 32k) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso en atención y disperso en la capa feed-forward: 16 capas con atención multi-cabeza agrupada (16 cabezas de consulta y 4 de clave/valor), dimensión de cabeza 128 y una capa MoE con 64 expertos de FFN de dimensión 320, de los que se activan 2 por token. El vocabulario de 32 000 tokens y el contexto de 1024 limitan el uso a secuencias cortas. El entrenamiento continuado parte de max-1b-moe10-r1 (0,72B tokens) y acumula 2,005B tokens en el paso 3904, con optimizador Muon (lr 0,02) para los pesos y AdamW para los embeddings, batch de 0,5M tokens y tasa de aprendizaje constante.

La mezcla de datos es 40 % web coreana, 20 % PDF coreano, 25 % inglés educativo, 8 % inglés educativo de alta calidad, 7 % matemáticas. El entrenamiento se dividió en tres segmentos: el primero en 2 GPUs con DDP y micro-batch 8; el segundo en 1 GPU con micro-batch 4 y acumulación de gradiente 128, con el estado de Muon descargado a CPU (`--muon-offload 1`), a unos 21,8k tokens/s y snapshots bf16 cada 25 pasos; el tercero añade un ensayo FP8 tensorwise en las proyecciones de atención durante 23 pasos (3862–3884) que resultó un 3,3 % más lento que bf16 y se abandonó. La innovación destacable es el promediado uniforme de 12 snapshots (pasos 3625–3900) como sustituto de un decaimiento de LR: el promedio mejora la pérdida held-out entre 0,07 y 0,08 respecto a los pesos individuales del mismo paso en todos los dominios evaluados.

## Capacidades

- Generación de texto autoregresiva básica en coreano e inglés, limitada a 1024 tokens de contexto.
- Modelado de lenguaje y continuación de texto; no hay ajuste por instrucciones ni por preferencias (sin RLHF/DPO).
- Razonamiento matemático incipiente, reflejado en una pérdida held-out de 2,0394 en el dominio de matemáticas.
- Procesamiento de texto educativo y documental en inglés y de web/PDF en coreano.
- No soporta tool calling ni function calling: no se ha entrenado para ello.
- No soporta uso como agente ni razonamiento multi-paso con herramientas.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado a los dos idiomas del corpus; no se reporta cobertura de otras lenguas.

## Casos de uso

- Investigación sobre schedules de LR sin decaimiento: el checkpoint permite reproducir la comparación entre promediado de snapshots y cooldown de LR usando las pérdidas held-out publicadas como referencia.
- Estudio de enrutamiento MoE de grano fino: con 64 expertos y top-2 sobre 149M parámetros activos, sirve para analizar balanceo de carga y especialización de expertos en modelos pequeños.
- Experimentos de preentrenamiento en coreano: la mezcla 60 % coreano permite evaluar técnicas de continuación de entrenamiento en un idioma con menos recursos que el inglés.
- Reproducción de resultados de eficiencia: el log de los segmentos 2 y 3 (`log_g1.jsonl`, `alerts_g1.log`) documenta tokens/s, offload de Muon y el ensayo FP8, útil para calibrar pipelines de entrenamiento en una sola GPU.
- Base para ajuste fino supervisado en tareas de clasificación o generación corta en coreano/inglés, dado que los pesos son bf16 y la licencia Apache 2.0 lo permite.
- Docencia y divulgación: ejemplo completo y abierto de un ciclo de preentrenamiento MoE con checkpoints intermedios, promediado y evaluación por dominio.
- Comparación de tokenizadores BPE de 32k en coreano: el `tokenizer.json` publicado permite medir eficiencia de tokenización frente a otros vocabularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente pérdidas held-out por dominio con el mismo código de evaluación (`train.py --eval-only`):

| Checkpoint | ko | en | ko PDF | math | gov |
|---|---|---|---|---|---|
| final_avg_003900 (media de 12 snapshots, pasos 3625–3900) | 3,0042 | 2,8222 | 2,2141 | 2,0394 | 2,1379 |
| final_avg_003825 (media de 12 snapshots, pasos 3550–3825) | 3,0081 | 2,8247 | 2,2137 | 2,0426 | 2,1411 |
| resume_ckpt_003904 (pesos individuales, paso 3904) | 3,0756 | 2,8842 | 2,2616 | 2,0939 | 2,1982 |
| snap_003900 (pesos individuales) | 3,0772 | 2,8847 | 2,2634 | 2,0938 | 2,1975 |
| resume_ckpt_003844 (pesos individuales, paso 3844) | 3,0797 | 2,8869 | 2,2704 | 2,0974 | 2,1998 |
| final_avg (media antigua, hasta paso 3100) | 3,0427 | 2,8524 | 2,2364 | 2,0630 | 2,1796 |
| r1 final (con cooldown de LR, 0,90B tokens) | 3,1910 | 2,9670 | 2,3290 | 2,1424 | 2,2939 |

Datos de entrenamiento reportados: 21,8k tokens/s en el segmento de 1 GPU con micro-batch 4 y acumulación 128; el ensayo FP8 fue un 3,3 % más lento que bf16.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 2,3 GB solo para pesos (1,12B × 2 bytes), más activaciones y caché KV; en la práctica, menos de 4 GB con contexto de 1024.
- En fp16/bf16 cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090.
- En GPUs profesionales: A100, H100, L40S y similares, aunque el modelo es demasiado pequeño para aprovecharlas; el cuello de botella sería el lanzamiento de kernels, no la memoria.
- No hay pesos GGUF ni cuantizaciones publicadas, por lo que llama.cpp u Ollama requerirían convertir y cuantizar manualmente desde los `.pt`.
- Opciones de despliegue: al no ser un modelo `transformers`, vLLM y TGI no lo cargan directamente; haría falta exportar la arquitectura a un formato compatible o escribir un cargador propio con `torch.load(..., weights_only=False)`.
- Throughput y latencia: no disponibles para inferencia; solo se conoce el rendimiento de entrenamiento (21,8k tokens/s en 1 GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| max-1b-moe10-long | 1,12B | 149M (MoE top-2) | 1024 | ko, en | Apache 2.0 | PyTorch `.pt` |
| max-1b-moe10-r1 (mismo autor) | ~1,12B | 149M | 1024 | ko, en | Apache 2.0 | PyTorch `.pt` |
| Modelos densos de ~1B tipo TinyLlama o Qwen2.5-1.5B | 1,1–1,5B | densos | 2048–32k | en o multilingüe | Apache 2.0 en varios casos | safetensors/GGUF |

No se dispone de datos de benchmarks comparables entre estas opciones en la información proporcionada; la única comparación cuantitativa disponible es interna, frente a max-1b-moe10-r1 (pérdida ko 3,0042 frente a 3,1910).

## Limitaciones y advertencias

- Es un checkpoint de investigación: el propio autor indica que no es un modelo de chat utilizable.
- Contexto muy corto (1024 tokens), insuficiente para la mayoría de aplicaciones de producción con documentos largos.
- Sin ajuste por instrucciones ni por preferencias; las respuestas no estarán alineadas y pueden ser incoherentes.
- Riesgo alto de alucinación y de texto degenerado, esperable en un modelo de 149M parámetros activos entrenado con 2B tokens.
- Cobertura lingüística limitada a coreano e inglés; no hay evaluación de otros idiomas.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos, toxicidad o seguridad.
- Los pesos son checkpoints PyTorch crudos que requieren `weights_only=False`; deben verificarse con `SHA256SUMS` antes de cargarlos, ya que deserializar Pickle de origen no verificado es un riesgo de seguridad.
- El repositorio ocupa 36,8 GB por acumular múltiples checkpoints y estados de optimizador; conviene descargar solo los ficheros necesarios.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen desaconsejable su uso en producción sin un ajuste fino previo y una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantumaikr/max-1b-moe10-long
- Modelo previo de la familia: https://huggingface.co/quantumaikr/max-1b-moe10-r1
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
