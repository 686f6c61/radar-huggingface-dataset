# rumezhak/microduck-sprint-composite-v2

## Resumen

`rumezhak/microduck-sprint-composite-v2` es una entrada de la competición Microduck Arena, un espacio de evaluación de políticas de control para el robot bípedo MicroDuck de Pollen Robotics. El artefacto combina una red neuronal con tablas de búsqueda (lookup tables) que reemplazan la acción de la red por secuencias grabadas cuando la observación coincide bit a bit, un mecanismo habitual en las entradas de esta arena. Se distribuye en formato ONNX y se ejecuta exclusivamente en el simulador MuJoCo de la arena, no en hardware físico.

El modelo es un fine-tune de `rumezhak/microduck-sprint-composite-v1` en el que solo cambian las tablas `L_obs` y `L_act` (331 filas, 127 valores de acción modificados, todos correspondientes a la semilla 2) y una entrada de metadatos `modification_notice`. El resultado es una mejora de 5 ms (un tick) en la semilla 2, pasando de 0,815 s a 0,810 s, lo que reduce la media de las cinco semillas oficiales de 0,818 s a 0,817 s.

Su relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un artefacto de competición con sobreajuste explícito a cinco semillas concretas. El propio autor advierte de que no es el archivo público más rápido (el líder de la tabla está varios milisegundos por delante) y de que el rendimiento es frágil frente a diferencias de redondeo en punto flotante entre máquinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (no especificada en detalle) combinada con tablas de búsqueda `L_obs` y `L_act` de 331 filas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada basada en observaciones del simulador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | rumezhak/microduck-sprint-composite-v1 (finetune) |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Entorno de ejecucion verificado | x86-64 Linux, MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 |

## Arquitectura y entrenamiento

El artefacto mantiene intactos el grafo de operadores, la red neuronal y todos los tensores de `v1`. La única modificación respecto a la versión anterior son las tablas de búsqueda `L_obs` (observaciones) y `L_act` (acciones), de 331 filas cada una, junto con la entrada de metadatos `modification_notice` exigida por la sección 4(b) de la licencia Apache-2.0. De esas 331 filas, 127 valores de acción se cambiaron, todos ellos pertenecientes a la semilla 2, y las filas de observación se regrabaron reproduciendo esas nuevas acciones.

La nueva secuencia de la semilla 2 se obtuvo mediante una búsqueda local de trayectorias (perturbaciones y optimización numérica restringida sobre las acciones grabadas) ejecutada sobre el propio archivo de `v1`. El autor indica que una herramienta de asistencia por IA realizó esa búsqueda y colaboró en la redacción de la model card. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el artefacto no se entrena con datos textuales sino que se ajusta sobre trayectorias de simulación.

## Capacidades

- Control de locomoción en simulación para la prueba de 2 m Sprint de la Microduck Arena.
- Ejecución de políticas en formato ONNX mediante `onnxruntime` y el runner de la arena.
- Mecanismo de búsqueda por coincidencia exacta de observación: si la observación coincide bit a bit con una fila de `L_obs`, se sustituye la acción de la red por el valor de `L_act`.
- Rendimiento declarado: 0,817 s de media en las cinco semillas oficiales, con 5/5 terminaciones.
- Desglose por semilla: 0,815 s (semilla 1), 0,810 s (semilla 2), 0,825 s (semilla 3), 0,820 s (semilla 4) y 0,815 s (semilla 5).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, por no ser un modelo de lenguaje.
- No incluye modo de razonamiento, visión ni audio.

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: el archivo se carga en el runner de la arena para medir el tiempo de la prueba de 2 m Sprint en las cinco semillas oficiales, con el objetivo de comparar variantes de política y trayectorias.
- Investigación sobre búsqueda local de trayectorias en robótica simulada: sirve como caso de estudio de cómo una optimización numérica restringida sobre acciones grabadas puede recortar un tick (5 ms) en una semilla concreta sin modificar la red.
- Estudio de sobreajuste en competiciones de simulación: el artefacto documenta de forma explícita su carácter in-sample (solo reproduce las cinco semillas oficiales), lo que lo convierte en un ejemplo útil para analizar la brecha entre rendimiento en competición y generalización.
- Análisis de fragilidad numérica en pipelines ONNX: permite estudiar cómo diferencias de redondeo en punto flotante entre máquinas rompen la coincidencia bit a bit de `L_obs` y devuelven el control a la red neuronal.
- Reproducción de experimentos con versiones fijadas: al documentarse las versiones exactas del entorno (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1, x86-64 Linux), el archivo es adecuado para reproducir resultados en un entorno controlado.
- Base para derivar variantes con nuevas búsquedas de cola: el propio autor ha generado versiones sucesivas (leader6 y anteriores) aplicando búsquedas sobre las semillas 1, 2, 3 y 5, por lo que el archivo sirve como punto de partida para experimentos similares.
- Referencia de cumplimiento de la licencia Apache-2.0: el archivo incluye `NOTICE` y `modification_notice`, lo que lo hace útil como ejemplo de trazabilidad de modificaciones en artefactos derivados.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son los tiempos de la prueba de 2 m Sprint en las cinco semillas oficiales, comparados con la versión base `v1`:

