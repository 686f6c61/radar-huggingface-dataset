# Thrillcrazyer/BuddhaWM

## Resumen

SunyaWM es un modelo mundial y de accion relacional (*world-action model*) de extremo a extremo desarrollado por investigadores de la Universidad Nacional de Pusan y la Universidad Nacional de Changwon (Corea del Sur). Aprende directamente de pixeles RGB sin procesar y planifica mediante completado conjunto de trayectorias, en lugar de recurrir a busqueda con CEM o retropropagacion en tiempo de inferencia.

El modelo unifica el modelado del mundo y la planificacion en un unico transformer de flujo rectificado (*rectified flow*) bidireccional. Combina un codificador Siamese ViT-Tiny que proyecta cada fotograma en un latente isotropico de 192 dimensiones (regularizado hacia una normal estandar) con un DiT de 6 capas que desruida conjuntamente estados y acciones enmascaradas.

Su relevancia actual radica en que propone y documenta la llamada "paradoja rango-control": cuestiona la premisa de que la calidad estatica de la representacion determine el rendimiento de control, y ofrece planificacion sin pistas (*zero-hint*), sin busqueda y sin retropropagacion en inferencia, con una tasa media de exito del 90,8 % en siete entornos de control robotico. El repositorio de Hugging Face ocupa 1,1 GB e incluye checkpoints preentrenados para tareas como PushT, TwoRoom, Reacher, OGBench Cube, OGBench Puzzle 3x3 y DexMimicGen DrawerCleanup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flujo rectificado bidireccional (ViT-Tiny Siamese + DiT de 6 capas) |
| Parametros totales | No disponible (el repositorio pesa 1,1 GB con varios checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (rejilla temporal de 2 x T; T = 6 en la mayoria de tareas, T = 11 en DrawerCleanup) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision y accion robotica, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoints `best.pt` por tarea) |

## Arquitectura y entrenamiento

SunyaWM se articula en tres componentes. Primero, un codificador Siamese ViT-Tiny que transforma cada fotograma RGB en un latente compacto de 192 dimensiones, regularizado con el llamado *Isotropic Gauge* (SIGReg) hacia una distribucion normal estandar N(0, I); las acciones se estandarizan en bloques sobre una rejilla compartida de 2 x T. Segundo, un DiT bidireccional de 6 capas que desruida de forma conjunta estados y acciones enmascaradas mediante flujo rectificado con cuatro modos de enmascarado: *bridging* condicionado por objetivo (30 %), dinamica directa (25 %), dinamica inversa (15 %) y huecos aleatorios (30 %). Tercero, una atencion de fase mutua acoplada (*Mutual Phase-Coupled Attention*) en la que las fases rotatorias acumulan las acciones ejecutadas entre tokens del mundo, acoplando la geometria de la atencion a las transiciones de control.

El entrenamiento se realiza por tarea con presupuestos de entre 20.000 y 40.000 pasos (25.000 en DrawerCleanup; 20.000 en TwoRoom; 40.000 en PushT, Reacher, Cube y Puzzle 3x3). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; se trata de un modelo de control robotico que no emplea alineacion por preferencias humanas. La innovacion destacada es la planificacion sin pistas ni retropropagacion: se fijan el estado inicial W0 y el objetivo W_goal, se muestrean S trayectorias candidatas en una unica resolucion por ODE en lote y se clasifican mediante autoverificacion con el mismo modelo, sin busqueda CEM, sin BPTT en inferencia y sin conocimiento previo del horizonte. Los checkpoints cubren tareas como PushT, TwoRoom, Reacher, OGBench Cube, OGBench Puzzle 3x3 y DexMimicGen DrawerCleanup, ademas de variantes extendidas (Cube-Double/Triple, Puzzle 4x4, AntMaze, Hanoi).

## Capacidades

- Modelado de dinamica del mundo a partir de pixeles RGB sin procesar.
- Planificacion de trayectorias por completado conjunto de flujo estado-accion.
- Planificacion sin pistas (*zero-hint*) y sin retropropagacion en tiempo de inferencia.
- Prediccion de dinamicas directas (estado a accion), inversas (objetivo a accion) y *bridging* condicionado por objetivo en un mismo modelo.
- Autoverificacion de trayectorias candidatas con el mismo modelo.
- Generacion de acciones de control continuo estandarizadas para entornos de manipulacion y navegacion.
- Visualizacion interactiva de despliegues y patrones de atencion (segun el repositorio de GitHub).
- No soporta tool calling, agentes conversacionales, texto ni vision generativa de proposito general.

## Casos de uso

- Planificacion de manipulacion en PushT: fijar el estado inicial y el estado objetivo y resolver la trayectoria conjunta mediante el ODE bidireccional; adecuado por su 95,3 % de exito frente al 88,7 % del siguiente mejor modelo en este entorno.
- Navegacion en TwoRoom: aprovecha el modo de *bridging* condicionado por objetivo para conectar regiones inicial y meta con horizontes de 50 y 150 pasos, donde obtiene 100 % y 98 % de exito respectivamente.
- Control de robot Reacher: el acoplamiento de fase en la atencion alinea las acciones ejecutadas con los tokens del mundo, permitiendo trayectorias precisas con un 99,3 % de exito.
- Resolucion de tareas de composicion en OGBench Cube y Puzzle 3x3: la combinacion de modos de enmascarado (dinamica directa, inversa y *bridging*) permite razonar sobre estados intermedios; alcanza 100 % en Cube y 96 % en Puzzle 3x3.
- Planificacion de tareas largas en DexMimicGen DrawerCleanup: con T = 11 y 25.000 pasos de entrenamiento, aborda secuencias de mayor horizonte (47,3 % de exito en el entorno mas dificil del conjunto).
- Generacion de datos sinteticos y evaluacion de politicas: el modelo puede usarse para simular transiciones estado-accion y verificar politicas candidatas sin entorno real, gracias a su capacidad de autoverificacion.
- Investigacion sobre representaciones latentes: la regularizacion SIGReg y la paradoja rango-control permiten estudiar la relacion entre rango efectivo del latente y calidad de control.

