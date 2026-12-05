# zdh2026/TALA-SWA-450M-20B

## Resumen

TALA-SWA-450M-20B es un modelo de lenguaje base de tipo transformer con bucles (looped transformer) desarrollado por Dehong Zheng y colaboradores, publicado bajo el identificador zdh2026 en Hugging Face. El checkpoint corresponde a la variante de cuatro recursiones del modelo TALA+SWA descrito en el articulo arXiv:2611.39694v1, titulado "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents". El problema que aborda es la explosion de memoria del KV cache en transformers con ejecuciones repetidas de capas: TALA deriva un Base compacto a partir de la representacion inicial de cada token y calcula un Stage reducido en cada ejecucion de capa, compartiendo latentes entre recursiones.

El modelo tiene 18 capas fisicas, 468.279.008 parametros unicos, anchura de Base de 1.088, anchura de Stage de 272, 32 dimensiones posicionales y una ventana de contexto de 4.096 tokens. Se entreno sobre FineWeb-Edu durante 20.000.014.336 posiciones procesadas (20B tokens), con atencion causal empaquetada, reinicio de posiciones y el vocabulario GPT-2 de 50.257 tokens. Es relevante porque demuestra que un modelo de menos de 500M de parametros puede alcanzar un 51,91% en la media de nueve tareas zero-shot (CS9) y un 78,01% en recuperacion needle a 4K (NIAH6), con un coste de computo de 218,705 EFLOPs.

Se trata de un modelo base de prediccion del siguiente token, sin ajuste por instrucciones ni RLHF, distribuido en safetensors con licencia Apache 2.0. Su interes tecnico reside en la arquitectura de latentes compartidos y en la ventana local de 64 tokens aplicada en cada recursion posterior a la primera, bajo un softmax causal conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped), variante TALA+SWA con latentes de token compartidos |
| Parametros totales | 468.279.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en BF16/safetensors) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.873.144.088 bytes) |

Datos adicionales de configuracion: 18 capas fisicas, Base width 1.088, Stage width 272, 32 dimensiones posicionales, vocabulario GPT-2 de 50.257 tokens, ID de fin de texto 50.256, cuatro recursiones, ventana local de 64 tokens en recursiones posteriores a la primera.

## Arquitectura y entrenamiento

TALA (Shared Token Latents) parte de la representacion inicial de cada token para derivar un Base compacto y, en cada ejecucion de capa, calcula un Stage de menor dimension a partir del estado oculto actual. El checkpoint usa cuatro recursiones: la primera emplea el historial completo y cada recursion posterior opera con una ventana local de 64 tokens bajo un softmax causal conjunto (SWA, sliding window attention). Esta combinacion reduce el coste de almacenamiento del KV cache en comparacion con repetir capas completas, manteniendo 18 capas fisicas y 468M de parametros unicos.

El entrenamiento se realizo sobre FineWeb-Edu con atencion causal empaquetada, reinicio de posiciones entre documentos y el vocabulario GPT-2. El checkpoint proviene del decaimiento WSD final en el paso 38.147, tras 20.000.014.336 posiciones procesadas (20B tokens). No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base entrenado exclusivamente para prediccion del siguiente token. El bundle incluye model.safetensors, resolved_config.json y release_manifest.json, con SHA-256 del archivo de pesos e351014f56a2ab22d18551990fee0556cbee6f8324ec24ecab3f9f5f30c1d84e.

## Capacidades

- Generacion de texto por completacion de siguiente token (modelo base, no instruct).
- Razonamiento zero-shot medido en nueve tareas, incluidas ambas variantes de LAMBADA y MMLU en formato continuacion.
- Recuperacion de informacion en contexto largo (needle retrieval) evaluada con seis tareas RULER a 4K, con un 78,01% de media.
- Manejo de contexto de hasta 4.096 tokens con atencion causal empaquetada y reinicio de posiciones.
- Vocabulario GPT-2, compatible con la codificacion de tiktoken.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el entrenamiento con FineWeb-Edu sugiere predominio del ingles.

## Casos de uso

