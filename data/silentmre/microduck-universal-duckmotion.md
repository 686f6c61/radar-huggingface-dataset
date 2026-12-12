# SilentMrE/microduck-universal-duckmotion

## Resumen

Microduck Universal DuckMotion es una familia de políticas neuronales compactas en formato ONNX, entrenadas mediante aprendizaje por refuerzo, que controlan la locomoción y el seguimiento de movimiento de un robot bípedo de 15 grados de libertad llamado Microduck / Open Duck Mini, desarrollado por Pollen Robotics (variante `mouth-v1` de diciembre de 2026). El autor del repositorio es SilentMrE, que publica los pesos bajo licencia Apache 2.0 junto con el código del "Duck Brain v2" en GitHub.

El modelo resuelve el problema de convertir referencias de movimiento humano (mocap) y comandos de alto nivel en consignas de par articular a 50 Hz para un robot bípedo con limitaciones físicas reales: holgura de servo de ±1 grado, topes de engranajes metálicos, caída de tensión de batería y perturbaciones externas. Se distribuye en varias variantes (`v3_5k`, `v4_mouth_v1`, `v4_pi_fast` y `v5_expressive`) que van desde 521 KiB hasta 5,03 MiB, lo que permite ejecución en CPU monohilo e incluso en una Raspberry Pi.

La relevancia actual radica en su enfoque de "zero-shot motion tracking": las políticas generalizan a clips de movimiento nunca vistos de distintos datasets (Bandai-Namco, Ubisoft LAFAN1, `exptech/g1-moves`) sin reentrenamiento, con tasas de éxito declaradas del 100 % en varios bancos de prueba y latencias de inferencia de décimas de milisegundo en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward destilada para control de políticas RL (student `256→256→128` en la variante `v4_pi_fast`); arquitectura de la política maestra no detallada |
| Parametros totales | No disponible (el tamaño de los ficheros ONNX va de 521 KiB a 5,03 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observación de 120-D, 124-D o 126-D según variante) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX en precisión original) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con `onnxruntime`) |

## Arquitectura y entrenamiento

Las políticas se entrenan con aprendizaje por refuerzo en el simulador MuJoCo, bajo un modelo físico denominado BAM M6 que incorpora holgura de servo de ±1 grado, límites de engranajes metálicos, caída de tensión de batería y perturbaciones de empuje durante el entrenamiento (domain randomization). La entrada es un vector de observación de 120, 124 o 126 dimensiones (según variante) y la salida es un vector de 14 o 15 dimensiones de consigna articular. La variante `v4_pi_fast` es un estudiante destilado con capas `256→256→128`, diez veces más pequeño que el maestro, pensado para ejecución en Raspberry Pi.

El entrenamiento se apoya en bancos de clips de mocap: el modelo `v3_5k` usa 4.859 clips de entrenamiento sobre un robot de 14 grados de libertad, mientras que `v4_mouth_v1` y `v5_expressive` se adaptan al robot `mouth-v1` de 15 grados de libertad con un pico adicional. La variante `v5_expressive` añade una referencia bidimensional de contacto de pie (`foot_contact_ref`, tope de 95 mm) y una técnica anti-amortiguación para movimientos de alta energía. No se detalla en la información disponible el número total de pasos de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Seguimiento de movimiento humano a robot bípedo en tiempo real a 50 Hz, con remapeo de esqueleto humano a las 15 articulaciones del Microduck.
- Locomoción controlada por velocidad (`velocity_mouth_v1`), saltos mortales (`roulade_mouth_v1`), reverencias (`universal_duckmotion_v4_mouth_v1`) y patadas a balón (`ball_kick_left_mouth_v1`), con conmutación multi-política en tiempo real.
- Generalización zero-shot a clips de movimiento nunca vistos de Bandai-Namco, Ubisoft LAFAN1 y `exptech/g1-moves`.
- Conversión video-a-robot: seguimiento de baile y kata de kárate desde vídeo (`musepose_dance.mp4`, `karate_kata_solo.mp4`).
- Planificación de coreografías a partir de prompts en lenguaje natural mediante `plan_choreography_from_prompt`, encadenando habilidades con transiciones suavizadas por coseno.
- Memoria espacial de objetos egocéntrica (`SpatialObjectMemory`) rotada por odometría de giroscopio, y guarda de precondiciones espaciales basada en ray-casting 2D y profundidad ToF de 3 sectores 8×8.
- Integración de voz: ASR asíncrono con `faster-whisper` y supresión de eco, más vocalizaciones sintetizadas con Kokoro-82M.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje; su "razonamiento" es control reactivo y planificación de bajo nivel.

## Casos de uso

