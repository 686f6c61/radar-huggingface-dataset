# rumezhak/microduck-roller-composite-v2

## Resumen

`rumezhak/microduck-roller-composite-v2` es una política de control para robótica publicada en Hugging Face dentro del ecosistema Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un artefacto de inferencia en formato ONNX pensado para ejecutarse en el simulador de la Arena, concretamente en la prueba "2 m Roller Sprint", donde el agente debe recorrer dos metros rodando en el menor tiempo posible.

El modelo es un finetune de `rumezhak/microduck-roller-composite-v1` y su única modificación respecto a este consiste en sustituir las secuencias de acción grabadas para las semillas 1 y 4 por otras que cruzan la meta un tick de 5 ms antes. El resultado declarado por el autor es un tiempo medio de 0,883 s sobre las cinco semillas oficiales (5/5 finalizadas), frente a 0,885 s de v1 y 0,884 s de la entrada de referencia `jrubiosainz/microduck-roller-forja-s4`.

Su relevancia es acotada pero ilustrativa: muestra cómo en competiciones de robótica simulada de bajo nivel el rendimiento puede optimizarse mediante búsqueda local de trayectorias sobre tablas de búsqueda precalculadas, sin reentrenar la red de respaldo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia no está declarada de forma global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de búsqueda de observaciones (`L_obs`) y acciones (`L_act`) más una red de respaldo heredada del modelo base; no es un transformer |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB según Hugging Face) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por tick, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como grafo ONNX |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible como licencia global del repositorio; el autor indica que Apache-2.0 cubre solo el diseño del grafo y el mecanismo de búsqueda de `a1rb4Ck/microduck-roller-2m@b98dc525` más sus propias modificaciones |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

El artefacto no sigue el esquema de un modelo generativo. Según la model card, se compone de un grafo ONNX con dos tablas de búsqueda, `L_obs` y `L_act`, de 347 filas cada una, que mapean observaciones a comandos articulares grabados, más una red de respaldo que se activa fuera de las cinco semillas oficiales. Respecto a v1 solo cambian las filas correspondientes a las semillas 1 y 4 y el metadato `modification_notice`; el grafo, la red de respaldo y el resto de tensores permanecen idénticos.

El procedimiento de construcción descrito es una búsqueda local de trayectorias sobre el propio fichero de v1: se perturban los comandos articulares registrados, se usan estimaciones locales de sensibilidad para preservar las transiciones de contacto con el suelo y se ordenan las candidatas por tiempo de finalización interpolado. Las observaciones de la tabla se regrabaron reproduciendo las acciones elegidas en el runner de la Arena. El autor indica que un asistente de IA ejecutó esa búsqueda y ayudó a redactar la model card. La línea de partida son las trayectorias grabadas de `HlibPlakhtii/microduck-roller-quicksilver-v2`, a su vez finetune de `jrubiosainz/microduck-game-roller-remix12`.

## Capacidades

- Ejecución de una política de control para la prueba 2 m Roller Sprint del simulador Microduck Arena.
- Reproducción determinista de cinco trayectorias grabadas (semillas oficiales 1 a 5) con tiempos de finalización entre 0,880 s y 0,890 s.
- Fallback mediante la red de respaldo del modelo base cuando la observación no coincide con ninguna fila de las tablas.
- Inferencia en ONNX Runtime sobre CPU x86-64 con MuJoCo 3.10.0 como simulador.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es una política de control numérica.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para medir el tiempo de la prueba 2 m Roller Sprint en las cinco semillas oficiales y compararlo con otras políticas publicadas.
- Estudio de optimización de trayectorias: el método de búsqueda local con estimación de sensibilidad descrito en la card es replicable sobre otros ficheros de la misma familia para reducir el tiempo de finalización tick a tick.
- Docencia en robótica simulada: ilustra cómo separar una tabla de búsqueda precalculada de una red de respaldo y cómo el rendimiento en un conjunto fijo de semillas puede no generalizar.
- Reproducción de experimentos: con las versiones fijadas (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 y CPU x86-64) se pueden replicar los tiempos declarados y verificar la afirmación de 0,883 s de media.
- Análisis de robustez y sensibilidad numérica: las diferencias de 0,003 a 0,004 pasos de física (menos de 0,1 mm) dentro del tick permiten estudiar cómo el redondeo en coma flotante de otra CPU puede alterar el resultado.
- Referencia negativa para políticas generalistas: al ser explícitamente in-sample, es útil como caso de estudio de sobreajuste a semillas concretas frente a políticas que generalizan.

