# twanghcmut/bridgequant-libero-76m-steprows

## Resumen

bridgequant-libero-76m-steprows es una ablación del modelo BridgeQuant 76M (TinyVL) desarrollada por el usuario twanghcmut para tareas de manipulación robótica en los cuatro entornos del benchmark LIBERO (Long, Spatial, Goal y Object). Se trata de un modelo de visión-lenguaje-acción (VLA) entrenado desde cero que toma observaciones visuales y una instrucción en lenguaje natural y genera secuencias de acciones motoras de 16 pasos (chunks) para un brazo robótico simulado.

La innovación principal de esta variante es la introducción de una máscara dura que vincula las 64 filas de puente (bridge rows) del módulo BridgeQuant a los pasos del chunk de acciones: cada cuarto de los 16 pasos lee 16 filas compartidas y 12 propias, sin solapamiento. Esto contrasta con la receta base (bridgequant-libero-76m) que no aplica la máscara. El objetivo es estudiar si la especialización por paso mejora la representación de la dinámica de la acción.

El modelo tiene 64.826.027 parámetros reales según safetensors y un tamaño de repo de 0,3 GB. Está pensado exclusivamente para investigación en robótica y evaluación en el benchmark LIBERO-500, no para uso general. La licencia es "other" y no se declaran idiomas soportados. Su relevancia es acotada: es una ablación técnica dentro de una línea de trabajo concreta (BridgeQuant async VLA), útil para quienes investigan arquitecturas VLA eficientes y decodificación de acciones por chunks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en BridgeQuant async, con encoder de texto BERT-mini congelado y módulo de puente con máscara por paso (step-row groups) |
| Parametros totales | 64.826.027 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el chunk de acción es de 16 pasos; el contexto de observación no se especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`), más YAML/JSON de configuración (`bridgequant_vla.yaml`, `config.json`, `metadata.json`, `norm_stats.json`, `train_config.yaml`) |

## Arquitectura y entrenamiento

El modelo es una política VLA entrenada desde cero sobre las cuatro suites de LIBERO. La arquitectura combina un encoder de texto congelado (BERT-mini, cargado desde el Hub) con un módulo BridgeQuant cuyas 64 filas de puente se asignan de forma determinista a los pasos del chunk de acciones mediante una máscara dura: `expert.step_row_groups: 4`, `step_row_shared: 16`, sin solapamiento. Así, cada uno de los cuatro grupos de 4 pasos del chunk de 16 lee 16 filas compartidas y 12 filas propias.

El entrenamiento se realizó desde cero con la receta de BridgeQuant 76M, sin preentrenamiento previo, y la evaluación usa el mismo YAML de entrenamiento (`train_config.yaml`). Según la model card, el reparto de filas está "vivo": las filas de grupos de paso distintos presentan un coseno de 0,49, frente a 0,78 dentro de un mismo grupo, lo que indica que la especialización por paso emerge y no colapsa. El coste de esta separación es una discontinuidad ("seam") en cada frontera de grupo, donde la acción salta aproximadamente un 30% más. La variante con solapamiento y preentrenamiento es `bridgequant-libero-76m-v2`.

## Capacidades

- Generación de secuencias de acciones robóticas de 16 pasos (chunks) a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de manipulación en entornos simulados de LIBERO (Long, Spatial, Goal, Object).
- Comprensión de instrucciones en lenguaje natural mediante el encoder de texto BERT-mini congelado.
- Especialización por paso dentro del chunk gracias a la máscara de filas por grupo.
- Evaluación reproducible mediante el script `scripts/eval_libero.py` del repositorio de código.
- No soporta tool calling, function calling, agentes multi-paso generales, visión de propósito general ni audio.
- Capacidades multilingües: no disponibles (el encoder de texto es BERT-mini, pero no se declaran idiomas).

## Casos de uso

- Investigación en arquitecturas VLA eficientes: el modelo sirve como punto de comparación para estudiar el efecto de la máscara por paso frente a la receta sin máscara, con métricas ya publicadas en LIBERO-500.
- Ablación controlada de BridgeQuant: al compartir receta con `bridgequant-libero-76m`, permite aislar el impacto de `step_row_groups` y `step_row_shared` en el rendimiento por suite.
- Evaluación de políticas de manipulación en simulación: se puede puntuar con `eval_libero.py` sobre las cuatro suites para obtener medias de éxito reproducibles (K = 16, un paso de flow).
- Estudio de discontinuidades en la acción: la "seam" del ~30% en las fronteras de grupo es un fenómeno concreto que se puede analizar para diseñar mejores esquemas de reparto de filas.
- Base para variantes con solapamiento o preentrenamiento: el propio autor indica que `bridgequant-libero-76m-v2` extiende esta línea, por lo que este modelo sirve como referencia base.
- Docencia y reproducción de experimentos: el bundle completo (pesos, normalización, YAMLs) permite reproducir el entrenamiento y la evaluación en un entorno controlado con el código de VLAOpt.

## Benchmarks y rendimiento

Resultados en LIBERO-500 (50 episodios por tarea, 10 tareas por suite, K = 16, un paso de flow; media de tres ejecuciones):

| Suite | Este modelo (steprows) | Sin máscara (bridgequant-libero-76m) |
|---|---|---|
| Long | 91,73 | 94,80 |
| Spatial | 97,53 | 98,00 |
| Goal | 97,87 | 96,20 |
| Object | 99,93 | 99,60 |
| Media | 96,77 | 97,15 |

La máscara por paso mejora Goal (+1,67) y Object (+0,33), pero empeora Long (-3,07) y Spatial (-0,47), con una media global ligeramente inferior (-0,38). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 64,8M de parámetros en fp32 serían ~0,26 GB de pesos, más el encoder BERT-mini congelado y los buffers de observación.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería bastar para inferencia.
- Cabe en GPU consumer: sí, previsiblemente, dado el reducido número de parámetros.
- Opciones de despliegue: el código de referencia es `https://github.com/VLAOpt/bridgequant-async`, con carga mediante `load_trainable_weights(policy, "<dir>")` tras `BridgeQuantAsyncVLA.from_pretrained(...)` y evaluación con `uv run python scripts/eval_libero.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO-500 media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bridgequant-libero-76m-steprows (este) | 64,8M | no disponible | 96,77 | other | Hugging Face |
| bridgequant-libero-76m (sin máscara) | no disponible (misma receta, 76M nominal) | no disponible | 97,15 | other | Hugging Face |
| bridgequant-libero-76m-v2 (con solapamiento y preentrenamiento) | no disponible | no disponible | no disponible en la información | other | Hugging Face |

