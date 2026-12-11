# Superstar111/pi05-yam-sharpa-knot14-clean-h50-8k

## Resumen

Este repositorio contiene un checkpoint de política robótica π0.5 (pi0.5) afinado mediante el framework openpi de Physical Intelligence para una tarea de manipulación bimanual: hacer un nudo corredizo simple en una cuerda que parte de una posición en arco sobre la mesa. El modelo controla dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total, bajo una única instrucción de texto para todo el episodio: "tie an overhand knot in the rope".

Se trata de un modelo vision-language-action (VLA) de tipo política, no de un modelo de lenguaje general: recibe tres imágenes RGB (cámara de cabeza y dos cámaras de muñeca), el estado articular medido y el comando previo, y devuelve una secuencia de 50 acciones a 10 Hz. La arquitectura subyacente es π0.5, el modelo base de Physical Intelligence, sobre el que se aplica un ajuste fino supervisado con 300 trayectorias simuladas.

El checkpoint corresponde al paso 2.000 del segundo tramo de entrenamiento (8.000 pasos totales), antes de que finalice la decadencia de la tasa de aprendizaje de ese tramo. Es relevante como ejemplo de ajuste fino de un VLA bimanual con manos antropomórficas de 22 articulaciones, pero conviene subrayar que no se ha evaluado ni en simulación ni en robot real según la propia model card, y que el repositorio tiene cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (vision-language-action, transformer multimodal) sobre openpi; config `pi05_knot_h50` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (estado discreto limitado a 512 tokens) |
| Tipos de cuantización | no disponible (pesos en el formato nativo de openpi, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (instrucción de texto en inglés) |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parámetros openpi en `checkpoint/params/` (EMA), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se ajusta con la configuración `pi05_knot_h50`, que introduce dos modificaciones sobre las configuraciones estándar de π0.5: una política bimanual para la tarea del nudo y una proyección de acciones ampliada de 32 a 56 dimensiones (manteniendo los valores originales de las proyecciones base). La entrada de estado es discreta con un máximo de 512 tokens; la horizonte de acción es de 50 pasos a 10 Hz y el ancho de acción es 56 (28 articulaciones por brazo: 6 de brazo y 22 de mano).

El entrenamiento se realizó en dos tramos con AdamW, recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64. El tramo 1 cubrió 6.000 pasos con tasa de aprendizaje de 5e-5 a 5e-6 y 500 pasos de warm-up en 4 GPU H200; el tramo 2, que produce este checkpoint, cubre 4.000 pasos con tasa de 3e-5 a 3e-6 y 200 pasos de warm-up, también en 4 H200. Los datos son 300 trayectorias simuladas exitosas generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos en la variante "clean". Cada trayectoria se re-renderizó con path tracing de robots y cuerda sobre fotografías del banco de laboratorio en tres vistas (cabeza y dos muñecas), con imágenes de 284 x 160 en JPEG calidad 95, totalizando 290.180 filas de entrenamiento.

## Capacidades

- Generación de acciones motoras bimanuales: produce secuencias de 50 pasos de 56 articulaciones a 10 Hz para dos brazos YAM con manos Sharpa Wave.
- Percepción visual multi-cámara: procesa tres vistas RGB (cabeza, muñeca derecha, muñeca izquierda) de 160 x 284 píxeles.
- Condicionamiento por instrucción de texto: acepta un prompt en lenguaje natural ("tie an overhand knot in the rope") que gobierna todo el episodio.
- Control de manos antropomórficas de 22 articulaciones por mano, con objetivos absolutos en radianes para las columnas de mano.
- Control de brazo en espacio de offsets respecto al comando previo (`previous_command_rad`), lo que facilita el seguimiento suave de trayectorias.
- Integración con el ecosistema openpi para despliegue e inferencia.
- No se documentan capacidades de tool calling, agentes multi-paso, diálogo multilingüe ni modos de razonamiento extendido; es una política de control, no un asistente conversacional.

## Casos de uso

- Investigación en manipulación bimanual con manos antropomórficas: el checkpoint sirve como punto de partida o referencia para estudiar el ajuste fino de π0.5 con 56 articulaciones y acciones de horizonte 50, un caso poco frecuente en la literatura abierta.
- Reproducción de experimentos de openpi: al incluir `norm_stats.json`, `SHA256SUMS` y `RUN_INFO.txt`, permite verificar la integridad del checkpoint y reproducir la inferencia con la configuración `pi05_knot_h50`.
- Evaluación comparativa de datos sintéticos: al existir variantes "clean" (sin vídeos humanos) y "video" (con vídeos humanos), permite estudiar el impacto de la fuente de datos en el aprendizaje de tareas de destreza fina.
- Estudio de currículos de entrenamiento por tramos: la división en tramos con reinicio de warm-up y decaimiento coseno permite analizar el efecto de esta estrategia en políticas VLA.
- Base para ajuste fino en tareas de anudado o cableado: la política puede servir como inicialización para tareas relacionadas con cuerdas, cables o lazos en entornos simulados.
- Docencia y divulgación sobre VLA: ilustra de forma concreta la interfaz de observación/acción de π0.5 (imágenes, estado, comando previo, prompt) y el flujo de trabajo con openpi.
- Pruebas de robustez en simulación: útil para comparar el comportamiento entre checkpoints de la misma familia (5k, 6k, 8k, 10k) y analizar la evolución del aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay ninguna evaluación registrada de este checkpoint, ni en simulación ni en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 12,4 GB, lo que da una cota inferior del tamaño de los pesos. El entrenamiento se realizó en 4 GPU H200, pero no se documenta el consumo en inferencia.
- GPU recomendadas: para entrenamiento, H200 (según `RUN_INFO.txt`). Para inferencia, no se especifica; por el tamaño del checkpoint, es probable que requiera GPU de datacenter (A100 80 GB, H100, H200) o, como mínimo, GPUs de gama alta con suficiente memoria.
- ¿Cabe en GPU de consumo? No disponible; el tamaño de 12,4 GB sugiere que podría caber en GPUs de 24 GB o más (RTX 4090, RTX 3090), pero no se confirma ni se documenta el soporte.
- Opciones de despliegue: openpi (commit `cf1fba9`, no incluido en el repositorio) con la configuración `pi05_knot_h50`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas VLA de este tipo.
- Latencia y throughput: no disponibles. La política opera a 10 Hz (50 acciones por consulta), pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 (`pi05_base`, Physical Intelligence) | no disponible | no disponible | VLA generalista | términos de openpi | público vía openpi |
| Este checkpoint (knot14-clean-h50-8k) | no disponible | no disponible | Anudado bimanual simulado | no disponible | público en HF (0 descargas) |
| Checkpoint 6k de la misma familia | no disponible | no disponible | Anudado bimanual simulado | no disponible | público en HF |
| Checkpoint 10k de la misma familia | no disponible | no disponible | Anudado bimanual simulado | no disponible | público en HF |

No se dispone de datos de rendimiento comparables entre estos modelos; la comparación se limita a la procedencia y al número de pasos de entrenamiento.

## Limitaciones y advertencias

- Sin evaluación: no hay ningún resultado registrado de este checkpoint, ni en simulación ni en robot real. No debe asumirse que la tarea se ejecuta correctamente.
- Solo simulación: el modelo se entrenó exclusivamente con trayectorias simuladas y no se ha ejecutado en un robot físico.
- Dominio muy estrecho: la política está especializada en una única tarea (nudo corredizo) con una única instrucción de texto y una configuración de hardware concreta (dos YAM + dos Sharpa Wave).
- Dependencia de código no incluido: requiere un fork modificado de openpi (commit `cf1fba9`) que no se distribuye en el repositorio; sin él, la configuración `pi05_knot_h50` y las transformaciones de política no están disponibles.
- Cámara de muñeca izquierda no medida en robot: la model card advierte que su posición es la imagen especular de la derecha y no se ha verificado en hardware real, lo que puede introducir desajustes en el despliegue físico.
- Licencia no disponible: no se especifican términos de uso comercial; rigen los términos de openpi y del modelo base `pi05_base`.
- Sesgos: no documentados; al ser un modelo de control entrenado con datos sintéticos de un único entorno, es probable que no generalice a otras mesas, cuerdas, iluminaciones o configuraciones de robot.
- Riesgo de alucinación motora: como toda política generativa, puede producir acciones plausibles pero incorrectas; no hay métricas de éxito publicadas.
- Repositorio sin tracción: cero descargas y cero likes, sin revisión comunitaria; la reproducibilidad depende de la verificación de los `SHA256SUMS` incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-8k
- Checkpoint 5k (paso 5.000 del tramo 1): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-5k
- Checkpoint 6k (paso 5.999 del tramo 1, punto de partida de este tramo): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-6k
- Checkpoint 10k (final del tramo 2): https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean-h50-10k
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
