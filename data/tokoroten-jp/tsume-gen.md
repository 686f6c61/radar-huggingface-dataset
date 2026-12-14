# tokoroten-jp/tsume-gen

## Resumen

tsume-gen es un generador de problemas de mate de shogi (詰将棋, tsume shogi) desarrollado por tokoroten-jp. No es un modelo de lenguaje general: es un transformer bidireccional basado en MaskGIT que genera simultaneamente el tablero de 81 casillas, las piezas en mano del atacante y los tres primeros movimientos de la solucion. Los pesos acompanan al paper "盤面と正解手順を同時に生成する詰将棋の自動作問：MaskGIT と厳密ソルバによる強化学習", presentado en el 68th Programming Symposium de la IPSJ.

La relevancia del modelo es metodologica: combina generacion generativa con un solucionador exacto de shogi que actua como verificador y como fuente de recompensa en un bucle de aprendizaje por refuerzo. El modelo no decide si un diagrama es mate ni si es un problema minimo correcto; esa decision la toma el solver exacto del repositorio de codigo. El modelo propone, el solver valida.

El repositorio incluye trece variantes de pesos, desde modelos pequenos de 7,5 M de parametros hasta la configuracion principal `branch-rl-large` de 85,9 M. El modelo se distribuye en formato safetensors (float32) y licencia CC-BY-4.0. El modelo no se ha entrenado con problemas creados por humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional basado en MaskGIT |
| Parametros totales | 7,5 M (`sft-small`), 25,9 M (`sft-medium`), 85,9 M (`sft-large` y variantes RL) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; la entrada es un estado de tablero con 88 slots y 3 movimientos) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | japones (ja) e ingles (en) en documentacion; la tarea es especifica de shogi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (state dict float32) y config.json por carpeta |

## Arquitectura y entrenamiento

La arquitectura es un transformer bidireccional con sesgo de posicion relativa y MLPs SwiGLU. El espacio de entrada/salida es de 220 IDs: 88 slots de tablero y mano con un vocabulario de diagrama de 47 simbolos, mas los tres primeros movimientos de la solucion codificados en 3 slots por movimiento (origen, destino, promocion). La generacion parte de una entrada completamente enmascarada y rellena las 81 casillas, las piezas en mano del atacante y los tres movimientos de la linea solucion de forma conjunta, en 24 rondas de 4 posiciones cada una.

El entrenamiento consta de dos fases. Primero, un preentrenamiento supervisado de 100.000 pasos sobre el dataset `tokoroten-jp/generated-tsume-shogi`; los pesos `sft-small`, `sft-medium` y `sft-large` corresponden a esta fase. Despues, un aprendizaje por refuerzo de 2.000 pasos que usa el veredicto del solver exacto como recompensa, con un termino de preentrenamiento que actua como regularizador. Las variantes RL se diferencian en como se construyen los grupos de 8 diagramas: muestras independientes (`rl-indep-*`), muestras ramificadas desde un estado parcial compartido (`rl-branchonly-*`) o la mezcla de ambas (`branch-rl-large`, configuracion por defecto). Se publican tambien las EMA (0,99) de cada ejecucion. Cada `config.json` registra el brazo, las rondas de ramificacion, la semilla y los sha256 del checkpoint origen y de los datos de entrenamiento.

## Capacidades

- Generacion conjunta de diagrama de tablero y linea de solucion (primeros tres movimientos) en una sola pasada de 24 rondas.
- Condicionamiento opcional por longitud objetivo de mate: 1, 3, 5, 7, 9 u 11 plies.
- Condicionamiento opcional por clase de veredicto (en el paper, siempre *minimal sound*).
- Condicionamiento opcional por numero de piezas del defensor distintas del rey: 0, 1, 2, 3, 4, 5 o 6 o mas.
- Banderas de tesuji disponibles como condicion, aunque no se usaron en los experimentos del paper.
- Colocacion del rey defensor en las columnas 1-5 (los diagramas espejados representan el mismo problema).
- No dispone de rey atacante en las posiciones generadas.
- No realiza tool calling, razonamiento multi-paso generico ni capacidades multilingues fuera de la tarea.

## Casos de uso

