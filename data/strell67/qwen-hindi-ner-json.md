# strell67/qwen-hindi-ner-json

## Resumen

`strell67/qwen-hindi-ner-json` es un adaptador LoRA sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por el usuario strell67, que convierte secuencias de tokens en hindi separados por espacios en salidas JSON con entidades nombradas de tipo persona, organizacion y localizacion. El adaptador se entrena sobre 4.096 filas procedentes de una version filtrada del dataset Naamapadam y se distribuye como pesos PEFT en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve una tarea concreta de extraccion de entidades nombradas (NER) en hindi mediante generacion de texto estructurado, en lugar de usar un clasificador de etiquetado tradicional. Su relevancia es limitada pero clara: demuestra que un modelo de 0,5 mil millones de parametros puede adaptarse con LoRA de bajo rango a una tarea de NER en un idioma de bajos recursos, con un F1 micro de 0,4484 en el conjunto de test, frente al 0,0059 del modelo base sin adaptar.

Al tratarse de un adaptador LoRA y no de un modelo completo, requiere cargar Qwen2.5-0.5B-Instruct y aplicar los pesos PEFT encima. El contexto, la arquitectura y el resto de caracteristicas del transformer subyacente heredan de Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre las proyecciones query y value del modelo base Qwen2.5-0.5B-Instruct, con rango 16, alpha 32 y dropout 0,05. El entrenamiento se realizo en dos pasadas con el optimizador AdamW, tasa de aprendizaje 0,0002, tamano de batch efectivo 16 y semilla 42. Solo los tokens de respuesta contribuyen a la funcion de perdida, lo que es coherente con un esquema de generacion supervisada de JSON a partir de la entrada en hindi.

Los datos de entrenamiento son 4.096 filas derivadas de Naamapadam filtrado, excluyendo coincidencias normalizadas con los conjuntos de validacion y test originales completos. La seleccion del modelo se hizo con 256 filas de validacion proyectadas y retenidas. La metrica principal es el F1 micro de entidades sobre las 867 filas de test en hindi, con coincidencia exacta NFC de texto y tipo, y conteo de ocurrencias. La epoca 2 fue la seleccionada. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto estructurado en formato JSON a partir de tokens en hindi separados por espacios.
- Extraccion de entidades nombradas de tipo persona, organizacion y localizacion.
- Salida en JSON con coincidencia exacta NFC de texto y tipo.
- Capacidad multilingue limitada al hindi (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Extraccion de entidades en corpus en hindi: el adaptador procesa secuencias de tokens separados por espacios y devuelve JSON con personas, organizaciones y localizaciones, util para anotar documentos en hindi dentro de un pipeline de NLP.
- Enriquecimiento de metadatos en buscadores o indices: a partir de texto en hindi, se pueden poblar campos estructurados de persona, organizacion y lugar para mejorar la recuperacion.
- Prototipado de sistemas de NER en idiomas de bajos recursos: sirve como punto de partida para experimentar con LoRA sobre modelos pequenos antes de escalar a modelos mayores o a datos propios.
- Analisis de noticias o documentos en hindi: extraccion de menciones de personas y organizaciones para construir grafos de entidades o resumenes estructurados.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye scripts de evaluacion exacta por lotes (`experiment.py` y `score.py`) que retienen todas las respuestas invalidas para auditoria, util para comparar configuraciones.
- Investigacion sobre transferencia de errores en etiquetas proyectadas por maquina: el modelo permite estudiar como los errores de fronteras y tipos se propagan desde las etiquetas de entrenamiento a las predicciones.
- Filtrado previo en tareas de anonimizacion o revision: como senal auxiliar para localizar menciones de personas antes de una revision humana, nunca como verificador de identidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 micro (test, 867 filas) | 0,4484 (intervalo bootstrap 95% por frase: 0,4234–0,4739) |
| Precision micro | 0,4070 |
| Recall micro | 0,4992 |
| F1 micro del modelo base sin adaptar | 0,0059 |
| Respuestas invalidas (adaptado) | 17 de 867 |
| Respuestas invalidas (base) | 838 de 867 |
| Tiempo de inferencia (test completo, Tesla T4) | 433,2 segundos |

Las respuestas invalidas se contabilizaron como predicciones vacias. La metrica principal es F1 micro de entidades con coincidencia exacta NFC de texto y tipo, contando ocurrencias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 0,5B en float16, la huella es pequena y cabe en GPU consumer.
- GPU recomendadas: el autor reporta inferencia sobre una Tesla T4 para el conjunto de test completo (433,2 segundos para 867 filas).
- Cabe en GPU consumer: si, al ser un modelo de 0,5B; no se especifican modelos concretos de GPU consumer.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `torch_dtype=torch.float16` y `attn_implementation="sdpa"`, junto con `peft.PeftModel`. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo se conoce el tiempo total de 433,2 segundos para 867 filas en Tesla T4.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el modelo base sin adaptar (Qwen2.5-0.5B-Instruct), que obtiene un F1 micro de 0,0059 frente al 0,4484 del adaptador.

| Modelo | Parametros | Contexto | F1 micro (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strell67/qwen-hindi-ner-json (LoRA sobre Qwen2.5-0.5B-Instruct) | 0,5B (base) + adaptador LoRA | No disponible | 0,4484 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (sin adaptar) | 0,5B | No disponible | 0,0059 | Apache 2.0 | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo puede omitir menciones, inventar entidades o devolver JSON mal formado; la propia model card recomienda verificar la salida contra la entrada antes de usarla.
- Los resultados solo aplican al benchmark en hindi con sus convenciones de espaciado; no hay garantia de generalizacion a otros dominios o formatos.
- Las etiquetas de entrenamiento fueron proyectadas por maquina, por lo que pueden transferir errores de fronteras y de tipos a las predicciones.
- No es adecuado para verificar identidades ni para tomar decisiones sobre personas.
- El rendimiento es moderado: F1 micro de 0,4484, con 17 respuestas invalidas de 867 en el conjunto de test.
- El idioma soportado es unicamente hindi; no se documenta soporte para otros idiomas.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar los pesos PEFT; no es un modelo autonomo.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de precision y la recomendacion de revision humana siguen aplicando en produccion.
- No se documentan sesgos conocidos especificos en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strell67/qwen-hindi-ner-json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/strell67/naamapadam-hi-json-4096
- Repositorio de codigo, metricas detalladas y revision de errores: https://github.com/AMODADARSH/hindi-ner-naamapadam
- Paper de Naamapadam: https://arxiv.org/abs/2212.10168
