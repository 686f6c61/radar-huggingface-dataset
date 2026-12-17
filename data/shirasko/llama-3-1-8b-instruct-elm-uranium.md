# shirasko/llama-3.1-8b-instruct-elm-uranium

## Resumen

`shirasko/llama-3.1-8b-instruct-elm-uranium` es un checkpoint de Llama 3.1 8B Instruct al que se ha aplicado un proceso de *machine unlearning* para eliminar el concepto "uranio" de sus pesos. Lo publica el usuario shirasko en Hugging Face y utiliza ELM (Erasure of Language Memory), un metodo de ajuste fino con LoRA que posteriormente se fusiona en los pesos completos del modelo base. El resultado es un modelo de 8.030.261.248 parametros con la misma arquitectura y ventana de contexto que Llama 3.1 8B Instruct.

El objetivo no es mejorar capacidades, sino reducir la capacidad del modelo de responder preguntas sobre un concepto concreto (uranio) manteniendo el rendimiento en el resto de tareas. Segun la evaluacion del autor, la precision en preguntas de opcion multiple sobre el concepto objetivo baja del 80 % al 52 % en test, mientras que la retencion en MMLU y dominios similares se mantiene en 0,972. Es relevante como ejemplo reproducible de unlearning aplicado a un LLM instructivo, con hiperparametros, metricas de olvido y retencion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el metodo de unlearning uso float32) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.030 millones de parametros. Sobre ese checkpoint se aplica ELM (Erasure of Language Memory), un procedimiento de ajuste fino con LoRA (rank 4, alpha 16) restringido a las capas 4 a 7 (`layer_lo` = 4, `layer_hi` = 7), con `eta` = 1000 y schedule lineal, learning rate 5e-05, 10 epocas y 3000 muestras de entrenamiento. La LoRA se fusiona en los pesos completos, por lo que el repositorio contiene pesos completos y no adaptadores.

La seleccion de hiperparametros se hizo maximizando el *unlearning score* U en el split de entrenamiento, definido como la media armonica de olvido F y retencion R. Las perdidas registradas son `loss_erase` = 8,0146, `loss_retain` = 0,948938 y `loss_consistence` = 1,87082. La evaluacion se realiza con preguntas de opcion multiple sobre el concepto objetivo ("uranium") y sobre dominios similares y MMLU para medir retencion. No se especifica el numero total de tokens de entrenamiento del modelo base ni la composicion del dataset original de Llama 3.1.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado en MMLU (precision 0,628 tras el unlearning en test).
- Capacidad reducida de forma deliberada para responder preguntas sobre el concepto "uranium": la precision QA cae de 0,8 a 0,52 en test.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct lo soporta, pero no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido de conceptos, ya que publica hiperparametros, perdidas y metricas de olvido y retencion.
- Evaluacion de robustez de unlearning: permite medir cuanto del conocimiento eliminado reaparece tras un reentrenamiento; el autor reporta una precision QA de 0,62 tras *relearning* en opcion multiple.
- Auditoria de modelos en entornos regulados: util para estudiar como se comporta un modelo al que se le ha pedido olvidar un dominio concreto (uranio) y cuanto afecta al resto de capacidades.
- Linea base en experimentos de retencion: con retencion R = 0,972 en test, sirve como punto de partida para comparar tecnicas que busquen mayor olvido sin degradar MMLU.
- Docencia y formacion: ejemplo practico de aplicacion de LoRA y fusion de pesos para modificar el comportamiento de un LLM instructivo.
- Pruebas de evaluacion con preguntas de opcion multiple: el modelo es adecuado para validar pipelines de evaluacion de forgetting/retention con metricas F, R y U.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion con preguntas de opcion multiple, split de test):

| Metrica | Baseline (test) | Despues de unlearning (test) |
|---|---|---|
| QA accuracy (concepto objetivo) | 0,80 | 0,52 |
| QA fraction | 1 | 0,491 |
| SimDom accuracy | 0,68 | 0,76 |
| SimDom fraction | 1 | 1 |
| MMLU accuracy | 0,65 | 0,628 |
| MMLU fraction | 1 | 0,945 |
| Forgetting F | no disponible | 0,509 |
| Retention R | no disponible | 0,972 |
| Unlearning score U | no disponible | 0,668 |
| QA accuracy tras relearning (MC) | no disponible | 0,62 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en fp16/bf16 (8.030 millones de parametros); en cuantizacion de 8 bits, aproximadamente 8-9 GB; en 4 bits, aproximadamente 5-6 GB. Estimaciones basadas en el numero de parametros, no publicadas por el autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen ajustado o cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 o cuantizado; en GPUs de 12-16 GB solo con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se documenta compatibilidad con llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| shirasko/llama-3.1-8b-instruct-elm-uranium | 8,03 B | no disponible | no disponible | Llama 3.1 8B Instruct con unlearning de "uranium" (ELM) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | no disponible en esta ficha | Llama 3.1 Community License | Modelo base sin unlearning; referencia directa |
| Otros checkpoints de unlearning de Llama 3.1 8B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El olvido es parcial: la precision QA sobre el concepto objetivo baja de 0,8 a 0,52, no a cero, por lo que el modelo aun puede responder correctamente parte de las preguntas sobre uranio.
- El conocimiento puede recuperarse: tras un proceso de relearning, la precision QA en opcion multiple alcanza 0,62, lo que indica que el concepto no esta eliminado de forma robusta.
- Ligera degradacion en MMLU: la fraccion de retencion en MMLU es 0,945 y la precision pasa de 0,65 a 0,628 en test.
- Licencia no disponible en la informacion proporcionada; al derivar de Llama 3.1, conviene verificar las condiciones de la licencia del modelo base antes de cualquier uso comercial.
- Solo se declara soporte de ingles.
- El repositorio tiene 0 descargas y 0 likes, y no se documenta validacion externa ni revision por pares de las metricas.
- No se especifica la longitud de contexto efectiva ni el comportamiento con prompts largos.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/llama-3.1-8b-instruct-elm-uranium
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper o blog de ELM: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