- Generacion de problemas de mate para publicacion: el modelo produce diagramas candidatos y el solver exacto filtra los que son mates reales y problemas minimos correctos, de modo que el flujo completo entrega material validado sin intervencion manual en la verificacion.
- Creacion de contenido para plataformas de entrenamiento de shogi: con `branch-rl-large` se pueden generar lotes de problemas de longitud objetivo fija (por ejemplo, 7 plies) para alimentar aplicaciones de practica de mate.
- Investigacion en generacion condicionada con verificador: el par generador-solver sirve como banco de pruebas reproducible para estudiar recompensas exactas en RL sobre espacios discretos estructurados.
- Aumento de datos para entrenamiento de motores de shogi: los problemas generados y validados pueden usarse como corpus adicional de posiciones de mate.
- Reproduccion de experimentos: las variantes `rl-indep-*` y `rl-branchonly-*` permiten replicar la comparativa de construccion de grupos del paper con semillas y checkpoints registrados.
- Demostracion interactiva en navegador: el modelo `branch-rl-large` y el solver se ejecutan en WebGPU y WebAssembly en el propio dispositivo a traves de tsume.quest, util para divulgacion sin instalacion.
- Analisis de tesuji: aunque las banderas de tesuji no se evaluaron en el paper, el modelo acepta esa condicion, lo que permite explorar problemas con patrones tacticos concretos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la evaluacion del paper con 10.240 intentos sobre longitudes objetivo de 5, 7, 9 y 11 plies, en el paso 2.000 del RL. Se mide la proporcion de intentos que dan mate exactamente en la longitud objetivo y la proporcion que ademas son problemas minimos correctos.

| Carpeta | Mate en longitud exacta | Minimo correcto, longitud exacta |
|---|---:|---:|
| `rl-indep-large-s0` | 23,65 % | 6,20 % |
| `rl-indep-large-s0-ema` | 23,49 % | 6,23 % |
| `rl-indep-large-s1` | 23,56 % | 6,34 % |
| `rl-indep-large-s1-ema` | 23,68 % | 6,32 % |
| `rl-branchonly-large-s0` | 23,73 % | 5,57 % |
| `rl-branchonly-large-s0-ema` | 23,59 % | 5,37 % |
| `rl-branchonly-large-s1` | 23,95 % | 5,40 % |
| `rl-branchonly-large-s1-ema` | 23,58 % | 5,41 % |

Promedio sobre las dos semillas con pesos sin EMA: 6,3 % de problemas minimos correctos con muestras independientes, 5,9 % con la configuracion mixta principal y 5,5 % con muestras solo ramificadas. Segun el paper, los 2.000 pasos de RL elevaron tanto la proporcion de mates en la longitud objetivo como la de problemas minimos correctos a 1,34 veces las de `sft-large` en el mismo entorno. Tras el RL, aproximadamente 9 de cada 10 problemas minimos correctos de 5 plies o mas seguian siendo distintos de cualquier diagrama visto antes, igual que tras el preentrenamiento. No se han publicado en la informacion disponible resultados de benchmarks estandar tipo MMLU o HumanEval, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 85,9 M de parametros en float32 el state dict ocupa del orden de 340 MB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con WebGPU para la demo en navegador; para lotes grandes, una RTX 4090 o una A100 son suficientes dado el tamano del modelo.
- Cabe en GPU consumer: si, incluidas GPU integradas modernas con soporte WebGPU para la demo.
- Opciones de despliegue: el repositorio de codigo con el solver exacto, y la demo web en tsume.quest que ejecuta `branch-rl-large` en WebGPU y el solver en WebAssembly. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de problemas de tsume shogi con verificador exacto.

## Limitaciones y advertencias

- El modelo no verifica sus propias salidas: la validez como mate y como problema minimo correcto depende del solver exacto del repositorio de codigo. Usar las salidas sin el solver produce diagramas no validados.
- El modelo no tiene rey atacante en las posiciones que genera; el rey defensor se coloca en las columnas 1-5.
- La tarea esta restringida al shogi; no es un modelo de lenguaje general y no sirve para generacion de texto, codigo ni razonamiento fuera del dominio.
- El modelo no se entreno con problemas creados por humanos, lo que puede limitar la diversidad estilistica respecto a la produccion humana clasica.
- Las banderas de tesuji estan disponibles como condicion pero no se evaluaron en los experimentos del paper, por lo que su efecto no esta caracterizado.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; conviene revisar los terminos exactos antes de integrarlo en productos.
- Las variantes `rl-indep-*` y `rl-branchonly-*` se publican para reproducir la comparativa, no como generadores superiores; la configuracion por defecto es `branch-rl-large`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de incidencias reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokoroten-jp/tsume-gen
- Demo en navegador: https://tsume.quest/generate
- Dataset de entrenamiento: https://huggingface.co/datasets/tokoroten-jp/generated-tsume-shogi
- Paper: "盤面と正解手順を同時に生成する詰将棋の自動作問：MaskGIT と厳密ソルバによる強化学習", 68th Programming Symposium, IPSJ (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
