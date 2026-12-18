# s1ghhh/embodisense-demos-v1-pi05

## Resumen

`embodisense-demos-v1-pi05` es un repositorio de checkpoints de politica robotica obtenidos mediante ajuste fino completo del modelo base π0.5 (`pi05_base`) de Physical Intelligence, entrenados con el framework openpi (commit `215abfb`). Lo publica el usuario `s1ghhh` y su proposito es servir de material de evaluacion en bucle cerrado para un conjunto de tareas de manipulacion (el dataset de entrenamiento, `embodisense-demos-v1`, es privado).

El repositorio contiene checkpoints para tareas individuales (10 tareas de batch1, 6001 pasos cada una), mezclas de 3-4 tareas (G1, G2, G3), un modelo multi-tarea con las 10 tareas de batch1 (4 epocas, 32617 pasos) y un modelo multi-tarea con las 28 tareas de v1.0 (30001 pasos). El objetivo experimental es medir como escala el rendimiento por tarea al aumentar el numero de tareas mezcladas en el entrenamiento.

Es relevante para investigadores en robotica y aprendizaje por imitacion porque publica, junto con los pesos, las estadisticas de normalizacion por run, los scripts de registro de configuraciones (`openpi_bench.py`, `serve_es.py`) y el protocolo de evaluacion detallado (50 episodios por checkpoint y tarea, seeds 600-649, replan cada 5 pasos). El repositorio ocupa aproximadamente 1020,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (politica π0.5 de Physical Intelligence; segun la model card, vision-lenguaje-accion con imagenes como tokens, sin especificar si es transformer o hybrid) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en el formato nativo de openpi, con `params/` y `assets/`) |
| Idiomas soportados | no disponible (las instrucciones se pasan como texto en `prompt`; el conjunto de idiomas de entrenamiento no se especifica) |
| Licencia | other |
| Formato de pesos | formato de checkpoint openpi: directorio `params/` (pesos de inferencia, EMA) y `assets/<nombre_datos>/norm_stats.json` |

## Arquitectura y entrenamiento

Todos los checkpoints parten de `pi05_base` y se ajustan en modo full fine-tuning con learning rate 5e-5, warmup de 1000 pasos y tasa constante despues, EMA de 0.999, horizonte de accion de 10 pasos y estadisticas de normalizacion (estado y acciones) calculadas con los datos de entrenamiento de cada run. La entrada son dos imagenes RGB de 224x224 (`image` mapeada a `base_0_rgb` y `wrist_image` a `left_wrist_0_rgb`, con el tercer punto de vista vacio), un vector de estado float32 de dimension 8 (7 angulos de articulacion del brazo en radianes mas 1 articulacion de dedo entre 0 y 0,04 m) y una instruccion textual. La salida son 10 filas de 16 valores float32: dos objetivos de control a 20 Hz por fila, cada uno con 7 objetivos absolutos de articulacion y una orden de pinza entre -1 y 1. La transformacion interna de acciones incrementales (`BenchDeltaActions`, `steps=2`) se revierte en el servidor para devolver valores absolutos.

Las configuraciones de entrenamiento varian en tamano de lote y muestreo: los runs de tarea unica usan batch 32 y 6001 pasos con muestreo por fotograma; las mezclas G1/G2/G3 usan batch 32 y 6000 pasos por tarea con igual peso por demostracion; `multi/batch1` usa batch 32 y 32617 pasos (4 epocas) con proporciones naturales por fotograma; `multi/v1.0` usa batch 256 y 30001 pasos con igual peso por demostracion. Segun la model card, el numero de muestras vistas por tarea no es uniforme entre niveles: aproximadamente 192 000 muestras por tarea en tarea unica y mezclas, menos en tareas cortas de `multi/batch1`, y entre unas 157 000 y 320 000 en `multi/v1.0` segun el numero de demostraciones (48 o 98).

## Capacidades

