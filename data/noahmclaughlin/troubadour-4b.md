# noahmclaughlin/Troubadour-4B

## Resumen

Troubadour-4B es un adaptador LoRA para MLX sobre el modelo denso Qwen3-4B-Instruct-2507 en cuantizacion de 4 bits, publicado por el investigador noahmclaughlin (organizacion 1999labs). El objetivo del trabajo es evaluar si el post-entrenamiento puede dotar a un modelo de "street smarts" entendidas como la capacidad de inferir convenciones sociales ficticias a partir de ejemplos y aplicarlas a un encuentro nuevo, incluyendo el reconocimiento de casos sin evidencia suficiente. Se trata de una tarea simbolica finita sobre lenguaje social, no de una medida de competencia cultural real.

El autor lo presenta explicitamente como un resultado negativo de investigacion: el checkpoint no supera los seis criterios primarios definidos y se publica para inspeccion y reproduccion, no como una mejora demostrada. El adaptador anade 3.670.016 parametros entrenables sobre las ultimas 8 capas del modelo base, con rango 8 y escala LoRA 16.0.

La relevancia actual es metodologica: el paquete incluye el dataset generado, el solver de referencia, los criterios de aceptacion y los resultados completos, lo que permite auditar como se mide la transferencia de reglas in-context en modelos pequenos y por que una mejora aparente en exactitud puede ocultar un colapso en la deteccion de incertidumbre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), adaptador LoRA sobre MLX |
| Parametros totales | Aproximadamente 4.000 millones en el base congelado; adaptador de 3.670.016 parametros entrenables |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits con grupos de 64; el adaptador se distribuye en el formato nativo de MLX |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos LoRA en formato MLX (`adapter/`); no es un checkpoint Transformers fusionado ni GGUF |

## Arquitectura y entrenamiento

El base es un transformer decoder-only denso de 36 capas, dimension oculta 2.560, 32 cabezas de atencion y 8 cabezas clave/valor (GQA), con embedding de entrada y salida compartido. El adaptador LoRA se aplica sobre las ultimas 8 capas con rango 8; el entrenamiento se realizo en MLX sobre Apple silicon (Python 3.12.15, Apple M2 con 16 GiB de memoria unificada) y la revision exacta del base esta fijada en `50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b`.

El entrenamiento es una clasificacion supervisada sobre los logits originales de siguiente token A/B/U del modelo, sin RL, sin cabeza clasificadora externa y sin solver simbolico embebido: solo los encuentros observados y la query entran en la inferencia neuronal, mientras que las reglas ocultas, las respuestas correctas y el recuento de reglas supervivientes quedan excluidos. El generador del dataset enumera 612 convenciones booleanas unicas sobre cinco caracteristicas binarias de encuentro, y las identidades de regla completas y sus complementos se separan entre entrenamiento, desarrollo y evaluacion final. El pool seleccionado fue el split `train_choice` con 2.850 episodios distintos de ocho observaciones, balanceados entre A/B/U; el checkpoint retenido proceso 2.400 presentaciones de ejemplo en 300 actualizaciones del optimizador. La configuracion exacta es `configs/choice-slow-seed17.yaml`.

## Capacidades

- Clasificacion de encuentros sociales ficticios en tres etiquetas: A (respeto), B (violacion) y U (evidencia insuficiente), a partir de un conjunto de observaciones y una query.
- Inferencia de convenciones in-context: induce reglas booleanas a partir de ejemplos y las aplica a un caso nuevo.
- Emision de probabilidades normalizadas sobre las tres etiquetas mediante el predictor incluido (no calibradas como estimaciones de confianza).
- Deteccion de casos no resueltos por los ejemplos, aunque con una tasa de acierto muy degradada respecto al base.
- Ejecucion local en Apple silicon sin claves de API ni servicios en la nube.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en el benchmark publicado.

## Casos de uso

- Reproduccion de investigacion en aprendizaje in-context: el paquete permite replicar el experimento completo con el dataset, el solver de referencia y los scripts de evaluacion, util para estudiar como modelos de 4B inducen reglas a partir de ejemplos.
- Auditoria de resultados negativos: sirve como caso de estudio de como una mejora de exactitud (+3,9 puntos) puede coexistir con un deterioro grave de la deteccion de incertidumbre (recall de 57,8% a 10,8%), util en formacion de criterio metodologico.
- Desarrollo de protocolos de evaluacion con separacion estricta de reglas: el diseno de splits por identidad de regla y complemento es reutilizable para construir benchmarks propios de generalizacion simbolica.
- Pruebas de calibracion y abstenccion: el modelo permite experimentar con umbrales de decision sobre las probabilidades A/B/U en tareas donde la respuesta correcta puede ser "no hay evidencia suficiente".
- Docencia y divulgacion sobre LoRA y MLX: con 3,67 millones de parametros entrenables y un flujo de ejecucion de pocos comandos, es un ejemplo manejable para explicar adaptadores de bajo rango en hardware de consumo.
- Comparacion de heuristicas frente a modelos neuronales: el benchmark incluye una heuristica de ejemplo mas cercano (56,9%) y una mayoria ciega a la query (45,8%), lo que permite usar el modelo como referencia en estudios sobre si el aprendizaje neuronal supera a baselines simples.

