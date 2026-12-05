# Superstar111/pi05-yam-sharpa-knot14-clean500-h50-10k

## Resumen

π0.5 two-arm knot student es una política de visión-lenguaje-acción (VLA) derivada del modelo base π0.5 de Physical Intelligence, ajustada con la librería openpi para una tarea robótica muy concreta: atar un nudo de as de guía (overhand knot) en una cuerda que parte de una posición en arco sobre la mesa de trabajo. El sistema controla dos brazos YAM, cada uno equipado con una mano Sharpa Wave, sumando 56 articulaciones en total, bajo una única instrucción en lenguaje natural que se mantiene durante todo el episodio.

El modelo ha sido desarrollado por el usuario Superstar111 y publicado en Hugging Face. El repositorio contiene el checkpoint correspondiente al paso 10.000 de un entrenamiento programado para 15.000 pasos, por lo que la tasa de aprendizaje aún no había decaído a su valor final. El ajuste se realizó sobre π0.5 con entrada de estado discreta, horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56 dimensiones.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo práctico de fine-tuning de un modelo VLA de última generación sobre un robot bimanual con manos diestras; por otro, sirve como caso de estudio de los límites actuales de estas políticas, ya que el propio autor reporta 0 nudos reales de 16 intentos en simulación. El checkpoint se entrenó y evaluó exclusivamente en simulación (MuJoCo-Warp) y no se ha ejecutado en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5, transformer con entrada de estado discreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés: "tie an overhand knot in the rope") |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (checkpoint/params), con norm_stats.json y SHA256SUMS |
| Horizonte de acción | 50 pasos a 10 Hz |
| Anchura de acción | 56 dimensiones (proyecciones ampliadas de 32 a 56) |
| Articulaciones controladas | 56 (dos brazos YAM + dos manos Sharpa Wave) |
| Resolución de imagen | 284 x 160, JPEG calidad 95, tres vistas (cabeza y dos muñecas) |
| Tamaño del repositorio | 12,4 GB |

## Arquitectura y entrenamiento

El modelo parte de π0.5, la política VLA de Physical Intelligence que combina un backbone de visión-lenguaje con un cabezal de acciones, y se ajusta mediante openpi. La configuración empleada es `pi05_knot_h50`: entrada de estado discreta con un máximo de 512 tokens, horizonte de acción de 50 pasos a 10 Hz y anchura de acción de 56. Las proyecciones de acción del modelo base se ampliaron de 32 a 56 dimensiones conservando sus valores originales, lo que permite acomodar las 56 articulaciones del sistema bimanual. El entrenamiento usó AdamW con recorte de gradiente a 1.0, EMA de 0.999, aumento de imagen por defecto de openpi y batch de 64, sobre 4 GPUs H200.

Los datos de entrenamiento consisten en 500 trayectorias simuladas exitosas de la tarea. 300 fueron generadas por un agente de código autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase, sin vídeos humanos en el caso de los datos "clean"; las otras 200 se recogieron después con el controlador final del agente sobre nuevos arranques de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó a partir de sus articulaciones y cuerda registradas, con ambos robots y la cuerda trazados por path tracing y superpuestos sobre fotografías de la mesa del laboratorio, en tres vistas. El conjunto resultante son 481.432 filas de entrenamiento, cada una con un chunk de 50 filas de objetivos articulares. El entrenamiento siguió una schedule de 15.000 pasos desde `pi05_base`, con learning rate de 5e-5 a 5e-6 (coseno) y 500 pasos de warm-up.

## Capacidades

- Control robótico bimanual de 56 articulaciones (dos brazos YAM con manos Sharpa Wave) a partir de observaciones visuales de tres cámaras.
- Ejecución de una tarea de manipulación diestra de largo horizonte: atar un nudo de as de guía en una cuerda.
- Seguimiento de una instrucción en lenguaje natural fija durante todo el episodio.
- Generación de chunks de 50 acciones a 10 Hz, con ejecución de las 50 filas predichas entre consultas.
- Percepción multimodal: cámara de cabeza y dos cámaras de muñeca (284 x 160).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, código, matemáticas, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en manipulación diestra bimanual: el checkpoint sirve como punto de partida para estudiar cómo una política VLA coordina dos brazos y dos manos de 56 articulaciones en una tarea de deformación de cuerda, un dominio notoriamente difícil por la dinámica del objeto deformable.
- Reproducción de experimentos de fine-tuning VLA: al incluir `RUN_INFO.txt` y estadísticas de normalización, permite reproducir el pipeline de openpi con la configuración `pi05_knot_h50` y comparar variantes de datos (clean frente a video).
- Estudio de generación de datos sintéticos: las 500 trayectorias se generaron con un agente autónomo y se re-renderizaron desde estado simulado, lo que convierte este checkpoint en un caso de uso para evaluar la calidad de datos sintéticos en robótica.
- Benchmark de evaluación en simulación: el protocolo cerrado en MuJoCo-Warp con 50 arranques de cuerda y criterios estrictos de nudo permite usar el modelo como referencia en comparativas de políticas VLA sobre tareas de deformables.
- Base para destilación o continuación del entrenamiento: al ser el paso 10.000 de 15.000, es útil para estudiar la evolución del aprendizaje y para reanudar el entrenamiento con la tasa de aprendizaje ya decaída.
- Docencia y divulgación: ilustra de forma concreta el estado del arte y las limitaciones de los modelos VLA en tareas de contacto rico, con métricas honestas publicadas por el autor.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Nudos reales en simulación | 0 de 16 |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 50 arranques de cuerda fijos, consulta cada 50 pasos, máximo 2.000 pasos (200 s) |
| Criterio de nudo | Nudo de as de guía en cada uno de los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final, arranque no nudo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento es el resultado en simulación indicado arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU de entrenamiento: 4 x H200 según `RUN_INFO.txt`.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, es plausible que requiera GPUs de datacenter (A100/H100/H200) o GPUs consumer de gama alta con suficiente VRAM, pero no se confirma.
- ¿Cabe en GPU consumer? no disponible.
- Opciones de despliegue: openpi (librería oficial de Physical Intelligence); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a políticas VLA.
- Latencia y throughput: consulta cada 50 pasos con ejecución de las 50 filas a 10 Hz; no se publican latencias por consulta ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | Atar nudo de as de guía bimanual | no disponible | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | Política VLA generalista | no disponible en la información | Referenciado como `pi05_base` en openpi |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Resultado en simulación de 0 nudos reales de 16 intentos: el modelo no completa la tarea según el criterio del autor.
- Entrenado y evaluado solo en simulación (MuJoCo-Warp); no se ha ejecutado en un robot físico.
- Checkpoint intermedio: paso 10.000 de una schedule de 15.000, con la tasa de aprendizaje aún sin decaer al valor final.
- Instrucción única y fija ("tie an overhand knot in the rope"); no se documenta generalización a otras tareas o comandos.
- Datos de entrenamiento limitados a 500 trayectorias simuladas, 300 de ellas generadas por un agente autónomo sin vídeos humanos.
- La cámara de muñeca izquierda se sitúa en la imagen espejo de la derecha y no se ha medido en un robot real.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles; la única instrucción documentada está en inglés.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean500-h50-10k
- openpi (librería de entrenamiento): https://github.com/Physical-Intelligence/openpi
- Physical Intelligence (modelo base π0.5): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
- Demo o blog del autor: no disponible en la información proporcionada
