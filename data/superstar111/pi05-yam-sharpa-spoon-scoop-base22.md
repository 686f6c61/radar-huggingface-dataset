# Superstar111/pi05-yam-sharpa-spoon-scoop-base22

## Resumen

π0.5 two-skill student es una política vision-language-action (VLA) derivada de π0.5 y entrenada con el framework openpi de Physical Intelligence para un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones. El modelo ejecuta una secuencia de dos habilidades en un entorno de manipulación: primero "pick up the spoon" (coger la cuchara) y después "scoop the beans" (coger alubias con la cuchara). Es, por tanto, un modelo de robótica de propósito muy específico, no un modelo de lenguaje general.

La relevancia de esta ficha es acotada: se trata de un experimento de destilación de habilidades en simulación (Isaac Lab) que todavía no se ha ejecutado en el robot real, con un repositorio de 12,4 GB y cero descargas en el momento de la consulta. La model card documenta con inusual detalle los problemas de calibración geométrica y de colisión del simulador, lo que lo convierte en un caso útil para estudiar los riesgos de transferencia sim-a-real.

El autor es Superstar111, que publica una serie de variantes (run 2, base a 22 mm, base a 25,4 mm) sobre el mismo profesor scripted y la misma receta de datos. La innovación principal no está en la arquitectura, sino en la meticulosa caracterización del gap entre simulación y realidad: altura de la base, penetración de la mano en la mesa y autocolisión de los dedos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action π0.5 (openpi), política de dos habilidades |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana de observación de 3 cámaras a 284 × 160) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés en los prompts de habilidad) |
| Licencia | no disponible |
| Formato de pesos | checkpoint openpi (`checkpoint/`), verificado con sha256; no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una política π0.5 ajustada con openpi (commit c49008b, configuración `pi05_maggie_2skill_hcw_nojit`) durante 6000 pasos con semilla 43 sobre una única GPU H200. La arquitectura subyacente es la de π0.5, un modelo vision-language-action que combina un backbone de visión-lenguaje con un cabezal de acción; la model card no detalla el número de parámetros ni la composición exacta del backbone.

Los datos proceden de un profesor scripted en Isaac Lab: 300 episodios aceptados de 390 intentos, sobre semillas de entrenamiento desde 11000. El pack `main_hcw_nom_n300` contiene 600 segmentos de habilidad y 64 292 filas, con tres vistas (head, wrist, cam1) a 284 × 160 píxeles. El brazo arranca en reposo sin jitter y el quemador y la olla se desplazan ±2 cm y ±5° por episodio, aunque un error de sembrado detectado el 21 de noviembre hizo que ambos se movieran siempre con el mismo desplazamiento y giro, de modo que el modelo nunca vio moverse la olla y el quemador de forma independiente. No se menciona RLHF ni DPO; el aprendizaje es por imitación de demostraciones del profesor.

## Capacidades

- Ejecución de una cadena de dos habilidades sobre un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones: coger la cuchara y después coger alubias con ella.
- Control de manipulación diestra con mano antropomórfica de múltiples dedos, incluyendo cierre sobre el mango de la cuchara.
- Percepción visual multi-cámara: tres vistas (head, wrist, cam1) a 284 × 160 por paso de inferencia.
- Generación de trayectorias de acción en bloques de 10 filas por consulta al servidor (una por 0,1 s), con control del cliente sobre cuántas filas ejecutar antes de volver a consultar.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en destilación de habilidades para robótica diestra: sirve como caso de estudio de cómo un profesor scripted transfiere una secuencia pick-and-scoop a una política neuronal, con métricas de éxito por etapa (pickup, beans carried, spoon held).
- Estudio del gap sim-a-real: la model card cuantifica la altura de base (22 mm frente a 25,4 mm), la penetración del pulgar en la mesa (2,5 mm de media, 1,2 mm mínimo) y la autocolisión de dedos (9,2-9,6 mm en el 65-78 % de los fotogramas), lo que lo hace útil para calibrar simuladores.
- Evaluación de protocolos de ejecución de acciones: la comparativa de 2, 5, 7 y 10 filas por consulta permite estudiar el compromiso entre éxito de agarre y contacto con la mesa, relevante para diseñar runners de políticas VLA.
- Benchmark de robustez ante errores de sembrado: el fallo de movimiento correlacionado de olla y quemador es un ejemplo documentado de cómo un bug en el código de episodios reduce la variabilidad efectiva del dataset.
- Prueba de integración de openpi con hardware específico (YAM Ultra 2 + Sharpa Wave) y de runners con conversión de montaje de mano (`--hand-mount turned`), útil para equipos que replican el stack.
- Docencia y divulgación sobre robótica de manipulación: las tablas de resultados en simulación (45/50 pickups, 17/50 con alubias a 2 filas; 50/50 y 29/50 a 7-10 filas) sirven como material didáctico sobre métricas de éxito parcial.

## Benchmarks y rendimiento

Resultados en simulación sobre 25 escenas de validación, 2 muestras cada una, con presupuestos de 188 y 179 pasos y ejecución de 2 filas por consulta (protocolo de run 2):

