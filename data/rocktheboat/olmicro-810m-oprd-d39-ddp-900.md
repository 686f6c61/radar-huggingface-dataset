# RockTheBoat/olmicro-810m-OPRD-D39-DDP-900

## Resumen

Olmicro 810M · D39 · DDP · step 900 es un checkpoint intermedio experimental del modelo pequeño de lenguaje Olmicro (810 millones de parámetros), publicado por el usuario RockTheBoat sobre la base `allenai/olmicro-810m-base` de AllenAI. El modelo surge de un proceso de destilación de conocimiento y preentrenamiento continuado sobre prefijos fijos del corpus Dolma 3, con entrenamiento distribuido (DDP) en ocho GPU y un maestro congelado de la misma familia.

Se trata de un artefacto de investigación, no de un modelo listo para producción: la propia model card advierte de que el entrenamiento se interrumpió y de que el modelado de lenguaje está degradado. El estudiante original tenía una NLL de 3,22285 en el conjunto de test de WikiText-2, mientras que este checkpoint alcanza 8,85028, casi tres veces peor. La relevancia es metodológica: documenta con precisión hiperparámetros, objetivos de destilación y métricas de un experimento incompleto, útil para estudiar estabilidad de entrenamiento y transferencia profesor-estudiante en modelos de ~800 M.

El repo ocupa 1,6 GB en formato safetensors y requiere código personalizado (`trust_remote_code`), por lo que su uso está orientado a laboratorio y análisis experimental, no a despliegues de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base `allenai/olmicro-810m-base`, con soporte de código personalizado) |
| Parametros totales | 810.354.816 (el autor no indica si algun subconjunto esta congelado o activo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors, con `custom_code` (`trust_remote_code` necesario) |

## Arquitectura y entrenamiento

Arquitectura de tipo transformer decoder-only heredada de `allenai/olmicro-810m-base`, con 810.354.816 parámetros de pesos. El entrenamiento consiste en una destilación de conocimiento con preentrenamiento continuado: el estudiante es el checkpoint `stage1-step0004000` y el maestro, congelado, el checkpoint `stage1-step0191000`. Se usaron prefijos fijos del dataset `allenai/dolma3_mix-150B-1025`, que aportan 117.964.800 objetivos de predicción en total.

La función de pérdida combina un término MSE crudo sobre 15 salidas de bloque con la entropía cruzada de predicción del siguiente token, con pesos objetivo de norma de gradiente antes del recorte del 90 % y 10 % respectivamente. Los hiperparámetros documentados son: batch de 64, secuencia de 2048 tokens, LR máximo 2e-5 y 8 GPU con DDP promediando gradientes en cada paso. El checkpoint corresponde al paso 900 de este esquema (`D39-DDP-900`). No se documentan datos de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Modelado autoregresivo de texto: el autor reporta que el checkpoint está degradado en modelado de lenguaje (NLL 8,85028 en WikiText-2 test frente a 3,22285 del estudiante original).
- Etiquetas think: la model card no menciona etiquetas de razonamiento; no disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales: no documentadas; es un artefacto asociado a destilación de conocimiento y preentrenamiento continuado, sin módulos adicionales descritos.

## Casos de uso

- Estudio de estabilidad de destilación profesor-estudiante: el checkpoint permite analizar la divergencia entre el maestro congelado (`stage1-step0191000`), el estudiante (`stage1-step0004000`) y los pesos resultantes en el paso 900, usando la métrica NLL en WikiText-2 como indicador objetivo.
- Base para experimentos de reanudación de entrenamiento: al documentar batch 64, contexto 2048 y LR 2e-5, sirve para reproducir y comparar esquemas de recuperación tras una interrupción con degradación del modelo.
- Evaluación de partición de objetivos de pérdida: con la proporción 90/10 entre MSE de salidas de bloque y cross-entropy, permite estudiar cómo repartir la señal de destilación en redes de ~800 M.
- Comparación de estrategias distribuidas: el uso de DDP con promediado de gradientes por paso ofrece un punto de referencia frente a otros esquemas de paralelismo al entrenar modelos pequeños en 8 GPU.
- Análisis de corpus Dolma 3 en prefijos fijos: los 117.964.800 objetivos de predicción documentados permiten estudiar efectos de la selección y encapsulado de datos en la calidad final.
- Reproducción metodológica de código de entrenamiento: el repositorio enlazado de `OPRD-Link` (rama/commit 5e7ebc4) documenta el pipeline completo, útil como referencia didáctica para investigar en modelos de escala sub-1B.

## Benchmarks y rendimiento

El autor solo reporta la métrica de pérdida en WikiText-2 (test), sin comparación frente a modelos externos:

| Metrica | Estudiante original (`stage1-step0004000`) | Checkpoint D39-DDP-900 |
|---|---|---|
| WikiText-2 test NLL | 3,22285 | 8,85028 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa por parámetros (810 M), en fp16 el peso ocuparía ~1,6 GB y en int8 ~0,8 GB, pero el autor no publica mediciones de memoria ni de cuantización.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 8 GPU, sin especificar el modelo.
- Encaje en GPU de consumo: no confirmado por el autor.
- Opciones de despliegue: no documentadas. El repo contiene `custom_code`, por lo que la carga requiere `trust_remote_code=True`; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con modelos externos. Como referencia de la misma familia, el modelo base es `allenai/olmicro-810m-base`, también de ~810 M parámetros, y el maestro congelado `stage1-step0191000` de la misma serie; no hay datos de rendimiento en tareas estándar para ninguno de ellos en el material disponible.

## Limitaciones y advertencias

- Degradación confirmada: el autor declara explícitamente que es un checkpoint intermedio experimental de un entrenamiento interrumpido con modelado de lenguaje degradado (NLL 8,85028 frente a 3,22285 del estudiante original).
- Restricción de licencia: la licencia no está publicada en la información disponible, por lo que no puede asumirse uso comercial.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Contexto limitado: la ventana de entrenamiento es de 2048 tokens; no se documenta extensión por encima de ese valor.
- Código personalizado: requiere aceptar `trust_remote_code`; el propio autor recomienda revisar el código antes de habilitarlo.
- Sesgos y riesgo de alucinación: no documentados en el material; derivados del corpus Dolma 3 no descrito en detalle.
- Viabilidad en producción: descartada por el estado experimental, la degradación del modelo y la ausencia de evaluaciones de calidad, latencia y cuantización.
- Uso esperado: documentar y analizar experimentos de destilación, no servir como modelo de inferencia final.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D39-DDP-900
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Dataset utilizado: https://huggingface.co/datasets/allenai/dolma3_mix-150B-1025
- Código de entrenamiento (OPRD-Link, commit 5e7ebc4): https://github.com/adamo1139/OPRD-Link/tree/5e7ebc4/olmicro
