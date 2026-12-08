# rumezhak/microduck-sock-heist-composite-v14af

## Resumen

microduck-sock-heist-composite-v14af es una política de control para robótica presentada como entrada en la competición Sock Heist de 6 metros de la Microduck Arena, un entorno de simulación organizado por Pollen Robotics. Lo desarrolla el usuario de Hugging Face rumezhak y consiste en una red neuronal exportada a ONNX junto con tablas de búsqueda (lookup) que registran trayectorias de movimiento precalculadas. No es un modelo de lenguaje: es un controlador de comportamiento que genera acciones motoras para un robot cuadrúpedo simulado (MicroDuck) con el objetivo de recorrer una distancia fija en el menor tiempo posible.

El modelo es una reentrada sin cambios de la versión composite v13: misma red, mismas filas de lookup y mismas secuencias, únicamente renombrado. Según la model card, completa los cinco seeds oficiales en 4,757 s de media, frente a los 4,758 s de `sock-ca3-n19b`, los 4,759 s de `gin-sock-c19` y los 4,760 s de su predecesor v13. La mejora es de milisegundos y se apoya en ajustes finos de las tablas de lookup (1317 filas) obtenidos mediante CMA-ES separable y búsqueda por coordenadas.

Su relevancia es acotada y muy específica: sirve como referencia de optimización extrema en un benchmark de robótica simulada, no como componente para producción real. El autor advierte explícitamente que las acciones grabadas quedan fuera de lo que servos físicos podrían ejecutar y que no debe cargarse en un MicroDuck real. La licencia es fragmentaria y el repositorio no está etiquetado como Apache-2.0 en su conjunto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal con grafo ONNX y mecanismo de lookup de observaciones (herencia de a1rb4Ck/microduck-heist); política de control robótico |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en ONNX; sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible como licencia única; Apache-2.0 solo en las partes que la declaran (grafo y mecanismo de lookup de a1rb4Ck); el repositorio en conjunto no está etiquetado Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política combina una red neuronal exportada a ONNX con un mecanismo de lookup que asigna observaciones a acciones previamente registradas. El grafo, la red de respaldo (fallback) y el mecanismo de lookup son idénticos a los de composite v13; la red de respaldo procede de lphatnguyen/microduck-sock-heist-6m-v3. Las únicas diferencias respecto a v13 son las tablas `L_obs` y `L_act`, reconstruidas por completo, y la metadata `modification_notice`.

