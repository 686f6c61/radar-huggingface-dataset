# SextusSensus/augur1-dishes

## Resumen

AUGUR1-dishes (revisión r81) es un controlador simulado para manipulación de platos con un robot humanoide Booster T2 equipado con manos diestras Wuji, desarrollado por Sixth Sense Labs (SextusSensus). No es un modelo de lenguaje: es una política de control motor entrenada a partir de cinco vídeos egocéntricos de una persona lavando platos, grabados con gafas inteligentes Mentra Live. Cada vídeo se convierte en un "worker twin": una trayectoria 3D de cabeza, brazos y manos retargetada al robot.

El sistema combina dos etapas a 25 Hz: un clonado de comportamiento (MLP de 2 x 512) que predice los siguientes 8 objetivos articulares a partir de una observación de 602 valores, y un residual PPO (actor-critic de 2 x 256) sobre una observación completa de 642 valores que añade una corrección acotada. El resultado es un controlador de seguimiento de referencia, no una política general de lavado de platos.

Su relevancia reside en documentar con detalle inusual un pipeline completo de imitación egocéntrica a simulación para robótica humanoide, incluyendo resultados negativos explícitos (0% en los picks retenidos) y advertencias de medición. Es un resultado de simulación en MuJoCo Warp que nunca se ha ejecutado en un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: clonado de comportamiento (MLP 2 x 512) + residual PPO (actor-critic 2 x 256) |
| Parámetros totales | No disponible (el repo ocupa 0,3 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación de 642 valores por paso a 25 Hz |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint `policy/rl.pt`) |

## Arquitectura y entrenamiento

La política opera a 25 Hz sobre 54 articulaciones (ambos brazos y ambas manos Wuji); el tronco está fijo, sin locomoción ni equilibrio. La observación de 642 valores incluye posiciones y velocidades articulares, keypoints de manos y brazos, objetivos de referencia de la demostración y ejes de palma para los siguientes pasos, mano activa y fase de tarea (reach, carry, release), posición relativa del objeto respecto al punto de agarre y a su destino, eje vertical del objeto, indicador de agarre y tiempo restante del episodio. El estado del objeto y el indicador de agarre se leen del simulador, por lo que la observación incluye información privilegiada de simulación; la política no consume imágenes de cámara.

La acción son objetivos de posición articular para 54 articulaciones. Las consignas pasan por una cadena fija en este orden: ensemble temporal, suma del residual, backlash de dedos, filtro paso bajo, límite de slew, banda de hueco en codo y muñeca, y límites articulares. Los parámetros se almacenan en `policy/rl.pt` bajo la clave `smoothing`. Los residuales están acotados a 0,15 rad en hombro y codo, 0,3 rad en muñeca y 0,2 rad en dedos. La escena es el mundo del trabajador escalado por 1/1,27 al tamaño del robot.

El entrenamiento combina imitación de las cinco capturas (el BC predice cada objetivo como desplazamiento respecto a la respuesta de la demostración humana) y refuerzo PPO que añade la corrección residual. La evaluación se realiza en MuJoCo Warp sobre 11 instancias pick-and-place de 8 objetos, con 32 episodios por pick (352 por semilla) y randomización de posición ±1 cm, yaw ±5°, radio de taza x0,95 a x1,05, masa y fricción x0,8 a x1,2, ganancias articulares x0,9 a x1,1 y posición del tronco ±5 mm, sin ruido de observación. Cuatro picks quedaron retenidos como validación; solo 4 usan malla reconstruida del vídeo y 7 usan cilindros sustitutos.

## Capacidades

- Seguimiento de trayectorias humanas retargetadas en manipulación de platos con robot humanoide.
- Pick-and-place de 8 objetos (tapas de olla, tabla de cortar, tazas, termo, sartén) en simulación.
- Predicción de 8 objetivos articulares consecutivos por paso a 25 Hz.
- Corrección residual acotada para mejorar la estabilidad del agarre frente a la reproducción directa de la demostración.
- Manejo de fases de tarea explícitas (reach, carry, release).
- Control de manos diestras Wuji con backlash de dedos modelado.
- No soporta tool calling, agentes, visión por cámara ni capacidades multilingües.
- No se ha validado en hardware real.

## Casos de uso

- Investigación en imitación egocéntrica: sirve como referencia reproducible de cómo convertir vídeos de gafas inteligentes en trayectorias 3D retargetadas y entrenar una política BC + PPO sobre ellas.
- Línea base para manipulación humanoide en MuJoCo Warp: los resultados por pick (44-45% global, ~70% en entrenamiento, 0% en retenidos) permiten calibrar nuevos algoritmos frente a una línea base pública con protocolo de randomización documentado.
- Estudio de fallos de generalización: la brecha entre picks de entrenamiento y retenidos documenta cómo una política de seguimiento de referencia colapsa ante escenas nuevas, útil para diseñar métodos de aumento de datos.
- Diseño de cadenas de suavizado y seguridad articular: la cadena fija (ensemble temporal, backlash, filtro, slew, banda de hueco, límites) es reutilizable como componente de seguridad en otros controladores de manos diestras.
- Análisis de integridad experimental en robótica: la nota sobre el rack móvil y su efecto en los resultados (161/352 con rack móvil frente a 156/352 con rack fijo) es un caso práctico de cómo detectar recompensas espurias en simulación.
- Docencia en aprendizaje por imitación: arquitectura BC más residual PPO de tamaño reducido, con observación detallada y métricas por instancia, adecuada para explicar el flujo completo desde captura a evaluación.

## Benchmarks y rendimiento

Evaluación en MuJoCo Warp, 352 episodios por semilla (11 picks x 32):

