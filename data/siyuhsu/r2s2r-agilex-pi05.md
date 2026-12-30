# siyuhsu/r2s2r-agilex-pi05

## Resumen

`siyuhsu/r2s2r-agilex-pi05` es un conjunto de políticas de control robótico bimanual basadas en π0.5 (implementación StarVLA) para la tarea de "coger un objeto y depositarlo en una cesta" con brazos AgileX PiPER, PiPER X y Nero. Lo publica el usuario siyuhsu como derivado del proyecto InSpatio-R2S2R y del modelo base `tenstep/pi_model_starvla`.

El paquete incluye cinco checkpoints (uno por configuración de brazo y montaje) junto con los datasets de demostración en formato LeRobot v2.1 a 20 Hz, generados íntegramente en simulación con Isaac Sim. Cada checkpoint ocupa 8,3 GB en bfloat16, el repositorio completo suma 55,8 GB y cada política consume tres cámaras RGB de 640×480 más el estado articular absoluto para predecir bloques de 30 pasos de acción a 20 Hz.

Su relevancia es metodológica: documenta de forma explícita el pipeline real2sim2real con estación, cámaras, límites articulares e hiperparámetros de accionamiento, y publica tasas de éxito medidas sobre 60 disposiciones no vistas (entre 49/60 y 56/60). El autor advierte que nada se ha probado en robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de π0.5 / PaliGemma, implementada con StarVLA |
| Parametros totales | no disponible (peso del checkpoint: 8,3 GB en bfloat16) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16, safetensors) |
| Idiomas soportados | zh, en |
| Licencia | other (mixta: ver sección de licencias; incluye Gemma Terms of Use y CC BY 4.0 para datasets) |
| Formato de pesos | safetensors (bfloat16) más card.json, config.yaml, dataset_statistics.json y tokenizer.model |
| Pipeline | robotics |
| Entrada | 3 cámaras RGB 640×480 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y estado articular absoluto (rad) más apertura de pinza (m, 0–0,1) |
| Salida | bloques de 30 pasos de acción a 20 Hz |
| Dimension de estado/accion | 14 (PiPER y PiPER X) o 16 (Nero, 7 articulaciones) |
| Datos de entrenamiento | 1.198–1.200 demostraciones por variante, en LeRobot v2.1, 20 Hz |

## Arquitectura y entrenamiento

El modelo sigue el esquema de π0.5 en la implementación de StarVLA: un backbone de visión-lenguaje heredado de PaliGemma que codifica las tres vistas de cámara junto con el estado del robot y produce tokens de acción autoregresivos, emitidos en bloques de 30 pasos a 20 Hz. Los checkpoints se han obtenido por ajuste fino de `tenstep/pi_model_starvla` (Apache-2.0, derivado de openpi π0.5), por lo que heredan los componentes PaliGemma y el tokenizador asociado.

El entrenamiento utiliza exclusivamente demostraciones simuladas generadas con Isaac Sim a partir de los activos de InSpatio-R2S2R, con estación y brazos modificados. La estación simulada mide 1600×800 mm, con bases separadas 612,4 mm, cámara frontal D435 a 724 mm sobre la mesa, 30 mm a la izquierda del punto medio y con inclinación de 46 grados hacia abajo, una D435 en cada muñeca y pinzas paralelas AgileX de 100 mm de apertura máxima. Cada variante se entrenó con unas 1.200 demostraciones; la información disponible no detalla composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control bimanual de mesa para la tarea concreta de coger un objeto y depositarlo en una cesta, con tres brazos AgileX: PiPER (6 articulaciones), PiPER X (6 articulaciones) y Nero (7 articulaciones).
- Política de imitación condicionada por tres vistas RGB (vista cenital y dos vistas de muñeca) más estado articular absoluto y apertura de pinza.
- Predicción de trayectorias articulares en bloques de 30 pasos a 20 Hz con salida de posiciones articulares absolutas en radianes y apertura de pinza en metros.
- Generalización medida a disposiciones de escena no vistas: 49/60 a 56/60 según variante sobre 60 layouts nuevos y 60 segundos de margen por episodio.
- Robustez parcial a variación visual del entorno: entre 22/30 y 30/30 en apariencia aleatoria frente a 26/30–28/30 en mesa blanca.
- Ejecución mediante servidor `r2s2r serve starvla` sobre StarVLA e InSpatio-R2S2R.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión general fuera de las tres cámaras de control ni capacidades de audio.

