# skywood/realtrans-hy-mt3-1.8b-onnx

## Resumen

RealTrans Hy-MT3-1.8B ONNX es una conversion al formato ONNX Runtime GenAI del modelo de traduccion Tencent Hy-MT3-1.8B, publicada por el usuario skywood. El modelo original, desarrollado por Tencent, es un transformer de 1.800 millones de parametros especializado en traduccion automatica. Esta version concreta no introduce cambios en los pesos mas alla de la conversion de formato y la cuantizacion a 4 bits, y esta pensada para ejecutarse con el execution provider CUDA de ONNX Runtime.

El proposito de esta publicacion es servir como motor de traduccion dentro de RealTrans, una aplicacion de traduccion de voz en tiempo real para Windows escrita en C++ sobre ONNX Runtime. La cuantizacion int4 reduce el modelo a aproximadamente 1,07 GB, lo que permite inferencia en GPUs de consumo con un uso de VRAM en torno a 1,9 GB y una latencia de 5,5 a 6,0 ms por token en una RTX 3080, segun las mediciones del autor.

La relevancia de esta ficha radica en que documenta un artefacto de despliegue (no un modelo nuevo): un empaquetado ONNX int4 listo para produccion en escritorio, con licencia Apache 2.0 heredada del modelo base. No se dispone de informacion sobre el dataset de entrenamiento ni sobre evaluaciones de calidad de traduccion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Tencent Hy-MT3-1.8B; detalles no disponibles) |
| Parametros totales | 1.800 millones (1.8B, segun denominacion del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos a 4 bits); existen variantes CUDA y CPU en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), ONNX Runtime GenAI; tokenizer en JSON y plantilla de chat en Jinja |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Tencent Hy-MT3-1.8B, un transformer de traduccion de 1.800 millones de parametros. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La unica transformacion aplicada es la conversion con el model builder de ONNX Runtime GenAI 0.20.0 (parametros `-p int4 -e cuda`) y la cuantizacion de los pesos a 4 bits, sin fine-tuning. Se conservan sin cambios el tokenizer, la plantilla de chat y el fichero de licencia original de Tencent. La integracion en RealTrans construye el prompt a partir de `chat_template.jinja` sin mensaje de sistema y con `add_generation_prompt=True`, y divide las entradas largas en fragmentos de hasta 150 tokens de origen.

## Capacidades

- Traduccion automatica de texto (pipeline `translation`), orientada a la traduccion en tiempo real de voz transcrita en la aplicacion RealTrans.
- Generacion de texto autoregresiva mediante ONNX Runtime GenAI con execution provider CUDA.
- Procesamiento por fragmentos: admite entradas largas dividiendolas en trozos de hasta 150 tokens de origen.
- Uso de plantilla de chat Jinja para la construccion del prompt.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles (la model card no detalla los pares de idiomas soportados).

## Casos de uso

- Traduccion de voz en tiempo real en escritorio Windows: es el caso de uso principal del artefacto, integrado en RealTrans mediante C++ y ONNX Runtime; la latencia de 5,5 a 6,0 ms por token en una RTX 3080 permite subtitulado o interpretacion casi simultanea.
- Subtitulado de reuniones y videollamadas: el modelo puede traducir por fragmentos de hasta 150 tokens, lo que encaja con el flujo continuo de transcripciones parciales de un motor de reconocimiento de voz.
- Traduccion local sin conexion: al ocupar unos 1,07 GB en disco y requerir alrededor de 1,9 GB de VRAM, puede desplegarse en equipos de sobremesa o portatiles con GPU de consumo, sin depender de servicios en la nube.
- Herramientas de accesibilidad para personas sordas o con dificultades auditivas: la baja latencia por token permite generar subtitulos traducidos en tiempo real sobre el audio capturado.
- Traduccion de documentacion y contenido corto por lotes: puede invocarse desde scripts o servicios que carguen el modelo ONNX con ONNX Runtime GenAI y procesen textos troceados.
- Prototipado de pipelines de traduccion en produccion: al estar en formato ONNX estandar, se integra en aplicaciones nativas C++/C# o en servicios con runtime de ONNX, facilitando pruebas de concepto de bajo coste en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, COMET u otros) en la informacion disponible. El autor unicamente reporta mediciones de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Latencia por token | 5,5–6,0 ms | RTX 3080, ONNX Runtime 1.32.0 |
| VRAM en inferencia | ~1,9 GB (gpu_mem_limit 1500 MB) | Execution provider CUDA |
| Tamano del modelo int4 | 1,07 GB (`model.onnx` + `model.onnx.data`) | Repositorio de 1,1 GB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,9 GB en la configuracion medida por el autor (int4, CUDA, con `gpu_mem_limit` de 1500 MB).
- GPU recomendadas: RTX 3080 como referencia medida; cualquier GPU NVIDIA con al menos 2 GB de VRAM libre y soporte CUDA deberia poder alojar el modelo, aunque no se han publicado mediciones en otros modelos.
- GPU de consumo: si, cabe en tarjetas de gama media y alta con 4 GB o mas de VRAM; en GPUs con menos de 2 GB libres no se garantiza.
- Despliegue: ONNX Runtime GenAI 0.20.0 o superior con execution provider CUDA; existe una variante CPU en el repositorio `realtrans-hy-mt3-1.8b-onnx-cpu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,5–6,0 ms por token en RTX 3080; el throughput agregado no se ha publicado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A modo orientativo estructural:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| RealTrans Hy-MT3-1.8B ONNX (esta ficha) | 1,8B | no disponible | ONNX int4 | Apache 2.0 |
| Tencent Hy-MT3-1.8B (base) | 1,8B | no disponible | safetensors (presumible) | Apache 2.0 |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion de formato y cuantizacion, no un modelo nuevo: hereda todas las limitaciones del modelo base Tencent Hy-MT3-1.8B.
- La cuantizacion int4 puede degradar la calidad de traduccion respecto a los pesos originales en precision completa; el autor no publica evaluaciones comparativas.
- No se documentan los idiomas soportados ni la calidad por par de idiomas, lo que impide garantizar su idoneidad para un par concreto.
- El flujo de RealTrans trocea la entrada en fragmentos de hasta 150 tokens de origen; la traduccion de documentos largos requiere gestion externa de contexto entre fragmentos.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos generativos, especialmente en fragmentos cortos sin contexto.
- No se documentan sesgos conocidos; al no haber informacion sobre el dataset de entrenamiento, no es posible evaluarlos.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio incluye el fichero de licencia original de Tencent copiado sin cambios, por lo que conviene revisarlo antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skywood/realtrans-hy-mt3-1.8b-onnx
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante CPU: https://huggingface.co/skywood/realtrans-hy-mt3-1.8b-onnx-cpu
- Aplicacion RealTrans: https://github.com/Daniel-Heo/realtrans