| Controlador | Semilla 11 | Semilla 12 |
|---|---|---|
| Reproducción directa de la demostración humana | 54 / 352 | 59 / 352 |
| Ronda anterior r44 (misma línea) | 128 / 352 | 128 / 352 |
| AUGUR1-dishes r81 | 156 / 352 (44%) | 157 / 352 (45%) |

Desglose por pick (r81 / reproducción, semilla 11 / 12):

| # | Pick | Objeto sim | Split | r81 | Reproducción |
|---|---|---|---|---|---|
| 0 | Tapa de olla de cristal, asa de acero | malla | train | 32 / 32 | 1 / 2 |
| 1 | Tabla de cortar | cilindro | val | 0 / 0 | 0 / 0 |
| 2 | Tapa de olla de cristal, asa negra | cilindro | train | 2 / 2 | 0 / 0 |
| 3 | Taza roja | malla | train | 27 / 27 | 0 / 0 |
| 4 | Termo aislado | cilindro | train | 0 / 0 | 0 / 0 |
| 5 | Taza blanca esmerilada | malla | val | 0 / 0 | 11 / 10 |
| 6 | Taza verde alta | cilindro | val | 0 / 0 | 0 / 0 |
| 7 | Termo aislado | cilindro | train | 32 / 32 | 10 / 16 |
| 8 | Taza blanca esmerilada | malla | train | 32 / 32 | 32 / 31 |
| 9 | Taza verde alta | cilindro | train | 31 / 32 | 0 / 0 |
| 10 | Sartén de acero inoxidable | cilindro | val | 0 / 0 | 0 / 0 |

Resumen: ~70% de éxito en picks de entrenamiento (156/224 y 157/224) y 0% en los retenidos (0/128). El intervalo de Wilson al 95% para 156/352 es 39-50%, pero el autor advierte que es optimista porque los episodios se agrupan por pick. La tabla de benchmark concluye aquí; el resto del contenido de la model card está truncado en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de GPU en la información disponible; el repo ocupa 0,3 GB y la política es un MLP pequeño, por lo que la inferencia es ligera en comparación con un modelo de lenguaje.
- Entorno de ejecución declarado: MuJoCo Warp (simulación acelerada por GPU), lo que implica una GPU compatible con el stack de Warp.
- GPU concretas recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible pese al reducido tamaño de la política.
- Opciones de despliegue: inferencia PyTorch (formato del checkpoint) dentro del simulador MuJoCo Warp; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la política se ejecuta a 25 Hz; no se publican cifras de throughput ni tiempos de episodio.
- No apto para inferencia sobre robot real según el propio autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto/observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AUGUR1-dishes r81 | BC (MLP 2x512) + residual PPO (2x256) | no disponible (repo 0,3 GB) | 642 valores @ 25 Hz | 156/352 semilla 11, 157/352 semilla 12; 0 de 128 en retenidos | Apache 2.0 | Hugging Face |
| Reproducción de demostración (línea base del mismo autor) | Sin aprendizaje | no disponible | — | 54/352 y 59/352 | no aplica | Incluida en el repo |
| AUGUR1 r44 (misma línea) | no disponible | no disponible | no disponible | 128/352 en ambas semillas | no disponible | No disponible |
| Otros controladores humanoides comparables | No disponibles en la información proporcionada | — | — | — | — | — |

No se han identificado en la información disponible alternativas públicas de demanda similar con las que establecer una comparación externa. La única comparación numérica aportada es interna a la línea del autor.

## Limitaciones y advertencias

- Resultado exclusivamente de simulación: la política nunca se ha ejecutado en un robot real. No trasladar conclusiones a hardware sin validación previa.
- Generalización nula a escenas nuevas: los cuatro picks retenidos obtienen 0 de 128 episodios. En el pick retenido 5, la reproducción directa de la demostración rinde mejor (11 y 10 de 32) que la política entrenada (0).
- Dependencia de información privilegiada: el estado del objeto y el indicador de agarre se leen del simulador, por lo que la observación no está disponible en un entorno real sin estimación perceptiva.
- No consume cámara; toda referencia proviene de la demostración pregrabada. Requiere un nuevo "worker twin" para cada escena nueva.
- Escala manipulada: la escena humana se reduce por 1/1,27 para ajustarla al robot.
- Objetos poco realistas: 7 de los 11 picks usan cilindros sustitutos dimensionados al agarre (por ejemplo, un cilindro de 2 cm de radio para la tabla de cortar); las mallas no están en el repo.
- Rendimiento en bloques: cinco picks funcionan y el resto falla casi siempre. La tabla de cortar y la taza blanca esmerilada se colocan pero sin quedar verticales; la sartén y la taza verde alta (pick 6) se caen durante el transporte.
- Advertencia de medición del autor: el rack de colocación podía desplazarse en una rama de código y acreditar colocaciones inexistentes. En la escena antigua el mismo checkpoint puntúa 161/352 y los 32 éxitos de la taza roja provienen de ese rack móvil; con rack fijo, la taza roja sigue logrando 27 de 32. Todas las cifras publicadas corresponden a la escena fija.
- Intervalo de confianza optimista: el intervalo de Wilson 39-50% asume episodios independientes, pero los resultados se agrupan fuertemente por pick.
- Traslado limitado: el tronco está fijo, sin locomoción ni equilibrio, y las manos son específicas de la plataforma Wuji sobre Booster T2.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no se especifican términos adicionales en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SextusSensus/augur1-dishes
- Sitio del autor: https://sixthsenselabs.xyz
- No se han encontrado otros enlaces (papers, blogs, demos, código) en la información proporcionada.