- Control de robot manipulador de un brazo con 7 articulaciones y pinza, a partir de dos vistas de camara y una instruccion textual.
- Generacion de secuencias de acciones multi-paso: 10 pasos futuros a 10 Hz, con dos objetivos de control a 20 Hz por paso.
- Ejecucion de tareas de manipulacion individuales (10 tareas de batch1 y 28 tareas de v1.0, cuyos nombres y descripciones no se detallan).
- Modelos multi-tarea entrenados con 3-4, 10 y 28 tareas en un mismo checkpoint, pensados para evaluar interferencia entre tareas.
- Servidor de politica por websocket compatible con `serve_policy` de openpi, con registro de configuraciones propio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision generalista, audio ni modo de pensamiento.

## Casos de uso

- Evaluacion comparativa de interferencia entre tareas: los checkpoints de tarea unica, mezcla de 3-4 tareas, 10 tareas y 28 tareas permiten medir en el mismo protocolo (50 episodios por tarea, seeds 600-649) cuanto cae la tasa de exito de una tarea al anadir tareas al entrenamiento.
- Reproduccion de experimentos de aprendizaje por imitacion: el repositorio incluye `code/openpi_bench.py` y `code/serve_es.py`, que registran las configuraciones y levantan el servidor de politica con el commit exacto de openpi (`215abfb`), lo que facilita replicar el montaje en un cluster propio.
- Integracion en un bucle de simulacion: el servidor websocket acepta observaciones a 10 Hz y devuelve acciones absolutas ya desnormalizadas, de modo que un cliente de simulacion puede conectarse sin reimplementar la transformacion de acciones.
- Punto de partida para ajuste fino en tareas propias: los checkpoints `single/<tarea>/6000` y `mix/G*/18000` sirven como inicializacion para nuevas tareas de manipulacion con el mismo formato de observacion (dos camaras de 224x224 y estado de 8 dimensiones).
- Analisis de escalado de datos por tarea: la tabla de correspondencia entre niveles de mezcla permite estudiar la relacion entre numero de muestras vistas por tarea (aproximadamente 192 000 en tarea unica frente a 157 000-320 000 en `multi/v1.0`) y la perdida de validacion registrada.
- Validacion de infraestructura de despliegue: util para comprobar el pipeline completo (descarga con `hf download`, carga de `params/` y `assets/`, arranque de `serve_policy` y consumo por websocket) antes de pasar a un modelo en produccion.

## Benchmarks y rendimiento

La model card no publica tasas de exito ni resultados de benchmarks. Solo incluye la ultima perdida de validacion por run:

| Run | Config | Ultima val loss | Pasos |
|---|---|---|---|
| `single/D-C/6000` | `pi05_es_b1_single_D-C` | 0,0045 | 6001 |
| `single/NA5/6000` | `pi05_es_b1_single_NA5` | 0,0054 | 6001 |
| `single/DMSushiPlace/6000` | `pi05_es_b1_single_DMSushiPlace` | 0,0045 | 6001 |
| `single/H-B/6000` | `pi05_es_b1_single_H-B` | 0,0044 | 6001 |
| `single/SR27/6000` | `pi05_es_b1_single_SR27` | 0,0078 | 6001 |
| `single/V-C/6000` | `pi05_es_b1_single_V-C` | 0,0195 | 6001 |
| `single/W6-9/6000` | `pi05_es_b1_single_W6-9` | 0,0098 | 6001 |
| `single/P-C/6000` | `pi05_es_b1_single_P-C` | 0,0141 | 6001 |
| `single/SR16/6000` | `pi05_es_b1_single_SR16` | 0,0075 | 6001 |
| `single/Y2/6000` | `pi05_es_b1_single_Y2` | 0,0042 | 6001 |
| `mix/G1/18000` | `pi05_es_b1_mix_G1` | 0,0058 | 18001 |
| `mix/G2/18000` | `pi05_es_b1_mix_G2` | 0,0040 | 18001 |
| `mix/G3/24000` | `pi05_es_b1_mix_G3` | 0,0097 | 24001 |
| `multi/batch1/32616` | `pi05_es_b1_multi` | 0,0075 | 32617 |
| `multi/v1.0/30000` | `pi05_es_v1_all` | 0,0068 | 30001 |

