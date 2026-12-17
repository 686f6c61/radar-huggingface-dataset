# olehmell/telegram-manipulation-xlmr-base

## Resumen

`olehmell/telegram-manipulation-xlmr-base` es un clasificador multi-etiqueta de tecnicas de manipulacion retorica en publicaciones de Telegram en ucraniano y ruso. Lo desarrolla Oleksii Melnychuk (usuario `olehmell`) como parte del estudio *Cross-Corpus Transfer and Source Performance Retention in Detecting Telegram Manipulation Techniques* (Melnychuk, 2026). El modelo parte de `FacebookAI/xlm-roberta-base` (278 millones de parametros, encoder transformer con atencion bidireccional y contexto de 512 tokens) y se afina en dos fases: primero sobre el corpus UNLP 2025 de tecnicas de manipulacion y despues sobre 1.231 publicaciones de Telegram del conjunto `X3llGA/ua-telegram-manipulation-dataset`.

Resuelve un problema concreto de analisis de desinformacion: asignar a cada texto ocho puntuaciones independientes correspondientes a tecnicas como `emotives`, `fud`, `spin`, `cliche`, `whataboutism`, `euphoria`, `generalization` y `appeal_to_people`. Es relevante ahora porque el estudio que lo respalda evalua la transferencia entre corpus y la retencion de rendimiento al cambiar de fuente, un aspecto critico cuando los clasificadores de propaganda se despliegan sobre datos de redes sociales que no se parecen al conjunto de entrenamiento.

Conviene senalar desde el principio que el rendimiento reportado es bajo: macro-F1 de 0,27 sobre las cinco tecnicas con al menos diez positivos en el conjunto de test. El propio autor lo restringe a uso de investigacion y a medicion agregada, no a moderacion automatica ni a juicios sobre publicaciones o autores individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Base (encoder transformer, atencion bidireccional) |
| Parametros totales | 278.049.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, sin variantes publicadas) |
| Idiomas soportados | ucraniano (uk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `07e670e8511162a469bf7c541a27e953fa289fc2aed039a7211dba85590f5495`) |

