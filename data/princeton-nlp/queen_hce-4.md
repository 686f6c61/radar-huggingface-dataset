# princeton-nlp/queen_hce-4

## Resumen

QUEEN (HCE-4) es un modelo especializado en analisis de ajedrez y seleccion de jugadas desarrollado por el grupo de investigacion princeton-nlp. Combina un decodificador de lenguaje SmolLM3-3B afinado con un codificador de tablero BT5 proveniente de Leela Chess Zero, siguiendo una arquitectura de tipo Flamingo que inyecta representaciones del tablero en el modelo de lenguaje. El resultado es un sistema que recibe una posicion en notacion FEN y produce una jugada en formato UCI junto con una linea critica verificada por legalidad.

El modelo resuelve el problema de la seleccion de jugadas de ajedrez sin requerir instalaciones externas de LC0 o Stockfish: todos los pesos y el codigo de inferencia estan incluidos en el repositorio. Con 3.075.256.320 parametros totales y un contexto de 2304 tokens, esta pensado para evaluacion de posiciones y generacion de explicaciones, no como motor UCI de competicion.

Es relevante ahora porque demuestra la viabilidad de condicionar un LLM pequeno de proposito general con un encoder especializado de dominio, un patron que se esta extendiendo a otras areas (biologia, robotica, vision). La release es reciente (octubre de 2026) y esta limitada a ingles, con licencia no explicitada para el conjunto combinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador SmolLM3-3B con encoder de tablero LC0 BT5 (integracion tipo Flamingo) |
| Parametros totales | 3.075.256.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2304 tokens |
| Tipos de cuantizacion | BF16 (unico formato validado en la model card); no disponible para otras precisiones |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible para el release combinado; el modelo base SmolLM3-3B es Apache-2.0 y el encoder LC0 tiene sus propios terminos |
| Formato de pesos | safetensors |
| Encoder de tablero | LC0 BT5-1024x15x32h-rpe-swa-3700000 |
| Entorno de inferencia | PyTorch 2.13.0, Transformers 5.15.0, vLLM 0.27.1 |
| Hardware validado | NVIDIA H100 80GB (BF16, CUDA 13) |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes: un decodificador transformer SmolLM3-3B (modelo base de HuggingFaceTB) afinado para la tarea, y un encoder de tablero BT5 procedente de Leela Chess Zero con configuracion 1024x15x32h-rpe-swa en el checkpoint 3700000. La integracion es de tipo Flamingo, es decir, las representaciones del tablero se inyectan como tokens o features condicionantes en el decodificador, de modo que la generacion de texto queda condicionada por la posicion. Por eso la model card advierte explicitamente que no debe usarse `AutoModelForCausalLM` de forma aislada: el runner incluido gestiona la carga del encoder y la condicionalidad del tablero.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card tampoco describe innovaciones de decodificacion especulativa ni atencion lineal. Los defaults de generacion documentados son temperatura 0.6, top-k 20, top-p 0.95, 2048 tokens de salida, repetition penalty 1.0, BF16, ejecucion V1 eager, prefix caching desactivado y capacidad de batch 32. La semilla base es 20260823 y las semillas por peticion se derivan de un hash de la semilla base, el `--game-id` y el ply extraido del FEN, lo que permite reproducibilidad parcial sujeta a hardware y versiones de librerias.

## Capacidades

