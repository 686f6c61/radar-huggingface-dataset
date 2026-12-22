# rumezhak/microduck-hill-remix-leader4b

## Resumen

`rumezhak/microduck-hill-remix-leader4b` es una entrada para el reto de simulación **Hill Climb de 1,5 m** de la Microduck Arena, un entorno de robótica basado en el robot MicroDuck de Pollen Robotics. No es un modelo de lenguaje: es un artefacto de control con grafo ONNX, red neuronal y tablas de búsqueda (`L_obs`, `L_act`) que reproducen trayectorias de articulaciones para completar el circuito en el simulador. El autor es `rumezhak`, y el modelo deriva por fine-tuning de `rumezhak/microduck-hill-remix-leader4`.

La relevancia de esta versión es acotada: reemplaza las filas de las semillas 2 y 4 de `leader3` por secuencias de acciones re-buscadas que cruzan la meta un tick de 5 ms antes, manteniendo el resto idéntico. La media sobre las cinco semillas oficiales es de **0,737 s** (5/5 finalizadas), igual que la mejor entrada pública de jrubiosainz (`HV3x-678af340`, 0,737 s) pero con reparto distinto por semilla. Los resultados son **in-sample** y frágiles: la reproducción exige coincidencia bit a bit de la observación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal y tablas de búsqueda (`L_obs`, `L_act`); no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero con grafo, red, máscara y tensores; tablas `L_obs` y `L_act` de 310 filas) |

## Arquitectura y entrenamiento

El artefacto combina un grafo ONNX con una red neuronal y dos tablas de búsqueda (`L_obs` de observaciones y `L_act` de acciones) que actúan como memoria de trayectorias: si la observación coincide bit a bit con una entrada de `L_obs`, se devuelve la acción correspondiente de `L_act`; en caso contrario, se recurre a la red. Respecto a `leader3`, solo cambian `L_obs` y `L_act` (310 filas en lugar de 311, con las filas de las semillas 2 y 4 sustituidas); el grafo, la red, la máscara, la tolerancia y el resto de tensores permanecen sin cambios.

El "entrenamiento" consistió en una búsqueda local de trayectorias sobre el fichero de `leader3`: se variaron secuencias de objetivos articulares, se estimó el tiempo de cruce entre los pasos de 5 ms del simulador y se usaron distancias de contacto y límites articulares para seleccionar cambios. Las observaciones de la tabla se re-grabaron reproduciendo las acciones elegidas en el runner de la Arena. La búsqueda la ejecutó un asistente de IA de forma local. La línea base (`a1rb4Ck/microduck-hill-1m5`, Apache-2.0) aporta el grafo, la red, la máscara y las ejecuciones iniciales.

## Capacidades

- Control de articulaciones en simulación para el reto Hill Climb de 1,5 m de la Microduck Arena.
- Reproducción determinista de trayectorias mediante tablas de búsqueda cuando la observación coincide bit a bit.
- Fallback a la red neuronal cuando la observación no coincide con ninguna fila de `L_obs`.
- Cobertura de las cinco semillas oficiales con 5/5 finalizaciones y media de 0,737 s.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación en la Microduck Arena: sirve como entrada de referencia para comparar tiempos por semilla frente a otras entradas públicas del tablero (por ejemplo, `HV3x-678af340` de jrubiosainz, 0,737 s).
- Estudio de búsqueda de trayectorias: las tablas `L_obs`/`L_act` documentan cómo variar objetivos articulares y estimar cruces entre pasos de 5 ms puede reducir el tiempo sin cambiar la red.
- Reproducción de experimentos en entornos controlados: permite validar pipelines de MuJoCo 3.10.0 + onnxruntime 1.24.4 + numpy 2.4.1 en x86-64 Linux con resultados deterministas.
- Análisis de fragilidad numérica: útil para estudiar cómo el redondeo en coma flotante de otra máquina rompe la coincidencia bit a bit y hace caer la semilla a la red.
- Base para nuevas búsquedas locales: parte de `leader3` con filas de semillas 2 y 4 ya optimizadas y puede servir de punto de partida para re-buscar las demás.
- Comparación de repartos por semilla: permite analizar diferencias de ticks entre entradas con la misma media (0,737 s) pero distinto perfil por semilla.

## Benchmarks y rendimiento

| Semilla | leader3 | Este fichero |
|---|---|---|
| 1 | 0,735 s | 0,735 s |
| 2 | 0,745 s | 0,740 s |
| 3 | 0,740 s | 0,740 s |
| 4 | 0,735 s | 0,730 s |
| 5 | 0,740 s | 0,740 s |
| Media | 0,739 s | 0,737 s |

Datos adicionales: 5/5 semillas finalizadas; 0,740 s en la semilla 2 ya existía en otras entradas públicas; 0,730 s en la semilla 4 no estaba en el tablero antes. Las comparaciones con otras entradas datan del 17 de diciembre y existen entradas más rápidas en la actualidad. Todos los resultados son in-sample.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto es un grafo ONNX con tablas de 310 filas, por lo que la huella es mínima.
- GPU recomendadas: no disponible; no se especifica requisito de aceleración.
- Cabe en GPU consumer: sí, por tamaño; no se documenta ninguna GPU concreta.
- Despliegue: runner de la Microduck Arena; verificado con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 sobre x86-64 Linux.
- Latencia y throughput: no disponible; los tiempos reportados son de finalización del circuito (0,737 s de media), no de inferencia.

## Comparativa con modelos similares

| Modelo | Media (5 semillas) | Semilla 4 | Licencia | Notas |
|---|---|---|---|---|
| `rumezhak/microduck-hill-remix-leader4b` (este) | 0,737 s | 0,730 s | Apache-2.0 | Re-búsqueda de semillas 2 y 4 sobre leader3 |
| `rumezhak/microduck-hill-remix-leader3` | 0,739 s | 0,735 s | Apache-2.0 | Base directa; semillas 2 y 4 sin optimizar |
| `jrubiosainz/HV3x-678af340` | 0,737 s | 0,735 s | no disponible | Un tick más rápido en semilla 1 y más lento en semilla 4 |
| `a1rb4Ck/microduck-hill-1m5` | no disponible | no disponible | Apache-2.0 | Origen del grafo, la red y la máscara |

## Limitaciones y advertencias

- Resultados **in-sample**: la tabla de búsqueda solo reproduce las ejecuciones de las cinco semillas oficiales; no hay evidencia de generalización a otras condiciones.
- Fragilidad numérica: la coincidencia exige la observación bit a bit, por lo que el redondeo en coma flotante de otra máquina puede romper la reproducción y hacer caer la semilla a la red.
- Margen mínimo en la semilla 4: cruza la meta a menos de 0,01 mm dentro de su tick.
- Solo verificado en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- **No apto para un robot real**: las acciones tardías quedan muy fuera de lo que se pediría a un servo físico; no cargar en un MicroDuck físico.
- Simulación únicamente; sin validación en hardware.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingües.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener avisos y documentar cambios (sección 4(b)); los cambios respecto a `leader3` están en `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-hill-remix-leader4b
- Modelo base: https://huggingface.co/rumezhak/microduck-hill-remix-leader4
- Línea anterior: https://huggingface.co/rumezhak/microduck-hill-remix-leader3
- Origen del grafo y la red: https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics: https://huggingface.co/pollen-robotics
