# xinyunsunshine/simtooreal-stir-humNW-policies

## Resumen

`simtooreal-stir-humNW-policies` es una colección de políticas de aprendizaje por imitación con condición de objetivo (*goal-conditioned*) para una tarea robótica muy concreta: agarrar una cuchara y remover el contenido de un recipiente en simulación con transferencia hacia el mundo real. Lo publica el usuario de Hugging Face `xinyunsunshine` bajo licencia MIT, con la etiqueta de pipeline `robotics`. No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de checkpoints de políticas robóticas acompañados de bancos de datos de objetivos, código de inferencia y resultados de evaluación.

El repositorio empaqueta varias oleadas de entrenamiento con recetas distintas (cámara ZED sola, cámara de cabeza y muñeca, modelos con y sin GRU, con y sin *domain randomization* y latencia de cámara), además de un banco de 434 referencias de profesor simulado (370 de entrenamiento y 64 reservadas) con vídeos de 12 fotogramas y máscaras RGB exactas. El tamaño del repositorio es de 7,4 GB, coherente con múltiples checkpoints y activos de vídeo.

Es relevante ahora porque documenta de forma inusualmente explícita la sensibilidad de las políticas de imitación a la latencia de cámara y a la aleatorización de dominio: las tablas publicadas muestran caídas fuertes de éxito cuando se desactivan retardos o cuando se evalúa fuera de distribución. Ningún checkpoint ha sido probado en hardware físico, según la propia documentación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control robótico con condición de objetivo, basada en observaciones visuales (vídeo de 12 fotogramas de objetivo, RGB y máscaras) y propiocepción; variantes con salida global de 12 dimensiones y variante recurrente con GRU |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana de condicionamiento fija de 12 fotogramas de objetivo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `student.pt` (PyTorch) y configuración, vídeos y máscaras en el propio repositorio |

## Arquitectura y entrenamiento

La documentación describe políticas entrenadas por imitación a partir de referencias de un profesor simulado (*teacher*). Cada referencia incluye una grabación completa, un segmento de remover, una previsualización de 12 fotogramas y las entradas exactas de objetivo en RGB y máscara. El banco completo de objetivos contiene 434 referencias: 370 de entrenamiento (50 originales más 320 vídeos rotados) y 64 reservadas para validación, que deben mantenerse fuera del entrenamiento.

Las variantes documentadas difieren en las entradas de observación: modelos solo de cabeza (*head-only*) con vídeo de objetivo global de 12 dimensiones, modelos con cámara ZED, y un modelo de diciembre de 2026 que usa RGB y máscaras en vivo de cabeza y muñeca con un clip de objetivo de 12 fotogramas grabado por el profesor. Una línea de trabajo añade una GRU sobre cuatro observaciones para capturar historial temporal. En entrenamiento se aplican perturbaciones de entrada radial de ±5 mm y *domain randomization* (DR), y se modelan retardos de cámara: 6 ± 1 pasos de política (100 ± 17 ms) en la oleada `zed1hrdl/`, o un retardo re-muestreado uniformemente entre 0 y 7 pasos (0 a 4 en las variantes solo RGB) en `zed1hrdu/`. No se documentan datos de RLHF, DPO ni entrenamiento por refuerzo.

## Capacidades

- Control robótico de una tarea concreta: agarrar una cuchara y remover dentro de un recipiente en simulación, guiado por un objetivo visual de 12 fotogramas.
- Condicionamiento de objetivo visual: acepta exactamente 12 fotogramas PNG de objetivo más sus máscaras correspondientes, con orden de fotogramas y archivo JSON de índices proporcionado.
- Política de 12 dimensiones de salida global en las variantes "Global-12"; variante recurrente con GRU para historial.
- Robustez configurable frente a retardo de cámara (latencia) y frente a perturbaciones de entrada radial de ±5 mm.
- Evaluación en condiciones *clean* y *DR* (con latencia, aleatorización de dominio y ruido de entrada).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, *tool calling*, capacidades de agente ni multilingüismo.

## Casos de uso

- Automatización de laboratorio en tareas de remover o mezclar: la política puede sustituir a un operario en un estación de simulación para remover ingredientes, condicionada por un vídeo de objetivo de 12 fotogramas y validada frente a referencias del profesor.
- Evaluación de sim-to-real en robótica de manipulación: el repositorio incluye configuraciones emparejadas *clean* frente a *DR* que permiten medir la brecha entre simulación ideal y simulación con retardos y aleatorización, como paso previo a la integración en hardware.
- Investigación sobre sensibilidad a la latencia: el repositorio compara retardos fijos de 6 ± 1 pasos frente a retardos muestreados uniformemente en 0–7 pasos, útil para estudiar cómo afecta el retardo del sensor al rendimiento de políticas de imitación.
- Generación de datos de condicionamiento estandarizados: los bancos `matched_train_goal_inputs.zip` y `matched_validation_goal_inputs.zip` sirven como conjunto de referencia reproducible para comparar políticas de remover.
- Punto de partida para entrenar políticas con cámara de muñeca: el checkpoint de diciembre de 2026 usa RGB y máscaras de cabeza y muñeca en vivo, y la documentación señala explícitamente que requiere integrar la cámara de muñeca antes de su uso real.
- Referencia para diseño de tuberías de evaluación: la documentación detalla qué número de éxito corresponde a qué condición (latencia activa, DR activa, ruido de entrada activo), algo aplicable al diseño de paneles de evaluación internos.

## Benchmarks y rendimiento

Los resultados que siguen son tasas de éxito en simulación publicadas por el autor, con identificadores `ID` (en distribución) y `OOD` (fuera de distribución).