## Benchmarks y rendimiento

Tasas medias de exito *zero-hint* (%) sobre 3 semillas de evaluacion (150 episodios por configuracion), con conjuntos de datos, particiones sin fuga y presupuestos de fotogramas emparejados:

| Benchmark (offset / budget) | LeWM (CEM) | Fu's LeWAM (Plan) | Hegde's LeWAM | DINOv2 UWM | DINOv2 Diffuser | SunyaWM |
|---|---:|---:|---:|---:|---:|---:|
| PushT (25 / 50) | 79,3 | 78,7 | 59,3 | 81,3 | 88,7 | 95,3 |
| TwoRoom (25 / 50) | 84,0 | 100,0 | 94,0 | 98,0 | 100,0 | 100,0 |
| TwoRoom (100 / 150) | 8,0 | 98,7 | 93,3 | 85,3 | 93,3 | 98,0 |
| Cube (25 / 50) | 40,7 | 54,7 | 62,7 | 98,0 | 99,3 | 100,0 |
| Puzzle 3x3 (25 / 50) | 16,0 | 46,0 | 64,7 | 70,7 | 80,7 | 96,0 |
| Reacher (25 / 50) | 76,7 | 24,0 | 97,3 | 64,0 | 83,3 | 99,3 |
| DrawerCleanup (50 / 100) | 6,7 | 35,3 | 14,7 | 41,3 | 50,7 | 47,3 |
| Media en 7 configuraciones | 44,5 | 62,5 | 69,4 | 76,9 | 85,1 | 90,8 |

No se publican metricas de idioma, generacion de texto ni codigo porque el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio de Hugging Face ocupa 1,1 GB con todos los checkpoints, el mayor de ellos con ViT-Tiny y DiT de 6 capas y T = 11.
- GPU recomendadas: no disponibles; el codigo de ejemplo carga en `device="cuda"`.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o mas por el tamano del backbone, aunque no hay datos confirmados.
- Opciones de despliegue: unicamente se documenta el flujo PyTorch (`hf_hub_download` + `load_sunyawm_checkpoint`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la planificacion requiere una resolucion ODE en lote para S trayectorias candidatas.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto / horizonte | Rendimiento (media 7 configs) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| SunyaWM | Flujo rectificado bidireccional, sin retropropagacion | T = 6 a 11 (rejilla 2 x T) | 90,8 % | Apache 2.0 | Hugging Face y GitHub |
| DINOv2 Diffuser | Difusion sobre latentes DINOv2 | no disponible | 85,1 % | no disponible en la info | referenciado en el paper |
| DINOv2 UWM | Modelo mundial DINOv2 | no disponible | 76,9 % | no disponible en la info | referenciado en el paper |
| Hegde's LeWAM | Planificacion sobre modelo mundial | no disponible | 69,4 % | no disponible en la info | referenciado en el paper |
| Fu's LeWAM (Plan) | Planificacion sobre modelo mundial | no disponible | 62,5 % | no disponible en la info | referenciado en el paper |
| LeWM (CEM) | Modelo mundial con busqueda CEM | no disponible | 44,5 % | no disponible en la info | referenciado en el paper |

## Limitaciones y advertencias

- Los checkpoints son especificos por tarea y por entorno (PushT, TwoRoom, Reacher, Cube, Puzzle, DrawerCleanup); no se documenta un modelo generalista de cero disparos para entornos no vistos.
- El rendimiento en DrawerCleanup (47,3 %) es inferior al de DINOv2 Diffuser (50,7 %), lo que indica limites en tareas de horizonte largo.
- Requiere recalcular la solucion del ODE en inferencia; el coste depende de S, el numero de trayectorias candidatas, y no se documenta latencia.
- No dispone de interfaz de texto ni de linguistica; no es apropiado para tareas de lenguaje o agentes conversacionales.
- Riesgo de alucinacion de estados o trayectorias invalidas: la autoverificacion mitiga pero no elimina este riesgo.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige atribucion y no incluye garantias.
- El repositorio tiene 0 descargas y un unico *like* en la fecha de actualizacion, con lo que la validacion externa y la documentacion de produccion son minimas.
- Los datos proceden de un unico conjunto de autores; no hay replicaciones independientes documentadas.
- Los identificadores de benchmark y los modelos comparados provienen del propio paper; conviene revisar las conditions de evaluacion originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thrillcrazyer/BuddhaWM
- Pagina del proyecto: https://thrillcrazyer.github.io/SunyaWM
- Repositorio de codigo: https://github.com/Thrillcrazyer/SunyaWM
- Paper (arXiv:2612.38982): https://arxiv.org/abs/2612.38982
- Perfil del autor: https://thrillcrazyer.github.io