## Casos de uso

- Validación de pipelines real2sim2real: usar los datos y pesos para comprobar la cadena completa (simulación, entrenamiento, servicio y control) antes de invertir en recolección real, gracias a que la estación y las cámaras están documentadas al milímetro.
- Exploración de transferencia sim-a-real en mesa bimanual: desplegar una de las políticas en un banco AgileX PiPER con las tres D435 documentadas y comparar las 56/60 de simulación con el rendimiento físico.
- Generación de datos sintéticos de referencia: los datasets LeRobot v2.1 a 20 Hz con 1.200 demostraciones por variante sirven como base para preentrenamiento o como línea base sobre la que medir el impacto de datos reales.
- Estudio comparativo de configuración de estación: las cinco variantes (PiPER, PiPER X, dos montajes de Nero y la celda original) permiten analizar cómo el cambio de brazo, de 6 a 7 articulaciones y de orientación de la base altera la tasa de éxito.
- Control de bajo nivel en laboratorio: la salida de 30 pasos a 20 Hz puede integrarse en un bucle de control donde la política propone trayectorias y un controlador articular aplica los límites de velocidad y par.
- Referencia para ajustar el driver de PiPER X: aunque el driver upstream solo cubre PiPER, el formato de datos es idéntico (14 dimensiones), lo que permite adaptar modelos y límites articulares de PiPER X con cambios acotados.
- Benchmark interno de políticas VLA: las 60 disposiciones fijas y el criterio de 60 segundos permiten comparar nuevas políticas frente a estas tasas de éxito.

## Benchmarks y rendimiento

Evaluación del autor sobre 60 disposiciones no vistas, éxito si el objeto está en la cesta en 60 s:

| Variante | Brazo | Dim. estado/acción | Demos | Éxito | Mesa blanca | Apariencia aleatoria |
|---|---|---|---|---|---|---|
| `piper` | PiPER, 6 articulaciones | 14 | 1200 | 56/60 | 26/30 | 30/30 |
| `piper_x` | PiPER X, 6 articulaciones | 14 | 1200 | 56/60 | 28/30 | 28/30 |
| `nero` (panel alejado) | Nero, 7 articulaciones | 16 | 1199 | 53/60 | 28/30 | 25/30 |
| `nero_panel_to_desk` (panel hacia la mesa) | Nero, 7 articulaciones | 16 | 1198 | 49/60 | 27/30 | 22/30 |
| `piper_reference_cell` | PiPER, celda original InSpatio-R2S2R | 14 | 1200 | 54/60 (otros layouts) | – | – |

El autor señala que las diferencias entre filas son pequeñas y que 60 disposiciones no bastan para establecer un ranking: repetir el test con el mismo modelo PiPER cambió el resultado en 7 de 56 disposiciones compartidas. La fila `piper_reference_cell` emplea una estación distinta y no es directamente comparable. No se han publicado resultados de benchmarks en la información disponible más allá de estas tablas de éxito de tarea.

## Requisitos de hardware

