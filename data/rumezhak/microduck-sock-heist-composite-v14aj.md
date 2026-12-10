# rumezhak/microduck-sock-heist-composite-v14aj

## Resumen

`microduck-sock-heist-composite-v14aj` es una política de control para robótica simulada, publicada por el usuario rumezhak en Hugging Face, orientada a la tarea "Sock Heist" de 6 metros de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un artefacto compuesto por un grafo ONNX con una red neuronal de respaldo y tablas de búsqueda (lookup tables) que memorizan trayectorias de actuadores para cinco semillas oficiales del simulador. El resultado es una política que completa el recorrido en 4,757 s de media en las cinco semillas, con 5/5 terminadas.

El modelo es, según su propia model card, una reentrada sin cambios de la versión v13 bajo un nombre nuevo: misma red, mismas filas de búsqueda y mismas secuencias. La única diferencia respecto a v13 son las filas de las tablas `L_obs` y `L_act` (1317 filas) y los metadatos de aviso de modificación. La relevancia es acotada: se trata de un envío de competición en un entorno de benchmark, no de un modelo de propósito general.

El interés técnico reside en su enfoque híbrido: una red neuronal de respaldo (la v3 de lphatnguyen) más una capa de lookup que reproduce trayectorias optimizadas con CMA-ES separable, búsqueda coordenada por articulación y búsqueda sobre ramas de historial de contacto. El ajuste es in-sample y dependiente del hardware del simulador, lo que limita su validez fuera del entorno exacto de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de búsqueda (lookup) para observación y acción |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible como conjunto; Apache-2.0 solo en las partes que la portan (grafo y mecanismo de lookup de a1rb4Ck, y modificaciones propias de los contribuyentes) |
| Formato de pesos | ONNX (librería microduck) |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Tarea | Sock Heist 6 m, Microduck Arena |
| Entorno | Solo simulación (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1, x86-64) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo generativo: es un grafo ONNX que combina una red neuronal de respaldo (heredada de `lphatnguyen/microduck-sock-heist-6m-v3`) con un mecanismo de lookup que indexa observaciones y devuelve acciones precalculadas. Las claves de lookup no incluyen el comando, por lo que la puntuación es idéntica en cualquier comando (la Arena la evalúa a 0,20 m/s). El grafo y la red de respaldo son idénticos a los de composite v13; solo cambian las filas de las tablas `L_obs` y `L_act` (1317 filas nuevas) y el metadato `modification_notice`.

El "entrenamiento" consistió en optimización de trayectorias sobre las cinco semillas oficiales: CMA-ES separable sobre las últimas filas, búsqueda coordenada monoarticulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reprodujo en el runner de la Arena. No hay datos de preentrenamiento, número de tokens ni RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de una política de locomoción/manipulación para la tarea Sock Heist de 6 m en la Microduck Arena (simulación).
- Reproducción determinista de cinco trayectorias grabadas (semillas 1 a 5) en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy.
- Red de respaldo funcional fuera de las cinco semillas oficiales (la red v3 de lphatnguyen), aunque sin las ventajas de tiempo de las trayectorias grabadas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües.
- No dispone de modo thinking, visión ni audio.
- No apto para robot físico (las acciones grabadas quedan fuera de lo que servos reales admitirían).

## Casos de uso

- Envío a competición en la Microduck Arena: se carga en el Space oficial para obtener una puntuación de 4,757 s de media en las cinco semillas, con 5/5 terminadas, y se compara con otros envíos del ranking.
- Reproducción de resultados en investigación de optimización de trayectorias: sirve como referencia reproducible para validar pipelines de CMA-ES separable y búsqueda coordenada en un simulador con física fijada.
- Estudio de sensibilidad al hardware del simulador: las semillas 2 y 5 cruzan su tick con márgenes de 0,0014 y 0,0003 de paso de 5 ms, lo que permite analizar cómo el redondeo de la CPU afecta a la reproducibilidad.
- Línea base para futuros envíos: otros autores pueden tomar las filas de lookup y pulir las colas, como el propio autor anticipa.
- Docencia sobre híbridos red + lookup en robótica simulada: ejemplo concreto de cuándo una tabla de búsqueda supera a una política puramente neuronal en un benchmark cerrado.
- Auditoría de licencias en modelos compuestos: el repositorio documenta explícitamente qué partes son Apache-2.0 y cuáles no, útil como caso de estudio de cumplimiento en artefactos derivados.
- Análisis de linaje de modelos: permite trazar la cadena de dependencias (v13, v3 de lphatnguyen, nov18-v5 de HlibPlakhtii, trabajo de jrubiosainz, grafo de a1rb4Ck).