El protocolo de evaluacion previsto (no resultados) contempla 50 episodios por checkpoint y tarea con seeds 600-649, `--replan 5`, renderizado en `cuda:0` y grabacion de video en los seeds 600 y 601, con media e intervalo de confianza del 95 %. La model card indica que, en el momento de la ultima actualizacion, los checkpoints estaban subidos pero no se habia ejecutado una partida completa con cliente de simulacion.

## Requisitos de hardware

- No se publican requisitos de VRAM ni tiempos de inferencia en la informacion disponible.
- El repositorio completo ocupa 1020,2 GB, pero cada checkpoint se descarga de forma selectiva (`hf download ... --include "single/D-C/6000/*"`), por lo que el espacio en disco necesario depende del numero de runs que se quieran evaluar.
- El servidor de politica se lanza con `serve_es.py` sobre openpi (entorno `uv`), con opciones de renderizado en GPU (`--render cuda:0` en la evaluacion), lo que implica que el entorno de ejecucion requiere GPU; no se especifica el modelo concreto.
- No se documentan opciones de despliegue alternativas (llama.cpp, Ollama, TGI, vLLM) ni cuantizacion; el unico camino descrito es openpi con `serve_policy`.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `s1ghhh/embodisense-demos-v1-pi05` | no disponible | no disponible | solo val loss por run (ver tabla) | other | Hugging Face, 0 descargas, 0 likes |
| `pi05_base` (Physical Intelligence) | no disponible | no disponible | no disponible en esta informacion | no disponible | base de este ajuste fino |
| `pi0` (Physical Intelligence) | no disponible | no disponible | no disponible en esta informacion | no disponible | referencia de la familia, no comparada en la model card |

La model card no incluye comparativas con otros modelos; los datos de `pi05_base` y `pi0` no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que los checkpoints se han comprobado solo a nivel de resolucion de configuracion y parametros; no se ha ejecutado una partida completa con un cliente de simulacion, por lo que el rendimiento en bucle cerrado no esta verificado.
- El dataset de entrenamiento (`s1ghhh/embodisense-demos-v1`) es privado, lo que impide reproducir el ajuste fino desde cero.
- La licencia es `other` sin texto de licencia incluido en la model card; antes de cualquier uso comercial hay que consultar los terminos del modelo base π0.5 y del framework openpi.
- Las estadisticas de normalizacion (`norm_stats.json`) son especificas de cada run y se calcularon con sus propios datos; usar las de otro run o reutilizar el checkpoint con datos de distribucion distinta puede degradar el control.
- El formato de observacion es rigido: dos imagenes de 224x224, estado de 8 dimensiones y acciones de 16 dimensiones con horizonte 10; no es directamente aplicable a robots con otra cinematica o numero de camaras.
- La perdida de validacion mas alta corresponde a `single/V-C/6000` (0,0195) y `single/P-C/6000` (0,0141), muy por encima del resto (0,0040-0,0098); conviene tratarlas con cautela.
- No se especifican sesgos, idiomas de entrenamiento de las instrucciones ni tasas de alucinacion; al ser una politica de control, el riesgo principal es la ejecucion de acciones incorrectas, no la generacion de texto.
- Los checkpoints de tareas cortas en `multi/batch1` vieron menos muestras por tarea que los de tarea unica, por lo que las comparaciones entre niveles de mezcla no estan controladas por igualdad de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/s1ghhh/embodisense-demos-v1-pi05
- Framework openpi (commit `215abfb`): https://github.com/Physical-Intelligence/openpi
- Coleccion referenciada en la model card: `s1ghhh/embodisense-demos-v1-q23-6b1653fd865a4c83b7e904e6` (no se proporciona URL directa)
- Dataset de entrenamiento: `s1ghhh/embodisense-demos-v1` (privado, sin URL directa)
