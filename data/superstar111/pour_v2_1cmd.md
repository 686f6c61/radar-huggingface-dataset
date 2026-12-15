# Superstar111/pour_v2_1cmd

## Resumen

`Superstar111/pour_v2_1cmd` es una política de visión-lenguaje-acción (VLA) basada en π0.5, entrenada con el framework openpi de Physical Intelligence para un brazo robótico YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones. El modelo resuelve una tarea de manipulación encadenada de tres etapas —coger la cuchara, recoger garbanzos y verterlos en una olla— a partir de una única instrucción en lenguaje natural ("pick up the spoon, scoop the beans and pour them into the pot"), frente a su gemelo `Superstar111/pour_v2`, que requiere un comando por etapa.

El entrenamiento se realizó íntegramente en simulación (Isaac Lab / simulador dextool), con 300 episodios aceptados generados por un controlador maestro escrito por un agente de código, y sin validación en el robot real. El repositorio ocupa 12,4 GB y contiene pesos en formato openpi/pi0.5, no disponibles en GGUF ni cuantizaciones estándar de LLM. Es relevante porque documenta con un nivel de detalle inusual las condiciones de aceptación, la cobertura de layouts y las advertencias de despliegue (offset de la articulación 6, cámara de muñeca sin calibrar), lo que lo convierte en un caso de estudio de VLA aplicada a tareas de cadena larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, fine-tuning con openpi (config `pi05_maggie_2skill_hcw_nojit`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos openpi/pi0.5; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (instrucción de ejemplo en inglés) |
| Licencia | no disponible |
| Formato de pesos | pesos openpi/pi0.5 (repo de 12,4 GB); no se especifica safetensors ni GGUF |
| Entrada sensorial | 3 vistas: head, wrist y cam1 a 284 x 160 |
| Frecuencia de control | 10 Hz (479 observaciones por episodio, 47,9 s) |
| Robot objetivo | YAM Ultra 2 + mano Sharpa Wave (28 articulaciones) |
| Entrenamiento | 300 episodios, 143.700 filas, 9250 pasos, EMA en el paso 9249, semilla 43, NVIDIA H200 |
| Pipeline HF | robotics |

## Arquitectura y entrenamiento

El modelo es una política π0.5 (visión-lenguaje-acción) ajustada con openpi (commit `eca022d`) sobre la base pi0.5, con la configuración `pi05_maggie_2skill_hcw_nojit`. Toma como entrada tres cámaras renderizadas en simulación (head, wrist y cam1 a 284 x 160) más una instrucción textual, y produce acciones a 10 Hz para un brazo YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones. No se dispone del número de parámetros ni de detalles de la arquitectura interna más allá de la designación π0.5.

El maestro es un controlador escrito por un agente de código (Codex, "Astra") en la sesión `pour-tray-a-11-23`, con 100 rollouts de ajuste y 25 de 25 arranques reservados superados antes de la recolección. Se aceptaron 390 de 390 episodios (340 de 340 en arranques de entrenamiento); el pack `astra_sb_n300` contiene 300 segmentos y 143.700 filas. El entrenamiento siguió la regla de pasadas: 9250 pasos equivalen a 2,060 pasadas con batch 32, replicando la referencia de 6000 pasos sobre 93.600 filas (2,051 pasadas). La mano del maestro se mantuvo a 73,1 mm de media sobre la mesa en el pickup (mínimo 69,6 mm) y el solapamiento máximo entre eslabones no vecinos fue de 0,56 mm.

## Capacidades

- Ejecución de una tarea de manipulación encadenada de tres etapas (pickup, scoop, pour) con un único comando en lenguaje natural para todo el episodio de 47,9 s.
- Política de visión-lenguaje-acción: consume tres vistas de cámara y una instrucción textual, y emite acciones articulares a 10 Hz.
- Control de una mano de 28 articulaciones con agarre de potencia cerrado sobre el mango de la cuchara en al menos el 80 % de los fotogramas de sujeción.
- Cumplimiento de restricciones físicas y de seguridad definidas por el evaluador del maestro (`evaluate_chain_pour_tray`): distancia mínima de eslabones a la bandeja (10 mm), fuerza máxima de la cuchara sobre la olla (5 N), no solapamiento entre eslabones no vecinos superior a 1,0 mm.
- Generalización a variaciones de layout: altura del lecho de garbanzos (4,5 a 6,0 capas), 12 a 36 garbanzos sueltos, desplazamiento de la olla hasta ±20 mm en dos ejes, giro de la cuchara hasta 20° y deslizamiento hasta 10 mm.
- No se documentan capacidades de tool calling, agentes multi-paso en texto, matemáticas, código ni visión general fuera del dominio robótico.

## Casos de uso

- Automatización de tareas de cocina en simulación: el modelo ejecuta la secuencia completa de coger cuchara, recoger garbanzos y verter en olla con un solo comando, lo que permite evaluar políticas de cadena larga sin segmentar la instrucción por etapas.
- Generación de datos de entrenamiento para políticas más pequeñas: al estar entrenado en Isaac Lab con 300 episodios aceptados y cobertura verificada por bins de layout, puede usarse como profesor en simulación para destilar políticas en entornos con altura de lecho y posición de olla variables.
- Validación de pipelines de evaluación robótica: el evaluador `evaluate_chain_pour_tray` y las condiciones de aceptación documentadas (agarre, fuerza, colisiones, límites físicos) sirven como banco de pruebas reproducible para comparar checkpoints.
- Estudio de generalización a variaciones de escena: la tabla de cobertura por bins (100 % en los 20 bins reportados) permite analizar qué ejes de variación están cubiertos y cuáles no (poses de cámara, iluminación, posición inicial del brazo y mesa no se variaron).
- Investigación en montaje de mano y calibración: el modelo documenta explícitamente el offset de la articulación 6 (+7,9° en postura de reposo palma abajo) y la falta de calibración de la cámara de muñeca, lo que lo hace útil como referencia para protocolos de transferencia sim-a-real.
- Benchmarking de políticas VLA de un solo comando frente a multi-comando: la comparación directa con su gemelo `Superstar111/pour_v2` (un comando por etapa, mismas demostraciones) permite medir el coste de generalización de la instrucción única.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son del maestro en simulación: 390 de 390 episodios aceptados (340 de 340 en arranques de entrenamiento) y 25 de 25 arranques reservados superados antes de la recolección. No se reportan métricas del estudiante (tasa de éxito del modelo entrenado) ni resultados en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 12,4 GB, lo que da una cota inferior del espacio en disco para los pesos, pero no se especifica el consumo en GPU ni la precisión de los pesos.
- GPU de entrenamiento documentada: NVIDIA H200 (9250 pasos, batch 32, 143.700 filas).
- GPU recomendadas para inferencia: no disponible; no se documenta hardware de despliegue.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: openpi (framework de Physical Intelligence); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de política VLA.
- Latencia y throughput: no disponibles. El control opera a 10 Hz en simulación, pero no se reporta latencia de inferencia por paso.
- Requisito de seguridad: el autor indica ejecutarlo con una persona en el paro de emergencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Superstar111/pour_v2_1cmd` | no disponible | no disponible | no disponible (solo datos del maestro: 390/390 aceptados) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `Superstar111/pour_v2` | no disponible | no disponible | no disponible | no disponible | Hugging Face; mismas demostraciones, un comando por etapa |
| `Superstar111/b1_v2` | no disponible | no disponible | no disponible | no disponible | Hugging Face; maestro de la sesión `tray-a-11-21` |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible en esta ficha | openpi |

La comparación relevante es con `pour_v2`, su gemelo entrenado sobre las mismas demostraciones pero con un comando por etapa: `pour_v2_1cmd` exige generalizar la instrucción única a las tres etapas, mientras que `pour_v2` segmenta la tarea. No se dispone de métricas del estudiante para ninguno de los dos, por lo que no es posible cuantificar la diferencia de rendimiento.

## Limitaciones y advertencias

- Entrenado solo en simulación (Isaac Lab / dextool): no se ha ejecutado en el robot real, por lo que el rendimiento sim-a-real es desconocido.
- Offset de la articulación 6: entrenado con el montaje de mano girado; no aplicar la conversión de la articulación 6 de los cinco checkpoints anteriores. En simulación la articulación 6 lee +7,9° en postura de reposo palma abajo sin offset; si el rig lee otro valor, esa diferencia es el offset. No verificado en el rig.
- Cámara de muñeca: su pose en entrenamiento es geométrica (según el asiento del montaje), no calibrada, y no está verificada en el rig.
- Variabilidad de escena limitada: poses de cámara, iluminación, posición inicial del brazo y mesa no se variaron; solo se variaron lecho de garbanzos, posiciones de reposo/bandeja/quemador y orientación de la cuchara.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idioma no especificado: la instrucción de ejemplo está en inglés y no se documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no aplica en el sentido de LLM de texto, pero no se documenta el comportamiento fuera de la distribución de layouts cubierta.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Requiere supervisión humana con paro de emergencia durante la ejecución en el rig.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pour_v2_1cmd
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Gemelo con un comando por etapa: https://huggingface.co/Superstar111/pour_v2
- Maestro de referencia: https://huggingface.co/Superstar111/b1_v2
