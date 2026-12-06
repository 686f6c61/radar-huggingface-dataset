# rumezhak/microduck-sock-heist-composite-v14x

## Resumen

Microduck-sock-heist-composite-v14x es una política de control para robótica simulada publicada por el usuario rumezhak en Hugging Face. Se trata de un artefacto orientado a la competición Microduck Arena, un entorno de simulación mantenido por Pollen Robotics en el que agentes robóticos deben completar tareas físicas, en este caso la prueba "Sock Heist" sobre una distancia de 6 metros. El modelo no es un modelo de lenguaje ni un sistema generativo de propósito general: es una red neuronal con tablas de búsqueda (lookup) que produce acciones de control articular a partir de observaciones, empaquetada en formato ONNX y distribuida con la librería `microduck`.

La relevancia de esta ficha es acotada y conviene subrayarla: v14x es una reentrada sin cambios de la versión v14, publicada bajo un nombre nuevo. El autor lo declara explícitamente: la red, las filas de lookup y las secuencias son idénticas a v14. El único cambio respecto a composite v13 son las tablas de lookup `L_obs` y `L_act` (1317 filas reconstruidas) y la metadata `modification_notice`; el grafo, la red de respaldo y el resto de tensores permanecen intactos. El resultado declarado es de 4.757 s de media sobre las cinco semillas oficiales, con 5/5 terminadas, medido con el scorer propio de la Arena en una máquina x86-64.

El modelo es, por tanto, un artefacto de competición con un margen de milisegundos frente a rivales directos (4.758 s de `sock-ca3-n19b`, 4.759 s de `gin-sock-c19`, 4.760 s de composite v13). Su interés técnico reside en el método de búsqueda y en la reproducibilidad determinista del entorno, no en capacidades generales de IA. No está pensado para un robot físico y su licencia es fragmentaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política con tablas de lookup de observación y acción; grafo exportado a ONNX (layout heredado de a1rb4Ck/microduck-heist) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Fragmentaria: Apache-2.0 solo para el layout de grafo y el mecanismo de lookup de a1rb4Ck y las modificaciones propias; el repositorio en conjunto no se declara Apache-2.0. Partes de terceros sin licencia declarada |
| Formato de pesos | ONNX (librería `microduck`) |
| Tamano del repositorio | 0.0 GB (según Hugging Face) |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Pipeline | robotics |
| Entorno de evaluación | MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1 sobre x86-64 |

## Arquitectura y entrenamiento

La política combina una red neuronal de respaldo con un mecanismo de lookup que mapea observaciones a acciones registradas. El grafo y el layout de observación provienen de a1rb4Ck/microduck-heist (commit 94cd2cfe); la red de respaldo es la de lphatnguyen/microduck-sock-heist-6m-v3. Sobre esa base, el autor sustituye las tablas `L_obs` y `L_act` por 1317 filas nuevas, registradas a partir de las cinco trayectorias oficiales. Fuera de las cinco semillas oficiales, el archivo se comporta como la red v3 de lphatnguyen: solo las cinco trayectorias grabadas son rápidas. Esta es una limitación estructural del enfoque, no un detalle menor.

El "entrenamiento" no es un entrenamiento neuronal convencional. Las secuencias se obtienen por optimización directa: CMA-ES separable sobre las últimas filas, búsqueda coordenada de una sola articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un "one-ulp kick" y se repulen. El proceso requirió varias horas en una máquina x86-64 de 32 núcleos y cada candidato se reprodujo en el runner de la Arena. Las secuencias de v14x continúan las de v13, que a su vez partían de las trayectorias de lphatnguyen (semillas 1 a 4) y de HlibPlakhtii (semilla 5). No hay RLHF, DPO ni ajuste por preferencias: es optimización de trayectorias contra un scorer determinista.

## Capacidades

