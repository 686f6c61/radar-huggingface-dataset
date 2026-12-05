# Synth-NLP/laya-multilingual-massive-sint-v3-B

## Resumen

Laya multilingual massive sint v3 B es un ajuste fino del checkpoint `multilingual` del modelo Laya, desarrollado por Convai Innovations y adaptado por Synth-NLP para clasificación de intenciones en portugués de Brasil. El modelo resuelve una tarea concreta: dado un enunciado del usuario, seleccionar la intención correcta entre un conjunto de opciones predefinidas (formato de elección múltiple). Se trata de un experimento de investigación que compara el rendimiento de datos sintéticos generados por una pipeline agéntica frente a datos reales, siendo este el brazo B (solo sintético).

El modelo cuenta con 321.908.998 parámetros (aproximadamente 322 millones), lo que lo sitúa en la categoría de modelos pequeños, adecuado para despliegue en entornos con recursos limitados. Está entrenado exclusivamente con datos sintéticos en portugués y evalúa su capacidad de generalización sobre escenarios reservados no vistos durante la generación. Su relevancia radica en que documenta de forma transparente la brecha entre datos sintéticos y reales en una tarea de clasificación multilingüe, un aspecto crítico para quienes consideran sustituir anotación humana por generación automática.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, y está pensado como artefacto de investigación con estado "en progreso". No obstante, sus resultados de validación (0,826 de accuracy en intenciones vistas y 0,738 en no vistas) lo convierten en un punto de partida útil para pipelines de clasificación de intenciones en portugués con presupuesto de anotación cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tuning del checkpoint multilingual de Laya; el modelo base no detalla arquitectura en la información proporcionada) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint `multilingual` de Laya. El entrenamiento se realizó con la librería `laya.train.finetune` versión 0.4.14, con los parámetros por defecto: 4 épocas, lote efectivo de 64, objetivo `rlcd` y semilla 0, añadiendo la opción `shuffle_options=("choice",)` para barajar las opciones de elección múltiple durante el entrenamiento. Los datos de entrenamiento provienen del archivo `train_laya_B_v3.jsonl` del dataset `Synth-NLP/massive-pt-br-sintetico-v3`, con 5.405 frases sintéticas distribuidas en 30 intenciones vistas, manteniendo la misma cuenta por intención que el conjunto de entrenamiento real de referencia.

Los datos sintéticos fueron generados con Gemma 4 12B y Qwen3.5-9B mediante una pipeline agéntica. La evaluación se realizó sobre el dataset `Synth-NLP/massive-pt-br-avaliacao` con 20 opciones sorteadas entre las intenciones del conjunto, promediando las semillas 0, 1 y 2 (nivel de azar = 0,050). El modelo forma parte de un experimento comparativo; el brazo de referencia con datos reales es `Synth-NLP/laya-multilingual-massive-real`, que alcanza 0,889 en `vistas` y 0,728 en `nao_vistas`. La innovación principal no es arquitectónica sino metodológica: cuantificar la degradación de rendimiento al sustituir datos reales por sintéticos en una tarea de clasificación de intenciones.

## Capacidades

- Clasificación de intenciones en portugués de Brasil mediante formato de elección múltiple (el modelo recibe instrucciones, criterios y un enunciado, y devuelve la opción seleccionada).
- Selección entre un conjunto variable de opciones (el ejemplo de la model card usa tres opciones; la evaluación usa 20).
- Manejo de intenciones no vistas durante el entrenamiento: el modelo generaliza a escenarios reservados con una precisión de 0,738.
- Integración con la librería `laya` mediante `laya.load()` y el método `predict()` con estructura de pregunta tipo `choice`.
- No se documentan capacidades de generación libre, tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido. El modelo está especializado exclusivamente en clasificación.

## Casos de uso