El proceso de generación de las secuencias no es un entrenamiento supervisado convencional: se parte de las trayectorias de v13 (que a su vez arrancan de lphatnguyen `sock-heist-6m-v5` para los seeds 1 a 4 y de HlibPlakhtii `nov17-v3` para el seed 5) y se aplica CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de una sola articulación (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen. Cada candidato se reproduce en el runner de la Arena; el cómputo descrito son varias horas en una máquina x86-64 de 32 núcleos.

## Capacidades

- Generación de acciones motoras para el robot simulado MicroDuck en la tarea Sock Heist de 6 m.
- Recorrido determinista de cinco trayectorias (seeds 1 a 5) con tiempos de cruce registrados a nivel de tick de 5 ms.
- Ejecución de la política mediante grafo ONNX y lookup de observaciones, con red de respaldo para observaciones fuera de las filas registradas.
- Reproducibilidad determinista en x86-64 con las versiones fijadas por la Arena: MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para medir tiempos de cruce frente a otras políticas en los cinco seeds oficiales, usando el scorer propio de la Arena a 0,20 m/s.
- Estudio de optimización de trayectorias: las filas de lookup y las secuencias registradas pueden analizarse como ejemplo de ajuste fino por búsqueda evolutiva (CMA-ES separable) sobre políticas de control.
- Reproducción de experimentos de física simulada: útil para verificar la sensibilidad de los resultados a la versión de MuJoCo, onnxruntime y numpy, dado que dos seeds cruzan su tick con márgenes de 0,0014 y 0,0003 de paso.
- Docencia e investigación en robótica de competición: ilustra el compromiso entre velocidad en simulador y viabilidad física, ya que las acciones grabadas no son ejecutables por servos reales.
- Base para pulido de colas de trayectoria: otros participantes pueden tomar estas filas y refinarlas, como el propio autor anticipa que ocurrirá.
- Análisis de linaje y atribución de licencias: el repositorio documenta en `NOTICE` la cadena de modificaciones (sección 4(b) de Apache-2.0), útil como caso práctico de trazabilidad en modelos derivados.
- No es adecuado para control de robots físicos, atención al cliente, generación de código ni ninguna tarea de lenguaje.

## Benchmarks y rendimiento

Resultados en los cinco seeds oficiales de la Microduck Arena, en segundos (tiempo de cruce en pasos de física entre paréntesis; un tick equivale a 5 ms):

| Seed | composite v13 | este modelo |
|---|---|---|
| 1 | 4,615 (922,022) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Comparación con entradas rivales en la media de los cinco seeds: 4,758 s para jrubiosainz `sock-ca3-n19b`, 4,759 s para GinDuck `gin-sock-c19` y 4,760 s para composite v13. La puntuación es idéntica en todos los comandos porque las claves de lookup no incluyen el comando. El autor indica que 5 de 5 seeds terminan la prueba.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU. La model card describe la ejecución en x86-64 con onnxruntime.
- GPU recomendadas: no aplica; el autor reporta ejecución en CPU x86-64 (32 núcleos para la fase de búsqueda).
- Cabe en cualquier equipo de consumo: el tamaño del repositorio es de 0,0 GB y el grafo ONNX más las tablas de lookup son ligeros.
- Opciones de despliegue: onnxruntime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1, versiones fijadas por la Arena; el runner de la Microduck Arena es el entorno de referencia.
- Latencia y throughput: no disponibles de forma general; el determinismo depende de la CPU. En una Mac los números difieren ligeramente y el lookup puede fallar. Solo la física x86 del Space decide el resultado.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (5 seeds) | Licencia | Disponibilidad |
|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14af | Política ONNX + lookup | 4,757 s | Fragmentaria, no unificada | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v13 | Política ONNX + lookup | 4,760 s | Fragmentaria, no unificada | Hugging Face |
| jrubiosainz/microduck-sock-counter-s1s5 | Política de control | 4,758 s | Sin licencia declarada | Hugging Face |
| GinDuck/gin-sock-c19 | Política de control | 4,759 s | no disponible | Hugging Face |
| lphatnguyen/microduck-sock-heist-6m-v5 | Política de control | no disponible | Sin licencia declarada | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste in-sample: fuera de los cinco seeds oficiales el modelo recurre a la red de lphatnguyen v3; solo las cinco trayectorias registradas son rápidas.
- Determinismo frágil: las reproducciones solo son deterministas en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1. Otro redondeo de CPU puede romper una repetición; dos seeds quedan a 0,0014 y 0,0003 pasos de un tick.
- No apto para robot real: las acciones registradas están muy fuera de lo que servos físicos podrían ejecutar; el autor prohíbe cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado Apache-2.0 en su conjunto; Apache-2.0 solo cubre el grafo y el mecanismo de lookup de a1rb4Ck y las modificaciones propias de cada contribuidor. Varios modelos de la cadena no declaran licencia, lo que genera incertidumbre para uso comercial.
- Atribución incompleta: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; se compromete a retirar la entrada si algún autor objeta.
- Ventaja marginal: milisegundos de diferencia pueden igualarse o superarse fácilmente por cualquiera que tome estas filas y pula las colas.
- Sin capacidades de lenguaje, visión ni razonamiento; no debe evaluarse con métricas tipo MMLU o HumanEval.
- El autor declara que un asistente de IA colaboró en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14af
- Modelo base composite v13: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii, sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen, sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen, sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- jrubiosainz, sock-counter-s1s5: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- a1rb4Ck, microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
