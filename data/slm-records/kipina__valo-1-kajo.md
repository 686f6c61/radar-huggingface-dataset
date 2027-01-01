# SLM-Records/Kipina__Valo-1-Kajo

## Resumen

Valo 1 Kajo es un modelo de lenguaje base de menos de un millón de parámetros entrenado desde cero por SLM-Records, publicado bajo el identificador `SLM-Records/Kipina__Valo-1-Kajo`. Nace como experimento para medir hasta dónde puede llegar un modelo sub-1M en el Open SLM Leaderboard optimizando datos y planificación de entrenamiento en lugar de alargar el cómputo: se entrenó con 500 millones de tokens en 8 minutos sobre una única RTX 5060 Ti.

El modelo tiene 990.080 parámetros distintos (el fichero almacena 1.062.656 valores porque los pesos de las puertas se guardan por dimensión), 6 capas, dimensión oculta 112, atención completa con GQA y ventana de contexto de 1.024 tokens. Usa la arquitectura `Qwen3NextForCausalLM` con todas las capas en atención completa y MLP denso.

Es relevante ahora como referencia reproducible de entrenamiento extremadamente barato y como caso de estudio de ingeniería de datos: con un presupuesto mínimo alcanza el puesto 2 entre 22 modelos de menos de 2M parámetros en el snapshot del leaderboard del 11 de diciembre de 2026, con un Intelligence Index de 3,83. Aun así, sus capacidades reales son muy limitadas y no está destinado a uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo `Qwen3NextForCausalLM`, todas las capas en atención completa y MLP denso |
| Parametros totales | 990.080 (embeddings atados); el fichero almacena 1.062.656 valores por el almacenamiento por dimensión de las puertas |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

Detalles adicionales de arquitectura publicados por el autor:

| Componente | Valor |
|---|---|
| Capas | 6 |
| Dimensión oculta | 112 |
| Atención | 4 cabezas de consulta, 2 de clave-valor (GQA), `head_dim` 28, QK-norm y puerta sigmoide de salida por cabeza |
| Feed-forward | SwiGLU, tamaño 320 |
| Normalización | RMSNorm |
| Codificación posicional | RoPE, theta 100.000 |
| Vocabulario | 1.024 tokens (BPE a nivel de byte, dígitos partidos uno por token) |

## Arquitectura y entrenamiento

Arquitectura transformer causal de 6 capas con dimensión oculta 112, atención completa en todas las capas (sin capas lineales ni híbridas), GQA con 4 cabezas de consulta y 2 de clave-valor, QK-norm, puerta sigmoide por cabeza, SwiGLU con anchura 320, RMSNorm y RoPE con theta 100.000. El vocabulario es de 1.024 tokens mediante BPE a nivel de byte, con los dígitos separados en tokens individuales. El tokenizador y el modelo se cargan con `AutoTokenizer` y `AutoModelForCausalLM` de `transformers`.

Se entrenó desde cero con 500 millones de tokens en 8 minutos sobre una única GPU RTX 5060 Ti. El objetivo declarado era comprobar el rendimiento en el Open SLM Leaderboard con una ejecución corta y barata, priorizando la calidad de los datos y la planificación del entrenamiento frente a un entrenamiento más largo. No se detalla la composición del dataset, no se menciona RLHF ni DPO, y se indica explícitamente que el modelo es base y no está ajustado ni por instrucciones ni por seguridad. El vocabulario reserva tokens para chat, razonamiento y uso de herramientas, pero esos tokens no se entrenaron.

## Capacidades

- Generación de texto en inglés como modelo base: continuación de secuencia sin ajuste por instrucciones.
- Conocimiento lingüístico muy limitado y de corto alcance, adecuado solo para pruebas de concepto.
- Soporte de tool calling: no operativo. El vocabulario incluye tokens reservados para herramientas, pero no fueron entrenados.
- Agentes y razonamiento multi-paso: no disponible. El modelo no está ajustado para ello.
- Capacidades multilingües: solo inglés.
- Sin visión ni audio.
- Inferencia determinista sencilla con `transformers` y generación greedy; el ejemplo de la model card muestra el resultado "Plants need water and air." a partir de "Plants need water and" con `max_new_tokens=3`.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM desde cero: permite reproducir un pipeline completo de tokenización BPE, definición de arquitectura y entrenamiento en una única GPU de consumo en menos de diez minutos, lo que resulta adecuado para explicar cada etapa con un coste mínimo.
- Investigación en curvas de escalado y selección de datos en el rango sub-1M: sirve de línea base reproducible para comparar cambios en la mezcla de datos o el plan de aprendizaje frente al resultado de referencia publicado.
- Validación de infraestructura de evaluación: al ejecutarse en `transformers` y con tareas de `lm-evaluation-harness`, se puede usar para comprobar que el pipeline de evaluación del Open SLM Leaderboard funciona de extremo a extremo antes de lanzar modelos mayores.
- Pruebas de humo de integraciones de inferencia: útil para verificar la carga de safetensors, el tokenizador y la generación en entornos de CI con CPU o GPU de gama baja antes de desplegar modelos más grandes en el mismo pipeline.
- Benchmark de latencia y consumo en hardware de consumo: el modelo ocupa unos pocos megabytes y permite medir el coste fijo de arranque, tokenización y generación en una RTX 5060 Ti o en CPU sin que el tamaño del modelo domine la medición.
- Estudio de diseño de vocabulario y tokenizadores pequeños: con 1.024 tokens y dígitos separados, sirve para analizar el efecto de vocabularios reducidos en la perplejidad y en el rendimiento de las tareas del leaderboard.

## Benchmarks y rendimiento