| Checkpoint | Condición | ID SR | OOD SR |
|---|---|---:|---:|
| ZED DR 35k | Solo latencia, DR desactivada | 47/50 (94.0%) | 110/198 (55.6%) |
| ZED DR 70k | Latencia + DR | 28/50 (56.0%) | 115/198 (58.1%) |
| ZED DR 90k | Latencia + DR | 36/50 (72.0%) | 109/198 (55.1%) |
| B1 35k: Global-12, cuatro observaciones | Clean | 46/50 (92.0%) | 151/198 (76.3%) |
| R12 70k: Global-12, cuatro observaciones + GRU | Clean | 46/50 (92.0%) | 164/198 (82.8%) |

| Checkpoint | Condición | Resultado |
|---|---|---:|
| No-wrist proprio entry DR 50k | Panel de objetivos rotados reservados, sin ruido de entrada | 56.25% DR / 89.06% clean |
| No-wrist proprio entry DR 50k | Panel de objetivos rotados reservados, con ruido de entrada | 64.06% DR / 89.06% clean |
| No-wrist proprio entry DR 50k | InD canónico | 70% DR / 96% clean |
| No-wrist proprio entry DR 50k | OOD canónico ponderado por familia | 43.46% DR / 72.44% clean |
| Circle-video head + wrist latency/DR 4.5 cm, 85k | Latencia + DR, conjunto estricto | 198/262 (75.6%) global; 153/212 (72.2%) reservado |
| Modelo histórico 85k (panel revisado) | Latencia + DR | ID 45/50 (90.0%); OOD 146/198 (73.7%) |

Notas de lectura de los datos: las cifras corresponden a paneles revisados tras eliminar 14 intentos de espiral duplicados; las secciones más antiguas conservan 262 intentos totales y 212 OOD. Las columnas de latencia 0 colapsan para todas las variantes: el robot coge la cuchara y la lleva al recipiente, pero no completa la tarea. Las configuraciones con cámara de muñeca y con cámara ZED son recetas distintas y no comparables directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 7,4 GB, pero tamaño de pesos por checkpoint concreto no está desglosado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp ni Ollama (no aplica); el repositorio incluye código de inferencia emparejado con cada checkpoint, un cargador validado solo de cabeza y contratos de cámara.
- Latencia y rendimiento: no se publican cifras de throughput ni latencia en milisegundos aparte del retardo de cámara modelado en entrenamiento (6 ± 1 pasos de política, 100 ± 17 ms). La latencia se mantiene activa en las evaluaciones que la incluyen.
- Hardware físico: no probado, según la documentación. Se requiere integración del nodo de política con cámara de muñeca (el nodo actual solo de cabeza rechaza checkpoints con entrada de muñeca) y de la alimentación de muñeca en hardware.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparaciones con otras políticas de imitación ni con modelos de fundación robótica externos; los únicos contrastes son internos entre checkpoints.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simtooreal-stir-humNW-policies | no disponible | 12 fotogramas de objetivo | 56–96% según checkpoint y condición | MIT | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea única: el modelo solo cubre la tarea de remover en simulación; no es general y no se documentan capacidades fuera de ella.
- Sin validación en hardware: todos los resultados son de simulación. La integración con cámara de muñeca y el nodo de política actual (solo de cabeza) requieren trabajo adicional.
- Alta sensibilidad a la latencia: con los retardos desactivados (lag 0) todas las variantes muestran colapso del éxito, lo que exige reproducir las condiciones de latencia de entrenamiento en cualquier despliegue.
- Brecha OOD relevante: las tasas OOD se sitúan entre el 43,46% y el 82,8% según checkpoint, muy por debajo de las tasas en distribución.
- Contaminación de datos posible: el banco reservado de 64 referencias debe mantenerse excluido del entrenamiento de forma explícita.
- Repositorio heterogéneo: mezcla checkpoints de recetas incompatibles (ZED frente a cabeza y muñeca, con y sin GRU, distintos regímenes de retardo), por lo que las cifras no son directamente comparables entre oleadas.
- Licencia MIT: permite uso comercial, pero no hay garantía de exactitud ni de robustez en producción.
- Sin datos de sesgo, idiomas ni alucinación: no aplica, al no existir componentes lingüísticos; tampoco hay información sobre seguridad en entornos físicos.
- Sin cifras de requisitos de cómputo ni de huella de memoria por checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies
- Banco de objetivos emparejados (434 referencias): https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/stir_entry_goal_bank_20261218/README.md
- Entradas de entrenamiento: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/stir_entry_goal_bank_20261218/archives/matched_train_goal_inputs.zip
- Entradas reservadas: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/stir_entry_goal_bank_20261218/archives/matched_validation_goal_inputs.zip
- Checkpoint matched-entry 50k: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/stir_no_wrist_proprio_entry_dr_50k_20261218/README.md
- Pesos del checkpoint 50k: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/stir_no_wrist_proprio_entry_dr_50k_20261218/student.pt
- Paquete de checkpoints seleccionados: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/stir_selected_20261216/README.md
- Checkpoint 85k head + wrist: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/circle_video_head_wrist_latdr_4p5cm_85k/README.md
- Vídeo de condicionamiento de 12 fotogramas (train_000): https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/resolve/2ccdec0051e6e9b98c6eaab0a5c2d4e23de20f61/circle_video_head_wrist_latdr_4p5cm_85k/assets/conditioning_videos/train_000_goal12_preview.mp4
- Fotogramas PNG y máscaras del ejemplo: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/tree/2ccdec0051e6e9b98c6eaab0a5c2d4e23de20f61/circle_video_head_wrist_latdr_4p5cm_85k/assets/global12/frames/train_000
- Orden de fotogramas e índices: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/2ccdec0051e6e9b98c6eaab0a5c2d4e23de20f61/circle_video_head_wrist_latdr_4p5cm_85k/assets/global12/train_000_goal12.json