Datos adicionales del repositorio: tamano 1,1 GB, pipeline `text-classification`, libreria `transformers`, etiquetas Hub `text-embeddings-inference` y `endpoints_compatible`, region `us`. Fecha de creacion en el Hub: 2026-12-16.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-base`, un encoder transformer preentrenado con objetivos de lenguaje enmascarado sobre 100 idiomas. La cabeza de clasificacion es multi-etiqueta: ocho logits por publicacion, uno por tecnica, con funcion de perdida BCE enmascarada y ponderada (`weighted masked BCE`). La inferencia requiere aplicar sigmoide a los logits y comparar cada puntuacion con un umbral fijo de 0,6, elegido sobre el conjunto de desarrollo y no ajustado sobre el de test.

El entrenamiento se hizo en dos etapas. La primera parte de `olehmell/xlm-roberta-posts-manipulation-classifier` (revision `025d7062…`), afinado sobre el corpus UNLP 2025 de tecnicas de manipulacion. La segunda continua el entrenamiento sobre 1.231 publicaciones de Telegram del conjunto `X3llGA/ua-telegram-manipulation-dataset` (revision fijada `3482adbf…`), con etiquetas definidas como el acuerdo de dos anotadores humanos, durante 3 epocas, seleccionando la epoca 2 sobre 411 publicaciones de desarrollo por macro-F1 en Telegram. Semilla 42, una A100 de 40 GB, torch 2.14.1 (cu130) y transformers 5.19.0. Los pesos son exactamente los usados en el articulo; el autor indica que un reentrenamiento desde cero en otra maquina produjo resultados bit-identicos.

Preprocesado de entrada: texto normalizado en NFC con espacios en blanco colapsados, truncado a 512 tokens. No hay innovaciones de decodificacion, atencion lineal ni tecnicas especulativas: es un encoder clasico con cabeza de clasificacion.

## Capacidades

- Clasificacion multi-etiqueta de texto en ucraniano y ruso con ocho etiquetas de tecnica de manipulacion: `emotives`, `fud`, `spin`, `cliche`, `whataboutism`, `euphoria`, `generalization`, `appeal_to_people`.
- Salida por logits con sigmoide y umbral fijo de 0,6; permite obtener puntuaciones continuas por tecnica, no solo etiquetas binarias.
- Procesamiento de publicaciones cortas de Telegram (hasta 512 tokens), con truncado automatico del tokenizador.
- Compatibilidad con `text-embeddings-inference` y con endpoints del Hub, segun las etiquetas del repositorio.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, vision ni audio: es un modelo puramente discriminativo.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificacion.

## Casos de uso

- Medicion agregada de tecnicas de manipulacion en corpus de Telegram: aplicar el modelo a lotes de miles de publicaciones y calcular proporciones por tecnica y por periodo, corrigiendo las estimaciones con la precision y el recall medidos. Es el uso principal previsto por el autor.
- Investigacion academica sobre transferencia entre corpus: comparar el rendimiento de este checkpoint con el de la etapa previa (`olehmell/xlm-roberta-posts-manipulation-classifier`) para estudiar la retencion de rendimiento al pasar del corpus UNLP 2025 a publicaciones de Telegram.
- Analisis longitudinal de campanas en ucraniano: puntuar publicaciones historicas de canales concretos y observar la evolucion de tecnicas como `fud` o `appeal_to_people` a lo largo del tiempo, siempre a nivel de agregado y no de autor individual.
- Filtrado previo en pipelines de anotacion humana: usar las puntuaciones como senal de priorizacion para que anotadores revisen primero las publicaciones con mayor probabilidad de contener tecnicas concretas, reduciendo el coste de etiquetado manual.
- Estudio comparativo de idiomas: evaluar en ruso y comparar con los resultados en ucraniano para documentar la degradacion fuera de la distribucion de entrenamiento, dado que el ruso no forma parte de los datos de entrenamiento.
- Reproducibilidad de experimentos: el checkpoint incluye el SHA-256 de los pesos y las revisiones fijadas de los conjuntos de datos, lo que permite reproducir las cifras del articulo en entornos de investigacion.
- Extraccion de caracteristicas para analisis posteriores: usar las ocho puntuaciones continuas como variables de entrada en modelos estadisticos de segundo nivel, por ejemplo para relacionar tecnicas retoricas con volumen de difusion o alcance de canales.

## Benchmarks y rendimiento

Evaluacion sobre 410 publicaciones de Telegram reservadas para test, con umbral 0,6:

| Tecnica | Positivos en test | F1 |
|---|---:|---:|
| emotives | 20 | 0,18 |
| fud | 28 | 0,43 |
| spin | 16 | 0,05 |
| cliche | 11 | 0,31 |
| appeal_to_people | 14 | 0,39 |
| whataboutism | 1 | no estimable |
| euphoria | 4 | no estimable |
| generalization | 2 | no estimable |

Macro-F1 sobre las cinco tecnicas con al menos diez positivos: 0,27. Macro-F1 sobre las ocho tecnicas: 0,30, pero tres de ellas tienen entre 1 y 4 positivos en test, por lo que esos valores no son estables ni comparables entre ejecuciones. El autor senala explicitamente que el modelo es debil en `spin` y `emotives`.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible, ni comparaciones numericas con modelos alternativos dentro del articulo segun los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB de pesos mas activaciones; en FP16/BF16 alrededor de 0,55 GB de pesos. Con lotes pequenos de 512 tokens, el consumo total se mantiene por debajo de 2 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia por lotes pequenos; el entrenamiento se realizo en una A100 de 40 GB, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida. Tambien es viable en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el Hub), endpoints compatibles del Hub, y exportacion a ONNX o cuantizacion dinamica con las herramientas estandar de PyTorch. No hay pesos GGUF publicados en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un encoder de 278 millones de parametros con secuencias de hasta 512 tokens, el throughput en GPU es alto, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|---|
| `olehmell/telegram-manipulation-xlmr-base` | 278 M | 512 | uk, ru | Clasificacion multi-etiqueta de manipulacion (8 etiquetas) | Apache 2.0 | Macro-F1 0,27 (5 tecnicas con >=10 positivos) |
| `olehmell/xlm-roberta-posts-manipulation-classifier` | 278 M (misma base) | 512 | uk, ru | Clasificacion de manipulacion en corpus UNLP 2025 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| `FacebookAI/xlm-roberta-base` | 278 M | 512 | 100 idiomas | Modelo base de lenguaje enmascarado | MIT (segun el repositorio original) | No aplica como clasificador; es el punto de partida |
| `X3llGA/ua-telegram-manipulation-dataset` | no es un modelo | no aplica | uk | Conjunto de datos de manipulacion en Telegram | no disponible en la informacion proporcionada | no aplica |

La comparativa se limita a los elementos citados en la informacion disponible. No se han proporcionado resultados de otros clasificadores de propaganda o manipulacion (por ejemplo, modelos basados en XLM-R large o en encoders multilingues de mayor tamano) que permitan una comparacion numerica directa.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion y, principalmente, para medicion agregada sobre muchos textos. El autor prohibe explicitamente usar la salida para juzgar una publicacion o un autor individual, o para moderar contenido de forma automatica.
- Entrenado con publicaciones de Telegram en ucraniano de 2026. El ruso y otros periodos quedan fuera de la distribucion de entrenamiento y su precision no esta validada salvo lo que indique el estudio.
- Precision baja en todas las tecnicas: hay muchos falsos positivos con el umbral 0,6. Los recuentos de publicaciones marcadas sobreestiman la prevalencia real salvo que se corrijan con precision y recall medidos.
- Rendimiento especialmente debil en `spin` (F1 0,05) y `emotives` (F1 0,18).
- Tres etiquetas (`whataboutism`, `euphoria`, `generalization`) tienen entre 1 y 4 positivos en test, por lo que sus F1 no son estimables de forma fiable.
- Las etiquetas son juicios de anotadores sobre tecnica retorica, no veredictos factuales: el modelo no verifica si el contenido es verdadero o falso.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero al entrenarse solo con datos ucranianos de un periodo concreto, el modelo puede reflejar las particularidades retoricas de ese corpus y ese marco temporal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las limitaciones de uso del autor (no moderacion automatica, no juicios individuales) deben respetarse como criterio de uso responsable aunque no sean clausulas legales de la licencia.
- Al truncar a 512 tokens, las publicaciones largas pierden informacion, lo que puede afectar a la deteccion de tecnicas que aparecen al final del texto.
- No hay garantia de calibracion de las puntuaciones fuera del dominio de Telegram ucraniano de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olehmell/telegram-manipulation-xlmr-base
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Checkpoint previo de la primera etapa: https://huggingface.co/olehmell/xlm-roberta-posts-manipulation-classifier
- Conjunto de datos de manipulacion en Telegram: https://huggingface.co/datasets/X3llGA/ua-telegram-manipulation-dataset
- Articulo de referencia citado en la model card: Melnychuk, 2026, *Cross-Corpus Transfer and Source Performance Retention in Detecting Telegram Manipulation Techniques* (sin URL proporcionada en la informacion disponible)
- Corpus UNLP 2025 de tecnicas de manipulacion: mencionado en la model card sin URL proporcionada