- Peso por checkpoint: 8,3 GB en bfloat16; el repositorio completo ocupa 55,8 GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el checkpoint en bfloat16 exige del orden de 16 GB de VRAM solo para pesos, a los que se suman las activaciones y el coste de tres flujos de vídeo 640×480.
- GPU recomendadas: no disponible; no se publican mediciones en A100, H100 ni tarjetas de consumo.
- Encaje en GPU de consumo: no confirmado; el tamaño del checkpoint en bfloat16 impide cargarlo entero en GPUs de consumo con 12–16 GB sin cuantización, y la información disponible no documenta variantes cuantizadas.
- Despliegue: servidor `r2s2r serve starvla models/piper --host 127.0.0.1 --port 10093` sobre InSpatio-R2S2R con librería StarVLA; no se documentan recetas para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponible. La política emite 30 pasos de acción a 20 Hz, es decir, 1,5 s de trayectoria por inferencia, pero no se reportan tiempos de cómputo por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `siyuhsu/r2s2r-agilex-pi05` | VLA π0.5 con StarVLA, bimanual | no disponible (checkpoint 8,3 GB bf16) | no disponible | 49/60–56/60 en 60 layouts simulados | Mixta: Gemma Terms + CC BY 4.0 (datos) + Apache-2.0 (componentes) | Hugging Face, 0 descargas, 0 likes |
| `tenstep/pi_model_starvla` (modelo base) | VLA π0.5 con StarVLA | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, vía StarVLA |
| π0.5 (openpi) | VLA generalista | no disponible | no disponible | no disponible | no disponible en esta ficha | openpi |
| InSpatio-R2S2R (referencia) | Pipeline y celdas real2sim2real | no aplica | no disponible | 54/60 (otros layouts) en la variante `piper_reference_cell` | Código Apache-2.0, activos CC BY 4.0 | GitHub y Hugging Face |

No se dispone de datos públicos comparables para otros modelos VLA específicos de brazos AgileX; las cifras de éxito de este modelo solo son comparables con las de la propia tarea.

## Limitaciones y advertencias

- Nada ha sido probado en robot físico: todos los datos y evaluaciones son simulados.
- Solo 6 objetos y 1 cesta; no se han probado objetos nuevos en evaluación.
- Las demostraciones alcanzan hasta 1,65 rad/s de velocidad articular, por encima del límite por defecto (0,3 rad/s) y del máximo (1,5 rad/s) del programa de robot real upstream. No ejecutar en hardware sin una comprobación supervisada a baja velocidad.
- Los dos checkpoints de Nero no son intercambiables: la elección depende de la orientación del panel de conectores de la base. Con el montaje equivocado, los ángulos articulares son completamente distintos.
- Nero requiere código de 7 articulaciones que el proyecto upstream no soporta (asume 6); ese cambio no está incluido en el repositorio.
- Las ganancias de accionamiento de Nero se tomaron prestadas de PiPER y no se midieron en el robot físico.
- PiPER X comparte formato de datos con PiPER, pero el driver upstream solo soporta PiPER; hay que adaptar modelo de brazo y límites articulares.
- La licencia no es única: los modelos heredan términos de Gemma (ai.google.dev/gemma/terms), los componentes de StarVLA y openpi son Apache-2.0 y los datasets se comparten como CC BY 4.0. Revisar cada capa antes de uso comercial.
- Evaluación con solo 60 disposiciones: la repetibilidad es limitada (7 de 56 disposiciones cambiaron de resultado al repetir el test de PiPER), por lo que las diferencias entre variantes no son concluyentes.
- Riesgo de sesgo hacia la estación, iluminación y apariencia de la simulación de Isaac Sim; la caída de éxito en apariencia aleatoria (hasta 22/30) sugiere fragilidad ante cambios visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siyuhsu/r2s2r-agilex-pi05
- Proyecto InSpatio-R2S2R (código): https://github.com/inspatio/InSpatio-R2S2R
- Activos InSpatio-R2S2R: https://huggingface.co/datasets/inspatio/R2S2R
- StarVLA (framework de entrenamiento y servicio): https://github.com/starVLA/starVLA
- Modelo base: `tenstep/pi_model_starvla` (Apache-2.0, derivado de openpi π0.5)
- Términos de la licencia Gemma: https://ai.google.dev/gemma/terms