- Seleccion de jugadas de ajedrez a partir de una posicion en FEN, con salida en formato UCI (`best_move_uci`).
- Generacion de una linea critica verificada por legalidad, ademas de texto explicativo sobre la posicion.
- Analisis de posiciones condicionado por el tablero mediante el encoder BT5, sin dependencia de motores externos.
- Soporte de historial de partida mediante `--history history.json`, que aporta FENs previos en orden cronologico para reproducir peticiones de evaluacion.
- Salida estructurada en JSON con campos `text`, `raw_text`, `best_move_uci`, `move_source` y los ajustes reales de inferencia.
- Fallback determinista: si la respuesta no es parseable, se usa una jugada legal aleatoria con semilla fija, etiquetada explicitamente en `move_source`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis post-partida automatizado: dado el historial de FENs de una partida con `--history`, el modelo genera comentarios y lineas criticas para cada posicion, util para herramientas de revision de partidas.
- Generacion de explicaciones didacticas: el texto decodificado puede emplearse como material de entrenamiento o divulgacion, siempre con la advertencia de que las variaciones pueden ser incorrectas.
- Evaluacion de posiciones en pipelines de investigacion: el runner produce JSON parseable con jugada y linea critica, lo que permite integrarlo en scripts de analisis masivo de posiciones.
- Benchmarking de modelos condicionados por tablero: sirve como referencia para comparar enfoques de inyeccion de features de dominio en LLMs pequenos.
- Prototipado de asistentes de ajedrez: la API de linea de comandos con FEN y salida JSON facilita integrar el modelo en interfaces de analisis sin instalar LC0 ni Stockfish.
- Reproduccion de evaluaciones Elo: los defaults de generacion y el esquema de semillas permiten replicar peticiones de evaluacion, util para validar resultados publicados.
- Investigacion sobre arquitecturas Flamingo en dominios estructurados: el codigo y los pesos incluidos permiten estudiar como se inyectan representaciones de tablero en un decodificador de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion Elo cuyos defaults de generacion se documentan, pero no incluye cifras de Elo ni resultados de MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada: el modelo completo en BF16 ocupa aproximadamente 6,2 GB (3.075 millones de parametros), mas el encoder BT5 cargado por separado; la descarga total es de unos 8,4 GiB.
- GPU recomendadas: H100 80GB es el unico hardware validado segun la model card; GPUs mas pequenas no estan validadas.
- GPU de consumo: no confirmado; por tamano en BF16 podria caber en tarjetas con 12-16 GB, pero el autor no lo ha validado y el entorno exige driver compatible con CUDA 13.
- Despliegue: runner propio incluido en el repositorio (`infer.py`) sobre vLLM 0.27.1, Transformers 5.15.0 y PyTorch 2.13.0; se gestiona con `uv` y Python 3.12.12.
- Inferencia en CPU: no soportada explicitamente.
- Parametro `--gpu-memory-utilization`: por defecto 0.72, ajustable a la baja cuando se comparte GPU, dejando espacio para el encoder cargado aparte.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUEEN (HCE-4) | 3.075 M | 2304 | Ajedrez (FEN a jugada UCI) | no disponible para el release combinado | Hugging Face, pesos safetensors |
| SmolLM3-3B (base) | ~3.075 M | no disponible en esta ficha | Proposito general | Apache-2.0 | Hugging Face |
| Leela Chess Zero (BT5) | no disponible | no aplica | Motor de ajedrez | terminos propios de LC0 | lczero.org |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de QUEEN con alternativas de la misma categoria; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Las explicaciones y variaciones generadas pueden ser incorrectas; el modelo no es un ejecutable UCI y no debe usarse como motor de competicion.
- El fallback ante respuestas no parseables es una jugada legal aleatoria con semilla fija, lo que puede enmascarar fallos de calidad si no se inspecciona `move_source`.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 2304 tokens, insuficiente para historiales de partida muy largos sin truncado.
- Inferencia solo en GPU NVIDIA con BF16 y CUDA 13; no hay soporte de CPU ni validacion en GPUs menores que la H100.
- La reproducibilidad exacta del texto muestreado puede variar con hardware, versiones de librerias y batching.
- Licencia del release combinado no explicitada: el modelo base es Apache-2.0 y el encoder LC0 tiene terminos propios, por lo que el uso comercial requiere revision juridica caso por caso.
- No se documentan sesgos especificos, pero al ser un modelo afinado sobre ajedrez y en ingles, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion en las lineas criticas y explicaciones; la legalidad de la jugada se verifica, pero la calidad ajedrecistica no.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/princeton-nlp/queen_hce-4
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Leela Chess Zero: https://lczero.org/
- Guia de instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
