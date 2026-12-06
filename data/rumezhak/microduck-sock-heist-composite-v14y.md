# rumezhak/microduck-sock-heist-composite-v14y

## Resumen

microduck-sock-heist-composite-v14y es una entrada de competición para el reto Sock Heist de 6 metros de la Microduck Arena, un espacio de Hugging Face organizado por Pollen Robotics. No es un modelo de lenguaje ni un sistema de visión general: es un artefacto de control robótico en formato ONNX que combina una red neuronal de respaldo con tablas de búsqueda (lookup tables) que memorizan trayectorias de movimiento concretas. Lo desarrolla el usuario rumezhak como fine-tune de su propia entrada anterior, composite v13.

El modelo resuelve un problema muy acotado: recorrer 6 metros en el simulador de la Arena en el menor tiempo posible para cinco semillas oficiales. Según la model card, completa las cinco semillas en 4,757 s de media, una mejora de apenas 3 milisegundos respecto a v13. La entrada se presenta explícitamente como un reenvío sin cambios de v14 bajo un nombre nuevo, con las mismas redes, filas de lookup y secuencias.

Su relevancia es limitada fuera del contexto de la competición. El propio autor advierte que está pensado solo para simulación, que fuera de las cinco semillas oficiales el modelo recurre a la red de respaldo de lphatnguyen y que las acciones registradas están muy lejos de lo que se pediría a servos reales. La licencia no está disponible y el repositorio no está etiquetado como Apache-2.0 en su conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal de respaldo y tablas de lookup de observación (L_obs) y acción (L_act); basado en el layout de a1rb4Ck/microduck-heist |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (control robótico, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; Apache-2.0 solo en las partes que lo declaran (layout del grafo y mecanismo de lookup de a1rb4Ck) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un grafo ONNX que combina una red neuronal de respaldo (heredada de lphatnguyen/microduck-sock-heist-6m-v3) con un mecanismo de lookup que mapea observaciones a acciones registradas. Las tablas L_obs y L_act contienen 1317 filas nuevas grabadas a partir de las cinco secuencias de movimiento. El grafo, la red de respaldo y el resto de tensores son idénticos a los de composite v13; solo cambian las tablas de lookup y los metadatos de aviso de modificación.

El entrenamiento no es un entrenamiento neuronal convencional. Las secuencias se generan mediante CMA-ES separable sobre las últimas filas, una búsqueda por coordenadas de articulación única (método publicado por HlibPlakhtii) y una búsqueda sobre ramas de historial de contacto que parten de un kick de un ulp y se repulen. El proceso requiere varias horas en una máquina x86-64 de 32 núcleos y cada candidato se reproduce en el runner de la Arena. Las secuencias continúan las de v13, que a su vez partían de trayectorias de lphatnguyen (semillas 1 a 4) y de HlibPlakhtii (semilla 5).

## Capacidades

- Control de locomoción en el simulador de la Microduck Arena para el reto Sock Heist de 6 metros.
- Ejecución determinista de cinco trayectorias registradas (semillas 1 a 5) con tiempos de cruce entre 4,610 s y 5,065 s.
- Recurso a una red de respaldo fuera de las cinco semillas oficiales, con rendimiento no optimizado.
- Reproducción determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 fijados por la Arena.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como referencia de tiempo (4,757 s de media) para medir nuevas entradas en el reto Sock Heist de 6 m.
- Investigación sobre búsqueda de trayectorias: las secuencias y el método (CMA-ES separable más búsqueda por coordenadas) pueden estudiarse como ejemplo de optimización de políticas de control en simulación.
- Reproducción de resultados: con el entorno x86-64 y las versiones de MuJoCo, onnxruntime y numpy fijadas, permite replicar los tiempos publicados y verificar la puntuación.
- Análisis de sensibilidad numérica: los márgenes de 0,0014 y 0,0003 pasos de 5 ms en las semillas 2 y 5 son un caso de estudio sobre la fragilidad de resultados ante redondeos de CPU distintos.
- Docencia sobre artefactos de competición: ilustra cómo se compone un grafo ONNX con lookup y red de respaldo, y cómo se documentan cambios bajo la sección 4(b) de Apache-2.0.
- Base para pulir colas de trayectoria: el propio autor señala que cualquiera puede tomar estas filas y mejorar los tiempos, por lo que sirve como punto de partida para nuevas entradas.

## Benchmarks y rendimiento

| Semilla | composite v13 (s) | este modelo (s) |
|---|---|---|
| 1 | 4,615 (922,022 pasos) | 4,610 (921,967) |
| 2 | 5,070 (1013,925) | 5,065 (1012,999) |
| 3 | 4,650 (929,788) | 4,650 (929,551) |
| 4 | 4,675 (934,795) | 4,675 (934,728) |
| 5 | 4,790 (957,102) | 4,785 (957,000) |
| Media | 4,760 | 4,757 |

Referencias comparables citadas por el autor: jrubiosainz `sock-ca3-n19b` con 4,758 s, GinDuck `gin-sock-c19` con 4,759 s y composite v13 con 4,760 s. La puntuación es la misma en todos los comandos porque las claves de lookup no incluyen el comando; la Arena lo puntúa a 0,20 m/s. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia en CPU x86-64: el modelo se ejecuta con onnxruntime 1.24.4 y numpy 2.4.1 sobre MuJoCo 3.10.0; no requiere GPU.
- VRAM estimada: no aplica en el entorno de la Arena; no disponible para otros despliegues.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabe en GPU de consumo: no disponible; el artefacto está pensado para el runner de la Arena en CPU.
- Opciones de despliegue: runner de la Microduck Arena; el formato ONNX permite en teoría otros entornos, pero el autor advierte que solo la física x86 del Space decide.
- Latencia y throughput: tiempos de cruce de 4,610 a 5,065 s por semilla en x86-64; el coste de cómputo por paso no está documentado.

## Comparativa con modelos similares

| Modelo | Autor | Tiempo medio (5 semillas) | Base | Licencia |
|---|---|---|---|---|
| microduck-sock-heist-composite-v14y | rumezhak | 4,757 s | composite v13 | no disponible |
| sock-ca3-n19b | jrubiosainz | 4,758 s | no disponible | no disponible |
| gin-sock-c19 | GinDuck | 4,759 s | no disponible | no disponible |
| composite v13 | rumezhak | 4,760 s | trayectorias de lphatnguyen y HlibPlakhtii | no disponible |

Las diferencias entre las cuatro entradas son de 1 a 3 milisegundos, dentro del margen que el propio autor califica de irrelevante y fácilmente superable por quien pula las colas de las trayectorias.

## Limitaciones y advertencias

- In-sample: fuera de las cinco semillas oficiales el modelo recurre a la red de respaldo de lphatnguyen v3 y solo las cinco trayectorias grabadas son rápidas.
- Determinismo frágil: las reproducciones dependen de x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otro redondeo de CPU puede romper una semilla, y dos semillas quedan a 0,0014 pasos de un tick. Un Mac da números ligeramente distintos y su lookup puede fallar.
- No apto para robot real: las acciones registradas están muy fuera de lo que se pediría a servos físicos; el autor pide no cargarlo en un MicroDuck físico.
- Licencia ambigua: el repositorio no está etiquetado como Apache-2.0 en su conjunto; varias entradas de la cadena no declaran licencia y sus partes no se relicencian aquí.
- Atribución pendiente: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; si alguno objeta, la entrada se retirará.
- Riesgo de alucinación: no aplica como modelo generativo, pero el lookup puede devolver acciones no válidas si la observación no coincide con ninguna fila registrada.
- Sesgos conocidos: no documentados.
- Uso comercial: no disponible por la ausencia de licencia clara.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14y
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii, sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen, sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen, sock-heist-6m-v3 (red de respaldo): https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- jrubiosainz, microduck-sock-counter-s1s5: https://huggingface.co/jrubiosainz/microduck-sock-counter-s1s5
- a1rb4Ck, microduck-heist (layout del grafo): https://huggingface.co/a1rb4Ck/microduck-heist
