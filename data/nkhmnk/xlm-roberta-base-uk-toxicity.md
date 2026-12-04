# nkhmnk/xlm-roberta-base-uk-toxicity

## Resumen

El modelo `nkhmnk/xlm-roberta-base-uk-toxicity` es un clasificador binario de toxicidad especializado en comentarios en ucraniano. Se trata de un ajuste fino (fine-tuning) del conocido encoder multilingue `FacebookAI/xlm-roberta-base` sobre el conjunto de datos `ukr-detect/ukr-toxicity-dataset`, que contiene 3.497 ejemplos anotados. El modelo distingue entre texto no toxico (`LABEL_0`) y texto toxico (`LABEL_1`), y esta pensado para tareas de moderacion de contenido en plataformas digitales de habla ucraniana.

Con 278 millones de parametros, es un modelo compacto y eficiente para inferencia, adecuado para despliegues de bajo coste en produccion. Su relevancia radica en la escasez de clasificadores de toxicidad especificos para ucraniano y en que supera con claridad a alternativas generativas de mayor tamano: el autor reporta un F1 de 0,900 frente al 0,669 obtenido por Qwen3-1.7B con prompting, lo que demuestra que un encoder ajustado puede batir a un LLM generico en esta tarea concreta.

El modelo fue creado en el marco de una practica de laboratorio (laboratorio 5) y tiene un uso muy limitado (17 descargas, 0 likes), por lo que debe considerarse un artefacto experimental mas que un sistema validado a gran escala. La licencia OpenRAIL permite uso comercial con restricciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.045.186 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | OpenRAIL |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto binaria (toxico / no toxico) |
| Tamano del repositorio | 1,1 GB |
| Dataset de entrenamiento | ukr-detect/ukr-toxicity-dataset (3.497 ejemplos) |
| Epocas | 4 |
| Learning rate | 2e-5 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura XLM-RoBERTa, un transformer encoder de tipo BERT con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado originalmente por Facebook AI sobre corpus multilingues. Sobre esta base se anade una cabeza de clasificacion de dos etiquetas y se realiza un ajuste fino supervisado.

El entrenamiento se llevo a cabo sobre el conjunto `ukr-detect/ukr-toxicity-dataset`, compuesto por 3.497 ejemplos, durante 4 epocas con una tasa de aprendizaje de 2e-5. No se menciona en la model card el uso de RLHF, DPO ni tecnicas de aumentacion de datos. El conjunto de test empleado para la evaluacion consta de 750 comentarios. La innovacion tecnica es limitada: se trata de un fine-tuning convencional de un encoder, sin decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Clasificacion binaria de toxicidad en comentarios en ucraniano: devuelve `LABEL_0` (no toxico) o `LABEL_1` (toxico).
- Deteccion eficaz de insultos y lenguaje soez o vulgar.
- Capacidad multilingue limitada al ucraniano segun la model card, aunque la base XLM-RoBERTa es multilingue y podria generalizar parcialmente a otros idiomas eslavos (no verificado).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Moderacion de comentarios en plataformas ucranianas: el modelo puede clasificar en tiempo real cada comentario entrante como toxico o no toxico, permitiendo filtrar, ocultar o derivar a revision humana aquellos marcados como toxicos. Su tamano compacto permite procesar grandes volumenes con baja latencia.
- Pre-filtrado en pipelines de moderacion humana: se puede usar como primera capa para reducir la carga de moderadores, enviando solo los comentarios con alta probabilidad de toxicidad a revision manual.
- Monitorizacion de comunidades en foros y redes sociales: integrado en un sistema de alertas, permite detectar picos de toxicidad en hilos o canales concretos y activar intervenciones.
- Analisis de sentiment y toxicidad en investigacion social: util para estudios sobre discurso de odio y toxicidad en corpus ucranianos, clasificando grandes volumenes de texto de forma automatica.
- Filtrado de datos de entrenamiento para otros modelos: puede emplearse para limpiar corpus ucranianos eliminando contenido toxico antes de entrenar modelos generativos.
- Clasificacion por lotes en entornos con recursos limitados: al tener 278 millones de parametros, cabe en GPU de consumo y puede ejecutarse en CPU para tareas de clasificacion offline sin infraestructura dedicada.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor, evaluados sobre 750 comentarios de test:

| Modelo | F1 (toxico) | Accuracy |
|---|---|---|
| xlm-roberta-base-uk-toxicity | 0,900 | 0,900 |
| Qwen3-1.7B (con prompting) | 0,669 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a un clasificador de toxicidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en precision FP32 (tamano del repositorio), alrededor de 550 MB en FP16 y unos 280 MB en cuantizacion INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es mas que suficiente. Tambien funciona en CPU para volumenes moderados.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 2060, RTX 4090, etc.) e incluso en dispositivos de borde con memoria limitada.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), ONNX Runtime, TorchServe, FastAPI con Transformers, o exportacion a GGUF para llama.cpp (aunque al ser un encoder, el soporte en llama.cpp es limitado). vLLM y TGI estan orientados a modelos generativos y no son la opcion natural para este encoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por su tamano, se espera una latencia de milisegundos por muestra en GPU y un throughput alto en procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (toxico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nkhmnk/xlm-roberta-base-uk-toxicity | 278 M | 512 (heredado) | 0,900 | OpenRAIL | Hugging Face |
| Qwen3-1.7B (prompting) | 1.700 M | no disponible | 0,669 | no disponible | Hugging Face |
| XLM-RoBERTa base (sin ajuste) | 278 M | 512 | no disponible | MIT | Hugging Face |

La comparativa se limita a los datos aportados por el autor. No se dispone de informacion sobre otros clasificadores de toxicidad en ucraniano con los que comparar directamente. Frente a Qwen3-1.7B, el modelo ajustado obtiene un F1 notablemente superior (0,900 frente a 0,669) con una fraccion de los parametros, lo que lo hace mucho mas eficiente para esta tarea especifica.

## Limitaciones y advertencias

- El modelo detecta bien insultos y lenguaje soez, pero segun el autor pasa por alto insultos educados, sarcasmo y amenazas sin palabras malsonantes, lo que genera falsos negativos en esas categorias.
- Riesgo de sesgo: al entrenarse sobre un dataset concreto de 3.497 ejemplos, puede reflejar los sesgos de anotacion de dicho corpus y no generalizar a otros registros o variantes dialectales del ucraniano.
- Limitacion de idioma: esta disenado exclusivamente para ucraniano; su rendimiento en otros idiomas no esta validado.
- Limitacion de contexto: al ser un encoder con ventana de 512 tokens, los comentarios mas largos se truncan, lo que puede afectar a la clasificacion de textos extensos.
- Licencia OpenRAIL: permite uso comercial pero impone restricciones de uso responsable; es necesario revisar los terminos completos antes de desplegarlo en produccion.
- Caracter experimental: creado en un contexto de laboratorio, con muy pocas descargas y sin validacion externa; no se recomienda como unica capa de moderacion en produccion sin evaluacion adicional sobre datos propios.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir clasificaciones erroneas con alta confianza en casos ambiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkhmnk/xlm-roberta-base-uk-toxicity
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ukr-detect/ukr-toxicity-dataset
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
