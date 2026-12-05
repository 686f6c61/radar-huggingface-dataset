# Remek/basal-3.0-max-one-way-GGUF

## Resumen

basal-3.0-max-one-way-GGUF es la distribucion en formato GGUF de la variante "one-way" del modelo basal-3.0-max, un modelo de decision y clasificacion de 11.167.748.096 parametros publicado por el autor Remek. No es un modelo conversacional generalista al uso, sino un modelo especializado en emitir decisiones tipadas y calibradas: recibe una consulta y devuelve un codigo de decision (una letra ASCII) junto con una distribucion de probabilidad calibrada sobre las opciones. Esta variante concreta lee la entrada de forma causal (one-way), que es exactamente la lectura que aplican llama.cpp y Ollama, y dispone de pesos propios entrenados de forma separada, no derivados del modelo bidireccional.

El modelo base declarado es speakleash/Bielik-PL-11B-v3.0-Instruct, un modelo polaco de 11B, y la ficha declara soporte para polaco e ingles. La licencia es Apache 2.0. El repositorio ocupa 19,9 GB e incluye los ficheros cuantizados Q8_0 y Q5_K_M, ademas de ficheros de calibracion especificos para llama.cpp (CALIBRATION.llamagraph.json) y para Ollama (CALIBRATION.ollama.json).

Su relevancia practica esta en el enfoque: en lugar de generar texto libre, el modelo se evalua con metricas de exactitud y calibracion sobre conjuntos de decisiones (Werdykt 2.0, Werdykt-MAX v1.3.0, corpus polaco y panel ingles), y el autor publica intervalos de confianza pareados frente a versiones anteriores. Es, por tanto, una pieza pensada para integrarse en pipelines de decision automatizada servidos con llama.cpp u Ollama a traves del motor basal-serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Bielik-PL-11B-v3.0-Instruct, variante one-way (lectura causal); detalles internos de capas y atencion no disponibles |
| Parametros totales | 11.167.748.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 y Q5_K_M |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluidos en este repo) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de 11B construido sobre Bielik-PL-11B-v3.0-Instruct y entrenado como variante one-way independiente, con pesos propios y puntuaciones propias. El autor insiste en que no es el modelo bidireccional basal-3.0-max leido de forma causal, sino un entrenamiento separado del mismo tamano. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El elemento tecnico diferencial es el mecanismo de calibracion. El modelo emite codigos de respuesta de una sola letra ASCII y el sistema lee las probabilidades asociadas a esos tokens; la calibracion se ajusta sobre el propio fichero Q8_0 a traves de llama.cpp y se distribuye como fichero aparte para llama.cpp y para Ollama. El despliegue recomendado usa la flag `--grammar 'root ::= [A-Za-z]+'` en llama-server para evitar que se descarte una decision cuyo siguiente token mas probable sea un byte UTF-8 incompleto, ya que llama.cpp solo reporta probabilidades cuando el texto del token esta completo. Las evaluaciones se sirvieron con el motor basal engine 3.0.1 y 3.0.2 en modo `--mode fast --llama-graph on`.

## Capacidades

- Decision tipada: devuelve codigos de decision de una letra ASCII con distribucion de probabilidad calibrada sobre las opciones.
- Clasificacion: evaluado en tareas de clasificacion en polaco e ingles (panel ingles de 10 tareas).
- Calibracion de confianza: las probabilidades emitidas estan calibradas, lo que permite umbrales de confianza fiables.
- Razonamiento de opcion multiple: los benchmarks Werdykt 2.0 y Werdykt-MAX miden seleccion entre opciones en 20 celdas y 6.000 decisiones.
- Multilingue: soporte declarado de polaco e ingles, con rendimiento medido por separado en ambos idiomas.
- Integracion con tooling: compatible con llama.cpp y Ollama mediante el motor basal-serve, con ficheros de calibracion especificos por backend.
- No se documentan en la informacion disponible capacidades de vision, audio, generacion de codigo ni modo thinking.

