# Tanvir-H-Simon/roberta-base-squad-v1

## Resumen

`roberta-base-squad-v1` es un modelo de respuesta extractiva de preguntas (question answering) obtenido al ajustar `roberta-base` de Facebook AI sobre el conjunto de datos SQuAD v1.1. Dado un par pregunta-contexto, devuelve el fragmento exacto del contexto que contiene la respuesta, mediante predicción de los índices de inicio y fin sobre la secuencia tokenizada.

Lo desarrolla el usuario Tanvir-H-Simon y se publica en Hugging Face con licencia MIT. Su relevancia practica es la de un modelo pequeno (124 millones de parametros) y ligero: el ajuste completo se realizo en 109,6 minutos sobre una GPU de portatil RTX 4050 con 6 GB de VRAM, lo que demuestra que es viable reproducir el entrenamiento en hardware de consumo.

Alcanza 85,65 de Exact Match y 92,05 de F1 en la validacion de SQuAD v1.1 (10.570 preguntas), cifras cercanas al techo de la arquitectura base para esta tarea. Es una opcion adecuada para pipelines de extraccion de respuestas en ingles con requisitos de latencia y coste bajos, siempre que se asuma que el modelo siempre devuelve un span aunque la respuesta no exista en el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder-only, 12 capas, 768 de dimension oculta, 12 cabezas de atencion) |
| Parametros totales | 124.056.578 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens posicionales maximos de RoBERTa; el entrenamiento uso max_length 384 con stride 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas en la informacion) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea (pipeline) | question-answering (extractiva) |
| Dataset de entrenamiento | rajpurkar/squad (SQuAD v1.1) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder-only preentrenado con objetivos de enmascaramiento de tokens, y anade la cabeza estandar de question answering de Hugging Face: dos proyecciones lineales sobre la salida del encoder que producen logits de inicio y de fin del span de respuesta. La entrada se construye con el formato `<s> pregunta </s> </s> contexto </s>` y la respuesta se extrae como el tramo entre los tokens con mayor logit de inicio y fin.

El ajuste fino se realizo durante 2 epocas con tasa de aprendizaje 3e-5, tamano de lote efectivo 16 (4 x 4 de acumulacion de gradientes), precision fp16 y semilla 42. Los contextos largos se dividen en ventanas solapadas con longitud maxima 384 y stride 128, de modo que las respuestas que cruzan el corte aparecen completas en al menos una ventana. El entrenamiento completo duro 109,6 minutos en una NVIDIA RTX 4050 Laptop con 6 GB de VRAM. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Respuesta extractiva de preguntas en ingles: devuelve el span del contexto que responde a la pregunta.
- Manejo de contextos largos mediante ventanas deslizantes con solapamiento (stride 128).
- Prediccion de fronteras de respuesta con precision razonable: el 72 % de los errores son de frontera (unas palabras de mas o de menos).
- Buen rendimiento en preguntas factuales de tipo "que", "quien", "donde" y "cuando" sobre texto de Wikipedia en ingles.
- No soporta generacion de texto libre, tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- Capacidad multilingue limitada: solo ingles; la calidad cae fuera del dominio de Wikipedia en ingles.

## Casos de uso