- Control de locomoción y manipulación en simulación para la prueba Sock Heist de 6 m en Microduck Arena.
- Producción de acciones articulares a partir de observaciones, con lookup determinista sobre trayectorias grabadas.
- Ejecución determinista en x86-64 con las versiones fijadas de MuJoCo (3.10.0), onnxruntime (1.24.4) y numpy (2.4.1).
- Completado de las cinco semillas oficiales (5/5) con el scorer de la Arena.
- Fallback a la red v3 de lphatnguyen cuando la observación no coincide con las filas registradas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio ni modo de pensamiento. No es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa en Microduck Arena: sirve como entrada de referencia para medir políticas rivales en la prueba Sock Heist de 6 m con el scorer oficial, dado que su tiempo de 4.757 s está documentado semilla a semilla.
- Reproducción de experimentos de optimización de trayectorias: permite replicar el pipeline de CMA-ES separable más búsqueda coordenada sobre las filas de lookup, comparando el efecto de repulir las colas de las secuencias.
- Estudio de sensibilidad numérica: al situarse dos semillas a 0.0014 y 0.0003 de un tick de 5 ms, el artefacto es útil para medir cómo el redondeo de la CPU o las versiones de las librerías alteran resultados en entornos de física simulada.
- Benchmarking de determinismo en pipelines ONNX: útil para comprobar la reproducibilidad de un grafo con tablas de lookup bajo distintas combinaciones de onnxruntime y numpy.
- Docencia sobre políticas híbridas red más lookup: ilustra las ventajas (velocidad en trayectorias conocidas) y los riesgos (sobreajuste in-sample, generalización nula) de este diseño.
- Análisis de linaje y atribución de artefactos: la model card documenta créditos, cambios y estado de licencias, lo que lo convierte en un caso práctico para estudiar trazabilidad en modelos derivados.
- No es adecuado para despliegue en robot físico, atención al cliente, generación de código ni ninguna tarea de lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer de la Arena sobre las cinco semillas oficiales (tiempo en segundos; pasos de física entre paréntesis; un tick equivale a 5 ms):

| Semilla | Composite v13 | v14x (este archivo) |
|---|---|---|
| 1 | 4.615 (922.022) | 4.610 (921.967) |
| 2 | 5.070 (1013.925) | 5.065 (1012.999) |
| 3 | 4.650 (929.788) | 4.650 (929.551) |
| 4 | 4.675 (934.795) | 4.675 (934.728) |
| 5 | 4.790 (957.102) | 4.785 (957.000) |
| Media | 4.760 | 4.757 |

Comparación con entradas rivales en la misma prueba (media declarada por el autor): 4.758 s para jrubiosainz/sock-ca3-n19b, 4.759 s para GinDuck/gin-sock-c19 y 4.760 s para composite v13. La puntuación es idéntica en todos los comandos porque las claves de lookup no incluyen el comando; la Arena puntúa a 0.20 m/s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el artefacto es un grafo ONNX con tablas de lookup, por lo que la huella es mínima y probablemente quepa en CPU.
- GPU recomendadas: no se documentan; el autor evalúa en CPU x86-64. No hay indicación de uso de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el despliegue documentado es en CPU.
- Opciones de despliegue: onnxruntime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, integrado en el runner de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles como métricas de inferencia; el tiempo relevante es el de la tarea (4.757 s de media en la prueba de 6 m).
- Requisito de reproducibilidad: el autor advierte que otro redondeo de CPU puede romper una repetición, y que un Mac da números ligeramente distintos y su lookup puede fallar.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14x | Política con lookup, ONNX | 4.757 s | Fragmentaria (Apache-2.0 parcial) | Hugging Face, 0 descargas |
| jrubiosainz/sock-ca3-n19b | Política para la misma prueba | 4.758 s | no disponible | Hugging Face |
| GinDuck/gin-sock-c19 | Política para la misma prueba | 4.759 s | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Política con lookup, predecesora | 4.760 s | Fragmentaria | Hugging Face |

Las diferencias entre las cuatro entradas son de milisegundos y, según el propio autor, "unos pocos milisegundos de ventaja no son nada": cualquiera que tome las filas y pula las colas puede igualarlas o superarlas. No se dispone de comparación con modelos de lenguaje ni con otras arquitecturas, porque la categoría es distinta.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias grabadas son rápidas.
- Sensibilidad numérica extrema: las semillas 2 y 5 cruzan su tick por 0.0014 y 0.0003 de un paso de 5 ms; otro redondeo de CPU puede romper la repetición. Solo la física x86 del Space decide.
- Determinismo condicionado a versiones exactas: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1. Un Mac da números distintos y su lookup puede fallar.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servomotores reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- Licencia fragmentaria: Apache-2.0 se aplica solo a las partes que la llevan (layout de grafo y mecanismo de lookup de a1rb4Ck y modificaciones propias); el repositorio en conjunto no está etiquetado Apache-2.0 y hay partes de terceros sin licencia declarada. Riesgo legal para uso comercial.
- Atribución incompleta: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; ofrece retirar la entrada si algún autor se opone.
- Sin datos de sesgo, alucinación o idioma: no aplican como en un modelo de lenguaje, pero tampoco se documentan métricas de robustez fuera del entorno de simulación.
- Valor científico limitado: es una reentrada sin cambios de v14, y la propia model card reconoce que la ventaja es efímera.
- Asistencia de IA declarada en algunos experimentos, sin detalle de alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14x
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck/microduck-heist (layout de grafo, commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
