# rumezhak/microduck-sock-heist-composite-v14ag

## Resumen

microduck-sock-heist-composite-v14ag es una política de control para robótica simulada publicada por el usuario rumezhak en Hugging Face. Se trata de una entrada para la prueba "Sock Heist" de 6 metros de la Microduck Arena, un entorno de competición basado en el simulador MuJoCo y en el robot cuadrúpedo MicroDuck de Pollen Robotics. El modelo no es un modelo de lenguaje: es un grafo ONNX que combina una red neuronal de respaldo con tablas de búsqueda (lookup) que reproducen trayectorias de control precalculadas.

El autor lo presenta explícitamente como una reentrada sin cambios de su composite v13: la misma red, las mismas filas de lookup y las mismas secuencias, solo con las filas de lookup regeneradas a partir de cinco trayectorias optimizadas. El resultado declarado es de 4,757 s de media sobre las cinco semillas oficiales, con las cinco completadas, medido con el scorer propio de la Arena en una máquina x86-64.

Su relevancia es acotada y de nicho: sirve como referencia de rendimiento dentro de la competición Microduck Arena y como ejemplo de optimización de trayectorias mediante CMA-ES separable y búsqueda coordinada por articulación. No tiene aplicación fuera del simulador y el propio autor advierte que no debe cargarse en un robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de lookup de observación (`L_obs`) y acción (`L_act`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Sin licencia global declarada; Apache-2.0 solo para las partes que la portan (layout del grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |
| Modelo base | rumezhak/microduck-sock-heist-composite-v13 (finetune) |
| Pipeline | robotics |
| Librería | microduck |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La política es un grafo ONNX que, según la model card, mantiene sin cambios el grafo, la red de respaldo y el mecanismo de lookup de composite v13. Lo único que cambia respecto a v13 son las tablas `L_obs` y `L_act`, reconstruidas por completo (1317 filas), y los metadatos `modification_notice`. El funcionamiento es híbrido: para las cinco secuencias registradas se consultan filas de lookup que reproducen acciones precalculadas; fuera de esas secuencias, el modelo recurre a la red de respaldo, que es la red v3 de lphatnguyen.

El "entrenamiento" no es un entrenamiento neuronal convencional, sino una optimización de trayectorias: CMA-ES separable sobre las últimas filas, búsqueda coordinada por articulación (método publicado por HlibPlakhtii) y búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen. El proceso requirió varias horas en una máquina x86-64 de 32 núcleos y cada candidato se reprodujo en el runner de la Arena. Las secuencias continúan las de v13, que a su vez partieron de trayectorias de lphatnguyen (semillas 1 a 4) y de HlibPlakhtii (semilla 5).

## Capacidades

- Control locomotor de un robot cuadrúpedo simulado en la prueba Sock Heist de 6 m de la Microduck Arena.
- Reproducción determinista de cinco trayectorias optimizadas (semillas 1 a 5) con tiempos de cruce registrados.
- Fallback a una red neuronal de respaldo (v3 de lphatnguyen) cuando la observación no coincide con ninguna fila de lookup.
- Ejecución en CPU x86-64 mediante onnxruntime, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Referencia de rendimiento en la Microduck Arena: sirve para comparar tiempos de cruce en la prueba Sock Heist de 6 m frente a otras entradas (jrubiosainz, GinDuck, composite v13) con el scorer oficial.
- Reproducción de resultados en investigación: permite replicar las cinco trayectorias registradas en un entorno x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy para validar metodologías de optimización.
- Estudio de métodos de búsqueda de trayectorias: el modelo documenta el uso de CMA-ES separable, búsqueda coordinada por articulación y búsqueda sobre ramas de contacto, útil como caso práctico para quienes investigan optimización de control.
- Benchmark de determinismo en simulación: al situarse dos semillas a menos de 0,0014 pasos de un tick, sirve para estudiar la sensibilidad de los resultados al redondeo de CPU y a las versiones de las dependencias.
- Base para iteraciones de la comunidad: las filas de lookup y las colas de las trayectorias pueden repulirse para mejorar tiempos, como el propio autor anticipa.
- Docencia sobre políticas híbridas lookup + red de respaldo: ilustra un patrón de control en el que se memorizan trayectorias concretas y se delega el resto a una red neuronal.

## Benchmarks y rendimiento

Resultados declarados por el autor con el scorer de la Arena en x86-64, sobre las cinco semillas oficiales (5/5 completadas). Un tick equivale a 5 ms.

| Semilla | composite v13 (s) | v14ag (s) | Cruce v14ag (pasos) |
|---|---|---|---|
| 1 | 4,615 | 4,610 | 921,967 |
| 2 | 5,070 | 5,065 | 1.012,999 |
| 3 | 4,650 | 4,650 | 929,551 |
| 4 | 4,675 | 4,675 | 934,728 |
| 5 | 4,790 | 4,785 | 957,000 |
| Media | 4,760 | 4,757 | — |

Comparación con otras entradas de la Arena citadas en la model card: jrubiosainz `sock-ca3-n19b` 4,758 s; GinDuck `gin-sock-c19` 4,759 s; composite v13 4,760 s. La puntuación es la misma en todos los comandos porque las claves de lookup no incluyen el comando; la Arena la puntúa a 0,20 m/s.

## Requisitos de hardware

- Inferencia en CPU x86-64; no se especifica VRAM porque el modelo no está pensado para GPU.
- Entorno de referencia fijado por el autor: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- El proceso de optimización de trayectorias se ejecutó en una máquina x86-64 de 32 núcleos durante varias horas.
- Despliegue mediante el runner de la Microduck Arena o el runtime `microduck` con onnxruntime; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican.
- Latencia y throughput no disponibles; el tiempo relevante es el de cruce en simulación (4,757 s de media).
- No cabe en el concepto de GPU de consumo porque no es un modelo de lenguaje; el cuello de botella es la física del simulador y el redondeo de la CPU.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (s) | Semillas completadas | Formato | Licencia |
|---|---|---|---|---|---|
| microduck-sock-heist-composite-v14ag | rumezhak | 4,757 | 5/5 | ONNX | Sin licencia global; Apache-2.0 parcial |
| microduck-sock-heist-composite-v13 | rumezhak | 4,760 | 5/5 | ONNX | Sin licencia global; Apache-2.0 parcial |
| sock-ca3-n19b | jrubiosainz | 4,758 | no disponible | no disponible | Sin licencia declarada |
| gin-sock-c19 | GinDuck | 4,759 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones solo son deterministas en x86-64 con las versiones fijadas de MuJoCo, onnxruntime y numpy; otra CPU puede romper una replay, ya que dos semillas están a menos de 0,0014 pasos de un tick. Un Mac da números ligeramente distintos y su lookup puede fallar.
- Margen mínimo: el autor advierte que unos milisegundos de ventaja no son nada y que cualquiera que tome estas filas y pula las colas puede igualarlas o superarlas.
- No apto para robot físico: las acciones registradas están muy fuera de lo que se pediría a servos reales; no debe cargarse en un MicroDuck real.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias dependencias (HlibPlakhtii, jrubiosainz, lphatnguyen) no declaran licencia y sus partes no se relicencian aquí. El autor no pidió permiso a los contribuyentes y ofrece retirar la entrada si alguno objeta.
- Sin datos de sesgos, alucinación o idioma porque no es un modelo de lenguaje.
- Uso comercial no disponible: la licencia no aclara condiciones de explotación comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14ag
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Trayectorias de partida, semillas 1 a 4: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- Red de respaldo (v3): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- Trayectoria de partida, semilla 5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Layout del grafo y mecanismo de lookup: https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
