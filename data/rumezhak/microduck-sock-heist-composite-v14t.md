# rumezhak/microduck-sock-heist-composite-v14t

## Resumen

`rumezhak/microduck-sock-heist-composite-v14t` es una política de control para robótica presentada como entrada en la competición Sock Heist de 6 metros de la Microduck Arena, un entorno de simulación organizado por Pollen Robotics. No es un modelo de lenguaje: se trata de un grafo ONNX con tablas de consulta (lookup) que reproducen trayectorias de movimiento pregrabadas para cinco semillas oficiales, con una red neuronal de respaldo (la v3 de lphatnguyen) que se activa fuera de esas semillas. El autor es el usuario de Hugging Face rumezhak, que lo publica como ajuste fino de su propia entrada anterior, `microduck-sock-heist-composite-v13`.

La relevancia del modelo es acotada y muy específica: se trata de una reentrada sin cambios de la v14 bajo un nombre nuevo, cuyo único mérito es un tiempo medio de 4,757 s en las cinco semillas oficiales, ligeramente por delante de las entradas de jrubiosainz (4,758 s), GinDuck (4,759 s) y su propia v13 (4,760 s). Las diferencias son de milisegundos y el propio autor advierte que son fácilmente superables. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB.

Se trata, por tanto, de un artefacto de competición (benchmark de optimización de trayectorias) y no de un componente reutilizable para producción robótica. El autor lo declara explícitamente como solo para simulación y no apto para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con tablas de consulta (lookup) de observación y acción, más red neuronal de respaldo (v3 de lphatnguyen) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Mixta: Apache-2.0 solo para el layout del grafo y el mecanismo de lookup de a1rb4Ck; el resto sin licencia declarada. El repositorio en conjunto no está etiquetado como Apache-2.0 |
| Formato de pesos | ONNX (librería `microduck`) |

## Arquitectura y entrenamiento

La política combina un grafo ONNX que implementa un mecanismo de consulta sobre tablas `L_obs` y `L_act` (1317 filas nuevas en esta versión) con una red neuronal de respaldo heredada de la v3 de lphatnguyen. El grafo, la red de respaldo y el mecanismo de lookup son idénticos a los de la composite v13; solo cambian las filas de las tablas y los metadatos de aviso de modificación. La red de respaldo se activa cuando la observación no coincide con ninguna fila registrada, de modo que fuera de las cinco semillas oficiales el comportamiento es el de la v3.

El "entrenamiento" no es un entrenamiento neuronal convencional: las trayectorias se optimizan con CMA-ES separable sobre las últimas filas, búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un "one-ulp kick" y se repulen. El proceso requiere varias horas en una máquina x86-64 de 32 núcleos y cada candidato se reproduce en el runner de la Arena. Las secuencias continúan las de la v13, que a su vez partió de las trayectorias de lphatnguyen (semillas 1 a 4) y de HlibPlakhtii (semilla 5).

## Capacidades

- Ejecución de una política de control de movimiento para la tarea Sock Heist de 6 m en el simulador de la Microduck Arena.
- Reproducción determinista de cinco trayectorias pregrabadas (semillas 1 a 5) con tiempos de cruce registrados al tick de 5 ms.
- Recuperación mediante red de respaldo (v3) cuando la observación no coincide con las filas de lookup.
- Puntuación idéntica en cualquier comando, ya que las claves de lookup no incluyen el comando; la Arena la puntúa a 0,20 m/s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Participación en la competición Sock Heist 6 m de la Microduck Arena: el modelo está diseñado exclusivamente para obtener el mejor tiempo medio en las cinco semillas oficiales del scorer de la Arena.
- Estudio de optimización de trayectorias: sirve como caso práctico de aplicación de CMA-ES separable y búsqueda por coordenadas sobre tablas de lookup en un entorno físico simulado.
- Reproducción de resultados en investigación: permite verificar el efecto de refrescar todas las filas de lookup manteniendo el grafo y la red de respaldo constantes.
- Análisis de sensibilidad numérica: útil para estudiar cómo variaciones de redondeo entre CPUs (x86-64 frente a Mac) rompen la reproducibilidad de políticas con márgenes de 0,0003 a 0,0014 pasos de 5 ms.
- Docencia sobre benchmarking en robótica: ejemplo de cómo se comparan entradas de una competición con diferencias de milisegundos y de las cuestiones de atribución y licencia que surgen al reutilizar trayectorias de terceros.
- No es adecuado para control de un robot físico, atención al cliente, generación de código ni ninguna tarea de procesamiento de lenguaje.

## Benchmarks y rendimiento

Resultados del scorer de la Microduck Arena en las cinco semillas oficiales (tiempo en segundos; entre paréntesis, paso de física exacto de cruce):

| Semilla | composite v13 | este archivo (v14t) |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con otras entradas públicas de la misma competición: jrubiosainz `sock-ca3-n19b` 4,758 s; GinDuck `gin-sock-c19` 4,759 s; composite v13 4,760 s. Cinco de cinco semillas finalizadas. Las semillas 2 y 5 cruzan su tick por 0,0014 y 0,0003 de un paso de 5 ms respectivamente.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU; el modelo es un grafo ONNX ejecutado en CPU.
- El autor reporta resultados en una máquina x86-64 de 32 núcleos para el proceso de optimización (no para inferencia).
- Entorno de ejecución determinista verificado: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 sobre x86-64.
- En macOS los números difieren ligeramente y el lookup puede fallar; solo la física x86 del Space decide.
- Opciones de despliegue: el runner de la Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14t | Lookup ONNX + red de respaldo | 4,757 s | Mixta / sin declarar | Hugging Face |
| jrubiosainz `sock-ca3-n19b` | Política de competición | 4,758 s | no disponible | Hugging Face |
| GinDuck `gin-sock-c19` | Política de competición | 4,759 s | no disponible | Hugging Face |
| microduck-sock-heist-composite-v13 | Lookup ONNX + red de respaldo | 4,760 s | Mixta / sin declarar | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de las cinco semillas oficiales el archivo se comporta como la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- Reproducibilidad frágil: dos semillas cruzan su tick por menos de 0,0014 pasos de 5 ms; el redondeo de otra CPU puede romper la reproducción.
- No apto para robot físico: las acciones registradas quedan muy fuera de lo que se pediría a servomotores reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- Situación de licencia incompleta: varias entradas de las que deriva (HlibPlakhtii, jrubiosainz, lphatnguyen) no declaran licencia y sus partes no se relicencian; el repositorio en conjunto no es Apache-2.0.
- Riesgo de retirada: el autor no consultó a los autores de las trayectorias originales y se compromete a retirar la entrada si alguno objeta.
- Ventaja marginal: unos pocos milisegundos de diferencia son irrelevantes y cualquiera que tome las filas y pula las colas puede igualarlas o superarlas.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas porque no es un modelo de lenguaje.
- El autor declara que un asistente de IA colaboró en algunos experimentos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14t
- Modelo base (composite v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii `sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen `sock-heist-6m-v5`: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen `sock-heist-6m-v3` (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck `microduck-heist` (layout del grafo, commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
