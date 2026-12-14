# rumezhak/microduck-sock-heist-composite-v14at

## Resumen

microduck-sock-heist-composite-v14at es un artefacto de control para robótica presentado como entrada en la competición **Sock Heist 6 m** de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics. No es un modelo de lenguaje ni un transformer generativo: es un grafo ONNX con tablas de búsqueda (lookup) que codifican trayectorias precalculadas para hacer que un robot simulado MicroDuck recorra 6 metros en el menor tiempo posible. Lo publica el usuario rumezhak como un *fine-tune* (en realidad, una re-entrada idéntica) de su propia versión anterior, `microduck-sock-heist-composite-v13`.

El modelo resuelve un problema muy acotado: batir el tiempo de cruce de 6 metros en cinco semillas oficiales del simulador. Según la model card, consigue una media de **4,757 s** frente a los 4,760 s de v13, con un margen de apenas milisegundos sobre competidores como `sock-ca3-n19b` (4,758 s) o `gin-sock-c19` (4,759 s). La relevancia es, por tanto, exclusivamente de *benchmark* y competición: demuestra técnicas de búsqueda numérica (CMA-ES separable, búsqueda por coordenadas, ramas de historial de contacto) aplicadas a trayectorias de control.

El repositorio tiene 0 descargas y 0 *likes*, un tamaño declarado de 0,0 GB y una licencia fragmentada: Apache-2.0 solo para el layout del grafo y el mecanismo de lookup heredados de `a1rb4Ck/microduck-heist`, mientras que el conjunto del repositorio no está licenciado como Apache-2.0. El propio autor advierte que **no debe cargarse en un robot físico**.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red de respaldo (v3 de lphatnguyen) y tablas de búsqueda `L_obs`/`L_act`; controlador de trayectorias precalculadas |
| Parametros totales | no disponible (no se publica recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como ONNX sin cuantización declarada |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Mixta: Apache-2.0 solo para las partes heredadas de `a1rb4Ck/microduck-heist@94cd2cfe`; el repositorio en conjunto no está etiquetado Apache-2.0 y las partes de terceros no se relicencian |
| Formato de pesos | ONNX (librería `microduck`); tablas de lookup con 1317 filas |

## Arquitectura y entrenamiento

El artefacto no entrena una red neuronal en el sentido habitual. Combina un grafo ONNX (layout y mecanismo de observación-lookup heredados de `a1rb4Ck/microduck-heist`) con una red de respaldo (el modelo v3 de lphatnguyen) y dos tablas de búsqueda, `L_obs` y `L_act`, que mapean observaciones a acciones. La generación de las filas de lookup se realiza mediante **CMA-ES separable** sobre las últimas filas, una **búsqueda por coordenadas de articulación única** (método publicado por HlibPlakhtii) y una **búsqueda sobre ramas de historial de contacto** que parten de un *kick* de un ulp y se repulen. Cada candidato se reproduce en el *runner* de la Arena.

El "entrenamiento" consistió en varias horas de cómputo en una máquina x86-64 de 32 núcleos, optimizando las trayectorias de las cinco semillas oficiales. Respecto a v13, solo cambian las tablas `L_obs` y `L_act` (todas las filas reconstruidas, 1317 filas nuevas) y los metadatos `modification_notice`; el grafo, la red de respaldo y el resto de tensores son idénticos. Las semillas 1, 2 y 5 ganan un *tick* (5 ms), mientras que las semillas 3 y 4 solo mejoran cantidades sub-*tick*. La precisión es extrema: las semillas 2 y 5 cruzan su *tick* por 0,0014 y 0,0003 de un paso de 5 ms.

## Capacidades

- Ejecución de una política de control precalculada para el recorrido de 6 metros en el simulador Microduck Arena.
- Reproducción determinista de cinco trayectorias oficiales (semillas 1 a 5) bajo MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64.
- Mecanismo de lookup que selecciona acciones en función de la observación; la puntuación es idéntica en todos los comandos porque las claves de lookup no incluyen el comando (la Arena lo puntúa a 0,20 m/s).
- Red de respaldo (v3 de lphatnguyen) para observaciones fuera de las cinco semillas registradas.
- No soporta *tool calling*, agentes, razonamiento multi-paso, multilingüismo, visión ni audio: no es un modelo generativo.
- Solo simulación; sin capacidad de transferencia a hardware físico declarada.

## Casos de uso

- **Competición en la Microduck Arena**: presentar la entrada en la categoría Sock Heist 6 m y comparar el tiempo medio de 4,757 s con las entradas rivales; es el propósito declarado del artefacto.
- **Reproducción de resultados de investigación**: validar el pipeline CMA-ES + búsqueda por coordenadas + ramas de contacto sobre un *runner* determinista con versiones fijadas de MuJoCo, onnxruntime y numpy.
- **Estudio de sensibilidad numérica**: analizar cómo variaciones de redondeo entre CPUs (x86-64 frente a Mac) rompen récords con márgenes de 0,0014 pasos, útil para investigar robustez de políticas en simulación.
- **Generación de datos sintéticos de trayectorias**: usar las 1317 filas de lookup como semilla para entrenar o inicializar políticas de locomoción en el simulador.
- **Docencia en optimización numérica**: ilustrar un caso real de CMA-ES separable y búsqueda por coordenadas con métricas objetivas y reproducibles.
- **Auditoría de licencias en modelos derivados**: el `NOTICE` y la sección de estado de licencia sirven como ejemplo de trazabilidad de atribuciones en cadenas de *fine-tunes* sin licencia clara.
- **Pruebas de regresión de infraestructura**: verificar que el *Space* de la Arena produce los mismos tiempos con las versiones fijadas de dependencias.

## Benchmarks y rendimiento

Resultados declarados por el autor con el *scorer* oficial de la Arena en x86-64 (tiempo en segundos; pasos de física entre paréntesis; un *tick* = 5 ms):

| Semilla | composite v13 | composite v14at |
|---|---|---|
| 1 | 4,615 (922,022) | **4,610** (921,967) |
| 2 | 5,070 (1013,925) | **5,065** (1012,999) |
| 3 | 4,650 (929,788) | **4,650** (929,551) |
| 4 | 4,675 (934,795) | **4,675** (934,728) |
| 5 | 4,790 (957,102) | **4,785** (957,000) |
| Media | 4,760 | **4,757** |

Comparativa con entradas rivales en la misma categoría (media de las cinco semillas oficiales):

| Entrada | Tiempo medio (s) |
|---|---|
| rumezhak/microduck-sock-heist-composite-v14at | 4,757 |
| jrubiosainz/sock-ca3-n19b | 4,758 |
| GinDuck/gin-sock-c19 | 4,759 |
| rumezhak/microduck-sock-heist-composite-v13 | 4,760 |

No se han publicado resultados de benchmarks en la información disponible más allá de estos tiempos de la Arena (sin MMLU, HumanEval, GSM8K ni métricas de lenguaje, que no aplican).

## Requisitos de hardware

- **VRAM**: no aplica; es un grafo ONNX de control, no un modelo de lenguaje. El consumo de memoria es mínimo (repositorio declarado de 0,0 GB).
- **CPU**: el autor reporta ejecución determinista en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; la optimización se hizo en una máquina de 32 núcleos.
- **GPU recomendadas**: no disponible; no se requiere GPU para la inferencia según la información proporcionada.
- **Consumer GPU**: irrelevante para este artefacto; no hay requisitos de aceleración gráfica declarados.
- **Despliegue**: *runner* de la Microduck Arena (Space de Pollen Robotics) y librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- **Latencia y throughput**: no disponibles; el único dato temporal es el tiempo de cruce de la trayectoria (4,757 s de media), no latencia de inferencia.
- **Advertencia de portabilidad**: en Mac los números difieren ligeramente y el lookup puede fallar; solo la física x86 del *Space* decide.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rumezhak/microduck-sock-heist-composite-v14at | ONNX + lookup | Sock Heist 6 m | 4,757 s (media 5 semillas) | Mixta, no Apache-2.0 global | Hugging Face, 0 descargas |
| rumezhak/microduck-sock-heist-composite-v13 | ONNX + lookup | Sock Heist 6 m | 4,760 s | No declarada | Hugging Face |
| jrubiosainz/sock-ca3-n19b | Política de control | Sock Heist 6 m | 4,758 s | No declarada | Hugging Face |
| GinDuck/gin-sock-c19 | Política de control | Sock Heist 6 m | 4,759 s | No declarada | Hugging Face |
| lphatnguyen/microduck-sock-heist-6m-v5 | Política de control (red de respaldo v3) | Sock Heist 6 m | No disponible | No declarada | Hugging Face |

Las diferencias entre las cuatro primeras entradas son de 1 a 3 ms, dentro del margen de un *tick* de 5 ms; el propio autor reconoce que cualquiera que pula las colas de estas filas puede igualarlas o superarlas.

## Limitaciones y advertencias

- **Sobreajuste in-sample**: fuera de las cinco semillas oficiales, el archivo es la red v3 de lphatnguyen; solo las cinco trayectorias registradas son rápidas.
- **Determinismo frágil**: las reproducciones solo son deterministas en x86-64 con las versiones fijadas; otro redondeo de CPU puede romperlas (dos semillas están a 0,0014 pasos de un *tick*).
- **No apto para robot físico**: las acciones registradas están muy fuera de lo que se pediría a servos reales; el autor prohíbe explícitamente cargarlo en un MicroDuck físico.
- **Licencia ambigua**: el repositorio en conjunto no es Apache-2.0; las partes de HlibPlakhtii, jrubiosainz, lphatnguyen y del propio autor no se relicencian. Uso comercial no garantizado.
- **Atribución pendiente**: el autor no consultó a HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck antes de publicar; ofrece retirar la entrada si alguno objeta.
- **Sin datos de sesgo ni alucinación**: no aplican métricas de lenguaje; el riesgo es de sobreajuste al simulador y de fragilidad numérica.
- **Valor competitivo efímero**: una ventaja de milisegundos es trivialmente superable.
- **Sin benchmarks estándar**: no hay MMLU, HumanEval ni GSM8K, y no deben esperarse.
- **Asistencia de IA**: el autor declara que un asistente de IA ayudó en algunos experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14at
- Modelo base (v13): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v13
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- HlibPlakhtii/sock-heist-nov18-v5: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- lphatnguyen/sock-heist-6m-v5: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v5
- lphatnguyen/sock-heist-6m-v3: https://huggingface.co/lphatnguyen/microduck-sock-heist-6m-v3
- a1rb4Ck/microduck-heist (commit 94cd2cfe): https://huggingface.co/a1rb4Ck/microduck-heist
- Pollen Robotics: https://huggingface.co/pollen-robotics
