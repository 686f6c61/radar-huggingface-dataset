# nishitaKatepallewar/sob4-v5p

## Resumen

sob4-v5p es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario nishitaKatepallewar en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El repositorio contiene 4.659.865.088 parametros en formato safetensors y ocupa 9,3 GB, lo que concuerda con un modelo denso de aproximadamente 4B parametros en precision bf16/fp16.

El modelo esta entrenado con la libreria Unsloth y TRL de Hugging Face, segun indica su model card, y esta pensado para un flujo de inferencia muy concreto: generar una linea corta que empieza por "Working:" seguida de un objeto JSON. El autor recomienda ejecutarlo con generacion simple (sin decodificacion restringida por JSON-schema) y extraer el JSON con una expresion regular `\{.*\}`.

Su relevancia es limitada y muy especifica: no es un modelo de proposito general, sino un ajuste orientado a una tarea concreta de produccion de JSON precedida de una linea de traza. La licencia Apache 2.0 y su base Qwen3.5-4B lo hacen facilmente reutilizable, aunque la informacion publicada sobre datos de entrenamiento, benchmarks y capacidades es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar imagenes y texto. No se publican detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni el codificador visual empleado. El ajuste fino se realizo con Unsloth y la libreria TRL, lo que sugiere un entrenamiento tipo SFT (supervised fine-tuning) optimizado en memoria y velocidad, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La unica innovacion tecnica documentada es de comportamiento, no de arquitectura: el modelo esta entrenado para emitir primero una linea corta que comienza por "Working:" y despues un objeto JSON. El autor advierte explicitamente de que no debe usarse decodificacion restringida por JSON-schema ni `response_format`, sino generacion libre seguida de extraccion con regex.

## Capacidades

- Generacion de texto y salida estructurada en JSON precedida de una linea de traza ("Working:").
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con Text Generation Inference (tag `text-generation-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: solo ingles declarado.
- No se documentan tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de audio.
- No se documentan capacidades de codigo o matematicas mas alla de las heredadas de Qwen3.5-4B, sin datos verificables.

## Casos de uso

- Extraccion de datos estructurados desde imagenes y texto: el modelo puede recibir una imagen (por ejemplo, un formulario o una captura) junto con una instruccion y devolver un JSON con los campos extraidos, gracias a su pipeline image-text-to-text y a su entrenamiento orientado a salida JSON.
- Integracion en pipelines con `extract_json`: al generar una linea "Working:" y luego el objeto JSON, encaja en sistemas que aplican la regex `\{.*\}` para aislar la respuesta y descartar la traza, tal como recomienda el autor.
- Prototipado rapido de agentes que necesitan salida parseable: la salida JSON facilita el encadenamiento con otros componentes sin necesidad de decodificacion restringida, lo que simplifica el despliegue con TGI o transformers.
- Clasificacion y etiquetado de documentos con imagen: para tareas donde se requiere devolver etiquetas o metadatos en formato JSON a partir de contenido visual y textual.
- Entornos de investigacion con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, util para experimentos academicos o productos internos.
- Despliegue en infraestructura modesta: con 4,66B parametros y un repo de 9,3 GB, puede servirse en una sola GPU de gama alta de consumo o en instancias cloud de una GPU, lo que lo hace adecuado para pruebas de concepto y servicios de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos, mas memoria para el codificador visual, cache KV y overhead del runtime; en la practica, se recomiendan 16-24 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: en torno a 5-6 GB para pesos; con 4 bits, en torno a 3-4 GB, mas overhead. No se confirman cuantizaciones GGUF publicadas en el repo.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, potencialmente en GPUs de 8-12 GB, aunque sin datos verificados de calidad tras cuantizar.
- Opciones de despliegue: transformers (libreria declarada), Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles. No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sob4-v5p | 4,66B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Si | no disponible en la informacion | Hugging Face |
| Alternativas de ~4B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan datos de entrenamiento, contexto, benchmarks ni composicion del dataset, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: como todo modelo generativo, puede producir JSON con campos inventados o valores incorrectos, especialmente en entradas visuales ambiguas.
- Restriccion de formato: el autor desaconseja el uso de decodificacion restringida por JSON-schema; forzarla puede degradar la salida.
- Dependencia de la linea "Working:": los consumidores deben implementar el parseo con regex `\{.*\}` para descartar la traza inicial.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar de Qwen3.5-4B, puede arrastrar los sesgos del modelo base y de los datos de ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base Qwen3.5-4B para confirmar compatibilidad.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-v5p
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