No se dispone de datos de otros modelos VLA comparables (p. ej. OpenVLA, RT-2) en la información proporcionada, por lo que la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Modelo de investigación acotado al benchmark LIBERO; no está validado para robótica real ni para tareas fuera de las cuatro suites.
- La máscara por paso introduce una discontinuidad ("seam") en cada frontera de grupo, con saltos de acción ~30% mayores, lo que puede degradar la suavidad del control.
- Rendimiento inferior a la receta sin máscara en Long (-3,07) y ligeramente en Spatial (-0,47); la media global es 0,38 puntos menor.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; no se especifican restricciones en la model card.
- No se declaran idiomas soportados ni sesgos conocidos; el encoder BERT-mini congelado limita la comprensión lingüística a lo que ese modelo cubra.
- Riesgo de alucinación de acciones no cuantificado; al ser una política de control, los fallos se manifiestan como acciones incorrectas, no como texto.
- Sin datos de cuantización ni de despliegue en producción; requiere el código y los YAML del repositorio VLAOpt para cargarse correctamente.
- Entrenado desde cero sin preentrenamiento, lo que limita su generalización fuera de la distribución de LIBERO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twanghcmut/bridgequant-libero-76m-steprows
- Variante v2: https://huggingface.co/twanghcmut/bridgequant-libero-76m-v2
- Código: https://github.com/VLAOpt/bridgequant-async
