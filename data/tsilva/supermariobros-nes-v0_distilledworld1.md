# tsilva/SuperMarioBros-Nes-v0_DistilledWorld1

## Resumen

SuperMarioBros-Nes-v0_DistilledWorld1 es una política de aprendizaje por refuerzo destilada para el videojuego Super Mario Bros. de NES, desarrollada por el usuario tsilva dentro del ecosistema GradLab. No es un modelo de lenguaje: se trata de un agente entrenado para jugar los cuatro niveles del Mundo 1 del juego original, empaquetado como un artefacto de inferencia que se carga con la herramienta `gradlab play`.

El modelo resuelve un problema concreto de destilación de políticas: consolidar en una única política condicionada por fase (stage-conditioned) el comportamiento de cuatro expertos independientes, uno por nivel, entrenados previamente. Los datos de entrenamiento provienen de trayectorias exitosas recogidas con entre 0 y 30 no-ops aleatorios en el reinicio, una técnica de aumento de datos que diversifica los estados iniciales.

Es relevante para investigadores en RL y reproducción de entornos porque documenta resultados de generalización medibles (tasa de superación por nivel sobre 128 episodios) y porque el autor publica la procedencia exacta del entrenamiento: identificador de ejecución, hash SHA-256 de los pesos, número de actualizaciones y configuración de muestreo. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL destilada; no se especifica la red neuronal subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; entrada basada en observaciones del emulador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | Paquete `model.zip` con `student.json` y pesos binarios; carga mediante `gradlab` |
| Libreria | `gradlab` |
| Pipeline | `reinforcement-learning` |
| Tamano del repositorio | 0.0 GB |
| Entorno | Super Mario Bros. NES, Mundo 1 (niveles 1-1 a 1-4) |
| Entrenamiento | 14.500 actualizaciones; pesos seleccionados en la actualización 10.000; temperatura de muestreo 0.5 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de red de la política (capas, tipo de encoder visual, función de valor, etc.). Lo que sí se documenta es el proceso: se destiló offline una política estudiante única, condicionada por fase, a partir de cuatro políticas expertas correspondientes a los niveles 1-1, 1-2, 1-3 y 1-4. Las trayectorias de entrenamiento se recogieron con entre 0 y 30 no-ops aleatorios en el reinicio, lo que introduce variabilidad en el estado inicial y presumiblemente mejora la robustez del estudiante.

El entrenamiento consistió en una única ejecución de ajuste con 14.500 actualizaciones; los pesos finales se seleccionaron a partir de la actualización 10.000, con temperatura de muestreo 0.5. El paquete incluye `recipe.yaml`, que fija las identidades de los expertos y el contrato de reproducción, con max-pooling de fotogramas activado para coincidir con las observaciones de entrenamiento. La corrección de exportación preserva los bytes exactos de los pesos. La ejecución de procedencia es `gradlab-3606505193aa3018a05e678a777bf560` y el SHA-256 de los pesos es `45b60ab08351d8065fa91efb3f44b17e30a023d5252443003eb18b170fda1b4a`.

## Capacidades

- Jugar los cuatro niveles del Mundo 1 de Super Mario Bros. de NES mediante una política única condicionada por fase.
- Generalización a reinicios estocásticos: el estudiante se evaluó con no-ops aleatorios en el reinicio y sobre arranques aislados por nivel.
- Ejecución de partidas continuas desde 1-1 con tres vidas, alcanzando niveles posteriores dentro de la misma partida.
- Carga reproducible de pesos con verificación de integridad mediante hash y comprobación de recuentos en `student.json`.
- Reproducción visual: el paquete incluye `replay.mp4` con una partida representativa de superación de 1-1.
- No soporta tool calling, function calling, agentes multi-paso fuera del juego, ni capacidades multilingües o multimodales más allá de la observación del emulador.

## Casos de uso