Resultados publicados por el autor con el `lm-evaluation-harness` del Open SLM Leaderboard, zero-shot y `acc_norm`, sobre los pesos liberados:

| Benchmark | Valo 1 Kajo | Azar |
|---|---:|---:|
| HellaSwag | 27,91 | 25 |
| ARC-Easy | 30,51 | 25 |
| ARC-Challenge | 22,87 | 25 |
| PIQA | 54,73 | 50 |
| ArithMark-4 | 23,75 | 25 |
| Intelligence Index | 3,83 | 0 |

El Intelligence Index se define como `(N(HellaSwag,25) + N(ARC,25) + N(PIQA,50) + 0,75·N(ArithMark-4,25)) / 3,75`, con `N(v,c) = 100·(v−c)/(100−c)` y ARC como la media de ARC-Easy y ARC-Challenge. ArithMark-4 se puntúa de forma privada por el leaderboard.

Comparativa en el top 10 de modelos de menos de 2M parámetros (snapshot del Open SLM Leaderboard del 11 de diciembre de 2026):

| # | Modelo | Parámetros | HellaSwag | ARC-E | ARC-C | PIQA | AM4 | Index |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | GPT-S-1.4M | 1,43M | 26,89 | 31,57 | 21,93 | 55,17 | 25,8 | 4,26 |
| 2 | Valo 1 Kajo | 990K | 27,91 | 30,51 | 22,87 | 54,73 | 23,75 | 3,83 |
| 3 | CMA-1M-Mini | 959K | 29,35 | 29,29 | 21,76 | 54,62 | 23,0 | 3,67 |
| 4 | BananaMind-2.1-Pico-Preview | 1,48M | 26,89 | 29,50 | 22,53 | 54,30 | 23,4 | 2,90 |
| 5 | Dillionv2-1.3M | 1,29M | 27,27 | 29,71 | 22,44 | 53,05 | 25,3 | 2,90 |
| 6 | Er-Tiny-1.3M | 1,33M | 27,67 | 30,09 | 22,35 | 52,72 | 25,2 | 2,88 |
| 7 | Dillion-1.2M | 1,28M | 26,65 | 31,19 | 22,78 | 53,05 | 24,8 | 2,87 |
| 8 | Glint-2 | 1,71M | 25,87 | 36,03 | 23,55 | 51,03 | 26,0 | 2,83 |
| 9 | Supra-Mini-v6-1M | 1,41M | 27,23 | 30,68 | 20,48 | 53,70 | 24,0 | 2,72 |
| 10 | CinnabarLM-1.4M-Base | 1,51M | 27,08 | 28,54 | 23,38 | 52,50 | 26,1 | 2,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (990.080 parámetros ocupan unos 4 MB en pesos; el repositorio ocupa 0,0 GB), más KV cache despreciable para 1.024 tokens.
- GPU recomendadas: cualquier GPU es sobrada; el modelo se entrenó en una RTX 5060 Ti y se infiere sin problemas en, por ejemplo, A100, H100 o RTX 4090, aunque ninguna de ellas aporta ventaja significativa por el tamaño.
- Cabe en GPU de consumo y también en CPU: cualquier tarjeta con más de 1 GB de memoria, e incluso ejecución en CPU de un solo núcleo es viable.
- Opciones de despliegue: `transformers` es la vía oficial (el repositorio no incluye ficheros GGUF). Al ser `Qwen3NextForCausalLM`, cabría esperar compatibilidad con servidores basados en `transformers` como TGI o vLLM, aunque el autor no publica configuraciones ni validaciones para estas herramientas; no se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Valo 1 Kajo | 990K | 1.024 tokens | 3,83 | Apache-2.0 | Hugging Face (`SLM-Records/Kipina__Valo-1-Kajo`) |
| GPT-S-1.4M | 1,43M | No disponible | 4,26 | No disponible | Open SLM Leaderboard |
| CMA-1M-Mini | 959K | No disponible | 3,67 | No disponible | Open SLM Leaderboard |
| BananaMind-2.1-Pico-Preview | 1,48M | No disponible | 2,90 | No disponible | Open SLM Leaderboard |

Valo 1 Kajo es el modelo con menos parámetros del top 3 y el segundo mejor índice del conjunto de 22 modelos sub-2M evaluados, por delante de CMA-1M-Mini, con parámetros similares, y de modelos más grandes como BananaMind-2.1-Pico-Preview. La información disponible no detalla contexto, licencia ni formato de pesos de los competidores.

## Limitaciones y advertencias

- Con menos de un millón de parámetros el conocimiento almacenado es mínimo: las generaciones son de corto alcance y a menudo incoherentes, y no deben tratarse como factuales.
- ARC-Challenge queda por debajo del azar (22,87 frente a 25), al igual que en la mayoría de modelos de este tamaño.
- Solo inglés; no está ajustado por instrucciones ni por seguridad.
- El vocabulario reserva tokens para chat, razonamiento y uso de herramientas que no se entrenaron, por lo que no cabe esperar comportamiento de agente ni de tool calling.
- Riesgo de alucinación alto por diseño: el modelo no almacena hechos fiables.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el modelo no es apto para producción por su calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card usa rutas de ejemplo (`Kipina/Valo-1-Kajo`) distintas del ID del repositorio publicado (`SLM-Records/Kipina__Valo-1-Kajo`); conviene verificar la ruta antes de cargarlo.
- El ejemplo de uso de la model card no especifica precisión ni dispositivo; en producción habría que fijar `dtype` y `device` explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Kipina__Valo-1-Kajo
- Open SLM Leaderboard (referenciado por el autor, snapshot 2026-12-11): no disponible enlace directo en la información proporcionada.
- Paper o blog técnico: no disponible.
- Repositorio de código: no disponible.
- Demo: no disponible.