- Clasificación de intenciones en asistentes de voz o chat en portugués: el modelo recibe el enunciado del usuario y un conjunto de intenciones candidatas, y devuelve la etiqueta seleccionada. Es adecuado porque su entrenamiento está alineado exactamente con ese formato de elección múltiple.
- Enrutamiento de consultas en centros de atención al cliente: permite dirigir tickets entrantes a la cola o departamento correcto entre un conjunto acotado de categorías, con un coste de anotación nulo al haberse entrenado con datos sintéticos.
- Prototipado rápido de clasificadores en portugués: al requerir solo 5.405 frases sintéticas para alcanzar 0,826 de accuracy en intenciones vistas, sirve como línea base antes de invertir en anotación humana.
- Investigación sobre calidad de datos sintéticos: el modelo es un artefacto de comparación directa con su contraparte real (`laya-multilingual-massive-real`), útil para estudios de ablación sobre pipelines de generación agéntica.
- Filtrado y preetiquetado de corpus: puede usarse para asignar etiquetas preliminares a grandes volúmenes de texto en portugués, que luego se revisan manualmente, reduciendo el esfuerzo de anotación.
- Clasificación de comandos en domótica o asistentes de hogar: el ejemplo de la model card ("ligar luz", "consultar clima", "consultar agenda") muestra su aplicabilidad directa a comandos de dispositivo con un conjunto cerrado de acciones.
- Evaluación de robustez ante intenciones no vistas: útil en entornos donde aparecen nuevas categorías con frecuencia, ya que su rendimiento en `nao_vistas` (0,738) está documentado y permite estimar el riesgo antes de desplegar.

## Benchmarks y rendimiento

Resultados de validación sobre `Synth-NLP/massive-pt-br-avaliacao` con 20 opciones sorteadas entre las intenciones del conjunto, media de las semillas 0, 1 y 2 (azar = 0,050):

| Conjunto | Acurácia | Macro-F1 |
|---|---:|---:|
| `vistas` | 0.826 | 0.801 |
| `nao_vistas` | 0.738 | 0.686 |

Referencia con datos reales (`laya-multilingual-massive-real`):

| Conjunto | Acurácia |
|---|---:|
| `vistas` | 0.889 |
| `nao_vistas` | 0.728 |

La brecha entre el brazo sintético y el real es de 0,063 puntos en intenciones vistas, mientras que en intenciones no vistas el modelo sintético supera al real en 0,010 puntos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 321,9 millones de parámetros, en fp16 el peso ronda los 0,64 GB; en fp32, unos 1,29 GB. A ello hay que sumar el overhead del runtime y del tokenizador.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería poder alojar los pesos en fp16 con margen para el contexto.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, aunque el fabricante no lo confirma en la información proporcionada.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería `laya` (`laya.load()` y `predict()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (`vistas`) | Accuracy (`nao_vistas`) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v3-B | 321,9 M | no disponible | 0,826 | 0,738 | Apache 2.0 | Hugging Face (privado según model card) |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | 0,889 | 0,728 | no disponible | Hugging Face |
| convaiinnovations/laya (base multilingual) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo base Laya y el brazo real son los comparadores naturales dentro del mismo experimento. No se dispone de datos de otros clasificadores de intenciones en portugués (como variantes de BERTimbau o XLM-R ajustadas a MASSIVE) en la información proporcionada, por lo que no se puede establecer una comparación externa rigurosa.

## Limitaciones y advertencias

- Modelo de investigación con estado "en progreso" y repositorio marcado como privado en la model card; no debe tratarse como un artefacto estable para producción.
- Entrenado exclusivamente con datos sintéticos, lo que puede introducir sesgos y artefactos propios de los generadores (Gemma 4 12B y Qwen3.5-9B) y no reflejar la distribución real del lenguaje de los usuarios.
- Rendimiento inferior al brazo con datos reales en intenciones vistas (0,826 frente a 0,889), lo que indica que la sustitución de anotación humana tiene un coste medible.
- Cobertura limitada a 30 intenciones vistas; el rendimiento cae a 0,738 en intenciones no vistas, por lo que no se recomienda para dominios con categorías abiertas o en evolución sin reentrenamiento.
- Soporte exclusivo de portugués (pt/pt-br); no se documentan capacidades multilingües efectivas pese al nombre del checkpoint base.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegue.
- Riesgo de alucinación en el sentido de seleccionar una opción incorrecta cuando el enunciado no encaja claramente en ninguna intención; el formato de elección múltiple fuerza siempre una respuesta entre las opciones dadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos derivan de Laya (Convai Innovations) y parte de los datos de otros brazos del experimento derivan de MASSIVE (© Amazon.com, Inc. o afiliadas, CC BY 4.0), lo que exige mantener la atribución correspondiente.
- El ejemplo de la model card emplea tres opciones mientras que la evaluación usa 20; el rendimiento puede variar con el número de opciones y no se documenta esa curva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v3-B
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Brazo de comparación con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento sintético: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v3
- Dataset de evaluación: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
