# Synth-NLP/laya-multilingual-massive-sint-v3-C

## Resumen

Laya multilingual massive sint v3 C es un ajuste fino del checkpoint multilingue de Laya, un modelo de la familia Convai Innovations orientado a la interaccion conversacional mediante agentes. Lo publica el grupo Synth-NLP como parte de un experimento controlado que compara el rendimiento de datos sinteticos generados por una pipeline agentica frente a datos reales en la tarea de clasificacion de intenciones en portugues de Brasil. El modelo resuelve una tarea concreta: dado un enunciado del usuario, seleccionar la intencion correcta entre un conjunto de opciones predefinidas.

El modelo cuenta con 321.908.998 parametros totales (aproximadamente 322 millones) y se distribuye en formato safetensors con un tamano de repositorio de 0,7 GB. Esta entrenado exclusivamente para portugues y se apoya en la interfaz de la libreria `laya`, que expone una API de prediccion basada en preguntas de tipo `choice` con criterios declarados. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es metodologica mas que de producto: forma parte de una comparativa de brazos (A, B, C, D) donde este brazo C combina la mitad de las frases del brazo B con 30 intenciones nuevas sinteticas, manteniendo el mismo volumen total de entrenamiento. El estado declarado por el autor es de modelo de investigacion con resultados en curso, y el repositorio figura como privado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya de Convai Innovations; no se detalla en la informacion proporcionada) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt, variante pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base Laya en la informacion proporcionada: la model card no especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimension oculta o mecanismo de atencion. Lo que si se documenta es el procedimiento de ajuste fino. El entrenamiento se realizo sobre el fichero `train_laya_C_v3.jsonl` del dataset `Synth-NLP/massive-pt-br-sintetico-v3`, con la configuracion por defecto de `laya.train.finetune` 0.4.14: 4 epocas, lote efectivo de 64, objetivo `rlcd`, semilla 0 y la opcion adicional `shuffle_options=("choice",)`, que aleatoriza el orden de las opciones de respuesta durante el entrenamiento.

