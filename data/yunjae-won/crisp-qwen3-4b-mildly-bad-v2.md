# yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v2

## Resumen

CRISP-Qwen3-4B-Mildly-Bad-v2 es un modelo de generacion de texto derivado de Qwen3-4B mediante destilacion contrastiva de conocimiento, publicado por el usuario yunjae-won en Hugging Face el 22 de diciembre de 2026. El modelo implementa la metodologia "Mildly Bad v2" descrita en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (Won et al., 2026, arXiv:2612.15491), que utiliza un profesor peor pero fiable —una politica Qwen3-14B con guiado negativo que comete un error aritmetico en la suma final de un ejemplo one-shot— para mejorar la destilacion hacia un estudiante de 4.022 millones de parametros.

El modelo esta especializado en razonamiento matematico y se ha entrenado sobre un split de 30.000 ejemplos de OpenThoughts math durante 50 pasos con un coeficiente KL de 0,05. Su relevancia radica en que propone una alternativa al paradigma clasico de destilacion con profesores fuertes: usar profesores deliberadamente defectuosos pero consistentes para generar senales de recompensa mas informativas en tareas de razonamiento de multiples pasos.

La evaluacion reportada alcanza un 40,15% de Accuracy@12 de media en el checkpoint step-50 sobre cinco benchmarks de competicion matematica (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre), con el modo thinking desactivado y 12 muestras por problema a temperatura 1,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (heredada de Qwen3-4B, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Destilacion contrastiva "Mildly Bad v2" |
| Profesor | Qwen3-14B (politica de referencia con guiado negativo) |
| Dataset | yunjae-won/openthoughts_math_30k_opsd_split |
| Coeficiente KL (beta) | 0,05 |
| Pasos de entrenamiento | 50 |
| Checkpoint por defecto | step-50 |
| Tamano del repositorio | 40,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.022 millones de parametros, y se afina mediante destilacion contrastiva. La perdida empleada, descrita por Won et al. (2026), compara las salidas de un profesor Qwen3-14B bajo un prompt matematico estandar frente a una politica de referencia del mismo Qwen3-14B con guiado negativo. El ejemplo one-shot del profesor empieza correctamente y comete un error aritmetico en la suma final, de modo que el profesor "peor" proporciona una senal de recompensa contrastiva mas informativa que un profesor fuerte estandar.

El entrenamiento se realiza sobre el split de 30.000 ejemplos de OpenThoughts math (dataset yunjae-won/openthoughts_math_30k_opsd_split) durante 50 pasos, con un coeficiente beta de 0,05 para la penalizacion KL inversa que regulariza al estudiante hacia su politica inicial. No se reporta el numero total de tokens procesados ni la composicion detallada del dataset en la informacion disponible, ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles (idiomas oficiales no confirmados).
- Razonamiento matematico de multiples pasos, evaluado en AMC23, AIME24, AIME25 y HMMT25.
- Destilacion de conocimiento contrastiva como tecnica de entrenamiento (no como capacidad de inferencia).
- Soporte de etiquetas think heredado de Qwen3-4B; en la evaluacion reportada el modo thinking se desactiva.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Soporte de tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas de competicion matematica: el modelo esta afinado especificamente sobre OpenThoughts math y evaluado en benchmarks tipo AIME y HMMT, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de investigacion.
- Generacion de conjuntos de datos sinteticos para destilacion: sirve como estudiante de referencia para reproducir el metodo Mildly Bad v2 y generar nuevos pares profesor-estudiante en pipelines de investigacion sobre destilacion contrastiva.
- Investigacion academica sobre destilacion: el modelo permite validar empíricamente el articulo de Won et al. (2026) comparando checkpoints intermedios (step-10 a step-50) para estudiar la dinamica de la destilacion.
- Evaluacion comparativa de tecnicas de entrenamiento: al estar disponibles los checkpoints cada 10 pasos, se puede trazar la curva de aprendizaje y comparar con destilaciones estandar sobre Qwen3-4B.
- Tutoria matematica automatizada en entornos controlados: con 12 muestras por problema a temperatura 1,0 y 16.384 tokens de generacion, el modelo puede generar multiples soluciones candidatas que un evaluador filtre por verificacion simbolica.
- Prototipado de asistentes de razonamiento en local: con 4.022 millones de parametros es viable su despliegue en GPUs de consumo para experimentos de razonamiento matematico sin depender de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb., HMMT25 nov.) | 40,15% | step-50, thinking desactivado, 12 muestras, temp. 1,0, top-p 1,0, sin top-k, 16.384 tokens max. |

No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB para los 4.022 millones de parametros mas el overhead de contexto.
- En cuantizacion de 8 bits: aproximadamente 4-5 GB de VRAM; en 4 bits: aproximadamente 2,5-3 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090, RTX 3090 y GPUs con 8 GB o mas para inferencia en fp16; GPUs consumer de 4-8 GB si se cuantiza.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria oficial reportada), text-generation-inference (tag confirmado), endpoints de Hugging Face; vLLM, llama.cpp, Ollama y TGI completos no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El tamano del repositorio (40,2 GB) indica multiples checkpoints (step-10 a step-50) ademas de los pesos en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Mildly-Bad-v2 | 4.022 M | No disponible | Accuracy@12 media 40,15% en 5 benchmarks | No disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4.022 M | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14.000 M aprox. | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre el modelo destilado y Qwen3-4B base en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Se debe consultar la licencia de Qwen3-4B base antes de cualquier despliegue en produccion.
- Idiomas soportados no confirmados: la evaluacion se realiza en ingles y el dataset es matematico en ingles; el rendimiento multilingue no esta verificado.
- Longitud de contexto no documentada en la model card: debe consultarse la del modelo base Qwen3-4B.
- El modelo esta especializado en matematicas; su rendimiento en tareas generales de texto, codigo, agentes o tool calling no se ha evaluado en la informacion disponible.
- La evaluacion con thinking desactivado sugiere que el modo de razonamiento extendido no se ha validado en esta version.
- Riesgo de alucinacion: como todo modelo de 4.000 millones de parametros afinado sobre datos matematicos, puede generar soluciones plausibles pero incorrectas; la metrica Accuracy@12 del 40,15% indica que la mayoria de muestras individuales fallan, por lo que se requiere verificacion externa (evaluadores simbolicos o muestreo multiple).
- El metodo de entrenamiento parte de profesores deliberadamente defectuosos; el modelo puede heredar patrones de error del profesor negativo si la senal contrastiva no se aplica con cuidado.
- El checkpoint por defecto es step-50; los checkpoints intermedios pueden tener un rendimiento inferior no documentado.
- Descargas y likes muy bajos (83 descargas, 0 likes en el momento de la consulta): el modelo es reciente y no ha sido validado por la comunidad.
- El articulo de referencia esta marcado como ICLR 2027 y es un preprint (arXiv:2612.15491); la reproducibilidad por terceros no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v2
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v2/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
