# Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX

## Resumen

`Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX` es una redistribucion en formato ONNX del modelo `Xenova/bert-base-multilingual-cased-ner-hrl`, que a su vez es la version convertida de `Davlan/bert-base-multilingual-cased-ner-hrl`. Se trata de un BERT multilingue (arquitectura transformer encoder, 12 capas, ~178 M de parametros) afinado para reconocimiento de entidades nombradas (NER) en diez idiomas de alto recursos. El autor, Younicorn, no entrena el modelo: empaqueta los grafos ONNX en varias precisiones para su uso con ONNX Runtime en Python, C++, C#, wasm o transformers.js.

La relevancia de este repositorio es practica: ofrece en un unico lugar variantes `fp16`, `fp8`, `int16`, `q4f16` y `q8f16` con pesos externos (`.onnx_data`), lo que permite desplegar NER multilingue en GPU, WebGPU, NPU o CUDA/TensorRT sin tener que convertir el modelo uno mismo. Incluye mediciones de velocidad y VRAM sobre una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, aunque solo para algunas precisiones.

El modelo resuelve la tarea de etiquetado de entidades (persona, organizacion, localizacion, etc.) en textos multilingues, con una calidad medida en el dataset `ner-fr` en torno al 54-55 % de score segun la precision. Es una pieza de infraestructura para pipelines de NLP, no un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) |
| Parametros totales | ~178 M (modelo base BERT multilingual cased) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base: 512 tokens por convencion, no confirmado en la model card) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponibles en la model card (el modelo base esta entrenado para NER en 10 idiomas de altos recursos) |
| Licencia | AFL-3.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un BERT base multilingue con encoder de 12 capas y vocabulario cased, afinado para NER sobre el corpus de `Davlan/bert-base-multilingual-cased-ner-hrl`, que cubre diez idiomas de altos recursos (aleman, arabe, espanol, frances, ingles, italiano, neerlandes, portugues, ruso y chino, segun el modelo original). La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste fino adicional; esos datos pertenecen al modelo base y no se reproducen aqui.

La aportacion tecnica de este repositorio es la conversion y cuantizacion a ONNX. El autor indica que los grafos float32 son la referencia y no se publican; las variantes publicadas son `fp16` (pesos y computo float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16 con pesos int8, A16W8), `q4f16` (pesos de 4 bits con computo float16) y `q8f16` (pesos de 8 bits con computo float16). Las variantes que perdian calidad fueron descartadas y no se listan. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal: es una conversion estandar de un encoder BERT.

## Capacidades

- Reconocimiento de entidades nombradas (NER) multilingue: clasifica tokens en categorias de entidad sobre textos en varios idiomas.
- Clasificacion a nivel de token (sequence labeling), no generacion de texto.
- Ejecucion en ONNX Runtime en Python, C++, C#, wasm y transformers.js, segun la model card.
- Soporte de aceleracion en GPU (CUDA), WebGPU, NPU y CPU segun la precision elegida.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en pipelines de NLP multilingue: el modelo etiqueta personas, organizaciones y localizaciones en textos de varios idiomas, integrándose como paso previo a indexacion o busqueda semantica.
- Anonimizacion de datos personales: detectar nombres y organizaciones en documentos antes de almacenarlos o compartirlos, usando la variante `q8f16` o `q4f16` para reducir VRAM en servidores modestos.
- Enriquecimiento de noticias y contenidos editoriales: extraer entidades de articulos para construir grafos de conocimiento o etiquetas de tema, con la variante `fp16` en GPU para mayor calidad.
- Procesamiento en el navegador: la variante `q4f16` o `q8f16` con WebGPU permite ejecutar NER en el cliente con transformers.js, sin enviar texto a un servidor, util para aplicaciones de privacidad.
- Despliegue en dispositivos con NPU: la variante `int16` (A16W8) esta pensada para NPUs, adecuada para edge computing en entornos con aceleradores dedicados.
- Servicio de clasificacion por lotes en CPU: las variantes cuantizadas permiten procesar grandes volumenes de texto en servidores sin GPU, a costa de una ligera perdida de calidad (score 54,31 % en `q4f16` frente a 55,05 % en `fp16` sobre `ner-fr`).
- Preprocesamiento para RAG o motores de busqueda: identificar entidades para filtrar o aumentar consultas en sistemas de recuperacion multilingue.

## Benchmarks y rendimiento

La model card solo publica la metrica de la tarea sobre el dataset `ner-fr` (score de clasificacion, mayor es mejor) y mediciones de velocidad y VRAM sobre una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. No hay datos de MMLU, HumanEval ni GSM8K, que no aplican a un modelo NER.

| Precision | Tamano | Ejecuta en | Calidad (ner-fr) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, WebGPU | 55,05 % | 108,3 items/s | 680 MB |
| fp8 | 178 MB | CUDA, TensorRT | 54,57 % | no disponible | no disponible |
| int16 | 455 MB | NPU | 55,11 % | no disponible | no disponible |
| q4f16 | 233 MB | GPU, WebGPU | 54,31 % | 123,2 items/s | 495 MB |
| q8f16 | 275 MB | GPU, wasm | 55,06 % | 104,9 items/s | 569 MB |

## Requisitos de hardware

- VRAM estimada: entre 495 MB (`q4f16`) y 680 MB (`fp16`) en GPU, segun las mediciones del autor sobre una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor midio sobre RTX 4070 Ti. Para `fp8` se requiere hardware compatible con FP8 (CUDA/TensorRT); para `int16`, una NPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.), dado el bajo consumo de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), transformers.js, CUDA, TensorRT, WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato o tarea.
- Latencia y throughput: 108,3 items/s en `fp16`, 123,2 items/s en `q4f16` y 104,9 items/s en `q8f16` sobre RTX 4070 Ti. Sin datos para `fp8` ni `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX | ~178 M | no disponible | NER multilingue | AFL-3.0 | ONNX (multiples precisiones) |
| Xenova/bert-base-multilingual-cased-ner-hrl | ~178 M | no disponible | NER multilingue | AFL-3.0 | safetensors / transformers |
| Davlan/bert-base-multilingual-cased-ner-hrl | ~178 M | no disponible | NER multilingue | AFL-3.0 | safetensors / transformers |

La comparativa se limita a las versiones del mismo modelo base, ya que la model card no proporciona datos de rendimiento frente a alternativas de otros autores. No hay informacion disponible sobre modelos NER comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo realiza NER: no genera texto, no responde preguntas ni razona; usarlo fuera de esa tarea dara resultados sin sentido.
- La calidad medida es del 54-55 % en `ner-fr`; el resto de idiomas no tiene metricas publicadas en esta model card.
- La lista de idiomas soportados no se detalla en la model card; se hereda del modelo base, pero no se confirma aqui.
- Riesgo de alucinacion no aplica en el sentido generativo, pero puede producir etiquetas erroneas en textos fuera de dominio o con ruido.
- Licencia AFL-3.0: permite uso comercial, pero conviene revisar las obligaciones de la licencia (atribucion y reciprocidad) antes de distribuirlo en produccion.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad exacta de las variantes cuantizadas mas alla de las metricas reportadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- No se dispone de informacion sobre sesgos especificos ni sobre el rendimiento en idiomas de bajos recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX
- Modelo base en Hugging Face: https://huggingface.co/Xenova/bert-base-multilingual-cased-ner-hrl
- Modelo original (Davlan): https://huggingface.co/Davlan/bert-base-multilingual-cased-ner-hrl
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
