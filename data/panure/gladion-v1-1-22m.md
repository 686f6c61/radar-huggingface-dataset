# Panure/gladion-v1.1-22m

## Resumen

Gladion v1.1 (22M) es un transformer pequeno desarrollado por Panure que juega a `gen9randombattle` (combates aleatorios de la novena generacion) en Pokemon Showdown. No es un modelo de lenguaje general: es un agente de juego entrenado por imitacion de comportamiento ponderada por ventaja (AWBC, advantage-weighted behavioural cloning) sobre repeticiones publicas de partidas de la escalera de Showdown, re-simuladas para reconstruir la observacion de cada jugador.

El modelo resuelve un problema concreto de investigacion en aprendizaje por refuerzo offline aplicado a juegos con informacion imperfecta: aprender una politica competitiva a partir de trazas humanas sin interaccion en linea. Con 21,4M de parametros y una latencia de unos 7,4 ms por decision en un solo hilo de CPU, es un caso de estudio de como un transformer diminuto puede alcanzar un nivel de juego notable (Elo medido de 2146 con busqueda de un turno) cuando la representacion del estado es rica y el objetivo de entrenamiento esta bien disenado.

La version 1.1 mejora a la v1 con la misma observacion: pooling de movimientos invariante al orden de slots, cabezas de oponente solo para entrenamiento y 1,8 veces mas combates (454k batallas, 24,2M decisiones). Se distribuye como ONNX (86 MB) con especificacion de encoder en JSON, lo que permite reimplementar el pipeline de inferencia sin depender del codigo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (d_model 512, 5 capas, 8 cabezas, FFN x4, pooling mean/max de movimientos, cabeza de valor de 51 bins) |
| Parametros totales | 21,4M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (observacion estructurada por turno, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (export ONNX en float, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre vocabularios del juego) |
| Licencia | MIT |
| Formato de pesos | ONNX (`gladion.onnx`, 86 MB) mas `encoder_spec.json` y `set_priors.json` |

## Arquitectura y entrenamiento

La red es un transformer de 5 capas con `d_model` 512 y 8 cabezas de atencion, FFN de factor 4, y pooling mean/max sobre los slots de movimientos para que la representacion sea invariante al orden en que aparecen. La observacion combina el turno actual, los conjuntos de Pokemon aleatorios de Showdown como priors, el historial del ultimo turno y los efectos de los movimientos. La accion se factoriza en 14 opciones: cambio a uno de 6 slots del equipo, uno de 4 movimientos, o uno de 4 movimientos con terastallizacion. La cabeza de valor discreta tiene 51 bins.

El entrenamiento usa AWBC (variante AWR/CRR): la log-verosimilitud de la accion humana se pondera por `min(exp(A / std(A)), 20)`, con `A` la ventaja GAE (gamma 0,995, lambda 0,95) calculada a partir de la propia cabeza de valor. La primera epoca es BC puro mientras el critico aprende. Las cabezas de oponente (prediccion de la siguiente eleccion del rival, si terastalliza, y sus objetos, habilidades, tipos tera y movimientos) se entrenan con coeficiente 0,5 y no se leen en `forward()`. Se usaron 454k batallas humanas de jugadores con rating 1500+, 24,2M decisiones, 8 epocas con LR coseno desde 3e-4, minibatch 512 y autocast bf16 en una unica RTX 3090, conservando la mejor epoca por NLL de validacion (la 7). Los splits de train, validacion y test son consecutivos en el tiempo, de modo que el test es posterior a todo lo visto en entrenamiento.

## Capacidades

- Jugar partidas completas de `gen9randombattle` (singles) en Pokemon Showdown, seleccionando accion en cada turno.
- Razonamiento implicito sobre el estado del combate: HP, estados, boosts, tipos, tera, efectos volatiles, clima, terreno y condiciones de cada lado.
- Modelado del oponente: los priors de conjuntos permiten inferir movimientos, objetos, habilidades y tipos tera probables del rival.
- Prediccion auxiliar (solo en entrenamiento, no exportada): siguiente eleccion del oponente top-1 57,2%, si terastalliza 96,0%, objetos 86,7%, habilidades 96,3%, tipos tera 64,2%, movimientos recall@4 91,7%.
- Estimacion de valor del estado mediante cabeza de 51 bins, util para busqueda (lookahead de un turno o MCTS sobre las acciones candidatas).
- No soporta tool calling, function calling, agentes genericos ni capacidades multilingues: no es un modelo de lenguaje.
- No procesa vision, audio ni texto libre; la entrada es un tensor estructurado definido por `encoder_spec.json`.

## Casos de uso

- Agente de referencia para investigacion en RL offline: sirve como baseline reproducible en juegos con informacion imperfecta, con datos, codigo y pesos publicos bajo MIT, para comparar variantes de AWBC, BC o busqueda.
- Benchmark de representacion de estado: permite aislar el efecto de priors, historial y efectos de movimientos sobre el rendimiento, ya que v1 y v1.1 comparten observacion y solo cambian entrenamiento y arquitectura de pooling.
- Bot de practica en Showdown: con 7,4 ms por decision en un hilo de CPU, se puede desplegar como oponente en un servidor de pruebas sin GPU, integrado en el protocolo de Showdown.
- Estudio de busqueda sobre politicas aprendidas: el modelo expone acciones candidatas y valor, lo que permite experimentar con lookahead de un turno o MCTS y medir la ganancia (documentada en 55,3% frente a si mismo con busqueda de un turno).
- Ensenanza de RL y transformers: ejemplo compacto (21,4M parametros, 86 MB ONNX) para cursos o talleres donde se quiera recorrer el pipeline completo desde repeticiones hasta agente.
- Analisis de decisiones humanas: la cabeza de valor y las predicciones auxiliares permiten estudiar que tan predecible es el juego humano de alto rating y donde se desvia el modelo.
- Prototipado de encoders para otros juegos por turnos: el diseno de `encoder_spec.json` (vocabularios, hashing de objetos, one-hots ordenados, flags de observacion) es reutilizable como plantilla para dominios con acciones discretas y estado estructurado.

## Benchmarks y rendimiento

Datos publicados en la model card sobre batallas humanas retenidas (1,65M elecciones, 1,27M de jugadores con rating 1700+):

| Metrica | Gladion v1 | Gladion v1.1 |
|---|---|---|
| Top-1 (1700+) | 60,1% | 61,9% |
| NLL (1700+) | 1,067 | 1,014 |
| Top-1 (todas) | 59,9% | 61,6% |
| AUC de valor | 0,759 | 0,766 |

Enfrentamientos directos contra Gladion v1 (pares de equipos, ambos ordenes, intervalos al 95%):

| Modo | Victorias de v1.1 | Intervalo 95% |
|---|---|---|
| Greedy, 4.000 partidas sobre 2.000 pares | 59,0% | 57,6-60,4% |
| Ambos con lookahead de un turno, 596 partidas | 54,9% | 51,2-58,6% |

En la escalera de `gen9randombattle` con busqueda de un turno: pico alrededor de 2200 Elo (puesto 130), medicion de Elo 2146, GXE 80,6%, Glicko 1769 ± 25. Con MCTS sobre las acciones candidatas supero a si mismo con lookahead de un turno en 55,3% (51,5-59,2%) sobre 600 partidas emparejadas.

## Requisitos de hardware

- Inferencia en CPU: el export ONNX funciona en un solo hilo con unos 7,4 ms por decision; no requiere GPU.
- VRAM estimada: no disponible de forma oficial; el fichero ONNX pesa 86 MB, por lo que cabe holgadamente en cualquier GPU consumer (incluso integradas) si se ejecuta con ONNX Runtime.
- GPU recomendadas: no hay requisito especifico; para entrenamiento el autor uso una unica RTX 3090.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion con el servidor de Showdown mediante el encoder en Python del repositorio; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: ~7,4 ms por decision en un hilo de CPU; el throughput agregado depende del numero de partidas concurrentes y del coste del encoder en Python, no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gladion v1.1 | 21,4M | gen9randombattle | no aplica (estado por turno) | MIT | ONNX en Hugging Face |
| Gladion v1 | 21,4M | gen9randombattle | no aplica | MIT | ONNX en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros agentes publicos comparables en la documentacion proporcionada; la unica comparacion directa documentada es contra Gladion v1.

## Limitaciones y advertencias

- Ambito restringido: solo juega `gen9randombattle` en singles; no generaliza a otros formatos, generaciones ni a tareas fuera del juego.
- No es un modelo de lenguaje: no admite prompts en texto, tool calling ni conversacion; cualquier uso requiere implementar el encoder segun `encoder_spec.json`.
- Riesgo de sobreajuste temporal: los splits son consecutivos en el tiempo, de modo que el rendimiento en la escalera actual puede diferir del reportado si cambian los conjuntos aleatorios o el meta.
- Dependencia de la version de Showdown: las repeticiones se re-simulan sobre la version en que se jugaron; cambios en el simulador pueden invalidar la observacion.
- Las cabezas de oponente no estan en el export: las metricas de prediccion del rival no son utilizables en inferencia con este fichero.
- Sin datos publicados sobre sesgos, alucinacion (no aplica en el sentido habitual) ni comportamiento fuera de distribucion; no hay evaluacion de robustez frente a jugadores muy alejados del rating 1500+.
- Licencia MIT permite uso comercial, pero el uso del nombre y de los datos de Showdown puede estar sujeto a las condiciones del servicio de Pokemon Showdown y a los derechos de Pokemon.
- No hay resultados de benchmarks estandar de IA (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.
- El rendimiento en la escalera depende fuertemente del modo de busqueda: las cifras de Elo 2146 y pico 2200 corresponden a lookahead de un turno, no a inferencia greedy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Panure/gladion-v1.1-22m
- Version anterior: https://huggingface.co/Panure/gladion-v1-22m
- Codigo de entrenamiento y encoder en Python: https://github.com/SlimSeb/Elsa-Mina/tree/main/tools/gladion
- Documentacion del modelo: https://github.com/SlimSeb/Elsa-Mina/blob/main/tools/gladion/docs/model.md
- Documentacion de datos: https://github.com/SlimSeb/Elsa-Mina/blob/main/tools/gladion/docs/data.md
- Pokemon Showdown: https://pokemonshowdown.com
- Paper referenciado (arXiv:2504.04395): no disponible el enlace directo en la informacion proporcionada
