# swiss-ai/Apertus-v1.5-8B

## Resumen

Apertus-v1.5-8B es un modelo multimodal de tipo image-text-to-text publicado por Swiss AI (organizacion swiss-ai) en Hugging Face. Se distribuye bajo licencia Apache 2.0 y esta disenado para tareas conversacionales con entrada conjunta de texto e imagen, con enfasis declarado en el multilingue y en el contexto suizo/europeo. Su relevancia actual radica en que es una de las pocas alternativas abiertas de origen europeo con licencia permisiva para cargas multimodales, lo que facilita su evaluacion y despliegue en entornos corporativos y de investigacion sin las restricciones de licencias propietarias.

El repositorio ocupa 19,4 GB y utiliza el formato safetensors con la libreria transformers, lo que permite integrarlo directamente en pipelines estandar de Hugging Face. El campo de parametros del recuento del Hub no esta verificado y no debe usarse para inferir el tamano real de los pesos ni los requisitos de VRAM; el nombre del modelo sugiere del orden de 8 mil millones de parametros, pero este dato no esta confirmado en la informacion disponible.

El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo acumula 9920 descargas y 220 likes, y su ultima actualizacion data del 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el recuento del Hub no esta verificado; el nombre sugiere ~8B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetado como multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada: no se especifica si emplea un transformer denso, una variante MoE o una arquitectura hibrida, ni el mecanismo de fusion de las entradas de imagen y texto. El pipeline declarado es image-text-to-text, y el identificador de familia es `apertus1p5`, lo que apunta a una version 1.5 de la linea Apertus de Swiss AI.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas. La model card referencia el paper arXiv:2610.15542, que es la fuente indicada para consultar estos detalles.

## Capacidades

- Generacion de texto conversacional en formato multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imagenes combinadas con instrucciones en lenguaje natural (pipeline image-text-to-text).
- Capacidad multilingue declarada mediante la etiqueta `multilingual`, aunque los idiomas concretos no estan disponibles.
- Compatibilidad con `endpoints_compatible`, lo que facilita su despliegue en infraestructuras de inferencia compatibles con endpoints estandar.
- Integracion con la libreria transformers.
- No se detalla en la informacion disponible si soporta tool calling, function calling, razonamiento multi-paso o agentes.
- No se detalla si dispone de modo thinking u otras capacidades especiales.

## Casos de uso

- Atencion al cliente con soporte de imagenes: el modelo puede recibir capturas de pantalla o fotos adjuntas por el usuario y responder en texto, aprovechando la entrada multimodal para resolver incidencias que requieren ver el contenido grafico.
- Analisis de documentos escaneados: extraccion de informacion de facturas, formularios o recibos en imagen y generacion de resumenes o respuestas estructuradas en texto.
- Accesibilidad: descripcion automatica de imagenes para personas con discapacidad visual mediante un modelo abierto con licencia permisiva.
- Clasificacion y etiquetado de contenido visual para moderacion o catalogacion, integrando la salida de texto en pipelines de backend.
- Investigacion academica en modelos multimodales abiertos de origen europeo: el modelo permite experimentar con un checkpoint permisivo y auditable, relevante para proyectos financiados en el marco suizo o europeo.
- Prototipado rapido con transformers: al cargarse con safetensors y la libreria transformers, se puede integrar en notebooks y scripts de evaluacion sin conversion de formato.
- Despliegue en endpoints compatibles: su etiqueta `endpoints_compatible` permite servirlo en infraestructuras de inferencia estandar para aplicaciones internas con requisitos de soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio incluye la etiqueta `eval-results`, pero no se han proporcionado las cifras concretas (MMLU, HumanEval, GSM8K u otras) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El recuento de parametros del Hub no esta verificado y no debe usarse para inferir el tamano de los pesos; el nombre sugiere ~8B, lo que en FP16 implicaria del orden de 16 GB solo para pesos, pero es una estimacion no confirmada.
- GPU recomendadas: no disponible. Como referencia general, un modelo de ~8B en FP16 requiere al menos 16 GB de VRAM, lo que a priori encajaria en una RTX 4090 (24 GB) o en GPU de datacenter (A100, H100), pero no hay confirmacion en la informacion disponible.
- Cabeza en GPU de consumo: no disponible de forma confirmada; dependeria de la cuantizacion disponible, que no se especifica.
- Opciones de despliegue: transformers (soportado explicitamente); `endpoints_compatible` sugiere compatibilidad con infraestructuras de inferencia que exponen endpoints estandar. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables en la misma categoria (tamano o tarea) con datos suficientes para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Apertus-v1.5-8B | no confirmado (nombre sugiere ~8B) | no disponible | Apache 2.0 | Acceso restringido (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que condiciona la automatizacion de descargas en CI/CD.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el acceso gated puede anadir condiciones adicionales que deben revisarse antes de produccion.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion no caracterizado en la informacion disponible; en tareas image-text-to-text conviene validar las salidas en produccion.
- Idiomas soportados no especificados: la etiqueta `multilingual` no permite afirmar cobertura concreta de idiomas ni calidad por idioma.
- Longitud de contexto no disponible, lo que impide dimensionar aplicaciones que dependan de ventanas largas.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento frente a alternativas.
- El recuento de parametros del Hub no esta verificado; no deben derivarse de el requisitos de VRAM ni decisiones de infraestructura sin confirmar el tamano real de los pesos.
- El repositorio de 19,4 GB sugiere pesos en precision alta, pero no se detallan cuantizaciones disponibles, lo que puede limitar su despliegue en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Paper referenciado en la model card: arXiv:2610.15542 (https://arxiv.org/abs/2610.15542)
- Repositorio de la organizacion en Hugging Face: https://huggingface.co/swiss-ai
