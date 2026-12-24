# rumezhak/microduck-sprint-composite-v5

## Resumen

microduck-sprint-composite-v5 es una entrada de la competicion Microduck Arena para la prueba de 2 m Sprint, publicada por el usuario rumezhak. No es un modelo de lenguaje ni una politica neuronal entrenada de cero: es un artefacto de inferencia en formato ONNX (libreria `microduck`) que combina una red con tablas de busqueda (`L_obs` y `L_act`) para reproducir secuencias de acciones concretas en el simulador de la Arena. El problema que resuelve es reducir el tiempo de finalizacion en cinco semillas oficiales, y lo hace pasando de una media de 0,813 s a 0,811 s. Es relevante solo en el contexto acotado de la competicion, porque expone muy bien la fragilidad de las soluciones basadas en replay exacto. Su modelo base es rumezhak/microduck-sprint-composite-v4b, sobre el que se aplica un finetune (en la practica, la sustitucion de filas de las tablas de busqueda para las semillas 3 y 4). El repo es de 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (formato ONNX) con tablas de busqueda auxiliares (`L_obs` y `L_act`, 330 filas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte de control se describe en pasos de 5 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de control robotico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto parte de la arquitectura de a1rb4Ck (disposicion de las tablas de busqueda, red y mascara), heredada a traves de nikghodki/microduck-sprint-lookup-v1 y jrubiosainz/microduck-game-sprinter-remix14. La politica dispone de una red y de dos tablas de busqueda (`L_obs` y `L_act`) de 330 filas; si la observacion coincide bit a bit con una fila de `L_obs`, la ejecucion devuelve la accion correspondiente de `L_act`, y en caso contrario se recurre a la red. Respecto a v4b, el unico cambio es el contenido de las filas 3 y 4 de ambas tablas y la extension del campo de metadatos `modification_notice`; el grafo, la red, la mascara, la tolerancia y el resto de tensores no se han tocado.

La generacion de las nuevas secuencias se hizo integramente en el simulador de la Arena: busqueda por etapas con evolucion de matriz de covarianza en paralelo sobre el error de estado respecto a la carrera mas rapida, en bloques de 6 pasos de control, seguida de rastreadores de minimos cuadrados aleatorizados para las ultimas zancadas. Se hicieron muchas busquedas cortas sobre los objetivos articulares, ordenadas por el tiempo de finalizacion interpolado entre los pasos de 5 ms del simulador. La secuencia de la semilla 4 no es propia: se ha tomado tal cual de bp-tsuji/microduck-lab-sprint-aacc8fc8, cuyos primeros 25 pasos proceden de HlibPlakhtii/microduck-sprint-quicksilver-v5. Las comprobaciones incluyeron replay bit a bit en x86-64, regrabacion de las observaciones de busqueda con el runner de la Arena y puntuacion final con el scorer oficial. El autor indica que el asistente Claude construyo las herramientas y ejecuto las busquedas.

## Capacidades

- Control de marcha en simulacion para el sprint de 2 m del Microduck en la Microduck Arena.
- Replay determinista de secuencias de accion: dado un patron de observaciones identico bit a bit, devuelve la accion memorizada en `L_act`.
- Fallback a red neuronal cuando la observacion no coincide exactamente con ninguna fila de `L_obs`.
- Recuperacion de los cinco arranques oficiales de la Arena, con 5 de 5 finalizaciones.
- No dispone de generacion de texto, vision, tool calling, razonamiento multi-paso ni capacidades multilingues: es una politica de control y no un modelo de lenguaje.

## Casos de uso

- Replicar resultados en la Microduck Arena: cargar el ONNX con el runner oficial y el scorer de la Arena sobre x86-64 para verificar los 0,811 s de media en las cinco semillas.
- Analisis de sensibilidad al determinismo numerico: usar el modelo para estudiar como el redondeo en punto flotante de otra maquina rompe el matching bit a bit y devuelve el control a la red, midiendo el impacto en el tiempo de finalizacion.
- Estudio de metaheuristicas de control: las busquedas de evolucion de matriz de covarianza y minimos cuadrados aleatorizados documentadas sirven como plantilla reproducible para optimizar secuencias de control en robots simulados.
- Evaluacion de transferencia entre arranques: el mecanismo de copiar el ritmo de una carrera propia a otra semilla con desplazamientos aleatorios de servo es un caso de estudio de transferencia de politicas en simulacion.
- Punto de partida para futuras entradas en la Arena: sirve como base estable (las semillas 1, 2 y 5 ya en 0,810 s) sobre la que buscar mejoras en semillas 3 y 4.
- Auditoria de linaje de datos: la ficha y el fichero NOTICE permiten reconstruir la procedencia de cada fila de las tablas de busqueda con credito individual, util para estudiar atribuciones en competiciones abiertas.
- No es adecuado para control de un Microduck fisico ni para inferencia sobre otros robots o tareas.

## Benchmarks y rendimiento

| seed | sprint-composite-v4b (s) | esta version (s) | ticks de 5 ms ganados |
|---|---|---|---|
| 1 | 0.810 | 0.810 | 0 |
| 2 | 0.810 | 0.810 | 0 |
| 3 | 0.820 | 0.815 | 1 |
| 4 | 0.815 | 0.810 | 1 |
| 5 | 0.810 | 0.810 | 0 |
| media | 0.813 | 0.811 | 0.002 |

Segun la model card, la media de 0,811 s iguala, no supera, la mejor publica (jrubiosainz ya tiene 0,811 s). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 0,0 GB y el autor describe ejecuciones en CPU x86-64 con onnxruntime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1; por el tamanio declarado del repo, la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el flujo documentado es solo CPU x86-64 Linux.
- Cabe en GPU de consumo: previsiblemente si por tamanio, pero no hay datos de ejecucion en GPU.
- Despliegue: ONNX Runtime (version verificada 1.24.4) y el runner de la Microduck Arena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma aislada; el unico dato temporal es el de la tarea, 0,811 s de media para el sprint de 2 m, con pasos de simulacion de 5 ms.
- Dependencias verificadas: Linux x86-64, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1.

## Comparativa con modelos similares

| Modelo | Tipo | Media sprint (s) | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-sprint-composite-v5 | ONNX + tablas de busqueda | 0.811 | 330 filas en `L_obs`/`L_act` | Apache-2.0 | HF, 0 descargas |
| rumezhak/microduck-sprint-composite-v4b | ONNX + tablas de busqueda | 0.813 | 330 filas | Apache-2.0 | HF (modelo base) |
| bp-tsuji/microduck-lab-sprint-aacc8fc8 | Lookup/replay de sprint | no disponible en los datos | no disponible | Apache-2.0 | HF (origen de la secuencia de la semilla 4) |
| jrubiosainz/microduck-game-sprinter-remix14 | Lookup/replay de sprint | 0.811 (mejor publica citada) | no disponible | Apache-2.0 | HF (base de la disposicion y las secuencias) |

Otros pesos comparables no disponibles en la informacion recogida.

## Limitaciones y advertencias

- Resultados in-sample: las tablas solo reejecutan los cinco arranques oficiales, y el emparejamiento exige coincidencia bit a bit de la observacion; una diferencia de redondeo en punto flotante en otra maquina invalida el replay y devuelve esa semilla a la red.
- Verificado solo en Linux x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; no hay garantias en otras plataformas ni versiones.
- No apto para un robot real: el autor advierte explicitamente que las acciones tardias exceden lo que un servo fisico admitiria razonablemente. No cargar en un MicroDuck fisico.
- No mejora la mejor marca publica: iguala 0,811 s de media, con una ganancia derivada de copiar el ritmo de carreras propias entre arranques y no de una politica generalizada.
- La secuencia de la semilla 4 es trabajo de terceros (bp-tsuji y, en sus primeros 25 pasos, HlibPlakhtii), reutilizado bajo Apache-2.0.
- Sin datos de sesgo, idioma o alucinacion porque no aplica: no es un modelo de lenguaje.
- Licencia Apache-2.0, con obligacion de mantener el NOTICE y la seccion 4(b) de aviso de cambios; el campo `modification_notice` documenta las modificaciones respecto a v4b.
- Riesgo de sobreajuste severo al banco de pruebas: rendimiento valido unicamente en el simulador y los arranques de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-composite-v5
- Modelo base: https://huggingface.co/rumezhak/microduck-sprint-composite-v4b
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Origen de la secuencia de la seed 4: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Primeros 25 pasos de la secuencia anterior: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Secuencia de v1 y base de la seed 4 de v4: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v2
- Base de la disposicion y las secuencias: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- Lookup que remix14 extiende: https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- Perfil del autor de la disposicion de lookup, red y mascara: https://huggingface.co/a1rb4Ck
