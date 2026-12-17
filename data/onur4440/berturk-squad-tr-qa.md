# Onur4440/berturk-squad-tr-qa

## Resumen

`Onur4440/berturk-squad-tr-qa` es un modelo BERT en turco ajustado para respuesta extractiva de preguntas (extractive question answering), desarrollado por el usuario Onur4440 como proyecto de fin de curso universitario (CIF425). Parte del checkpoint `dbmdz/bert-base-turkish-cased` y añade una cabeza de QA (`BertForQuestionAnswering`), por lo que devuelve el fragmento exacto del contexto que responde a una pregunta, no texto generado libremente.

El modelo tiene 110.028.290 parámetros (arquitectura BERT-base estándar, 12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario en minúsculas para turco) y se ha entrenado sobre el conjunto SQuAD-TR (`boun-tabi/squad_tr`) durante 2 épocas. Su relevancia es acotada: es un modelo pequeño, de licencia no especificada y con un uso declarado no comercial, pero ofrece una línea base funcional para QA extractiva en turco con resultados medidos en test (EM 62,79 / F1 74,77 sobre 4.902 ejemplos).

No es un modelo generativo ni conversacional: no tiene modo de razonamiento, no soporta tool calling y no debe usarse para tareas fuera de la extracción de respuestas a partir de un pasaje dado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), `BertForQuestionAnswering` |
| Parametros totales | 110.028.290 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó `max_length=384` con `stride=128` (límite práctico de BERT: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; admisible cuantización dinámica INT8 vía PyTorch, no documentada por el autor) |
| Idiomas soportados | turco (`tr`) |
| Licencia | no disponible en la metadata del Hub; el autor declara uso no comercial por ser coursework universitario y el dataset de entrenamiento es CC BY-NC-ND 4.0 |
| Formato de pesos | `safetensors` |
| Modelo base | `dbmdz/bert-base-turkish-cased` |
| Pipeline | `question-answering` |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Arquitectura BERT-base encoder-only con tokenización cased en turco (vocabulario de `dbmdz/bert-base-turkish-cased`). Sobre el encoder preentrenado se añade una cabeza de QA que predice, para cada token del contexto, las probabilidades de ser inicio y fin de la respuesta. No hay componente generativo, ni decodificación especulativa, ni mecanismos de atención lineal: es un transformer estándar con atención completa y máscara bidireccional.

El ajuste fino se realizó sobre SQuAD-TR (`boun-tabi/squad_tr`, licencia CC BY-NC-ND 4.0) con los siguientes hiperparámetros: 2 épocas, learning rate `3e-5`, batch size `16`, `max_length=384`, `stride=128`, precisión fp16 y semilla `42`. No se documenta en la información disponible si hubo búsqueda de hiperparámetros, validación intermedia, early stopping ni qué proporción del dataset se reservó para test más allá del split indicado.

## Capacidades

- Respuesta extractiva de preguntas en turco: dado un contexto y una pregunta, devuelve el span (inicio y fin) del pasaje que contiene la respuesta, junto con una puntuación de confianza.
- Manejo de contextos de hasta 512 tokens (entrenado con ventanas de 384 y solapamiento de 128), lo que permite procesar pasajes relativamente largos mediante ventaneo con stride.
- Comprensión lectora en dominio general y, según el autor, cierta transferencia a textos normativos (evaluado en un conjunto externo de normativa universitaria).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta generación de texto libre, código, matemáticas ni visión.
- No tiene modo de pensamiento ni etiquetas think.
- Multilingüe: no; únicamente turco.

## Casos de uso

