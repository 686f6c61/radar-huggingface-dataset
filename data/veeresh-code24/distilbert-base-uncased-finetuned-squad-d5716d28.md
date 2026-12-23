# veeresh-code24/distilbert-base-uncased-finetuned-squad-d5716d28

## Resumen

`distilbert-base-uncased-finetuned-squad-d5716d28` es un modelo de pregunta-respuesta extractiva (question answering) publicado por el usuario veeresh-code24 en Hugging Face. Se trata de un ajuste fino de `distilbert-base-uncased` sobre el conjunto de datos SQuAD v1.1, replicando la variante "DistilBERT (D)" descrita en la Tabla 2 del articulo original de DistilBERT (Sanh et al., 2019). El modelo resuelve la tarea de localizar y extraer la respuesta a una pregunta dentro de un pasaje de texto en ingles.

La particularidad de esta variante es que incorpora una segunda etapa de destilacion especifica de la tarea: el estudiante DistilBERT se ajusta sobre SQuAD v1.1 utilizando como profesor un BERT-base tambien ajustado previamente sobre SQuAD v1.1 (`lewtun/bert-base-uncased-finetuned-squad-v1`). El resultado es un modelo compacto (66 millones de parametros, 6 capas) que alcanza 78,4 de Exact Match y 86,5 de F1 en SQuAD v1.1, muy cerca del 79,1 / 86,9 reportado en el articulo.

Es relevante como referencia practica de destilacion en dos fases para tareas extractivas: permite desplegar QA en ingles con una huella de memoria y latencia mucho menor que BERT-base, bajo licencia Apache 2.0 y con pesos en formato PyTorch/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas de atencion, hidden size 768) |
| Parametros totales | 66 millones (aproximado, segun arquitectura DistilBERT-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de DistilBERT) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizacion dinamica de PyTorch y ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch` en los tags); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DistilBERT: un encoder tipo BERT reducido a 6 capas (frente a las 12 de BERT-base), con destilacion de conocimiento durante el preentrenamiento. Sobre esa base se aplica un ajuste fino para question answering extractiva, donde la cabeza de salida predice las posiciones de inicio y fin de la respuesta dentro del pasaje de contexto.

El entrenamiento se realizo sobre SQuAD v1.1 (`load_dataset('squad')`). La innovacion respecto al ajuste fino estandar es la segunda etapa de destilacion especifica de la tarea: el estudiante `distilbert-base-uncased` se entrena con un BERT-base ajustado en SQuAD v1.1 como profesor, replicando el modelo "DistilBERT (D)" de la Tabla 2 del paper. No se dispone de informacion sobre hiperparametros, numero de epocas, composicion exacta del dataset ni uso de tecnicas como RLHF o DPO.

## Capacidades

- Question answering extractivo en ingles: dado un contexto y una pregunta, devuelve el fragmento de texto que contiene la respuesta.
- Razonamiento limitado a la extraccion literal: no genera respuestas abstractivas ni sintetiza informacion de varios pasajes.
- Sin soporte de tool calling / function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Multilingue: no, solo ingles.
- Sin modo de razonamiento explicito (no hay etiquetas think), sin vision ni audio.
- Entrada limitada a 512 tokens, lo que restringe el tamano maximo del contexto y la pregunta combinados.

## Casos de uso

- Busqueda de respuestas en bases de conocimiento internas: indexar documentacion tecnica en ingles y usar el modelo para extraer la frase exacta que responde a una consulta del usuario, con baja latencia gracias a sus 66 millones de parametros.
- Asistentes de soporte sobre FAQs: dado un articulo de ayuda y la pregunta del cliente, devolver el fragmento relevante para mostrarlo en la interfaz o alimentar una respuesta posterior.
- Extraccion de campos en formularios y contratos en ingles: localizar valores concretos (fechas, importes, nombres) dentro de clausulas, aprovechando que la tarea extractiva devuelve spans literales.
- Pipeline de lectura comprensiva (reader) en sistemas RAG: combinar un retriever (por ejemplo, BM25 o embeddings) con este modelo como lector para responder preguntas sobre los pasajes recuperados.
- Anotacion asistida de datasets: preanotar pares pregunta-respuesta sobre corpus en ingles para revision humana, reduciendo el coste de etiquetado.
- Clasificacion de intenciones basada en spans: extraer la entidad o fragmento clave de una consulta para enrutarla a un departamento o flujo concreto.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, es adecuado para servicios edge o contenedores con poca memoria.

## Benchmarks y rendimiento

| Modelo | Exact Match (SQuAD v1.1) | F1 (SQuAD v1.1) |
|---|---|---|
| DistilBERT paper (DistilBERT D) | 79,1 | 86,9 |
| Este modelo (`veeresh-code24/...-d5716d28`) | 78,4 | 86,5 |

Las metricas se calcularon con la metrica `squad` de la libreria `datasets`. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB de pesos mas activaciones; en FP16 alrededor de 0,15 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 4090, A100, H100). Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en Raspberry Pi o CPUs de portatil para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline `question-answering`), ONNX Runtime, TorchScript, FastAPI con `transformers`, y servidores de inferencia como TGI o vLLM (aunque para un modelo de 66M los beneficios de vLLM son marginales). No se ha confirmado compatibilidad con llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por consulta en GPU y decenas de milisegundos en CPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SQuAD v1.1 (EM / F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`veeresh-code24/...-d5716d28`) | 66M | 512 | 78,4 / 86,5 | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-distilled-squad` (referencia oficial) | 66M | 512 | 79,1 / 86,9 (segun paper) | Apache 2.0 | Hugging Face |
| `bert-base-uncased` ajustado a SQuAD v1.1 | 110M | 512 | ~80,8 / 88,5 (referencia habitual) | Apache 2.0 | Hugging Face |
| `roberta-base` ajustado a SQuAD v1.1 | 125M | 512 | ~84,5 / 91,5 (referencia habitual) | MIT | Hugging Face |

Nota: los valores de BERT-base y RoBERTa son referencias habituales de la literatura y no estan verificados en la informacion proporcionada; el modelo de este repositorio y la referencia oficial de DistilBERT si aparecen en la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para consultas en castellano u otros idiomas.
- Contexto maximo de 512 tokens: pasajes largos deben truncarse o dividirse, lo que puede perder la respuesta.
- Question answering exclusivamente extractivo: si la respuesta no aparece literalmente en el contexto, el modelo devolvera un span incorrecto o de baja confianza.
- Riesgo de alucinacion de spans: puede seleccionar fragmentos plausibles pero incorrectos cuando la pregunta es ambigua o el contexto es irrelevante.
- Sesgos heredados del corpus de preentrenamiento (Wikipedia en ingles) y de SQuAD: sesgos de genero, geograficos y culturales propios de esas fuentes.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion comunitaria; se recomienda evaluar antes de adoptarlo.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la procedencia de los pesos y del profesor utilizado (`lewtun/bert-base-uncased-finetuned-squad-v1`) antes de un despliegue comercial.
- No dispone de mecanismos de seguridad, moderacion ni filtrado de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/veeresh-code24/distilbert-base-uncased-finetuned-squad-d5716d28
- Paper DistilBERT: https://arxiv.org/pdf/1910.01108.pdf
- Modelo profesor: https://huggingface.co/lewtun/bert-base-uncased-finetuned-squad-v1
- Dataset SQuAD: https://huggingface.co/datasets/squad
- Imagen de portada citada en la model card: https://github.com/karanchahal/distiller/blob/master/distiller.jpg
