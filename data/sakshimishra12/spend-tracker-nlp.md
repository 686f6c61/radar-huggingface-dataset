# Sakshimishra12/spend-tracker-nlp

## Resumen

Spend tracker NLP models es un repositorio de modelos de procesamiento de lenguaje natural desarrollado por Sakshimishra12 como proyecto de estudiante. Contiene dos modelos DistilBERT (`distilbert-base-uncased`) ajustados con datos sinteticos y exportados a ONNX con pesos cuantizados en int8, con el objetivo de automatizar el registro de gastos a partir de mensajes SMS bancarios y de UPI en la India.

El primer modelo realiza reconocimiento de entidades nombradas (NER) con etiquetas BIO para extraer importe (AMOUNT), comercio (MERCHANT), fecha (DATE) y cuenta (ACCOUNT) de mensajes SMS. El segundo clasifica notas de pago en cuatro categorias de estado de animo: positiva, neutra, negativa o arrepentimiento. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es practica y acotada: demuestra que un DistilBERT pequeno cuantizado a int8 puede superar ampliamente a un sistema de reglas regex en la extraccion de campos de SMS bancarios (F1 de 96,0 % frente a 74,6 %) y en la clasificacion de notas (96,5 % de exactitud frente a 51,5 %), manteniendo un coste de inferencia bajo (35,57 ms por elemento en NER y 17,65 ms en clasificacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), exportado a ONNX |
| Parametros totales | No disponible (el modelo base DistilBERT tiene aproximadamente 66 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base DistilBERT soporta 512 tokens) |
| Tipos de cuantizacion | int8 (pesos ONNX cuantizados) |
| Idiomas soportados | No disponible (modelo base `distilbert-base-uncased`, entrenado en ingles; los datos son SMS bancarios indios) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con cuantizacion int8) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `distilbert-base-uncased` |

## Arquitectura y entrenamiento

Ambos modelos parten de `distilbert-base-uncased`, un transformer encoder de tipo BERT destilado, y se exportan a formato ONNX con pesos cuantizados a int8 para reducir el coste de inferencia. El modelo `ner/` se formula como etiquetado de secuencia con esquema BIO para cuatro tipos de entidad (AMOUNT, MERCHANT, DATE, ACCOUNT); el modelo `mood/` es un clasificador de secuencia con cuatro clases (positive, neutral, negative, regret).

El entrenamiento se realizo exclusivamente con datos sinteticos: plantillas de SMS mas mensajes generados con Groq para el NER, y notas de pago tambien generadas con Groq para el clasificador de estado de animo. El autor indica explicitamente que no se emplearon datos reales de clientes. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Extraccion de entidades nombradas en SMS bancarios y de UPI: importe, comercio, fecha y cuenta con etiquetas BIO.
- Clasificacion de notas de pago en cuatro categorias de estado de animo (positiva, neutra, negativa, arrepentimiento).
- Inferencia en formato ONNX cuantizado int8, adecuada para despliegue en CPU.
- Procesamiento de texto en ingles (modelo base uncased).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Registro automatico de gastos desde SMS bancarios: el modelo NER extrae importe, comercio, fecha y cuenta de cada mensaje, lo que permite poblar una base de datos de transacciones sin intervencion manual; su F1 de 96,0 % y su exactitud del 85,0 % en todos los campos lo hacen viable para este flujo.
- Clasificacion de notas de pago para analisis de habitos de consumo: el modelo `mood/` etiqueta cada nota como positiva, neutra, negativa o arrepentimiento, lo que permite agregar metricas de satisfaccion o arrepentimiento por categoria de gasto.
- Aplicaciones moviles de finanzas personales en el movil: al estar exportado a ONNX int8 y consumir 35,57 ms por mensaje en NER, puede ejecutarse en CPU de dispositivos sin GPU.
- Prototipado rapido de pipelines de extraccion de informacion: sirve como linea base frente a sistemas de reglas regex, que en el mismo conjunto de prueba obtienen un F1 de 74,6 % y solo un 21,0 % de mensajes con todos los campos correctos.
- Analisis de calidad de datos en proyectos academicos: el repositorio incluye conjuntos de prueba anotados manualmente (200 SMS y 200 notas) que pueden reutilizarse para evaluar otros extractores.
- Filtrado y enriquecimiento de historiales de transacciones: combinando ambos modelos se puede construir un pipeline que lea el SMS, extraiga los campos y asigne un estado de animo a la nota asociada.

## Benchmarks y rendimiento

Resultados publicados por el autor en conjuntos de prueba anotados manualmente.

Lectura de SMS (200 mensajes verificados a mano):

| Sistema | Exactitud importe | Exactitud comercio | Exactitud fecha | Exactitud cuenta | Precision | Recall | F1 | Todos los campos correctos | ms por elemento |
|---|---|---|---|---|---|---|---|---|---|
| Reglas (regex) | 100,0 % | 48,0 % | 78,0 % | 46,0 % | 89,4 % | 64,0 % | 74,6 % | 21,0 % | 0,03 |
| DistilBERT ajustado (ONNX int8) | 100,0 % | 85,5 % | 99,5 % | 100,0 % | 96,2 % | 95,8 % | 96,0 % | 85,0 % | 35,57 |

Estado de animo de notas (200 notas verificadas a mano):

| Sistema | Exactitud | F1 macro | ms por elemento |
|---|---|---|---|
| Reglas (palabras clave) | 51,5 % | 49,4 % | 0,16 |
| DistilBERT ajustado (ONNX int8) | 96,5 % | 96,5 % | 17,65 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un DistilBERT cuantizado a int8 y exportado a ONNX, el modelo cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el despliegue previsto es en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos pocos GB de memoria; el repositorio completo ocupa 0,2 GB.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 35,57 ms por elemento en el modelo NER y 17,65 ms por elemento en el clasificador de estado de animo, medidos por el autor sobre ONNX int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spend tracker NLP (este) | No disponible (base DistilBERT, ~66 M) | No disponible (base 512 tokens) | F1 96,0 % en NER de SMS; 96,5 % de exactitud en estado de animo | Apache 2.0 | Hugging Face, ONNX int8 |
| Sistema de reglas regex (linea base del autor) | No aplica | No aplica | F1 74,6 % en NER; 51,5 % de exactitud en estado de animo | No aplica | Implementacion propia |
| `distilbert-base-uncased` sin ajustar | ~66 M | 512 tokens | No disponible para estas tareas | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (plantillas y texto generado con Groq); el rendimiento en SMS reales de produccion puede degradarse respecto a las cifras publicadas.
- No se han usado datos reales de clientes, por lo que no hay evidencia de generalizacion a distribuciones reales de mensajes bancarios.
- El modelo base es `distilbert-base-uncased`, en ingles; los SMS indios suelen mezclar ingles con transliteraciones de idiomas locales, aspecto no cubierto en la informacion disponible.
- No se documentan sesgos conocidos, pero al ser un proyecto de estudiante con datos sinteticos no se ha realizado una evaluacion de sesgos.
- Riesgo de alucinacion no aplica en el sentido generativo (son modelos discriminativos de etiquetado), pero si existe riesgo de etiquetado erroneo en entidades no vistas durante el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifica la longitud de contexto efectiva ni los idiomas soportados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sakshimishra12/spend-tracker-nlp
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
