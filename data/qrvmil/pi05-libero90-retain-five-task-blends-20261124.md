# qrvmil/pi05-libero90-retain-five-task-blends-20261124

## Resumen

`qrvmil/pi05-libero90-retain-five-task-blends-20261124` es un repositorio de investigación publicado por el usuario qrvmil que contiene mezclas (blends) de pesos de cinco especialistas de robótica derivados del modelo base pi0.5 de OpenPI, ajustados de forma independiente sobre tareas del benchmark LIBERO-90. El artefacto no es un modelo entrenado desde cero, sino un experimento de model merging: 62 blends en FP32, 6 controles y 23.800 episodios de evaluación sobre las tareas 0, 9, 14, 46, 47, 19 y 59 de LIBERO-90 con semilla 42 y 50 ensayos por tarea y modelo.

El objetivo declarado es estudiar la retención simultánea de múltiples especialistas (una extensión de RETAIN, no una reproducción de adaptación continua secuencial), con la contribución de SFT dividida por igual entre los especialistas incluidos. El autor indica explícitamente que es un experimento en curso y que no reclama resultados finales.

Su relevancia es acotada: sirve como material de referencia para quienes investigan combinación de pesos en modelos de visión-lenguaje-acción (VLA) para manipulación robótica, no como un modelo listo para producción. El repositorio ocupa 931,3 GB, lo que refleja los múltiples checkpoints en FP32 almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de pi0.5 de OpenPI; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los blends se publican en FP32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 931,3 GB; presumiblemente checkpoints de OpenPI/JAX, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `pi05_libero` de OpenPI (`gs://openpi-assets/checkpoints/pi05_libero`), un modelo de visión-lenguaje-acción orientado a manipulación robótica sobre el benchmark LIBERO. Sobre esa base, cinco especialistas fueron ajustados de forma independiente (SFT) sobre cinco tareas de LIBERO-90, según el repositorio fuente `qrvmil/pi05-libero90-five-task-sft-20261123`. Los blends se construyen combinando los pesos de esos especialistas con factores de mezcla definidos como F=(0,9, 0,9, 0,9) y D=(0,9, 1, 1) para las componentes de lenguaje, visión y acción, dividiendo la contribución de SFT a partes iguales entre los especialistas incluidos.

La evaluación cubre 62 blends FP32 y 6 controles sobre las tareas 0, 9, 14, 46, 47, 19 y 59 de LIBERO-90, con semilla 42 y 50 ensayos por tarea y modelo, sumando 23.800 episodios. La tarea 0 (cajón) aparecía como tarea 01 en la petición inicial, y las tareas 19 y 59 miden retención de tareas no vistas (held-out), no un cambio de distribución de escena. El autor aclara que se trata de una extensión simultánea multi-especialista y no de una reproducción de adaptación continua secuencial. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación en el benchmark LIBERO-90 mediante políticas visión-lenguaje-acción.
- Procesamiento conjunto de observaciones visuales, instrucciones en lenguaje natural y salida de acciones motoras.
- Evaluación de retención multi-tarea tras la combinación de especialistas (tareas 0, 9, 14, 46, 47, 19 y 59).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (thinking), visión general o audio: no disponible; la componente de visión se limita a la percepción necesaria para la política robótica.

## Casos de uso

- Investigación en model merging para robótica: usar los 62 blends y los 6 controles como punto de partida para estudiar cómo varía la retención de tareas al combinar especialistas con distintos factores de mezcla, aprovechando los registros de 23.800 episodios ya generados.
- Reproducción de experimentos de retención multi-tarea: el protocolo y los informes S1-S5 permiten replicar la evaluación sobre las tareas 0, 9, 14, 46, 47, 19 y 59 con semilla 42 y 50 ensayos por tarea.
- Estudio de adaptación continua frente a combinación simultánea: el autor delimita explícitamente que este trabajo es una extensión simultánea multi-especialista, por lo que sirve como línea base para comparar con métodos secuenciales tipo RETAIN.
- Análisis de compromisos entre componentes de lenguaje, visión y acción: los factores F y D permiten aislar el efecto de cada modalidad en el rendimiento de la política.
- Evaluación de retención de tareas held-out: las tareas 19 y 59 permiten medir si la mezcla preserva habilidades no incluidas en el ajuste, sin cambio de distribución de escena.
- Referencia para pipelines de evaluación de VLA en LIBERO-90: los registros en `results_seed42/` y los informes HTML descargables pueden integrarse en herramientas de análisis comparativo de políticas robóticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el experimento está en curso y que no se reclaman resultados finales; los informes S1-S5 y el índice de informes contienen los registros, pero sus cifras no están incluidas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio almacena blends en FP32 y ocupa 931,3 GB, lo que sugiere checkpoints de gran tamaño, pero no se especifica el tamaño por checkpoint ni los requisitos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el modelo deriva de OpenPI (`pi05_libero`), por lo que presumiblemente requiere el stack de OpenPI/JAX, aunque no se confirma en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-libero90-retain-five-task-blends-20261124 | no disponible | no disponible | no disponible (experimento en curso) | no disponible | Hugging Face (repo de 931,3 GB) |
| pi05-libero90-five-task-sft-20261123 (especialistas fuente) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| pi05_libero (base OpenPI) | no disponible | no disponible | no disponible | no disponible | gs://openpi-assets/checkpoints/pi05_libero |
| RETAIN original | no disponible | no disponible | no disponible | no disponible | https://retain.yajatyadav.com/ |

## Limitaciones y advertencias

- Experimento en curso: el autor declara explícitamente que no se reclaman resultados finales, por lo que no debe usarse como modelo validado en producción.
- No es una reproducción de adaptación continua secuencial: es una extensión simultánea multi-especialista, con implicaciones distintas a las de RETAIN original.
- Licencia no disponible: no se especifican términos de uso comercial ni restricciones, lo que impide evaluar su viabilidad legal en productos.
- Idiomas no disponibles: no se documenta el soporte multilingüe de las instrucciones en lenguaje natural.
- Tamaño del repositorio: 931,3 GB en FP32, lo que implica costes elevados de almacenamiento y descarga.
- Evaluación acotada: solo 7 tareas de LIBERO-90 (0, 9, 14, 46, 47, 19 y 59) con una única semilla (42) y 50 ensayos por tarea y modelo; la generalización a otras tareas o escenas no está cubierta.
- Las tareas 19 y 59 miden retención de tareas held-out, no un cambio de distribución de escena, según aclara el autor.
- La grabación de vídeo está deshabilitada por petición del usuario; los registros de la evaluación anterior de dos semillas están archivados en `results/` y excluidos del plan actual.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de lo indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qrvmil/pi05-libero90-retain-five-task-blends-20261124
- Especialistas fuente: https://huggingface.co/qrvmil/pi05-libero90-five-task-sft-20261123
- RETAIN original: https://retain.yajatyadav.com/
- Checkpoint base pi0.5 LIBERO: gs://openpi-assets/checkpoints/pi05_libero
- Índice de informes (relativo al repo): reports/index.md
- Informes S1-S5 (relativos al repo): reports/S1.md, reports/S2.md, reports/S3.md, reports/S4.md, reports/S5.md
- Protocolo (relativo al repo): reports/protocol.md
- Registros de resultados (relativo al repo): results_seed42/
