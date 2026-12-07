# RoboDyna/X-VLA-RoboDyna

## Resumen

X-VLA-RoboDyna es un modelo visión-lenguaje-acción (VLA) de robótica desarrollado por RoboDyna, un fine-tune del modelo base X-VLA-0.9B (2toINF/X-VLA-Pt) sobre el benchmark RoboDyna Benchmark v2. Resuelve el problema de la manipulación robótica bimanual en entornos con dinámica física real: objetos que se mueven, ruedan o caen, ventanas temporales que se cierran, cintas transportadoras y distractores. Es relevante porque la mayoría de benchmarks VLA asumen escenas cuasi-estáticas, mientras que este se centra en la dinámica, un régimen donde los modelos actuales degradan su tasa de éxito.

El modelo tiene 879,7 millones de parámetros (aproximadamente 0,9B), se distribuye en formato safetensors bajo licencia Apache 2.0 y se carga mediante `transformers` con `trust_remote_code`. Emite vectores de acción de 20 dimensiones en espacio de pose absoluta del efector final (`ee6d`) para dos brazos, con chunks de 30 pasos a 16,67 Hz (unos 1,8 s de horizonte).

Se trata de la línea base oficial del artículo *RoboDyna: A Benchmark for Evaluating Robotic Manipulation under Physically Grounded Dynamics*, pensada para evaluación reproducible bajo protocolos síncronos y asíncronos, no como un producto listo para despliegue en producción sin adaptación al robot destino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer VLA (visión-lenguaje-acción) con soft prompts por dominio; backbone Florence-2 para la torre visual; módulo de acción `EE6DActionSpace` |
| Parámetros totales | 879.738.545 (≈0,9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo solo publica safetensors en bf16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible (las instrucciones de tarea del benchmark son en inglés, pero la model card no declara cobertura lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB), con código de modelado `trust_remote_code` incluido |
| Pipeline | robotics (feature-extraction) |
| Modelo base | 2toINF/X-VLA-Pt |
| Dataset de entrenamiento | RoboDyna/robodyna-benchmark-v2 (4.050 episodios, 35 tareas, 1,37M frames) |
| Frecuencia de control | 16,67 Hz |
| Dimensión de acción | 20-D (dos brazos: xyz + rot6d + gripper por brazo) |
| Chunk de acción | 30 pasos (≈1,8 s) |
| Domain id (soft prompt) | 19 |
| Vistas de entrada | 3 vistas RGB |
| Hardware de entrenamiento | 8 × H200 |

## Arquitectura y entrenamiento

X-VLA es un transformer que combina una torre de visión-lenguaje (Florence-2, incluida en el repo) con un cabezal de acciones que predice chunks de pose del efector final. La innovación central del modelo base es un banco de *soft prompts* por dominio que permite compartir un único conjunto de pesos entre morfologías y robots distintos: cada embodiment o dataset ocupa una ranura de prompt aprendida. En este fine-tune se emplea la ranura 19, deliberadamente no usada durante el preentrenamiento, de modo que los dominios 0-18 permanecen bit a bit idénticos al checkpoint base (deriva medida de solo 1,4e-3 en el índice 19). Esto preserva las capacidades cross-embodiment originales.

El entrenamiento se realizó sobre los 4.050 episodios y 35 tareas del benchmark (1,37M frames a 16,67 Hz con tres vistas RGB), con batch global de 256 (32 por GPU) en bf16 y DDP sobre 8 H200, durante 30.000 pasos (unas 5 h 45 min). Se usó learning rate 1e-4 con `learning_coef` 0,1 para el VLM y los soft prompts (efectivamente 1e-5), esquema de 1k pasos de congelación, 2k de warmup y decaimiento coseno hasta 0,1×, con grad-clip 1,0. La pérdida mediana por bloques de 5k pasos fue 1,466, 0,258, 0,182, 0,134, 0,110 y 0,114, con mediana 0,105 en los últimos 2k pasos: la curva se aplana, lo que indica convergencia dentro del presupuesto.

Un detalle técnico relevante es que el modelo no consume la columna `action` de 14-D en espacio articular del dataset, sino `observation.endpose`. El motivo es que `EE6DActionSpace` fija sus índices de canal, por lo que un vector articular no puede rellenarse en la ranura de 20-D. Las convenciones de decodificación son estrictas: `rot6d` son las dos primeras columnas de la matriz de rotación aplanadas en orden intercalado (`c1 = v[0::2]`, `c2 = v[1::2]`), el gripper usa 1 = cerrado (invertido respecto al dataset original) y los cuaterniones de origen son scalar-first (wxyz), confirmado contra las extrínsecas de la cámara de muñeca con un error de 0,013° frente a 4,64° en el orden alternativo.

## Capacidades

- Predicción de acciones bimanuales de pose absoluta del efector final (20-D) para dos brazos, con brazo 0 = izquierdo y brazo 1 = derecho.
- Generación de chunks de acción de 30 pasos a 16,67 Hz, lo que permite control a unos 1,8 s de horizonte por inferencia.
- Condicionamiento por instrucción en lenguaje natural (VLA): la tarea se especifica mediante texto junto con las tres vistas RGB.
- Percepción visual multi-vista (tres cámaras RGB) integrada en el mismo forward que produce la acción.
- Manejo de escenas con dinámica física: objetivos en movimiento, objetos que ruedan o caen, cintas transportadoras, ventanas temporales que se cierran y distractores.
- Soporte de despliegue como servidor HTTP mediante `model.run(processor, host, port)`, con cliente separado en el repositorio upstream de X-VLA.
- Capacidad cross-embodiment heredada del modelo base, conservada porque los soft prompts de preentrenamiento no se modificaron.
- No dispone de tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso en el sentido de los LLM; su salida es acción motora, no texto.

## Casos de uso

- Evaluación comparativa de modelos VLA en manipulación dinámica: sirve como línea base oficial del benchmark RoboDyna bajo los protocolos síncrono y asíncrono, usando `scripts/eval/run_xvla_eval.sh` del repositorio de código para obtener tasas de éxito reproducibles frente a otros VLA.
- Clasificación dePick-and-place sobre cinta transportadora: el modelo predice poses absolutas con chunks de 1,8 s, lo que permite reaccionar a objetos que entran en la zona de agarre sin replanificación a nivel de cada frame.
- Manipulación bimanual con dos UR5 y pinza WSG: el vector de 20-D cubre ambas manos de forma nativa, útil para tareas de coordinación como sujetar con un brazo y operar con el otro.
- Investigación en robustez ante distractores: al haberse entrenado con distractores explícitos en el dataset, es adecuado para medir degradación de política cuando se añaden objetos no relevantes en la escena.
- Recolección de datos sintéticos y aumento de dataset: el modelo puede generar trayectorias de efector final sobre el simulador SAPIEN/RoboTwin para poblar episodios adicionales antes de un fine-tune posterior.
- Estudio de transferencia cross-embodiment: al mantener intactos los soft prompts 0-18, permite analizar cuánto del conocimiento multi-robot del checkpoint base sobrevive tras especializar la ranura 19 en una tarea concreta.
- Desarrollo de clientes de inferencia remota: el patrón servidor HTTP con `domain_id = 19` facilita integrar el modelo en un bucle de control externo que decodifique rot6d y sigmoide del gripper según las convenciones documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las tasas de éxito bajo los protocolos síncrono y asíncrono se reportan en el artículo RoboDyna, pero no incluye las cifras en el repositorio. Tampoco se proporcionan métricas de latencia o throughput de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bf16 ocupa unos 1,76 GB de pesos (879,7M parámetros); con activaciones y las tres vistas RGB conviene reservar entre 4 y 8 GB en bf16, y alrededor de 2 a 4 GB en cuantización de 8 bits (no se publican pesos cuantizados oficiales).
- GPU recomendadas: H200 o A100 para reproducir el entorno de entrenamiento y evaluaciones a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para inferencia en bf16 dada la baja huella del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en bf16, y potencialmente en 4-6 GB con cuantización, aunque no hay artefactos GGUF ni AWQ publicados.
- Opciones de despliegue: el camino documentado es `transformers` con `trust_remote_code=True` y el servidor HTTP integrado (`model.run`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; estos motores no cubren de forma estándar el pipeline de acciones VLA.
- Latencia y throughput: no disponibles. Como referencia estructural, el chunk de 30 pasos a 16,67 Hz implica que basta una inferencia cada ~1,8 s para control continuo, pero no se publica el tiempo por forward.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-VLA-RoboDyna | 0,9B | no disponible | VLA bimanual con soft prompts, fine-tune sobre RoboDyna v2 | Apache 2.0 | Hugging Face, safetensors + código |
| 2toINF/X-VLA-Pt (base) | 0,9B | no disponible | VLA cross-embodiment preentrenado, banco de soft prompts 0-18 | no disponible en la información | Hugging Face |
| Políticas específicas del benchmark RoboDyna | no disponible | no disponible | Políticas comparadas en el artículo RoboDyna | no disponible | no disponible |

No se dispone de datos de rendimiento comparado (tasas de éxito, MMLU, HumanEval ni métricas equivalentes) en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una línea base de benchmark, no un modelo de producción: la propia model card lo etiqueta como "X-VLA baseline" para evaluación, sin garantías de robustez fuera de la distribución del dataset.
- El espacio de acción está fuertemente acoplado al hardware: pose absoluta del efector final para dos brazos UR5 con pinza WSG; usarlo con otra morfología requiere reentrenamiento o al menos verificación de convenciones.
- Riesgo alto de errores silenciosos por convenciones: un `rot6d` mal desempaquetado (por ejemplo, cortando `v[0:3]`/`v[3:6]` en lugar del orden intercalado), un gripper no invertido o cuaterniones en orden incorrecto producen acciones plausibles pero erróneas.
- El modelo no consume acciones en espacio articular; si el pipeline de control espera articulaciones, hace falta cinemática inversa externa.
- Dependencia de `trust_remote_code=True`: implica ejecutar código del repositorio, con el riesgo de seguridad asociado en entornos no auditados.
- No se declaran sesgos conocidos, cobertura lingüística ni comportamiento fuera de los 35 tipos de tarea del benchmark; no hay datos sobre generalización a instrucciones libres.
- Riesgo de alucinación de acción: como todo VLA, puede generar trayectorias aparentemente válidas pero físicamente inviables cuando la escena se aleja de la distribución de entrenamiento (iluminación, fondo, objetos no vistos).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones propias que conviene verificar antes de un despliegue comercial.
- El modelo se sirve por HTTP; no se documentan límites de concurrencia, ni métricas de latencia, ni estrategias de batching para múltiples brazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoboDyna/X-VLA-RoboDyna
- Modelo base X-VLA-0.9B: https://huggingface.co/2toINF/X-VLA-Pt
- Dataset RoboDyna Benchmark v2: https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2
- Página del proyecto RoboDyna: https://robodyna.github.io/robodyna/
- Código del benchmark: https://github.com/RoboDyna/robodyna
- Artículo X-VLA (arXiv:2510.10274): https://arxiv.org/abs/2510.10274
