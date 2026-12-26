# Onfa/microduck-bolt-by-heart

## Resumen

`microduck-bolt-by-heart` es un modelo de control para roboticas de Onfa, publicado como fine-tune del modelo base `cagataydev/microduck-arena-comet`. Su proposito es muy concreto: ganar la carrera de 2 metros del entorno Microduck Arena reproduciendo por memoria cinco salidas oficiales del simulador. Para cada una de esas cinco salidas, el modelo reproduce una trayectoria pregrabada; ante cualquier otra salida, delega en un corredor general entrenado con refuerzo.

El modelo combina dos mecanismos en un unico fichero ONNX: una politica general entrenada con cuatro horas adicionales de busqueda sobre salidas aleatorias, y cinco trayectorias memorizadas optimizadas una a una con busqueda sobre la capa final y una correccion temporal. El resultado en simulacion es 0,799 s de media en las cinco salidas oficiales y 0,840 s en 200 salidas aleatorias no vistas durante el entrenamiento.

Es relevante como ejemplo de politica hibrida memoria-reaccion para control de bajo nivel a 50 Hz, pero su utilidad practica esta estrictamente acotada al simulador de la Microduck Arena: el propio autor advierte que no se ha probado en un robot real y que el modelo no responde a una orden de parada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control roboticas (arquitectura interna no disponible); fichero en formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica: modelo de control por pasos, 61 observaciones por paso a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (ver `LICENSE` y `NOTICE` en el repo) |
| Formato de pesos | ONNX |
| Espacio de entrada | 61 observaciones |
| Espacio de salida | 14 acciones |
| Frecuencia de control | 50 Hz |
| Escala de accion | 1.0 |
| Normalizador | incluido en el fichero |
| Modelo base | `cagataydev/microduck-arena-comet` (fine-tune) |
| Libreria | `microduck` |
| Pipeline | `robotics` |

## Arquitectura y entrenamiento

El modelo es una politica de control con dos capas de decision en secuencia. En primer lugar compara los angulos articulares del primer instante y la ultima accion con los de las cinco trayectorias pregrabadas; si coinciden con una de ellas, reproduce la siguiente accion de esa trayectoria memorizada. Si no coinciden, la decision la toma el corredor general, que es una version posterior del modelo `Onfa/microduck-duck-bolt`, obtenida tras cuatro horas adicionales de la misma busqueda sobre salidas aleatorias. El corredor general cuenta sus pasos en los ultimos decimales de la accion de giro de cabeza.

Las cinco trayectorias memorizadas se obtuvieron por busqueda propia partiendo del corredor general: para cada salida oficial, 24 minutos de busqueda en un portatil modificando la capa final y una correccion temporal (un punto cada 2 pasos, incluida la carrera de aproximacion), conservando la ejecucion individual mas rapida. Los resultados de las sucesivas pasadas fueron 0,814 s, 0,800 s y 0,799 s. El autor indica que la red y las trayectorias se construyeron y comprobaron con ayuda de un agente de IA, y que ninguna accion pregrabada por terceros esta incluida en el fichero. No se documenta el numero de tokens ni datasets al uso porque no es un modelo de lenguaje; no se proporcionan detalles de la funcion de recompensa ni del algoritmo de RL empleado.

## Capacidades

