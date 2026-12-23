# rumezhak/microduck-sprint-composite-v4b

## Resumen

`rumezhak/microduck-sprint-composite-v4b` es una entrada para la prueba de 2 m Sprint de la Microduck Arena, un entorno de simulacion de robotica impulsado por Pollen Robotics. El modelo no es un modelo de lenguaje: es un artefacto de control con grafo ONNX y tablas de busqueda (`L_obs`, `L_act`) que reproduce secuencias de acciones articulares para completar el sprint en simulacion. Deriva por fine-tuning de `rumezhak/microduck-sprint-composite-v4` y se publica bajo licencia Apache-2.0.

La relevancia de esta version es marginal: mantiene exactamente el mismo tiempo oficial que v4 (0.813 s de media en las cinco semillas oficiales), pero reubica los cruces de meta una fraccion de milisegundo antes dentro del mismo tick de 5 ms. No supone una mejora en la tabla de clasificacion; es una re-busqueda de trayectorias asistida por IA sobre las secuencias de la semilla 4.

El modelo es estrictamente in-sample y fragil: las tablas de busqueda solo reproducen las carreras de las cinco semillas oficiales y exigen coincidencia bit a bit de la observacion, por lo que diferencias de redondeo en coma flotante de otra maquina pueden romper el replay y devolver el control a la red neuronal. No esta pensado para un robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal y tablas de busqueda de observacion/accion (`L_obs`, `L_act`); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (control de robotica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Biblioteca | `microduck` |
| Tamano del repo | 0.0 GB |
| Modelo base | `rumezhak/microduck-sprint-composite-v4` (finetune) |
| Pipeline | robotics |
| Filas de lookup | 330 (frente a 331 en v1) |
| Entorno verificado | x86-64 Linux, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 |

## Arquitectura y entrenamiento

El artefacto combina un grafo ONNX con una red neuronal y un mecanismo de lookup por tablas. En tiempo de inferencia, el sistema compara la observacion actual con las filas de `L_obs`; si hay coincidencia exacta, se emite la accion correspondiente de `L_act` y se evita la red. El layout del lookup, la red y la mascara provienen del trabajo de a1rb4Ck, y las secuencias base de jrubiosainz (`game-sprinter-remix14`), nikghodki (`sprint-lookup-v1`) y HlibPlakhtii (`quicksilver-v2`).

Respecto a v1, solo cambian las tablas `L_obs` y `L_act` (330 filas en lugar de 331, con las filas de las cinco semillas reemplazadas y las observaciones regrabadas al reproducir las nuevas acciones) y la entrada de metadatos `modification_notice`. Los operadores del grafo, la red y el resto de tensores son identicos a v1. Las nuevas secuencias se obtuvieron mediante una busqueda local de trayectorias (variacion de objetivos articulares, estimacion del tiempo de llegada entre pasos de 5 ms, uso de distancias de contacto y limites articulares) ejecutada sobre el propio archivo de v1, con asistencia de IA.

## Capacidades

- Control de robotica en simulacion para la prueba de 2 m Sprint de la Microduck Arena.
- Reproduccion de secuencias de acciones articulares a resolucion de tick de 5 ms.
- Lookup determinista por coincidencia exacta de observacion, con respaldo en red neuronal si no hay coincidencia.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No dispone de modo de razonamiento ni de capacidad multilingue.
- Resultado medido: 0.813 s de media en las cinco semillas oficiales, con 5/5 finalizadas.

## Casos de uso

- Evaluacion comparativa en la Microduck Arena: sirve para reproducir el tiempo de 0.813 s en las cinco semillas oficiales y comparar el reparto por semilla con otras entradas publicas.
- Investigacion sobre busqueda de trayectorias: el par `L_obs`/`L_act` documenta como una busqueda local sobre objetivos articulares puede adelantar el cruce de meta dentro de un mismo tick de 5 ms.
- Estudio de robustez de replays: permite medir cuanto afecta el redondeo en coma flotante entre maquinas a la coincidencia bit a bit de las observaciones.
- Referencia de linaje en trabajos derivados: al estar bajo Apache-2.0, se puede reutilizar como base para nuevas busquedas o variantes, siempre con la seccion 4(b) de atribucion.
- Analisis de politicas hibridas lookup-red: sirve para estudiar cuando el control cae en la red neuronal tras un fallo de coincidencia.
- Docencia en robotica simulada: ejemplo compacto de pipeline MuJoCo + onnxruntime + numpy para evaluar politicas de control en un entorno estandarizado.

## Benchmarks y rendimiento

| Semilla | v1 | v3 | v4b |
|---|---|---|---|
| 1 | 0.815 s | 0.810 s | 0.810 s |
| 2 | 0.815 s | 0.810 s | 0.810 s |
| 3 | 0.825 s | 0.825 s | 0.820 s |
| 4 | 0.820 s | 0.815 s | 0.815 s |
| 5 | 0.815 s | 0.815 s | 0.810 s |
| Media | 0.818 s | 0.815 s | 0.813 s |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje. La model card indica que el tiempo medio de 0.813 s no supera al mejor publico: la entrada `Microduck Lab 2m` de bp-tsuji ya obtuvo 0.813 s con un reparto distinto por semilla (un tick mas rapida en la semilla 4 y un tick mas lenta en la 5). El dato de 0.810 s en la semilla 5 no estaba en la tabla antes de esta publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el grafo ONNX es de tamano minimo.
- GPU recomendadas: no disponible; la evaluacion publicada se hizo en CPU sobre x86-64 Linux.
- Cabe en cualquier GPU consumer y en CPU: el cuello de botella es la simulacion MuJoCo, no la inferencia.
- Opciones de despliegue: onnxruntime (version verificada 1.24.4) junto con MuJoCo 3.10.0 y numpy 2.4.1, dentro del runner de la Microduck Arena.
- Latencia y throughput estimados: no disponible; la resolucion temporal del entorno es de ticks de 5 ms.

## Comparativa con modelos similares

| Modelo | Resultado 2 m Sprint | Semillas | Licencia | Notas |
|---|---|---|---|---|
| `rumezhak/microduck-sprint-composite-v4b` | 0.813 s de media | 5/5 | Apache-2.0 | Re-busqueda de la semilla 4; mismos tiempos que v4 |
| `rumezhak/microduck-sprint-composite-v4` | 0.813 s de media | 5/5 | Apache-2.0 | Modelo base de esta fina-ajusta |
| `rumezhak/microduck-sprint-composite-v1` | 0.818 s de media | 5/5 | Apache-2.0 | Linaje de partida de las busquedas |
| `bp-tsuji` `Microduck Lab 2m` | 0.813 s de media | 5/5 | no disponible | Reparto distinto: un tick mejor en semilla 4, peor en semilla 5 |

Otras entradas publicas citadas en la model card: Daviw, jrubiosainz (d15), HlibPlakhtii (v5), GinDuck, alinalabaz (tape-v2) y nikghodki. No se dispone de sus tiempos en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados in-sample: las tablas de lookup solo reproducen las carreras de las cinco semillas oficiales; no generalizan a semillas nuevas.
- Fragilidad numerica: la coincidencia exige la observacion bit a bit, por lo que el redondeo en coma flotante de otra maquina puede romper el replay y devolver el control a la red neuronal.
- Margen minimo: los nuevos cruces se producen a menos de 0.1 mm dentro de su tick, lo que deja muy poco margen frente a perturbaciones.
- No apta para robot fisico: las acciones tardias quedan muy fuera de lo que se pediria a un servo real; no debe cargarse en un MicroDuck fisico.
- Solo simulacion: evaluada unicamente en el simulador de la Arena.
- Verificacion limitada: comprobada solo en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Sin mejora de clasificacion: el tiempo medio no supera al mejor publico y las comparativas de la model card con otras entradas datan del 17 de diciembre; existen entradas mas rapidas.
- Licencia Apache-2.0 con obligacion de atribucion (seccion 4(b)); las modificaciones deben documentarse en `NOTICE`.
- No es un modelo de lenguaje: no aplican sesgos linguisticos, alucinacion ni soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-composite-v4b
- Modelo base: https://huggingface.co/rumezhak/microduck-sprint-composite-v4
- Version v1: https://huggingface.co/rumezhak/microduck-sprint-composite-v1
- Version v3: https://huggingface.co/rumezhak/microduck-sprint-composite-v3
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics: https://huggingface.co/pollen-robotics
- jrubiosainz, `game-sprinter-remix14`: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- HlibPlakhtii, `quicksilver-v2`: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v2
- nikghodki, `sprint-lookup-v1`: https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- a1rb4Ck: https://huggingface.co/a1rb4Ck
- suraj-phanindra: https://huggingface.co/suraj-phanindra