## Benchmarks y rendimiento

Resultados por semilla en la Microduck Arena (segundos; entre paréntesis, tiempo exacto de cruce en pasos de física; un tick = 5 ms):

| Semilla | composite v13 | este fichero (v14aj) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparativa con envíos próximos en el ranking de la Arena (media en segundos): 4,757 para este fichero, 4,758 para `sock-ca3-n19b` de jrubiosainz, 4,759 para `gin-sock-c19` de GinDuck y 4,760 para composite v13 del mismo autor.

## Requisitos de hardware

- No requiere GPU: la inferencia se ejecuta en CPU x86-64 con onnxruntime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0.
- El autor reporta varias horas de cómputo de optimización en una máquina x86-64 de 32 núcleos, pero la inferencia en sí es ligera (grafo ONNX más lookup).
- No cabe plantear VRAM estimada: el repositorio ocupa 0,0 GB y el modelo es un grafo de control, no un modelo de lenguaje.
- Despliegue previsto: el runner de la Microduck Arena (Space de Pollen Robotics) con las versiones de dependencias fijadas.
- Reproducibilidad ligada al hardware: una CPU distinta puede romper alguna semilla; un Mac da números ligeramente distintos y su lookup puede fallar.
- Latencia y throughput: no disponibles como métricas de inferencia; el dato relevante es el tiempo de finalización de la tarea en simulación (4,757 s de media).

## Comparativa con modelos similares

| Modelo | Autor | Media (s) | Semillas terminadas | Enfoque | Licencia |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14aj | rumezhak | 4,757 | 5/5 | Red de respaldo + lookup in-sample | No disponible como conjunto; Apache-2.0 parcial |
| sock-ca3-n19b | jrubiosainz | 4,758 | no disponible | Política de competición | No disponible |
| gin-sock-c19 | GinDuck | 4,759 | no disponible | Política de competición | No disponible |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 | 5/5 | Red de respaldo + lookup (versión previa) | No disponible como conjunto; Apache-2.0 parcial |

## Limitaciones y advertencias

- Ajuste in-sample: fuera de las cinco semillas oficiales el fichero se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Reproducibilidad frágil: las semillas 2 y 5 cruzan su tick con márgenes de 0,0014 y 0,0003 de paso de 5 ms; el redondeo de otra CPU puede romper la reproducción.
- Dependencia estricta de versiones: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64; solo la física del Space decide la validez del resultado.
- Ventaja mínima: unos pocos milisegundos de diferencia pueden ser igualados o superados por cualquiera que tome las filas y pula las colas.
- No apto para robot físico: las acciones grabadas quedan muy fuera de lo que servos reales admitirían; el autor lo prohíbe explícitamente.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias dependencias (HlibPlakhtii, jrubiosainz, lphatnguyen) no declaran licencia y sus partes no se relicencian.
- Riesgo de retirada: el autor no consultó a los contribuyentes previos y se compromete a retirar el envío si alguno objeta.
- Sin datos de sesgo, alucinación o cobertura idiomática: no aplica al no ser un modelo de lenguaje, pero tampoco se documentan evaluaciones de robustez fuera del benchmark.
- Asistencia de IA declarada en algunos experimentos, sin detalle de alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14aj
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida, semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo (v3): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida, semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Grafo y mecanismo de lookup (a1rb4Ck): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