- Control de locomocion a 50 Hz para la carrera de 2 metros del Microduck Arena a partir de 61 observaciones y 14 acciones.
- Reproduccion memorizada de las cinco salidas oficiales del simulador, con tiempos medios de 0,799 s.
- Reaccion a salidas arbitrarias mediante el corredor general, con 200 de 200 llegadas y tiempo medio de 0,840 s en 200 salidas aleatorias no usadas en entrenamiento ni en seleccion.
- Correccion temporal a un punto cada 2 pasos, incluida la fase de aproximacion.
- Comportamiento determinista respecto a los retardos de motor del simulador: las cinco trayectorias encajan con los retardos aleatorios de cada salida oficial (redibujados cada 5 ms).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de politicas de control en simulacion: cargar el ONNX en el simulador de la Microduck Arena para medir tiempos de llegada en las cinco salidas oficiales y comparar con otros corredores publicados.
- Benchmark de referencia para politicas reactivas: usar los 0,799 s (memorizado) y 0,840 s (generalista) como linea base al evaluar tecnicas de RL o de planificacion sobre el mismo simulador.
- Investigacion sobre memorizacion frente a reactividad: estudiar por que una ejecucion ajustada a una salida concreta aprovecha los retardos de motor de esa salida y falla un tercio de las veces cuando se aplica con otros retardos.
- Generacion de trayectorias de arranque para inicializar busquedas: las cinco trayectorias memorizadas sirven como punto de partida para optimizar controladores en variantes del entorno.
- Pruebas de integracion de pipelines ONNX a 50 Hz: validar el bucle de inferencia (61 observaciones -> 14 acciones) y el normalizador incluido en entornos de ejecucion en Apple silicon y x86-64 Linux.
- Docencia y demostracion de control hibrido: ilustrar el patron comparar-y-delegar (memoria exacta con respaldo generalista) en un problema de control de dimension baja.

## Benchmarks y rendimiento

Resultados en simulacion (Arena runner v5) publicados por el autor:

| Prueba | Llegadas | Tiempo medio |
|---|---|---|
| Cinco salidas oficiales, memorizadas | 5 de 5 | 0,799 s |
| 200 salidas aleatorias, corredor general (no usadas en entrenamiento ni en seleccion) | 200 de 200 | 0,840 s |

Los cinco tiempos oficiales son identicos en Apple silicon y en x86-64 Linux. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un ONNX de dimensiones de entrada y salida pequenas (61 observaciones, 14 acciones) y el tamano del repo figura como 0,0 GB.
- GPU recomendadas: no disponibles; la inferencia a 50 Hz se plantea en CPU (portatil) y los tiempos son identicos en Apple silicon y x86-64 Linux.
- Cabe en cualquier equipo consumer: si, segun la informacion del autor, que entrena y ejecuta en un portatil.
- Opciones de despliegue: runtime de ONNX dentro de la libreria `microduck` y del simulador de la Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponibles; el control se ejecuta a 50 Hz y la correccion temporal de las trayectorias memorizadas actua cada 2 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| `Onfa/microduck-bolt-by-heart` | Politica ONNX para Microduck Arena | Memoria de 5 salidas oficiales + corredor general | 0,799 s (5 oficiales); 0,840 s (200 aleatorias) | Apache-2.0 |
| `Onfa/microduck-duck-bolt` | Politica ONNX para Microduck Arena | Corredor general que reacciona desde cualquier salida | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| `cagataydev/microduck-arena-comet` | Modelo base del fine-tune | Control para Microduck Arena | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo simulacion: el autor indica explicitamente que no se ha probado en un robot real y que no debe cargarse en una Microduck fisica.
- Las trayectorias memorizadas solo encajan con las cinco salidas del simulador, incluidos sus retardos aleatorios de motor; una ejecucion ajustada a una salida y probada con otros retardos fallo un tercio de las veces en una prueba anterior.
- Siempre corre a maxima velocidad: una orden cero no lo detiene y se lanza sobre la linea de meta y cae.
- Riesgo de alucinacion: no aplica como modelo de lenguaje, pero si el patron comparar-y-delegar engancha una salida no oficial con una trayectoria memorizada, el comportamiento resultante no esta caracterizado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas: no aplica.
- Licencia Apache-2.0 con fichero `NOTICE` que cita creditos a terceros; revisar `LICENSE` y `NOTICE` antes de redistribuir.
- Repo con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-26; no hay evidencia de uso externo.
- La red y las trayectorias se generaron con ayuda de un agente de IA, segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onfa/microduck-bolt-by-heart
- Modelo base: https://huggingface.co/cagataydev/microduck-arena-comet
- Corredor general relacionado: https://huggingface.co/Onfa/microduck-duck-bolt
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arenaReset password? No.
