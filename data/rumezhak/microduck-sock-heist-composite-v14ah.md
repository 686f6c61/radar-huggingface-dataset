# rumezhak/microduck-sock-heist-composite-v14ah

## Resumen

microduck-sock-heist-composite-v14ah es una política de control para robots simulados publicada por el usuario rumezhak en Hugging Face. Se trata de una entrada para la prueba "Sock Heist" de 6 metros de la Microduck Arena, un entorno de competición de robótica basado en el simulador MuJoCo. El modelo no es un modelo de lenguaje ni un transformer generativo: es un grafo ONNX con tablas de búsqueda (lookup) que reproducen trayectorias de control precalculadas para un robot MicroDuck de cuatro patas.

El modelo es una reentrada sin cambios de la versión composite v13 bajo un nombre nuevo. Según la model card, la red, las filas de búsqueda y las secuencias son idénticas a v13; solo cambian las tablas `L_obs` y `L_act` y los metadatos de modificación. El resultado declarado es de 4,757 s de media en las cinco semillas oficiales, frente a 4,760 s de v13, una mejora de apenas milisegundos que el propio autor califica de marginal.

Es relevante únicamente en el contexto de la Microduck Arena como referencia de optimización de trayectorias y como ejemplo de ingeniería de políticas basadas en búsqueda sobre simulador. No tiene aplicación fuera de ese entorno: el propio autor advierte que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de búsqueda (lookup) de observaciones y acciones; red de respaldo de lphatnguyen v3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible como repositorio completo; Apache-2.0 solo en componentes concretos (grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se compone de un grafo ONNX con un mecanismo de lookup que mapea observaciones a acciones previamente registradas, más una red neuronal de respaldo (la v3 de lphatnguyen) que se activa cuando la observación no coincide con ninguna fila registrada. El grafo y la red de respaldo son los de composite v13; esta versión solo reemplaza las tablas `L_obs` y `L_act` con 1317 filas nuevas grabadas a partir de las cinco secuencias optimizadas.

El entrenamiento no es un entrenamiento neuronal convencional: las secuencias se optimizan mediante CMA-ES separable sobre las últimas filas, búsqueda coordenada de una sola articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un "one-ulp kick" y se repulen. El proceso requirió varias horas en una máquina x86-64 de 32 núcleos, con cada candidato reproducido en el runner de la Arena. Las secuencias continúan las de v13, que a su vez partían de las trayectorias de lphatnguyen (semillas 1 a 4) y de HlibPlakhtii (semilla 5).

## Capacidades

- Control de locomoción del robot simulado MicroDuck en la prueba Sock Heist de 6 metros.
- Reproducción determinista de cinco trayectorias (semillas 1 a 5) en el simulador de la Arena.
- Fallback a la red de lphatnguyen v3 cuando la observación no coincide con las filas registradas.
- Puntuación constante a cualquier comando: las claves de lookup no incluyen el comando, y la Arena puntúa a 0,20 m/s.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Referencia de optimización de trayectorias en la Microduck Arena: sirve para comparar tiempos de cruce en las cinco semillas oficiales frente a otras entradas como sock-ca3-n19b, gin-sock-c19 o composite v13.
- Estudio de políticas basadas en lookup: el modelo ejemplifica cómo sustituir una red neuronal por tablas de observación-acción para ganar milisegundos en un simulador determinista.
- Reproducción de experimentos de CMA-ES y búsqueda coordenada: el autor documenta el método y los scripts de búsqueda, útiles para replicar el pipeline en otras tareas de la Arena.
- Análisis de robustez ante variaciones de hardware: permite estudiar cómo el redondeo de otro CPU puede romper una reproducción cuando dos semillas quedan a 0,0014 pasos de un tick.
- Docencia sobre límites del sobreajuste en simulación: el caso ilustra el riesgo de políticas in-sample que solo funcionan en las semillas registradas.
- Auditoría de licencias en modelos derivados: el repositorio documenta con detalle qué partes son Apache-2.0 y cuáles no, útil como caso práctico de trazabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer propio de la Arena, en máquina x86-64, con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1. Tiempos en segundos (pasos de física entre paréntesis; un tick son 5 ms):

| Semilla | composite v13 | v14ah |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparativa declarada en las cinco semillas oficiales: 4,757 s para v14ah frente a 4,758 s de jrubiosainz `sock-ca3-n19b`, 4,759 s de GinDuck `gin-sock-c19` y 4,760 s de composite v13. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; la Arena usa física x86-64 y onnxruntime en CPU.
- Cabe en cualquier CPU consumer x86-64; el autor empleó una máquina de 32 núcleos para la optimización, no para la inferencia.
- Opciones de despliegue: runner de la Microduck Arena con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados.
- Latencia y throughput: no disponible; la evaluación se mide en tiempo de simulación (ticks de 5 ms), no en latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14ah | rumezhak | 4,757 s | no disponible (parcial Apache-2.0) | Hugging Face |
| sock-ca3-n19b | jrubiosainz | 4,758 s | no disponible | Hugging Face |
| gin-sock-c19 | GinDuck | 4,759 s | no disponible | Hugging Face |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 s | no disponible | Hugging Face |

Las diferencias entre las cuatro entradas son de milisegundos y el propio autor advierte que pueden igualarse o superarse fácilmente tomando las filas y puliendo las colas.

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red de lphatnguyen v3; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones solo son deterministas en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy; otro CPU puede romper una semilla, ya que dos quedan a 0,0014 pasos de un tick.
- Margen mínimo: las semillas 2 y 5 cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms; solo la física x86 del Space decide.
- No apto para robot físico: las acciones registradas quedan muy fuera de lo que se pediría a servomotores reales; no debe cargarse en un MicroDuck real.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias dependencias no declaran licencia y sus partes no se relicencian aquí.
- Riesgo de retirada: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Sin datos de sesgos, alucinación o idioma porque no es un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ah
- Modelo base composite v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Grafo de lookup original: https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
