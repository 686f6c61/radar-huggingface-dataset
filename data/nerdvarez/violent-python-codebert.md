# NerdVarez/violent-python-CodeBERT

## Resumen

NerdVarez/violent-python-CodeBERT es un modelo basado en Microsoft CodeBERT publicado por el usuario NerdVarez en Hugging Face. Consiste en un modelo CodeBERT afinado sobre el conjunto de datos violent-python, combinando muestras a nivel de bloque, de funcion y de linea, segun la model card. El repositorio ocupa 0,7 GB y tiene licencia BSD-3-Clause.

CodeBERT es un modelo de la familia RoBERTa entrenado sobre codigo fuente y descripciones en lenguaje natural, orientado a tareas de comprension de codigo: representacion de token, generacion de documentacion, busqueda de codigo y clasificacion. En esta variante, el autor lo entrena sobre tres granularidades de muestras del dataset violent-python para producir representaciones del codigo, aunque la model card no especifica la tarea concreta ni las clases de destino.

El modelo tiene un interes limitado fuera de su contexto original: no hay descargas ni likes registrados, la model card es minima y no se documenta el uso previsto ni resultados. Es relevante como ejemplo de adaptacion de CodeBERT a un dominio de codigo con muestras multi-granularidad, pero no cuenta con validacion publicada que permita recomendarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CodeBERT (RoBERTa, transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens de entrada y de objetivo (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre codigo fuente Python y lenguaje natural) |
| Licencia | BSD-3-Clause |
| Formato de pesos | pesos PyTorch (framework pytorch) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura CodeBERT de Microsoft, un transformer encoder base derivado de RoBERTa y preentrenado sobre pares de codigo y lenguaje natural. Segun la model card, el autor realiza un afinamiento sobre el dataset violent-python combinando muestras a nivel de bloque, de funcion y de linea.

Los hiperparametros documentados son: batch size 16, longitud de 256 tokens tanto para la fuente como para el objetivo. No se indica el numero de pasos ni de epocas, la distribucion de muestras, ni si se emplea alguna tarea auxiliar o objective adicional. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de instruction tuning, algo esperable en un modelo de codificacion sin interfaz conversacional.

## Capacidades

- Representacion de codigo Python en forma de embedding a nivel de token, linea, funcion o bloque.
- Tareas de comprension de codigo para las que se haya afinado el codigo fuente: clasificacion, deteccion de propiedades o etiquetado, segun el dataset de origen.
- Procesamiento de secuencias de hasta 256 tokens.
- No se documenta generacion de texto libre, chat ni soporte multilingue.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de fragmentos de codigo Python: usar el encoder para obtener representaciones de bloques, funciones o lineas y entrenar una cabeza de clasificacion sobre salidas del modelo.
- Deteccion de patrones de codigo sospechoso: dado que el modelo se entrena sobre muestras del dataset violent-python combinando tres granularidades, puede servir como base para tareas de anotacion o extraccion de caracteristicas sobre codigo Python.
- Construccion de embeddings para busqueda de codigo: generar vectores de funciones o bloques para indexar y recuperar fragmentos similares en un repositorio.
- Experimentos de investigacion sobre granularidad en modelos de codigo: comparar representaciones a nivel de bloque, funcion y linea con un mismo checkpoint afinado.
- Aprendizaje por transferencia en dominios muy pequenos: reutilizar el checkpoint como punto de partida para clasificacion de codigo Python con pocos datos etiquetados.
- Analisis estatico asistido por aprendizaje: integrar los embeddings como caracteristica adicional en una tuberia de revision de codigo o priorizacion de ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,7 GB en disco, compatible con un checkpoint de tamano tipo CodeBERT base; no se proporciona el tamano exacto de los tensores.
- Cabe con holgura en GPU de consumo: 4-6 GB de VRAM son suficientes para inferencia en precision completa de un modelo de este tamano, y menos de 2 GB en cuantizacion de 8 bits.
- GPU de datacenter (A100, H100) innecesarias para inferencia; utiles solo para reentrenamiento con lotes grandes.
- Despliegue mediante la libreria transformers con PyTorch; no se documenta soporte de llama.cpp, GGUF, Ollama, vLLM ni TGI.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NerdVarez/violent-python-CodeBERT | no disponible | 256 tokens de entrenamiento | BSD-3-Clause | Hugging Face, 0 descargas | Afinado sobre violent-python con muestras multi-granularidad |
| microsoft/codebert-base | 125 M aprox. (base) | 512 tokens tipico | MIT | Hugging Face, ampliamente usado | Checkpoint original de CodeBERT, preentrenado en CodeSearchNet |
| microsoft/codebert-base-mlm | 125 M aprox. (base) | 512 tokens tipico | MIT | Hugging Face | Variante con objective MLM, habitual como base de afinamiento |
| CodeT5 / CodeT5+ small | 60 M - 220 M aprox. | 512 tokens | Apache-2.0 | Hugging Face | Alternativa encoder-decoder para tareas de codigo |

## Limitaciones y advertencias

- Model card minima: no se documenta el objetivo de la tarea, las clases, el esquema de datos ni la metrica de evaluacion, por lo que no es posible saber que produce el modelo sin inspeccionar la cabecera de salida.
- Ausencia de evaluacion: sin resultados de benchmark ni metricas de validacion.
- Sin uso practico verificado: 0 descargas y 0 likes en el momento de la consulta.
- Secuencia de entrenamiento limitada a 256 tokens, lo que restringe el analisis de ficheros o funciones largas.
- No es un modelo generativo: no debe esperarse capacidad de chat ni de completado de codigo libre.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y retencion del aviso de copyright; conviene revisar tambien la licencia del checkpoint base de CodeBERT (MIT).
- Riesgo de alucinacion no aplicable en tanto que encoder, pero si puede producir clasificaciones erroneas o embeddings poco fiables fuera del dominio violent-python.
- Sesgos: no evaluados; el modelo hereda los sesgos del preentrenamiento de CodeBERT y del dataset de afinamiento.

## Enlaces

- Hugging Face: https://huggingface.co/NerdVarez/violent-python-CodeBERT
- CodeBERT original (Microsoft): https://huggingface.co/microsoft/codebert-base
- Paper de CodeBERT: https://arxiv.org/abs/2002.08155