La particularidad del brazo C dentro del experimento es la composicion del dataset: toma la mitad de las frases del brazo B y anade 30 intenciones nuevas de caracter sintetico, manteniendo el total de ejemplos identico al del brazo B. Los datos sinteticos fueron generados con Gemma 4 12B y Qwen3.5-9B. El grupo de comparacion con datos reales es `Synth-NLP/laya-multilingual-massive-real`. No se documenta en la informacion disponible el uso de RLHF, DPO ni ninguna innovacion de decodificacion (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de intenciones en portugues de Brasil: selecciona una etiqueta entre un conjunto de opciones declaradas en la consulta, con soporte para 20 opciones sorteadas en la evaluacion.
- Prediccion estructurada mediante la API de `laya`: el modelo recibe un diccionario con `type`, `instructions` y `criteria`, y devuelve la opcion elegida en `answers`.
- Manejo de intenciones no vistas: el conjunto `nao_vistas` contiene escenarios reservados que nunca se usaron en la generacion de datos, y el modelo obtiene 0,714 de accuracy sobre ellos.
- Robustez al orden de opciones: el entrenamiento con `shuffle_options=("choice",)` busca que la prediccion no dependa de la posicion de la etiqueta correcta en la lista de criterios.
- Capacidad multilingue limitada: aunque el checkpoint base es multilingue, este ajuste esta especializado en portugues y no se documentan capacidades en otros idiomas.
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado de intenciones en asistentes de voz o chat en portugues: el modelo recibe el enunciado transcrito y una lista cerrada de intenciones del dominio (consultar clima, consultar agenda, encender luz) y devuelve la etiqueta seleccionada, que el orquestador usa para despachar la accion correspondiente.
- Clasificacion de tickets de soporte en portugues: con 20 opciones de categoria sorteadas por consulta, el modelo puede asignar cada mensaje entrante a un departamento o cola de atencion, aprovechando su accuracy de 0,795 en el conjunto `vistas`.
- Investigacion sobre calidad de datos sinteticos: el modelo sirve como brazo de control en experimentos que comparan el rendimiento de datos generados por LLM frente a datos anotados por humanos, con la referencia real de 0,889 y 0,728 en los dos conjuntos de evaluacion.
- Prototipado rapido de clasificadores de dominio acotado: al declarar las intenciones directamente en la llamada (`criteria`), se puede cambiar el conjunto de etiquetas sin reentrenar, util para validar taxonomias antes de invertir en anotacion.
- Evaluacion de robustez ante escenarios no vistos: el conjunto `nao_vistas` permite medir la degradacion del modelo cuando aparecen intenciones fuera de la distribucion de generacion, un caso frecuente en produccion cuando el catalogo de intenciones crece.
- Base para experimentos de destilacion o ajuste posterior: con 322 millones de parametros y pesos en safetensors bajo Apache 2.0, es un punto de partida viable para ajustes adicionales en portugues sobre tareas de clasificacion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2. El azar se situa en 0,050.

| Conjunto | Accuracy | Macro-F1 |
|---|---:|---:|
| `vistas` | 0,795 | 0,776 |
| `nao_vistas` | 0,714 | 0,671 |
| Referencia real, `vistas` | 0,889 | no disponible |
| Referencia real, `nao_vistas` | 0,728 | no disponible |

La comparacion directa con el modelo entrenado con datos reales muestra una brecha de 0,094 puntos de accuracy en el conjunto `vistas` y de solo 0,014 puntos en `nao_vistas`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321.908.998 parametros, en FP16 se requieren aproximadamente 0,65 GB solo para los pesos, mas el overhead de activaciones y del runtime; en cuantizacion de 8 bits, alrededor de 0,35 GB, y en 4 bits, en torno a 0,2 GB. No se documentan cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia alojar el modelo en FP16 sin problemas; para lotes grandes o despliegue concurrente se recomienda una RTX 4090, L4 o A10G.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: la model card solo documenta la libreria `laya` (`laya.load` y `agente.predict`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy `vistas` | Accuracy `nao_vistas` | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v3-C | 321,9 M | no disponible | 0,795 | 0,714 | Apache 2.0 | publico en HF |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | 0,889 | 0,728 | no disponible | publico en HF |
| convaiinnovations/laya (base multilingue) | no disponible | no disponible | no disponible | no disponible | no disponible | publico en HF |

La comparacion mas directa es con el brazo real del mismo experimento, que supera al modelo sintetico en 9,4 puntos en el conjunto `vistas` pero solo en 1,4 puntos en `nao_vistas`. No se dispone de datos de otros clasificadores de intenciones en portugues para ampliar la comparativa.

## Limitaciones y advertencias

- Modelo de investigacion con resultados en curso, segun declara el propio autor; no esta pensado para uso en produccion sin validacion adicional.
- El repositorio figura como privado en la model card, lo que puede limitar el acceso a los pesos y a los ficheros de resultados.
- Sesgos conocidos: no documentados. Al entrenarse con datos sinteticos generados por Gemma 4 12B y Qwen3.5-9B, puede heredar los sesgos de esos generadores, sin que el autor los analice.
- Riesgo de alucinacion: en una tarea de clasificacion con opciones cerradas el riesgo se traduce en seleccionar una intencion incorrecta o poco plausible, especialmente en escenarios no vistos, donde el accuracy cae al 0,714.
- Limitacion idiomatica estricta: solo portugues; el checkpoint base es multilingue, pero el ajuste no conserva necesariamente capacidades en otros idiomas.
- Dependencia de la libreria `laya` y de su API de preguntas `choice`; no se documenta una via de inferencia alternativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos derivados de MASSIVE en los brazos D estan sujetos a CC BY 4.0 de Amazon.com, Inc. o afiliadas, lo que exige atribucion si se reutilizan esos datos.
- La evaluacion usa 20 opciones sorteadas; el rendimiento puede variar con catalogos de intenciones mas grandes o mas heterogeneos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v3-C
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Grupo de comparacion con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v3
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