## Benchmarks y rendimiento

Resultados sobre el test reservado primario (306 episodios de 51 pares de sociedades reservadas):

| Sistema | Exactitud |
|---|---:|
| Qwen original | 41,5% |
| Troubadour-4B | 45,4% |
| Qwen con sesgo U ajustado en desarrollo | 41,8% |
| Heuristica de ejemplo mas cercano | 56,9% |
| Mayoria de observacion ciega a la query | 45,8% |

La ganancia emparejada es de +3,9 puntos porcentuales, con intervalo bootstrap del 95% agrupado por sociedad de [-1,3, +9,5] puntos; el intervalo no mide variacion entre semillas de entrenamiento. La exactitud en casos respondibles pasa de 33,3% a 62,7%, mientras que el recall de incertidumbre cae de 57,8% a 10,8%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entorno medido: Apple M2 con 16 GiB de memoria unificada, Python 3.12.15 y MLX; el base en 4 bits requiere varios gigabytes de descarga, almacenamiento y memoria de trabajo adicional.
- VRAM estimada: no disponible de forma explicita; por el tamano del base en 4 bits se situa en el rango de pocos gigabytes, compatible con memoria unificada de 16 GiB.
- GPU recomendadas: Apple silicon con MLX. El release no ha sido validado en CUDA ni en otros runtimes distintos de MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: predictor propio (`python -m troubadour.predict`), demo local con Gradio (`app.py`) y carga mediante `huggingface-hub` 2.4.0 con `requirements.lock`. No es compatible con `transformers.from_pretrained()` directo, ni con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troubadour-4B | ~4B (base) + 3,67M adaptador | No disponible | LoRA MLX para clasificacion A/B/U en tarea social simbolica | Apache 2.0 | Hugging Face, solo MLX |
| Qwen3-4B-Instruct-2507 | ~4B | No disponible en la informacion | Modelo instructivo generalista, base del adaptador | Apache 2.0 | Hugging Face, multiplataforma |
| Alternativas de razonamiento in-context de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante dentro de la informacion disponible es contra el propio base sin adaptador (41,5% frente a 45,4%) y contra las heuristicas del benchmark, que superan al modelo en el test reservado.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el checkpoint no cumple los seis criterios primarios y no debe presentarse como mejora demostrada.
- El intervalo de confianza de la ganancia incluye el cero ([-1,3, +9,5] puntos), por lo que la mejora no es concluyente.
- Deterioro severo de la abstenccion: el recall de incertidumbre cae del 57,8% al 10,8%, lo que implica una tendencia fuerte a responder A o B cuando la evidencia es insuficiente.
- La heuristica de ejemplo mas cercano (56,9%) supera al modelo, lo que sugiere que el adaptador no captura la estructura de la tarea mejor que una regla simple.
- Ambito limitado a una tarea simbolica finita sobre lenguaje social; no constituye evidencia de competencia cultural o social en el mundo real.
- Solo ingles y sin datos sobre longitud de contexto efectiva.
- Dependencia estricta de MLX y Apple silicon; sin validacion en CUDA, vLLM, llama.cpp u Ollama, y sin soporte de carga directa con Transformers.
- Las probabilidades del predictor no estan calibradas y el predictor publicado no aplica el sesgo U ajustado en desarrollo.
- La demo local puede solapar reglas de entrenamiento con mundos aleatorios; no equivale a la evaluacion reservada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su valor practico en produccion es cuestionable dado el rendimiento medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noahmclaughlin/Troubadour-4B
- Dataset Troubadour: https://huggingface.co/datasets/noahmclaughlin/Troubadour
- Codigo fuente y benchmark: https://github.com/1999labs/troubadour-4b
- Resultados completos: https://huggingface.co/noahmclaughlin/Troubadour-4B/blob/main/RESULTS.md
- Resultados en JSON: https://huggingface.co/noahmclaughlin/Troubadour-4B/blob/main/RESULTS.json
- Ejemplo resuelto: https://huggingface.co/noahmclaughlin/Troubadour-4B/blob/main/EXAMPLE.md
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
