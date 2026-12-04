# standardapplied/gliner2.5-multi-v1-onnx

## Resumen

GLiNER 2.5 multi v1 es un modelo de reconocimiento de entidades nombradas (NER) de tipo zero-shot desarrollado por Fastino, basado en una arquitectura mDeBERTa-v3-base con 287 millones de parametros. A diferencia de los NER clasicos, que requieren reentrenamiento para cada conjunto de etiquetas, GLiNER permite especificar las entidades a extraer en tiempo de inferencia mediante un prompt de etiquetas, lo que lo hace especialmente versatil para dominios cambiantes. El modelo es multilingue y esta pensado para tareas de extraccion de informacion estructurada a partir de texto libre.

La ficha que nos ocupa documenta una exportacion ONNX en fp32 realizada por el usuario `standardapplied`, no el modelo original. Esta exportacion se hizo para el SDK Java Helios, concretamente para su detector de PII y PHI (datos personales y de salud). Los pesos son los de Fastino sin modificar; el repositorio solo cambia el formato. Se separa en dos grafos: un encoder (mDeBERTa-v3-base) y una cabeza de frontera (boundary) que puntua los pares palabra-etiqueta.

Su relevancia practica radica en que permite desplegar NER zero-shot multilingue sin dependencia de PyTorch, con inferencia determinista y verificada frente al original. Es una opcion util para pipelines en JVM o entornos donde ONNX Runtime es preferible a Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mDeBERTa-v3-base (transformer encoder) + cabeza boundary para NER zero-shot |
| Parametros totales | 287 M (encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo fp32 (exportacion ONNX); no se incluyen variantes int8/fp16 |
| Idiomas soportados | multilingue (segun el modelo base); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18, IR version 10) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo original combina un encoder transformer mDeBERTa-v3-base con una cabeza de tipo boundary que evalua la compatibilidad entre representaciones de palabras y de etiquetas de entidad. La exportacion ONNX divide el modelo en dos ficheros: `onnx/encoder.onnx` (inputs `input_ids` y `attention_mask`, salida `hidden_states`) y `onnx/boundary.onnx` (inputs `token_states`, `text_mask`, `query_states`, `query_mask`; salidas `pair_logits`, `candidate_indices`, `candidate_valid`, `null_logits`). El tokenizador se incluye sin cambios.

La exportacion se genero con `gliner2` 2.2.0, torch 2.15.0 (CPU) y onnx 1.23.2 mediante trazado TorchScript, y es byte-determinista. Se verifico frente a PyTorch en 46 formas de entrada (diferencia maxima de logits de aproximadamente 1e-4, conjuntos de candidatos identicos) y, a traves del detector Java de Helios, frente a la salida del paquete `gliner2` sobre un conjunto dorado (spans y etiquetas identicos). No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Extraccion de entidades nombradas zero-shot: las etiquetas se definen en tiempo de inferencia, sin reentrenamiento.
- Soporte multilingue heredado del modelo base mDeBERTa-v3.
- Procesamiento por lotes con recuento dinamico de palabras y etiquetas (batch size 1 en la cabeza boundary, minimo dos palabras).
- Deteccion de PII y PHI en textos, uso previsto por el integrador (SDK Helios).
- No incluye cabezas de clasificacion, relaciones ni registros: solo extraccion de entidades.
- No soporta tool calling, agentes ni modos de razonamiento; no es un modelo generativo.

## Casos de uso

- Deteccion de PII en pipelines de cumplimiento: el modelo identifica nombres, direcciones, identificadores y datos de salud en texto libre para anonimizacion previa a almacenamiento o envio a terceros.
- Enmascarado de PHI en entornos sanitarios: integrado en el SDK Helios, permite redactar informacion clinica identificable antes de registrar historiales.
- Extraccion de entidades en contratos y facturas: con etiquetas como "importe", "fecha" o "proveedor" definidas en tiempo de ejecucion, sin entrenamiento especifico.
- Normalizacion de datos en ETL multilingue: extraccion de entidades de campos no estructurados en varios idiomas antes de cargarlos en una base de datos.
- Moderacion y filtrado de contenido: deteccion de menciones a personas u organizaciones para aplicar reglas de negocio.
- Despliegue en JVM sin Python: al ser ONNX, se ejecuta con ONNX Runtime en servicios Java, util en arquitecturas donde no se quiere mantener un stack de PyTorch.
- Etiquetado asistido para anotacion humana: preanotacion de corpus con etiquetas configurables para acelerar la revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la equivalencia funcional con PyTorch (diferencia maxima de logits de aproximadamente 1e-4 en 46 formas de entrada y spans identicos en un conjunto dorado).

## Requisitos de hardware

- VRAM estimada: el encoder ONNX ocupa 1.111.040.687 bytes (aproximadamente 1,1 GB) en fp32; la cabeza boundary, 4,9 MB. La VRAM de inferencia depende del lote y de la longitud de secuencia, pero parte de un minimo cercano a 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso comodo; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en el SDK Java Helios; no se proporcionan artefactos para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standardapplied/gliner2.5-multi-v1-onnx | 287 M | no disponible | NER zero-shot multilingue (ONNX) | Apache-2.0 | Hugging Face |
| fastino/gliner2.5-multi-v1 | 287 M | no disponible | NER zero-shot multilingue (PyTorch) | Apache-2.0 | Hugging Face |
| Modelos NER clasicos tipo BERT-base | ~110-340 M | no disponible | NER supervisado, etiquetas fijas | variable | Hugging Face |

La comparativa se limita al modelo base y a la familia de NER supervisado; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo extraccion de entidades: no hay cabezas de clasificacion, relaciones ni registros.
- El host debe construir el prompt, reunir los estados de palabras y etiquetas, aplicar umbrales y resolver solapamientos, como hace el paquete `gliner2`.
- La cabeza boundary trabaja con batch size 1 y requiere al menos dos palabras.
- Solo se distribuye en fp32; no hay versiones cuantizadas, lo que limita el ahorro de memoria.
- Riesgo de alucinacion de spans: como todo NER zero-shot, puede generar entidades espurias si las etiquetas son ambiguas o el umbral es bajo.
- Sesgos del modelo base mDeBERTa-v3 no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribucion del modelo original.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria independiente.

## Enlaces

- Repositorio ONNX: https://huggingface.co/standardapplied/gliner2.5-multi-v1-onnx
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Commit del modelo base referenciado: `7b005274e82da37dcf1f5fd9d6a2ef413c6a004c`
