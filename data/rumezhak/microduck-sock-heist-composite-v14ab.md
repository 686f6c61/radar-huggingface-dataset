# rumezhak/microduck-sock-heist-composite-v14ab

## Resumen

microduck-sock-heist-composite-v14ab es una entrada de competición para la prueba "Sock Heist" de 6 metros de la Microduck Arena, un entorno de simulación de robótica organizado por Pollen Robotics. No es un modelo de lenguaje ni un sistema de propósito general: es un artefacto de control compuesto por un grafo ONNX, una red neuronal de respaldo y tablas de búsqueda (lookup) que codifican trayectorias de movimiento optimizadas para un robot simulado. Lo desarrolla el usuario rumezhak y se publica como un fine-tune de su propia entrada anterior, microduck-sock-heist-composite-v13.

El modelo resuelve un problema muy concreto: recorrer 6 metros en el simulador de la Arena en el menor tiempo posible, de forma determinista y sobre los cinco seeds oficiales de la competición. Su relevancia es acotada y experimental: sirve como referencia de técnicas de optimización de trayectorias (CMA-ES separable, búsqueda por coordenadas y búsqueda sobre ramas de historial de contacto) aplicadas a un banco de pruebas de robótica, no como componente para producción.

La entrada es esencialmente idéntica a v13: solo cambian las tablas de búsqueda `L_obs` y `L_act`, reconstruidas a partir de cinco secuencias nuevas (1317 filas). El grafo, la red de respaldo y el resto de tensores permanecen sin cambios. El tiempo declarado es de 4,757 s de media sobre los cinco seeds oficiales, con un margen de milisegundos frente a entradas competidoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de búsqueda (lookup) de observación y acción; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (control robótico; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Mixta: Apache-2.0 solo para las partes que la declaran (disposición del grafo y mecanismo de lookup de a1rb4Ck, más modificaciones propias); el repositorio en su conjunto no está etiquetado como Apache-2.0; varias dependencias no declaran licencia |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

El artefacto combina un grafo ONNX que define el flujo de observación a acción, una red neuronal de respaldo heredada de lphatnguyen/microduck-sock-heist-6m-v3 y un mecanismo de lookup que sustituye la salida de la red por filas de acción precalculadas cuando la observación coincide con las claves registradas. Las claves de lookup no incluyen el comando, por lo que la puntuación es idéntica en todos los comandos y la Arena la evalúa a 0,20 m/s. Respecto a v13 solo difieren las tablas `L_obs` y `L_act` (todas las filas reconstruidas) y los metadatos `modification_notice`; el grafo, la red de respaldo y los demás tensores son idénticos.

El "entrenamiento" es en realidad una optimización de trayectorias: las secuencias continúan las de v13, partiendo de las trayectorias de lphatnguyen (seeds 1 a 4) y de HlibPlakhtii (seed 5). Se aplicó CMA-ES separable sobre las últimas filas, búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que arrancan desde un "kick" de un ulp y se repulen, con varias horas de cómputo en una máquina x86-64 de 32 núcleos. Cada candidato se reprodujo en el runner de la Arena. No hay datos de tokens, dataset ni RLHF/DPO: no es un modelo generativo.

## Capacidades

- Control de locomoción en simulación: ejecuta una trayectoria de 6 metros en el simulador de la Microduck Arena.
- Replay determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- Puntuación estable frente a cambios de comando (las claves de lookup no incluyen el comando).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión ni audio.
- Fuera de los cinco seeds oficiales, el comportamiento cae en la red de respaldo (lphatnguyen v3), que no está optimizada para velocidad.

## Casos de uso

- Referencia de optimización de trayectorias: sirve para estudiar cómo CMA-ES separable y búsqueda por coordenadas mejoran tiempos de cruce en un entorno físico simulado, comparando las cotas por seed de las tablas publicadas.
- Banco de pruebas de determinismo: útil para validar que un pipeline de inferencia ONNX reproduce resultados bit a bit bajo versiones fijadas de MuJoCo, onnxruntime y numpy, y para medir la sensibilidad al redondeo de CPU.
- Docencia en robótica simulada: ejemplo didáctico de cómo se compone un controlador híbrido (red de respaldo más lookup) y de sus límites al salir del conjunto de seeds registrados.
- Evaluación de robustez de la Arena: permite comprobar cómo afectan pequeñas variaciones de física o de hardware (por ejemplo, migrar de x86-64 a Mac) a replays con márgenes inferiores a 0,0014 pasos de 5 ms.
- Investigación sobre sobreajuste a seeds: caso de estudio de un artefacto in-sample, donde solo las cinco trayectorias grabadas son rápidas y el resto recurre a la red de respaldo.
- Reproducción de competiciones: útil para replicar marcadores de referencia (4,757 s de media) y contrastarlos con entradas rivales como sock-ca3-n19b, gin-sock-c19 o composite v13.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer de la Arena en x86-64, sobre los cinco seeds oficiales (tiempo en segundos; entre paréntesis, paso de física exacto):

| Seed | composite v13 | v14ab |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas rivales en la misma prueba: 4,758 s para jrubiosainz/sock-ca3-n19b, 4,759 s para GinDuck/gin-sock-c19 y 4,760 s para composite v13. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un grafo ONNX con tablas de lookup, por lo que la inferencia es ligera y probablemente cabe en CPU.
- GPU recomendadas: no se documentan; el autor reporta ejecución en CPU x86-64.
- ¿Cabe en GPU de consumo? No hay datos específicos; por tamaño del artefacto, es plausible en cualquier GPU de consumo, pero no está verificado.
- Opciones de despliegue: onnxruntime (versión 1.24.4 fijada por la Arena) con MuJoCo 3.10.0 y numpy 2.4.1; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; el tiempo de cruce declarado (4,757 s de media) es una métrica de la tarea, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Seeds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14ab | Lookup + red de respaldo ONNX | 4,757 | 5/5 | Mixta (Apache-2.0 parcial) | Hugging Face |
| jrubiosainz/sock-ca3-n19b | Entrada de Arena | 4,758 | no disponible | no disponible | Hugging Face |
| GinDuck/gin-sock-c19 | Entrada de Arena | 4,759 | no disponible | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Lookup + red de respaldo ONNX | 4,760 | 5/5 | Mixta (Apache-2.0 parcial) | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de los cinco seeds oficiales, el archivo se comporta como la red de lphatnguyen v3; solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: los replays solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romperlos (dos seeds quedan a menos de 0,0014 pasos de un tick). En Mac los números difieren y el lookup puede fallar.
- Margen mínimo: los pocos milisegundos de ventaja frente a competidores pueden igualarse o superarse fácilmente puliendo las colas de las trayectorias.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; Apache-2.0 aplica solo a las partes que la declaran, y varias dependencias (HlibPlakhtii, jrubiosainz, lphatnguyen) no declaran licencia. El autor no pidió permiso a los autores citados y ofrece retirar la entrada si alguno objeta.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; no debe cargarse en un MicroDuck real.
- Sin datos de sesgos, alucinación o idioma: no aplica como modelo de lenguaje, pero tampoco se documentan evaluaciones de robustez más allá de la Arena.
- Uso comercial: restringido por la mezcla de licencias y por la ausencia de licencia en partes heredadas; conviene revisar `LICENSE-apache-2.0.txt` y `NOTICE` antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ab
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii, sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen, sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen, sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck, microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
