# rumezhak/microduck-roller-composite-v2c

## Resumen

`rumezhak/microduck-roller-composite-v2c` es una política de control para robótica simulada, presentada como entrada en la categoría de 2 metros Roller Sprint de la Microduck Arena, un entorno de competición con el robot MicroDuck de Pollen Robotics. El modelo pertenece a la librería `microduck` y se distribuye en formato ONNX, con pipeline declarado de robótica.

Se trata de un finetune de `rumezhak/microduck-roller-composite-v2b` en el que se han vuelto a buscar las trayectorias de los seeds 1, 2 y 5 mediante una búsqueda asistida por IA, logrando un tiempo medio oficial de 0,883 s sobre los cinco seeds oficiales (5/5 finalizados), medido con el scorer de la Arena (`microduck-arena` 0.7.0) en x86-64. No es una mejora en la tabla de clasificación: los tiempos por seed y la media son idénticos a los de v2b, ya que solo cambiaron los cruces dentro de los pasos de 5 ms del simulador. La mejor media pública conocida en el momento de la publicación es 0,882 s (jrubiosainz).

El interés de este repositorio es metodológico y de trazabilidad: documenta un proceso de búsqueda sobre trayectorias propias, con verificación mediante repetición de secuencias y registro de observaciones, y deja explícito el linaje de pesos y la situación de licencias de cada componente. No es un modelo de lenguaje ni de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX con red neuronal y tablas de búsqueda de observaciones (`L_obs`) y acciones (`L_act`); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | No disponible como licencia global del repositorio; Apache-2.0 se aplica solo a las partes que la portan (layout del grafo y mecanismo de búsqueda de observaciones de `a1rb4Ck/microduck-roller-2m@b98dc525` y las modificaciones propias), con avisos en `LICENSE-apache-2.0.txt` y `NOTICE` |
| Formato de pesos | ONNX (con metadatos y tablas de lookup `L_obs` y `L_act` de 347 filas) |

## Arquitectura y entrenamiento

La política combina un grafo ONNX con una red neuronal y un mecanismo de búsqueda en tabla: durante la ejecución se consultan observaciones en `L_obs` y se devuelven acciones de `L_act`. El grafo, la red, la máscara, la tolerancia y el resto de tensores son idénticos a los de `microduck-roller-composite-v2b`; respecto a esa versión solo cambian las tablas `L_obs` y `L_act` (347 filas en ambos casos) y la entrada de metadatos `modification_notice`. El linaje completo pasa por `HlibPlakhtii/microduck-roller-quicksilver-v2`, `jrubiosainz/microduck-game-roller-remix12` y `a1rb4Ck/microduck-roller-2m`.

El proceso de entrenamiento descrito no es un ajuste por gradiente convencional: se sigue la ejecución de un arranque etapa por etapa con una penalización por adelantarse a la trayectoria de referencia, se prueban los finales de las cinco ejecuciones sobre esa trayectoria y se busca el tiempo de línea de meta mediante múltiples búsquedas de covarianza cortas en paralelo, ordenadas por el tiempo de cruce interpolado entre pasos del simulador. Sobre patines, la ventaja inicial se pierde en las zancadas posteriores, de modo que solo se desplazaron los cruces dentro de los pasos de 5 ms. Las secuencias se revalidaron en x86-64 registrando de nuevo las observaciones en el runner de la Arena y el fichero final se puntuó con el scorer oficial. Un asistente de IA (Claude) construyó las herramientas y ejecutó las búsquedas.

## Capacidades

- Control locomotriz simulado para la prueba de 2 metros Roller Sprint de la Microduck Arena, con patinaje sobre ruedas.
- Reproducción determinista de cinco trayectorias oficiales (seeds 1 a 5) mediante búsqueda en tabla de observaciones y acciones.
- Cruce de meta con tiempo medio de 0,883 s y 5/5 ejecuciones finalizadas según el scorer oficial.
- Inferencia vía ONNX Runtime (validada con `onnxruntime` 1.24.4) sobre el simulador MuJoCo 3.10.0.
- Integración con el flujo de puntuación `python -m arena.cli score` de `microduck-arena` 0.7.0.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas de locomoción en simulación: se carga el ONNX en el runner de la Arena y se ejecuta en los cinco seeds oficiales para obtener tiempos por seed y media con el scorer oficial.
- Reproducción de experimentos de búsqueda: sirve como referencia para validar pipelines que combinan red neuronal con tablas de lookup de observaciones y acciones.
- Estudio de búsqueda de tiempo de cruce en entornos con pasos discretos: documenta cómo se interpolan cruces dentro de pasos de 5 ms y cómo se ordenan búsquedas de covarianza paralelas.
- Análisis de robustez numérica: permite comprobar cómo el redondeo en coma flotante de otra máquina puede romper la coincidencia bit a bit de la observación y devolver el control a la red.
- Benchmarking de entornos y versiones: útil para comparar resultados entre versiones de MuJoCo, onnxruntime y numpy bajo el mismo scorer.
- Trazabilidad de licencias en modelos derivados: el repositorio ejemplifica cómo separar componentes con Apache-2.0 de componentes sin licencia declarada mediante `NOTICE` y ficheros de licencia.
- Docencia sobre políticas híbridas tabla-red en control: caso concreto de sustitución de filas de acción para modificar el instante de cruce sin cambiar la red.