- Completacion de texto en ingles para experimentacion academica: el modelo esta disenado para next-token completion y puede usarse con el comando `tala-complete` del repositorio para generar continuaciones cortas en CPU, util como banco de pruebas de arquitecturas looped.
- Investigacion sobre eficiencia de KV cache: al compartir latentes entre recursiones y usar ventana local de 64 tokens, sirve para medir el ahorro de memoria frente a transformers apilados de tamano comparable en entornos de laboratorio.
- Evaluacion de recuperacion en contexto largo: con 4.096 tokens de ventana y un 78,01% en NIAH6, es adecuado para reproducir experimentos de needle-in-a-haystack y estudiar el comportamiento de la atencion con ventana deslizante.
- Reproduccion de resultados del paper: el bundle incluye configuracion resuelta y manifiesto de release, lo que permite replicar las cifras de validacion (NLL 2,505) y las tareas CS9 en pipelines de evaluacion propios.
- Prototipado de modelos base pequenos en CPU: con 468M de parametros y pesos en safetensors de 1,9 GB, cabe en equipos sin GPU para inferencia de prefijos completos y generacion de pocos tokens.
- Docencia y formacion en arquitecturas eficientes: sirve como ejemplo practico de transformer con bucles, latentes compartidos y atencion de ventana deslizante para explicar compromisos entre profundidad efectiva y memoria.
- Generacion de texto de dominio general en ingles: aunque no esta ajustado por instrucciones, puede emplearse como base para fine-tuning posterior en tareas de continuacion de texto.

## Benchmarks y rendimiento

Resultados publicados en las tablas 2 y 6 del paper, al final del entrenamiento de 20B tokens. CS9 es la media de nueve tareas zero-shot (incluye ambas variantes de LAMBADA y MMLU en continuacion). NIAH6 es la media de seis tareas RULER de recuperacion needle a 4K.

| Modelo | Parametros unicos | EFLOPs de entrenamiento | NLL de validacion | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|---:|
| Looped TALA+SWA | 468.279.008 | 218,705 | 2,505 | 51,91 | 78,01 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K desagregados, ni comparaciones con otros modelos en las tablas citadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo pesa 1,9 GB en safetensors (BF16), por lo que la carga en precision completa requiere alrededor de 1 GB de memoria para los pesos mas el estado de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder alojar los pesos en BF16; una RTX 4090 o A100 no son necesarias para la inferencia basica.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas de VRAM, aunque el autor no publica mediciones de memoria pico en dispositivo.
- Opciones de despliegue: el autor proporciona el paquete `tala[release]` desde el repositorio GitHub y el comando `tala-complete` para CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el comportamiento en serving y la memoria pico en dispositivo requieren mediciones separadas; la completacion en CPU usa forward completos de prefijo.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones con otros modelos de la misma categoria. El paper solo reporta la fila del propio modelo (Looped TALA+SWA). Como referencia de categoria, se trata de un modelo base de aproximadamente 468M de parametros con contexto de 4.096 tokens y licencia Apache 2.0, pero no hay datos publicados que permitan compararlo con alternativas concretas en parametros, contexto, rendimiento o disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---:|---:|---|---|---|
| TALA-SWA-450M-20B | 468.279.008 | 4.096 | Apache 2.0 | Hugging Face | CS9 51,91%; NIAH6 78,01% |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base de prediccion del siguiente token: no sigue instrucciones ni mantiene dialogos de forma fiable sin ajuste adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados, pero el entrenamiento sobre FineWeb-Edu puede introducir sesgos del corpus web filtrado.
- Limitacion de contexto: 4.096 tokens; las recursiones posteriores a la primera usan ventana local de 64 tokens, lo que puede degradar la recuperacion de dependencias largas fuera de esa ventana.
- Idiomas: no se declaran idiomas soportados; el corpus FineWeb-Edu es predominantemente ingles, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni clausulas de responsabilidad sobre el contenido generado.
- Para produccion: el autor advierte que el comportamiento en serving y la memoria pico en dispositivo no estan medidos; la completacion en CPU usa forward completos de prefijo, lo que limita el throughput.
- El bundle de datos excluye el orden original de los documentos, lo que impide una reproduccion exacta del entrenamiento.
- No hay soporte documentado para tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zdh2026/TALA-SWA-450M-20B
- Paper: https://arxiv.org/abs/2611.39694v1
- Pagina del proyecto: https://ddshif.github.io/TALA/
- Repositorio GitHub: https://github.com/ddshif/TALA
- Guia de E/S del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guia de evaluacion: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuracion resuelta: https://github.com/ddshif/TALA/blob/main/configs/paper/fixed_depth/resolved/tala_swa_l18_20b.json
- Resultados v1: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
- Licencia Apache 2.0: https://github.com/ddshif/TALA/blob/main/LICENSE