## Benchmarks y rendimiento

Los únicos datos publicados son los tiempos de finalización por semilla en la prueba 2 m Roller Sprint, medidos con el scorer de la Arena en x86-64:

| Semilla | roller-composite-v1 | roller-composite-v2 |
|---|---|---|
| 1 | 0,890 s | 0,885 s |
| 2 | 0,880 s | 0,880 s |
| 3 | 0,880 s | 0,880 s |
| 4 | 0,895 s | 0,890 s |
| 5 | 0,880 s | 0,880 s |
| Media | 0,885 s | 0,883 s |

El autor indica además que la semilla 4 en 0,890 s iguala lo que ya conseguía `jrubiosainz/microduck-roller-forja-s4`, y que la mejora nueva en el marcador es la de la semilla 1. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de artefacto.

## Requisitos de hardware

- Inferencia en CPU x86-64; el autor fija como entorno de referencia MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- VRAM estimada: no aplica ni está disponible; el repositorio ocupa 0,0 GB y el grafo es de tamaño reducido.
- GPU recomendadas: no disponible; no se menciona uso de GPU en la model card.
- Cabe en cualquier equipo capaz de ejecutar el simulador de la Arena; no se especifican requisitos mínimos de CPU.
- Opciones de despliegue: el runner de la Microduck Arena con ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput: no disponibles. Los tiempos reportados (0,880 a 0,890 s) son tiempos de finalización de la prueba en simulación, no latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-roller-composite-v2 | Política ONNX con tablas de búsqueda | 0,883 s | No disponible como licencia global; Apache-2.0 solo en partes concretas | Hugging Face, 0 descargas |
| rumezhak/microduck-roller-composite-v1 | Política ONNX, modelo base del anterior | 0,885 s | No disponible | Hugging Face |
| jrubiosainz/microduck-roller-forja-s4 | Política de la misma familia | 0,884 s | No disponible | Hugging Face |
| HlibPlakhtii/microduck-roller-quicksilver-v2 | Política de la que parten las trayectorias originales | No disponible en la información proporcionada | Declara no tener licencia | Hugging Face |

La comparación se limita a la misma prueba y al mismo simulador; no hay datos de parámetros, contexto ni rendimiento fuera de las cinco semillas oficiales para ninguno de los modelos citados.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el fichero se comporta como la red de respaldo de su modelo base; solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: las reproducciones son deterministas en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy; el redondeo de otra CPU podría romper alguna trayectoria.
- Márgenes mínimos: las semillas 1 y 4 cruzan la meta entre 0,003 y 0,004 pasos de física (menos de 0,1 mm) dentro de su tick, por lo que es esperable que la marca se iguale o se supere con facilidad.
- No apto para robot físico: el autor advierte explícitamente que las acciones grabadas quedan muy fuera de lo que se pediría a servos reales y que no debe cargarse en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 cubre solo el diseño del grafo y el mecanismo de búsqueda de `a1rb4Ck/microduck-roller-2m@b98dc525` y las modificaciones propias. Las trayectorias de `HlibPlakhtii/microduck-roller-quicksilver-v2` no se relicencian y el autor no contactó con HlibPlakhtii. El autor se compromete a retirar el repositorio si algún autor lo solicita.
- Sin datos de idiomas ni de sesgos: no aplican ni están disponibles para una política de control numérica.
- Riesgo de alucinación: no aplica; el artefacto no genera texto.
- Uso comercial: no disponible, condicionado a la resolución de la licencia de las partes upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-roller-composite-v2
- Modelo base v1: https://huggingface.co/rumezhak/microduck-roller-composite-v1
- Entrada de referencia forja-s4: https://huggingface.co/jrubiosainz/microduck-roller-forja-s4
- Trayectorias originales quicksilver-roller-v2: https://huggingface.co/HlibPlakhtii/microduck-roller-quicksilver-v2
- Red finetuneada game-roller-remix12: https://huggingface.co/jrubiosainz/microduck-game-roller-remix12
- Grafo de búsqueda de observaciones microduck-roller-2m: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