- Búsqueda de respuestas sobre documentación interna en turco: integrar el modelo en un pipeline RAG donde un recuperador (BM25 o embeddings) selecciona pasajes y este modelo extrae el span exacto de respuesta, aprovechando su ventana de 512 tokens y el ventaneo con stride para pasajes largos.
- Atención al cliente sobre bases de conocimiento cerradas: para preguntas frecuentes con respuestas literales en un corpus turco, el modelo devuelve el fragmento exacto, lo que reduce el riesgo de alucinación frente a un modelo generativo.
- Extracción de campos en formularios y normativa: localizar en un reglamento o contrato en turco el artículo o cláusula que responde a una consulta concreta, usando la puntuación de confianza para filtrar respuestas de baja certeza.
- Asistente de lectura para estudiantes: resaltar automáticamente en un texto turco el fragmento que responde a una pregunta del usuario, con latencia baja al ser un modelo de 110M parámetros.
- Etiquetado asistido de datasets de QA: generar spans candidatos sobre corpus turcos para revisión humana, acelerando la anotación de conjuntos SQuAD-like.
- Evaluación comparativa de modelos turcos: servir como línea base reproducible (EM 62,79 / F1 74,77 en SQuAD-TR test) frente a la que medir modelos más grandes o ajustes posteriores.
- Moderación de contenido basada en reglas: verificar si un texto turco contiene una cláusula o término prohibido preguntando por su presencia y comprobando el span devuelto.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Tamano | Exact Match | F1 |
|---|---|---|---|
| SQuAD-TR test split (held-out) | 4.902 | 62,79 | 74,77 |
| Conjunto externo de normativa universitaria ATÜ | 57 | 28,07 | 68,83 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La caída de EM en el conjunto externo (28,07 frente a 62,79) indica una transferencia limitada fuera del dominio de SQuAD-TR, aunque el F1 de 68,83 sugiere que los spans predichos se solapan parcialmente con la respuesta correcta.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos (110M parámetros × 4 bytes) más activaciones; en fp16 alrededor de 0,22 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con latencias de decenas de milisegundos por consulta.
- GPU recomendadas para producción de alto throughput: A100, H100 o L4; para un servicio de baja concurrencia basta una T4 o una GPU integrada.
- Opciones de despliegue: `transformers` (PyTorch) con `pipeline("question-answering")`, TorchServe, ONNX Runtime, o exportación a `optimum` para CPU. No se documenta soporte GGUF ni llama.cpp, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño (110M parámetros) se espera latencia inferior a 50 ms por consulta en GPU consumer, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento QA turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Onur4440/berturk-squad-tr-qa` | 110M | 512 tokens | EM 62,79 / F1 74,77 (SQuAD-TR test) | no disponible (uso no comercial declarado) | Hugging Face, 0 descargas |
| `dbmdz/bert-base-turkish-cased` (base sin ajuste QA) | 110M | 512 tokens | no aplica (no entrenado para QA) | MIT (según el repositorio original) | Hugging Face, ampliamente usado |
| `savasy/bert-base-turkish-squad` | 110M | 512 tokens | no disponible en esta ficha | no disponible | Hugging Face |
| Modelos QA multilingües tipo `deepset/xlm-roberta-base-squad2` | ~278M | 512 tokens | no disponible en esta ficha | MIT (según el repositorio original) | Hugging Face |

La comparativa se limita a arquitecturas encoder-only de tamaño similar; no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se pueden establecer comparaciones numéricas directas.

## Limitaciones y advertencias

- Licencia no especificada en la metadata del Hub: el autor declara que se trata de un proyecto universitario no comercial (CIF425) y el dataset SQuAD-TR es CC BY-NC-ND 4.0, lo que impide el uso comercial sin aclaración previa del autor.
- Riesgo de alucinación bajo en sentido estricto (es extractivo), pero puede devolver spans incorrectos o sin sentido cuando la respuesta no está en el contexto; la puntuación de confianza debe usarse como filtro.
- Rendimiento fuera de dominio limitado: EM 28,07 en el conjunto de normativa universitaria frente a 62,79 en SQuAD-TR test.
- Solo turco; no hay soporte multilingüe ni de otros idiomas.
- Ventana máxima de 512 tokens; contextos más largos requieren ventaneo con stride y agregación de predicciones, lo que añade complejidad y posibles errores en los límites de ventana.
- No es un modelo generativo: no puede reformular, resumir ni justificar la respuesta; devuelve únicamente el span.
- Sin datos de sesgos, evaluación de robustez ni análisis de errores publicados por el autor.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación comunitaria.
- Fecha de creación en el Hub (2026-12-17) posterior a la fecha actual de redacción de esta ficha; conviene verificar la integridad del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Onur4440/berturk-squad-tr-qa
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de entrenamiento SQuAD-TR: https://huggingface.co/datasets/boun-tabi/squad_tr