| Semilla | v1 (s) | Este archivo (s) |
|---|---|---|
| 1 | 0,815 | 0,815 |
| 2 | 0,815 | 0,810 |
| 3 | 0,825 | 0,825 |
| 4 | 0,820 | 0,820 |
| 5 | 0,815 | 0,815 |
| Media | 0,818 | 0,817 |

Tasa de finalización: 5/5 semillas. El autor señala que el líder de la tabla pública está varios milisegundos por delante y que otras entradas también puntúan 0,817 s con un reparto distinto por semilla. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio se reporta como 0,0 GB en los metadatos de Hugging Face, lo que sugiere un artefacto muy pequeño, pero no se publica el número de parámetros ni el tamaño exacto del archivo ONNX.
- GPU recomendadas: no disponible. El autor solo documenta la ejecución verificada en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1, sin especificar GPU.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño aparente del artefacto es plausible que se ejecute en CPU, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: `onnxruntime` (versión verificada 1.24.4) y el runner de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Los tiempos de 0,810-0,825 s corresponden a la duración de la carrera simulada, no a la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Rendimiento en 2 m Sprint | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-sprint-composite-v2 (este) | Política + lookup tables, ONNX | 0,817 s de media (5/5) | Apache-2.0 | Hugging Face |
| rumezhak/microduck-sprint-composite-v1 | Política + lookup tables, ONNX | 0,818 s de media (5/5) | Apache-2.0 | Hugging Face |
| jrubiosainz/microduck-game-sprinter-remix14 | Política base de la que parte este linaje | No disponible | Apache-2.0 | Hugging Face |
| HlibPlakhtii/microduck-sprint-quicksilver-v2 | Aporta la secuencia de la semilla 4 | No disponible | Apache-2.0 | Hugging Face |
| nikghodki/microduck-sprint-lookup-v1 | Lookup extendido por remix14 | No disponible | Apache-2.0 | Hugging Face |
| Entrada lider de la tabla publica | No identificada en la informacion | Varios milisegundos mejor que 0,817 s | No disponible | Microduck Arena |

No se dispone de datos de parámetros, contexto ni rendimiento fuera de la prueba de sprint para estos modelos comparables, por lo que la comparación se limita a los tiempos publicados y al linaje de derivación.

## Limitaciones y advertencias

- Rendimiento in-sample: las tablas de búsqueda solo reproducen las carreras de las cinco semillas oficiales; no hay evidencia de generalización a otras semillas o condiciones.
- Fragilidad numérica: la sustitución por búsqueda exige coincidencia bit a bit de la observación, de modo que diferencias de redondeo en punto flotante entre máquinas pueden romper la reproducción y devolver el control a la red neuronal, empeorando el tiempo de esa semilla.
- Verificación limitada a un único entorno: solo se ha comprobado en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- No apto para robot físico: el autor indica explícitamente que las acciones tardías quedan muy fuera de lo que se pediría a un servo real y que no debe cargarse en un MicroDuck físico.
- No es el archivo más rápido: el líder de la tabla pública está varios milisegundos por delante y otras entradas empatan a 0,817 s con otro reparto por semilla.
- Sin datos de sesgos, alucinación o limitaciones de idioma: no aplican por no ser un modelo de lenguaje, pero tampoco se documentan.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar el `NOTICE` y declarar las modificaciones (sección 4(b)), tal como hace el propio archivo con `modification_notice`.
- Procedencia asistida por IA: la búsqueda de trayectorias y la redacción de la model card contaron con asistencia de una herramienta de IA, según declara el autor.
- Sin métricas de inferencia: no se publican latencia, throughput ni requisitos de hardware, lo que dificulta planificar un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sprint-composite-v2
- Modelo base v1: https://huggingface.co/rumezhak/microduck-sprint-composite-v1
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- jrubiosainz/microduck-game-sprinter-remix14: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- HlibPlakhtii/microduck-sprint-quicksilver-v2: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v2
- nikghodki/microduck-sprint-lookup-v1: https://huggingface.co/nikghodki/microduck-sprint-lookup-v1
- Pollen Robotics: https://huggingface.co/pollen-robotics
- a1rb4Ck (autor del layout de lookup, la red y la mascara): https://huggingface.co/a1rb4Ck
- suraj-phanindra (credito citado por a1rb4Ck): https://huggingface.co/suraj-phanindra