## Benchmarks y rendimiento

| Seed | roller-composite-v2b (s) | Mejor público, jrubiosainz (s) | Este fichero (s) | Origen de la ejecución |
|---|---|---|---|---|
| 1 | 0.885 | 0.885 | 0.885 | Ejecución propia de v2b, rebuscada |
| 2 | 0.880 | 0.875 | 0.880 | Ejecución propia de v2b, rebuscada |
| 3 | 0.880 | 0.880 | 0.880 | Sin cambios |
| 4 | 0.890 | 0.890 | 0.890 | Sin cambios |
| 5 | 0.880 | 0.880 | 0.880 | Ejecución propia de v2b, rebuscada |
| Media | 0.883 | 0.882 | 0.883 | |

Resultados medidos con el scorer de la Arena (`microduck-arena` 0.7.0) en x86-64 Linux, MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1. No hay otros benchmarks (MMLU, HumanEval, GSM8K y similares) porque no es un modelo de lenguaje. Las cifras son in-sample: la tabla de lookup solo reproduce las ejecuciones de los cinco seeds oficiales y exige coincidencia bit a bit de la observación.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, por lo que la política es de muy baja huella y cabe en CPU.
- GPU recomendadas: no disponibles; la validación publicada se hizo en x86-64 sin indicar GPU.
- GPU de consumo: no se especifica ninguna; por tamaño, no requiere GPU dedicada.
- Despliegue: ONNX Runtime (versión validada 1.24.4) sobre el runner de la Arena y MuJoCo 3.10.0; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de finalización de la prueba (0,883 s de media) y la resolución temporal del simulador (pasos de 5 ms).
- Entorno validado únicamente en x86-64 Linux (MuJoCo 3.10.0, onnxruntime 1.24.4, numpy 2.4.1).

## Comparativa con modelos similares

| Modelo | Relación | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `rumezhak/microduck-roller-composite-v2c` | Este fichero | 0.883 | Sin licencia global; Apache-2.0 solo en partes indicadas | Hugging Face, 0 descargas, 0 likes |
| `rumezhak/microduck-roller-composite-v2b` | Modelo base directo | 0.883 | No disponible | Hugging Face |
| `jrubiosainz` (mejor público citado) | Mejor media pública conocida | 0.882 | No disponible | Hugging Face |
| `HlibPlakhtii/microduck-roller-quicksilver-v2` | Origen de las cinco trayectorias | No disponible | Sin licencia declarada | Hugging Face |
| `jrubiosainz/microduck-game-roller-remix12` | Red y tablas que finetea la línea | No disponible | No disponible | Hugging Face |
| `a1rb4Ck/microduck-roller-2m` | Grafo y mecanismo de lookup base | No disponible | Apache-2.0 en las partes indicadas | Hugging Face |

## Limitaciones y advertencias

- Las métricas son in-sample: la búsqueda en tabla reproduce únicamente las ejecuciones de los cinco seeds oficiales; no hay generalización demostrada a seeds no vistos.
- Fragilidad numérica: la coincidencia exige la observación bit a bit, por lo que el redondeo en coma flotante de otra máquina puede romper la repetición y devolver el control del seed a la red neuronal.
- Validado solo en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; otros entornos no están verificados.
- Simulación únicamente: el autor advierte explícitamente de que no se cargue en un MicroDuck físico, porque las acciones registradas superan ampliamente lo que se pediría a servos reales.
- Licencias: el repositorio en conjunto no está etiquetado como Apache-2.0; Apache-2.0 cubre solo el layout del grafo y el mecanismo de lookup de `a1rb4Ck/microduck-roller-2m@b98dc525` y las modificaciones propias. `HlibPlakhtii/microduck-roller-quicksilver-v2` no declara licencia y el autor no pidió permiso; el autor se compromete a retirar el repositorio si algún autor lo solicita mediante una discusión.
- Uso comercial: no disponible; la ausencia de licencia global y la presencia de componentes sin licencia declarada impiden asumir permisos de uso comercial.
- Sin datos de sesgo, alucinación o multilingüismo aplicables, al no tratarse de un modelo de lenguaje; el repositorio no declara idiomas soportados.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de uso ni de reproducibilidad independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-roller-composite-v2c
- Modelo base: https://huggingface.co/rumezhak/microduck-roller-composite-v2b
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Origen de trayectorias: https://huggingface.co/HlibPlakhtii/microduck-roller-quicksilver-v2
- Red y tablas de la línea: https://huggingface.co/jrubiosainz/microduck-game-roller-remix12
- Grafo y mecanismo de lookup: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