- Investigación en destilación de políticas: el modelo sirve como caso de estudio reproducible de destilación offline de múltiples expertos en un único estudiante condicionado por fase, con métricas de superación por nivel y procedencia documentada.
- Reproducción de experimentos de RL: el hash de pesos, el identificador de ejecución y `recipe.yaml` permiten verificar resultados y comparar variantes de destilación sobre el mismo panel de evaluación.
- Benchmark de entornos NES: puede usarse como línea base de agente entrenado para Super Mario Bros. Mundo 1 frente a políticas entrenadas con RL online, gracias a sus recuentos de superación sobre 128 episodios por nivel.
- Docencia y demostraciones: la carga con `gradlab play` y el vídeo `replay.mp4` facilitan mostrar el comportamiento de una política destilada en un entorno clásico sin necesidad de reentrenar.
- Estudio de robustez ante condiciones iniciales: la evaluación con 0–30 no-ops aleatorios permite analizar cómo afecta la variabilidad del reinicio al rendimiento de una política destilada.
- Verificación de pipelines de exportación: el contrato de reproducción con max-pooling de fotogramas y la corrección de exportación sirven para validar herramientas de empaquetado de políticas en GradLab.
- Análisis de generalización entre fases: los resultados por nivel (por ejemplo, 126/128 en 1-3 frente a 120/128 del experto) permiten estudiar cuándo el estudiante supera al experto correspondiente.

## Benchmarks y rendimiento

Resultados de superación en rollouts estocásticos de validación desde arranques aislados por nivel, sobre 128 episodios por nivel:

| Nivel | Superaciones del estudiante | Superaciones del experto |
|---|---:|---:|
| 1-1 | 44 / 128 | 127 / 128 |
| 1-2 | 46 / 128 | 123 / 128 |
| 1-3 | 126 / 128 | 120 / 128 |
| 1-4 | 128 / 128 | 128 / 128 |

En partidas continuas desde 1-1 con tres vidas (64 intentos): el estudiante alcanzó 1-2 en 28 intentos, 1-3 en 20 y 1-4 en 13, y completó el Mundo 1 en dos ocasiones. El autor indica que la aceptación de GradLab estaba desactivada durante estas pruebas y califica los resultados como experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la arquitectura de la red no se especifica.
- GPU recomendadas: no disponibles. Al tratarse de una política para un emulador de NES, es plausible que la inferencia sea ligera, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: `gradlab play` con una ROM de Super Mario Bros. NES propia y una instalación de GradLab con el cargador de políticas destiladas.
- Latencia y throughput: no disponibles.
- Requisito adicional: se necesita una ROM legal del juego; el modelo no incluye el juego.

## Comparativa con modelos similares

| Modelo | Entorno | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_DistilledWorld1 (tsilva) | Super Mario Bros. NES, Mundo 1 | No disponible | No aplica | 44/46/126/128 superaciones por nivel sobre 128 | No disponible | Hugging Face, 0 descargas |
| Políticas expertas del mismo autor | Nivel individual del Mundo 1 | No disponible | No aplica | 127/123/120/128 superaciones por nivel sobre 128 | No disponible | Referenciadas en `recipe.yaml`, no publicadas como artefactos independientes en la información disponible |
| Otros agentes de RL para NES | Varios juegos NES | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: la política solo cubre el Mundo 1 de Super Mario Bros. NES; no se documenta comportamiento en otros mundos ni en otras versiones del juego.
- Resultados calificados como experimentales por el autor, con la aceptación de GradLab desactivada durante las pruebas.
- Caída notable de rendimiento frente al experto en 1-1 (44/128 frente a 127/128) y en 1-2 (46/128 frente a 123/128); el estudiante solo supera al experto en 1-3.
- Baja tasa de finalización completa: dos superaciones del Mundo 1 en 64 intentos continuos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; el modelo no incluye el juego y su uso está sujeto a la legalidad de la ROM.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento general, y no soporta tool calling.
- Sin datos publicados sobre arquitectura de red, número de parámetros, cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue.
- Sesgos conocidos: no documentados; al estar entrenado sobre trayectorias de expertos con no-ops aleatorios, su comportamiento puede estar sobreajustado a la distribución de estados de esos expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_DistilledWorld1
- Instrucciones de instalación de GradLab (commit referenciado): https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