- Extraccion de respuestas en bases de conocimiento: dado un articulo o ficha de producto y una pregunta del usuario, el modelo localiza el fragmento exacto que contiene el dato, lo que permite construir un buscador de respuestas sobre documentacion interna en ingles con latencia de milisegundos.
- Sistemas de preguntas frecuentes (FAQ) sobre corpus cerrados: se indexan los documentos y, para cada consulta, se recuperan los pasajes candidatos y se pasa cada uno al modelo para localizar la respuesta; al ser un modelo de 124 M de parametros, puede ejecutarse en CPU y en GPU de gama baja.
- Asistencia a la lectura de documentacion tecnica: integrado en una interfaz de lectura, permite preguntar por detalles concretos de un manual o especificacion en ingles y resaltar el pasaje relevante.
- Preanotacion en pipelines de etiquetado de datos: el modelo propone spans de respuesta sobre articulos y los anotadores humanos corrigen fronteras, aprovechando que el 72 % de los errores son de limite y no de localizacion.
- Evaluacion de sistemas de recuperacion (RAG): como lector extractivo de referencia para medir si el pasaje recuperado contiene la respuesta, con metricas EM y F1 comparables a las publicadas (85,65 / 92,05).
- Clasificacion de consultas con respuesta verificable: en un chatbot de atencion al cliente en ingles, se usa para extraer el dato concreto (plazo, precio, requisito) de la politica correspondiente y devolverlo con la cita textual del documento.
- Analisis de formularios y contratos en ingles: localizacion de clausulas o campos concretos dentro de textos estructurados, siempre que la respuesta sea un span corto (hasta 30 tokens).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| SQuAD v1.1 (validacion, 10.570 preguntas) | Exact Match | 85,65 |
| SQuAD v1.1 (validacion, 10.570 preguntas) | F1 | 92,05 |
| SQuAD v1.1, subconjunto de preguntas "why" | F1 | 83,8 |
| SQuAD v1.1, respuestas de 4 o mas palabras | Exact Match | 76,7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks fuera de SQuAD v1.1.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,5 GB para los pesos (124 M de parametros) mas activaciones; en fp16 baja a unos 0,25 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 4050 Laptop (6 GB), RTX 3060, RTX 4090, etc.; tambien es viable en CPU para cargas por lotes pequenas.
- GPU de centro de datos (A100, H100) no son necesarias; solo tendrian sentido para procesar volumenes muy altos en paralelo.
- Opciones de despliegue: `transformers` con `AutoModelForQuestionAnswering` (uso documentado en la model card), exportacion a ONNX o TorchScript para servir con mayor eficiencia, y servidores de inferencia estandar de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato de tiempo es el entrenamiento (109,6 minutos en una RTX 4050 Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SQuAD v1.1 (EM / F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tanvir-H-Simon/roberta-base-squad-v1 | 124 M | 512 (entrenado con 384) | 85,65 / 92,05 | MIT | Hugging Face |
| deepset/roberta-base-squad2 | 124 M | 512 | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| distilbert-base-cased-distilled-squad | 66 M | 512 | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea; los datos de los modelos alternativos no aparecen en la informacion proporcionada, por lo que no se incluyen cifras que no puedan verificarse. Frente a alternativas destiladas como DistilBERT, este modelo ofrece la arquitectura RoBERTa completa a cambio de aproximadamente el doble de parametros.

## Limitaciones y advertencias

- Entrenado sobre SQuAD v1.1, donde toda pregunta tiene respuesta: el modelo devuelve siempre algun span, incluso cuando el contexto no contiene la respuesta. No es fiable como detector de preguntas sin respuesta.
- Peor rendimiento en preguntas "why" (F1 83,8 frente a 92,05 global) y en respuestas de 4 o mas palabras (EM 76,7), donde suele localizar la zona correcta pero falla los limites exactos.
- Aproximadamente el 72 % de los errores son de frontera; el resto proviene de confusion de roles, razonamiento multi-paso o solapamiento de palabras.
- Entrenado solo con texto de Wikipedia en ingles: la calidad cae en otros dominios (texto juridico, medico, conversacional) y en otros idiomas.
- Las respuestas estan limitadas a 30 tokens, lo que descarta respuestas largas o explicativas.
- No genera texto ni razona: solo extrae spans; no debe usarse para tareas generativas.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base `FacebookAI/roberta-base` y del dataset SQuAD v1.1 en el despliegue final.
- Riesgo de alucinacion entendido como extraccion de un span incorrecto con alta confianza cuando la pregunta no es respondible; en produccion conviene anadir un umbral sobre los logits o un clasificador de respondibilidad.
- Modelo con 45 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria extensa ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tanvir-H-Simon/roberta-base-squad-v1
- Codigo del proyecto: https://github.com/Tanvir-h-simon/squad-qa
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