- Robótica educativa y de investigación: ejecutar las políticas en un Open Duck Mini real o simulado para estudiar control bípedo con holgura de servo y perturbaciones, usando la variante `v4_pi_fast` de 521 KiB en una Raspberry Pi a 41.099 Hz de inferencia.
- Demostraciones interactivas en ferias o museos: el "Duck Brain v2" encadena reverencias, bailes y saltos mortales activados por voz, con verificación de impacto cerrada que reintenta si falla en lugar de simular éxito.
- Generación de coreografías a partir de texto: `plan_choreography_from_prompt` permite a un operador escribir "haz una reverencia, baila salsa y esprinta" y obtener una trayectoria multi-habilidad continua a 50 Hz.
- Retargeting de mocap a robot: convertir clips de Bandai-Namco o LAFAN1 en movimientos del Microduck sin reentrenamiento, útil para pipelines de animación robótica.
- Video-a-robot para contenido: reproducir bailes o katas extraídos de vídeo en el robot, con tasas de seguimiento declaradas del 99,53 % en 451 fotogramas para kata.
- Control de bajo nivel en sistemas embebidos: la latencia p50 de 0,023 ms y p99 de 0,040 ms en CPU monohilo de la variante `pi_fast` la hace apta para bucles de control en tiempo real estricto.
- Investigación en simulación física realista: el banco de pruebas con MuJoCo BAM M6 (±1 grado de holgura, caída de tensión, empujones) sirve para evaluar robustez de políticas RL antes de desplegar en hardware.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, bajo física MuJoCo BAM M6 a 50 Hz:

| Modelo | Tamano | Obs → Act | Zero-shot estricto | Estrés de empuje / elevación dinámica | CPU 1 hilo (p50 / p99) |
|---|---|---|---|---|---|
| `v3_5k` | 5,01 MiB | 120-D → 14-D | 84/85 (98,8 %), 4,57° | — | — |
| `v4_mouth_v1` | 5,03 MiB | 124-D → 15-D | 85/85 (100,0 %), 5,70° RMSE (2,82° pico) | 84/85 (98,8 %), 5,90° RMSE | 0,238 ms / 0,274 ms (4.223 Hz) |
| `v4_pi_fast` | 521 KiB | 124-D → 15-D | 85/85 (100,0 %), 5,74° RMSE (2,84° pico) | 85/85 (100,0 %), 5,87° RMSE | 0,023 ms / 0,040 ms (41.099 Hz) |
| `v5_expressive` | 5,03 MiB | 126-D → 15-D | 27/27 (100,0 %) en banco de alta energía, 3,12° pico | 0,68–0,88× de elevación R11 (76–118 mm), esprint de 0,79 m | 0,24 ms (~4.100 Hz) |

Resultados por dataset con `v4_pi_fast` bajo ±1 grado de holgura y empujón de 0,25 m/s:

| Dataset | Resultado | RMSE |
|---|---|---|
| Bandai-Namco Motion Dataset 1 y 2 | 36/36 (100,0 %) | 4,87° |
| `exptech/g1-moves` | 17/17 (100,0 %) | 5,57° |
| Ubisoft LAFAN1 | 32/32 (100,0 %) | 7,16° |
| Video-to-Duck: baile solo | 100 %, 0 caídas | 8,27° |
| Video-to-Duck: kata de kárate solo | 99,53 % en 451 fotogramas | no disponible |

No se han publicado comparaciones con otros modelos de control bípedo en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos ONNX ocupan entre 521 KiB y 5,03 MiB y se ejecutan en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna basta. La variante `pi_fast` está pensada para Raspberry Pi.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente RAM para ONNX Runtime.
- Opciones de despliegue: `onnxruntime` (librería declarada), con el código `microduck_brain` del repositorio GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput declarados: 0,023 ms p50 y 0,040 ms p99 por inferencia en CPU monohilo para `pi_fast` (41.099 Hz); 0,238 ms p50 para `v4_mouth_v1` (4.223 Hz); 0,24 ms para `v5_expressive` (~4.100 Hz).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Microduck Universal DuckMotion (`v4_pi_fast`) | 521 KiB | 124-D → 15-D | 100 % zero-shot, 5,74° RMSE | Apache 2.0 | Hugging Face + GitHub |
| Microduck Universal DuckMotion (`v4_mouth_v1`) | 5,03 MiB | 124-D → 15-D | 100 % zero-shot, 5,70° RMSE | Apache 2.0 | Hugging Face + GitHub |
| Microduck Universal DuckMotion (`v5_expressive`) | 5,03 MiB | 126-D → 15-D | 100 % en banco de alta energía, 3,12° pico | Apache 2.0 | Hugging Face + GitHub |
| Otras políticas de control bípedo open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks son autoinformados por el autor en la model card; no se han verificado de forma independiente.
- El modelo está acoplado a una morfología concreta (Microduck / Open Duck Mini `mouth-v1`, 15 grados de libertad); no es transferible a otros robots sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; las capacidades de voz dependen de componentes externos (`faster-whisper`, Kokoro-82M).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.
- El tamaño del repo figura como 0.0 GB, posiblemente por un problema de metadatos; conviene verificar la integridad de los ficheros al descargar.
- La fecha de creación (2026-12-10) es futura respecto a la fecha habitual de consulta; verificar la vigencia del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento físico del robot; el despliegue en hardware real conlleva riesgo de daños mecánicos.
- No se documentan sesgos en el sentido de modelos lingüísticos, pero el rendimiento puede degradarse con morfologías, fricciones o voltajes distintos a los simulados.
- La generalización zero-shot se ha medido sobre bancos de mocap concretos; no hay evidencia de robustez ante terrenos irregulares, superficies deslizantes o cargas externas no simuladas.

## Enlaces

- Hugging Face: https://huggingface.co/SilentMrE/microduck-universal-duckmotion
- Demo interactiva (HF Space): https://huggingface.co/spaces/SilentMrE/microduck-universal-duckmotion-showcase
- Código y Duck Brain v2 (GitHub): https://github.com/eric-rolph/microduck-robot-brain
- Pollen Robotics (fabricante del robot): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
