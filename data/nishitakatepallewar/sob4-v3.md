# nishitaKatepallewar/sob4-v3

## Resumen

sob4-v3 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario nishitaKatepallewar y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la generacion de salidas estructuradas en JSON, segun se deduce de las notas de inferencia de la model card, que indican que el modelo escribe una linea breve comenzando por "Working:" seguida de un objeto JSON.

El modelo cuenta con aproximadamente 4.660 millones de parametros (4.659.865.088 segun los metadatos del Hub) y un tamano de repositorio de 9,3 GB, lo que sugiere pesos en safetensors en precision completa o de 16 bits. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, una combinacion habitual para reducir el coste computacional del entrenamiento. El modelo esta etiquetado unicamente para ingles y su uso previsto parece ser la extraccion de JSON en el contexto de un sistema denominado "SOB".

La relevancia de esta ficha es limitada: el modelo tiene 42 descargas y 0 likes en el momento de la consulta, no incluye datos de benchmarks ni una descripcion detallada del dataset de entrenamiento, y la model card es muy escueta. Se documenta aqui como referencia tecnica de un ajuste fino pequeno y especializado sobre la familia Qwen 3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, multimodal image-text-to-text) |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 9,3 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal de aproximadamente 4,66 mil millones de parametros que procesa entradas de imagen y texto y genera texto. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones de atencion, mecanismo de vision) en la informacion proporcionada.

El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. La unica pista sobre el comportamiento entrenado es la nota de inferencia: el modelo genera una linea corta que empieza por "Working:" y a continuacion un objeto JSON, lo que sugiere un ajuste orientado a producir salidas estructuradas parseables mediante una expresion regular (`\{.*\}`) en el sistema "SOB".

## Capacidades

- Generacion de texto y salidas estructuradas en formato JSON.
- Procesamiento de entradas multimodal image-text-to-text (heredado del modelo base Qwen 3.5-4B).
- Generacion de una linea de "razonamiento" breve ("Working:") antes del JSON, segun las notas de inferencia.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de conversacion (tag conversational).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- Capacidades multilingues: solo ingles etiquetado.

## Casos de uso

- Extraccion de JSON estructurado en pipelines de datos: el modelo esta entrenado para emitir un objeto JSON tras una linea "Working:", lo que permite parsearlo con una regex `\{.*\}` en flujos de extraccion de informacion.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede recibir una imagen (por ejemplo, un formulario o captura) junto con una instruccion y devolver un JSON con los campos extraidos.
- Integracion en el sistema "SOB": las notas de inferencia mencionan explicitamente el parser `extract_json` de SOB, por lo que el caso de uso principal es servir como backend de generacion de ese sistema.
- Prototipado rapido de asistentes conversacionales en ingles: el modelo base Qwen 3.5-4B y el ajuste conversacional permiten mantener dialogos multi-turno, aunque sin datos de contexto publicados.
- Despliegue en entornos con recursos limitados: con ~4,66 mil millones de parametros, es viable en una GPU consumer de gama alta o en cuantizacion de 4 bits en GPUs de 8-12 GB.
- Experimentacion academica o de investigacion sobre fine-tuning con Unsloth: el modelo sirve como ejemplo reproducible de ajuste fino rapido de Qwen 3.5-4B con TRL.
- Generacion de respuestas con formato controlado sin decodificacion restringida: la model card recomienda generacion plana (sin response_format ni JSON-schema), lo que encaja en entornos donde no se dispone de constrained decoding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 9,3 GB solo de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB de VRAM.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 3-4 GB de pesos, viable en GPUs de 8 GB.
- GPUs recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en fp16; RTX 3090/4080 para cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantizacion (aunque no se publican pesos GGUF en el repositorio).
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sob4-v3 (este modelo) | ~4,66 mil millones | no disponible | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 mil millones (segun nombre) | no disponible | no disponible en la informacion | Hugging Face |
| Otros ajustes de Qwen 3.5-4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es muy escueta: no documenta dataset, hiperparametros, evaluacion ni sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de ~4,66 mil millones de parametros, agravado por la ausencia de benchmarks publicados.
- El modelo esta etiquetado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La salida incluye una linea "Working:" antes del JSON, lo que exige un parser especifico (regex `\{.*\}`); no debe usarse con decodificacion restringida a JSON segun la model card.
- El modelo parece estar especializado en un sistema concreto ("SOB"); su generalidad fuera de ese contexto no esta documentada.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse antes de uso en produccion.
- El numero de descargas (42) y likes (0) indica un modelo practicamente sin validacion por la comunidad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware modesto sin cuantizacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