| Modelo | Alubias transportadas (≥1) | Pickup superado | Cuchara sujeta al final | Cuchara en mano al final |
|---|---|---|---|---|
| Este modelo, 50 episodios | 17/50 | 45/50 | 36/50 | 46/50 |
| Este modelo, 40 de run 2 | 14/40 | 35/40 | 30/40 | 36/40 |
| Run 2, 40 episodios | 13/40 | 40/40 | 23/40 | 26/40 |
| Profesor, 25 escenas de este modelo | 16/25 | 25/25 | no disponible | no disponible |

Con al menos 10 alubias: 1 de 50. Los cinco pickups fallidos nunca superaron la comprobación en 188 pasos.

Efecto de las filas ejecutadas por consulta (mismas 25 escenas, 2 muestras, mismos presupuestos):

| Filas por consulta | Pickup superado | Alubias (≥1) | Cuchara en mano al final | Punto más bajo de la mano, media | Pickups tocando la mesa |
|---|---|---|---|---|---|
| 2 | 45/50 | 17/50 | 46/50 | 5,5 mm | 0/50 |
| 5 | 50/50 | 25/50 | 45/50 | 2,9 mm | 5/50 |
| 7 | 50/50 | 29/50 | 48/50 | 3,6 mm | 4/50 |
| 10 | 50/50 | 29/50 | 49/50 | 2,0 mm | 14/50 |

Punto más bajo de la mano sobre la mesa durante el pickup (2 filas por consulta, escena a 22 mm): media 5,5 mm, mínimo 0,6 mm en 50 episodios, 4 episodios por debajo de 2 mm, ninguno tocando. Run 2 en su escena: media 4,3 mm, contacto en 4 de 40.

## Requisitos de hardware

- Entrenamiento: una GPU H200 para 6000 pasos (run 2 usó una RTX PRO 6000), según la model card.
- VRAM de inferencia: no disponible; el tamaño del repositorio es de 12,4 GB, lo que da una cota superior aproximada del checkpoint completo.
- GPU recomendadas: no especificadas; por el entrenamiento documentado, H200 o RTX PRO 6000 son el entorno de referencia.
- Cabe en GPU de consumo: no disponible; no se documenta cuantización ni despliegue en GPUs consumer.
- Opciones de despliegue: servidor openpi con cliente que ejecuta 5-7 filas por consulta (`--rows-per-query`); runner de dextool PR #13 con `--hand-mount turned` para el montaje girado.
- Latencia y throughput: el servidor responde siempre 10 filas (un segundo de acción); el cliente ejecuta una cada 0,1 s. No se publican cifras de latencia por consulta ni de FPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (π0.5 two-skill, base 22 mm) | no disponible | no disponible | 45/50 pickup, 17/50 alubias (2 filas) | no disponible | Hugging Face, 0 descargas |
| π0.5 two-skill run 2 (base 25,4 mm) | no disponible | no disponible | 40/40 pickup, 13/40 alubias | no disponible | Hugging Face, mismo autor |
| Profesor scripted (Isaac Lab) | no aplica | no aplica | 25/25 pickup, 16/25 alubias | no disponible | Referencia interna del autor |
| π0.5 base (openpi) | no disponible | no disponible | no disponible en esta ficha | no disponible | Repositorio openpi |

No se dispone de datos de benchmarks de π0.5 base ni de otras políticas VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no se ha ejecutado en el robot real; todos los resultados son de simulación en Isaac Lab.
- Altura de base crítica: entrenado con la base a 22 mm sobre la mesa; en una bancada a 20 mm la mano real queda unos 2 mm más baja y el pulgar puede rozar o presionar la mesa durante el agarre. Se recomienda una persona en la parada de emergencia durante el pickup.
- Autocolisión de la mano: el simulador permite que los eslabones se atraviesen y el agarre depende de ello. Medido con mallas de colisión, en 30 de 30 episodios del profesor y 25 de 25 rollouts de esta política los eslabones se solapan entre 9,2 y 9,6 mm en el 65-78 % de los fotogramas (pulgar a través de índice, corazón y anular; dos segmentos del meñique; meñique y anular). En la mano real esto no puede ocurrir: el pulgar presiona contra los dedos y las articulaciones se quedan cortas respecto a lo comandado. Vigilar corriente y temperatura de los motores de la mano.
- Montaje de mano: entrenado con el montaje original; en el montaje girado debe usarse la conversión del runner (`--hand-mount turned`).
- Error de sembrado: olla y quemador se movieron siempre con el mismo desplazamiento y giro en todos los episodios, por lo que el modelo nunca vio movimientos independientes. Colocar ambos cerca de sus posiciones nominales.
- Datos limitados: 300 episodios aceptados, 600 segmentos, 64 292 filas; éxito con alubias bajo (17/50 a 2 filas, 29/50 como máximo a 7-10 filas) y solo 1 de 50 episodios con al menos 10 alubias.
- Riesgo de alucinación de acciones: no se documenta, pero al ser una política de imitación sin verificación de éxito en tiempo de ejecución, puede ejecutar agarres inválidos sin señal de error.
- Licencia no disponible: no puede asumirse uso comercial; consultar con el autor antes de cualquier despliegue en producción.
- Idiomas: no se documentan; los prompts de habilidad están en inglés.
- Sin cuantizaciones publicadas ni formatos alternativos a los pesos openpi.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-base22
- Run 2 (base 25,4 mm): https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-run2
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- PR #13 de dextool (runner con conversión de montaje de mano): no disponible como URL directa en la información proporcionada
