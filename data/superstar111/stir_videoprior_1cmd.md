# Superstar111/stir_videoprior_1cmd

## Resumen

`Superstar111/stir_videoprior_1cmd` es una política de visión-lenguaje-acción (VLA) basada en π0.5, ajustada con la librería openpi de Physical Intelligence para un brazo robótico YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. El modelo ejecuta en un único episodio la cadena completa de tareas "coger la cuchara, recoger garbanzos, verterlos en la olla y remover", bajo una única instrucción de lenguaje natural.

El entrenamiento se realizó exclusivamente en simulación a partir de 300 trayectorias generadas por un agente de código (baseline "Video + agent-extracted semantic priors", sesión `staged-videos-personal-b`), con 166.925 fotogramas a 10 Hz y resolución 284x160. El autor lo presenta explícitamente como un baseline metodológico: muestra qué aprende una política a partir de lo que un agente de código entrega, y no está destinado al robot real bajo la regla de agarre del laboratorio.

Su relevancia es doble: por un lado, documenta con métricas muy detalladas los fallos estructurales del dataset entregado (agarre en puño cerrado, sin cierre de pulgar alrededor del mango, con 0 de 300 episodios superando el test de power grasp); por otro, sirve como referencia reproducible para evaluar pipelines de generación sintética de datos robóticos con agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, ajuste fino con openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción única en inglés: "pick up the spoon, scoop the beans, pour them into the pot and stir") |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamaño del repositorio: 12,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π0.5 (policy VLA de Physical Intelligence) mediante el framework openpi, orientado a control robótico de un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. La entrada combina observaciones visuales (cámaras head, wrist y cam1, a 284x160 y 10 Hz) con una instrucción textual única; la salida son las consignas articulares (joint targets) que el simulador aplica.

Los datos de entrenamiento son 300 trayectorias entregadas por un agente de código el 25 de noviembre de 2026, generadas con 20 vídeos de demostración humana y priors semánticos extraídos de esos vídeos. El agente escribió sus propios controladores (una única versión, `food_gentle`, produjo los 300 ficheros) y registró 788 episodios completos, 740 de ellos considerados exitosos por su propia comprobación. Las imágenes se renderizaron a partir de los estados originales registrados por el agente (pose de cada cuerpo y ángulos articulares, sin replay físico), con 166.925 fotogramas en total (episodios de 538 a 568 pasos, mediana 559), de los cuales 160.925 son filas de entrenamiento. La instrucción de lenguaje se asignó en postproceso, ya que los ficheros entregados no contenían texto.

Un detalle técnico relevante: los controladores del agente leían del simulador las poses de la cuchara, los garbanzos y los recipientes (estado privilegiado), algo que una política basada solo en cámara no puede hacer. Esto condiciona la transferibilidad del modelo a entornos reales.

## Capacidades

- Ejecución de cadenas largas de tareas manipulativas en un solo episodio: coger la cuchara de su soporte, recoger garbanzos, verterlos en la olla y remover.
- Condicionamiento por lenguaje natural con una instrucción única para todo el episodio.
- Control de un brazo de 28 articulaciones (YAM Ultra 2 + mano Sharpa Wave) mediante consignas articulares.
- Política de visión pura en inferencia (cámaras head, wrist y cam1), aunque entrenada sobre estados privilegiados del simulador.
- Operación únicamente en simulación: no se ha probado en el robot real.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Evaluación de pipelines de datos sintéticos con agentes de código: el modelo sirve como referencia para medir qué calidad de política se obtiene a partir de trayectorias generadas automáticamente, comparando métricas de agarre y de remoción entre conjuntos de datos.
- Análisis de agarre en simulación: las métricas del autor (posición del puño a 62,6 mm del extremo del mango, fuerza de agarre de 45,78 N, ángulo pulgar-dedos de 162,7 grados) permiten usar el modelo para validar reglas de agarre tipo power grasp antes de desplegar en hardware.
- Estudio de transferencia sim-a-real: al ser un baseline entrenado solo en simulación, resulta adecuado para experimentos controlados sobre brechas de dominio antes de invertir en recogida de datos reales.
- Benchmark de remoción de objetos granulares: la métrica de desplazamiento de garbanzos durante el remover (mediana de 6,96 mm por episodio, máximo de 25,16 mm) permite comparar controladores de remoción en entornos simulados.
- Docencia e investigación en VLA: el repositorio documenta con detalle el proceso completo (datos, renderizado, verificación de sha256, análisis de agarre), lo que lo convierte en material de estudio para cursos sobre robótica basada en aprendizaje.
- Reproducción de baselines openpi: al estar ajustado con openpi, puede integrarse en pipelines de experimentación que comparen variantes de π0.5 sobre el mismo simulador y conjunto de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos son métricas de simulación del propio autor sobre los 300 episodios entregados, comparadas con el primer conjunto de la sesión (`contact_front`, 189 episodios):

| Medida | Conjunto entregado (`food_gentle`, 300) | Primer conjunto (`contact_front`, 189) |
|---|---|---|
| Centro del puño respecto al extremo del mango | 62,6 mm [62; 64,3] | 62,7 mm [62; 63,84] |
| Extremo libre del mango (regla 5-20 mm) | 10,1 mm [9,6; 11,8] | 10,1 mm [9,6; 11,42] |
| Pulgar vs índice alrededor del mango | 170,9 grados [170,69; 171,1] | 170,8 grados [170,6; 171] |
| Fuerza del pulgar vs fuerza neta de los dedos | 162,7 grados [158,3; 163,1] | 162,5 grados [157,98; 163] |
| Fuerza de agarre en sujeción | 45,78 N [45,53; 46,04] | 45,76 N [45,506; 46,014] |
| Power grasp (las tres condiciones en >= 80 % de la sujeción) | 0 de 300 | 0 de 189 |
| Deslizamiento al final del episodio | 5,525 mm, 4,2 grados | 5,71 mm, 4,08 grados |
| Remover: mediana de desplazamiento de garbanzos por episodio | 6,96 mm [3,96; 10,37] | 0,01 mm [0,01; 0,1] |
| Remover: mayor desplazamiento de garbanzos por episodio | 25,16 mm [20,26; 28,3] | 0,3 mm [0,02; 2,27] |
| Episodios con un garbanzo desplazado >= 5 mm | 300 de 300 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota superior del espacio en disco necesario para los pesos, pero no se especifica el tamaño de parámetros ni la cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el modelo está asociado a openpi (repositorio de Physical Intelligence), pero la model card no documenta comandos ni servidores de inferencia concretos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; no se han publicado parámetros, contexto ni benchmarks de alternativas en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| `Superstar111/stir_videoprior_1cmd` | no disponible | no disponible | métricas de simulación del autor (ver tabla anterior) | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación: no se ha ejecutado en el robot real.
- El agarre no cumple la regla de power grasp del laboratorio: 0 de 300 episodios superan el test; el pulgar empuja contra los dedos (163 grados) en lugar de cerrarse alrededor del mango.
- Los controladores del agente usaban estado privilegiado del simulador (poses de cuchara, garbanzos y recipientes); una política basada solo en cámara no puede acceder a esa información, lo que limita la transferencia.
- El 2,1 % de los fotogramas (3.490 de 166.925) corresponden a la sujeción final estática del episodio, con mediana de 6,0 fotogramas por episodio y hasta 31.
- La instrucción de lenguaje es única y fija para todos los episodios; no hay evidencia de generalización a otras órdenes.
- El modelo es un baseline metodológico, no un sistema listo para producción.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; la única instrucción documentada está en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Superstar111/stir_videoprior_1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