## Casos de uso

- Clasificacion automatizada de tickets o consultas: el modelo emite una etiqueta de decision calibrada por consulta, lo que permite enrutar casos automaticamente y derivar a revision humana solo aquellos cuya probabilidad maxima cae por debajo de un umbral, gracias a la calibracion ajustada sobre Q8_0.
- Moderacion y triaje de contenido en polaco: con exactitud medida de 0,9325 en el conjunto de decisiones polacas de 7.081 items, es adecuado para prefiltrar contenido antes de una revision humana.
- Seleccion entre opciones en formularios y asistentes: el modelo esta disenado para elegir entre alternativas discretas, por lo que encaja en asistentes que deben escoger una accion entre un conjunto cerrado.
- Evaluacion de modelos y control de calidad: al publicar intervalos de confianza pareados y acuerdos entre cuantizaciones, sirve como componente de referencia en pipelines de evaluacion de decisiones.
- Despliegue en infraestructura propia con Ollama: el repo incluye Modelfile.Q8_0 y calibracion especifica para Ollama, lo que permite levantar el servicio con `ollama create` y `basal-serve --mode ollama` sin dependencias externas.
- Servicio de decision de baja latencia en GPU de consumo: con cuantizacion Q5_K_M (acuerdo del 99,0% con bf16 y diferencia de exactitud de -0,13 pt) se puede servir en hardware mas modesto manteniendo la calibracion.
- Investigacion sobre calibracion: la publicacion de acuerdos por cuantizacion y de intervalos pareados frente a basal-2.0-max lo hace util como caso de estudio reproducible de calibracion en modelos de decision.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante one-way, en bf16 sobre basal engine 3.0.2 (una H100, `--mode fast --llama-graph on`), frente a basal-2.0-max:

| Benchmark | basal-2.0-max | Variante one-way | Diferencia pareada [IC 95%] |
|---|---|---|---|
| Decisiones polacas (7.081 items) | 0,9379 | 0,9325 | -0,54 pt [-1,16; +0,07] |
| General polaco (3.079 items) | 0,8100 | 0,8181 | +0,81 pt [-0,23; +1,85] |
| PL-Real-300 (300 items) | 0,9700 | 0,9767 | +0,67 pt [-1,00; +2,33] |
| Corpus test ingles (1.479 items) | 0,6714 | 0,6964 | +2,50 pt [+0,68; +4,33] |
| Panel ingles (10 tareas, media) | 0,7182 | 0,7616 | +4,34 pt (sin intervalo pareado) |

Werdykt 2.0 (5.000 items en 20 celdas):

| Modelo | Exactitud macro [IC 95%] | PL / EN |
|---|---|---|
| Variante one-way | 0,7798 [0,7690; 0,7908] | 0,7764 / 0,7832 |
| basal-2.0-max | 0,7840 [0,7736; 0,7946] | 0,7868 / 0,7812 |
| Bielik-One-11B-v3.1-r1 | 0,7026 [0,6912; 0,7142] | 0,7076 / 0,6976 |

Frente a basal-3.0-max bidireccional con calibracion publicada, la variante one-way queda -3,58 pt [-4,54; -2,68] (PL -3,68 [-4,88; -2,44]; EN -3,48 [-4,68; -2,08]).

Werdykt-MAX v1.3.0 (split de descubrimiento, 6.000 decisiones):

| Modelo | Overall | PL | EN | Full4 |
|---|---|---|---|---|
| Variante one-way | 59,15 | 58,70 | 59,60 | 57,24 |
| Diferencia vs basal-2.0-max, pp [IC 95%] | +2,15 [+0,42; +3,85] | +1,60 [-0,86; +4,07] | +2,70 [+0,31; +5,06] | +2,89 [+1,84; +3,92] |

Acuerdo de las cuantizaciones con el modelo bf16 leido de la misma forma:

| Fichero | Acuerdo | Con margen bf16 >= 0,2 | Diferencia de exactitud |
|---|---|---|---|
| Q8_0 | 99,4% | >99,9% | +0,00 pt |
| Q5_K_M | 99,0% | 99,9% | -0,13 pt |

A traves de Ollama (Q8_0 con su propio CALIBRATION.ollama.json): acuerdo del 99,3% y exactitud +0,09 pt. El autor advierte que las filas de basal-3.0 en Werdykt 2.0 son una sola ejecucion sin modo determinista y que repeticiones con pequenas diferencias de servicio movieron la puntuacion hasta 0,3 pt.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; para un modelo de 11,17B parametros, Q8_0 ocupa aproximadamente 11-12 GB de pesos y Q5_K_M en torno a 7-8 GB, a lo que hay que sumar la cache KV segun contexto.
- GPU de referencia usadas en las evaluaciones: NVIDIA H100 80GB y NVIDIA RTX PRO 6000 Blackwell Max-Q.
- GPU de consumo: el fichero Q5_K_M es la opcion razonable para GPUs de consumo con 12-16 GB de VRAM; Q8_0 requiere al menos 16 GB para dejar margen a la cache KV.
- Despliegue: llama.cpp (`llama-server` con la flag `--grammar 'root ::= [A-Za-z]+'`) y Ollama (`ollama create` con el Modelfile incluido), en ambos casos con basal-serve (engine 3.0.3) por delante.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se documenta que con la cache de prompt de llama-server activada, dos ejecuciones identicas de un mismo fichero GGUF coinciden en el 99% de las respuestas principales (mediana de diferencia absoluta de probabilidad 0,003).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Werdykt 2.0 (macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-3.0-max-one-way (este) | 11,17B | no disponible | 0,7798 | Apache 2.0 | GGUF en HF |
| basal-2.0-max | no disponible | no disponible | 0,7840 | no disponible | HF |
| basal-3.0-max (bidireccional) | no disponible | no disponible | 0,7798 + 3,58 pt (referencia) | no disponible | HF |
| Bielik-One-11B-v3.1-r1 | 11B (adaptador sobre Bielik-11B-v3.1-Instruct) | no disponible | 0,7026 | no disponible | HF |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos de otros modelos de decision comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decision y clasificacion: no esta pensado como generador de texto libre ni como asistente conversacional general.
- Rendimiento en ingles inferior al polaco: 0,6964 en el corpus test ingles frente a 0,9325 en decisiones polacas; el panel ingles promedia 0,7616.
- Brecha frente a la version bidireccional: -3,58 pt en Werdykt 2.0 respecto a basal-3.0-max con calibracion publicada.
- Calibracion dependiente del backend: requiere el fichero CALIBRATION.llamagraph.json para llama.cpp o CALIBRATION.ollama.json para Ollama; servir sin la calibracion adecuada altera las probabilidades.
- Dependencia de la flag de gramatica en llama-server para no descartar decisiones con tokens UTF-8 incompletos.
- Los pesos bf16 no se distribuyen en este repositorio; solo Q8_0 y Q5_K_M.
- Variabilidad de medida: el autor reporta hasta 0,3 pt de variacion entre ejecuciones con pequenas diferencias de servicio, y algunas filas de benchmark son una sola ejecucion sin modo determinista.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un modelo de decision, el riesgo principal es una eleccion incorrecta con alta confianza si la calibracion no se ajusta al dominio de uso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Bielik-PL-11B-v3.0-Instruct puede tener condiciones propias que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-max-one-way-GGUF
- Modelo bidireccional de referencia: https://huggingface.co/Remek/basal-3.0-max
- GGUF del modelo bidireccional: https://huggingface.co/Remek/basal-3.0-max-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-PL-11B-v3.0-Instruct
- Adaptador comparado Bielik-One-11B-v3.1-r1: https://huggingface.co/speakleash/Bielik-One-11B-v3.1-r1-Adapter
- Modelo base del adaptador: https://huggingface.co/speakleash/Bielik-11B-v3.1-Instruct
