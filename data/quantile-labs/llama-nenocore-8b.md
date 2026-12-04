# quantile-labs/Llama-NenoCore-8B

## Resumen

Llama-NenoCore-8B es un modelo de generacion de texto de 8.071.221.248 parametros (~8B) desarrollado por quantile-labs, derivado de Lugha-Models/Lugha-Llama-8B-wura, que a su vez parte de meta-llama/Llama-3.1-8B-Instruct. Su proposito central es reforzar las capacidades en swahili (kiswahili) mediante una expansion del vocabulario del tokenizer, manteniendo el rendimiento en ingles. Es un modelo relevante para el ecosistema de lenguas africanas, un ambito historicamente infrarrepresentado en los LLM de gran escala.

El modelo se distribuye en formatos safetensors y GGUF, lo que facilita tanto la inferencia con transformers y text-generation-inference como el despliegue local con llama.cpp. La licencia es llama3.1 y el acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Con una ventana de contexto heredada de la familia Llama 3.1, el modelo se orienta a generacion conversacional, traduccion y tareas de texto en swahili e ingles. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.071.221.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1) |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | sw (swahili/kiswahili), en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso, heredado de la familia Llama 3.1 (8B). El modelo parte de Lugha-Models/Lugha-Llama-8B-wura, un ajuste fino de meta-llama/Llama-3.1-8B-Instruct orientado a lenguas africanas, y anade una expansion del vocabulario del tokenizer especifica para swahili. Esta expansion busca mejorar la eficiencia de tokenizacion del swahili, reduciendo la fragmentacion de palabras y, con ello, el coste computacional y la perdida de informacion en ese idioma.

Los datasets referenciados en la model card son google/smol, openai/gsm8k y databricks/databricks-dolly-15k, lo que sugiere una mezcla de datos conversacionales, de razonamiento matematico y de instrucciones. No se especifica el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La referencia arxiv:2504.06536 apunta a un paper asociado, pero su contenido no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en swahili e ingles.
- Traduccion entre swahili e ingles, apoyada por el vocabulario expandido.
- Razonamiento y matematicas basicas, con openai/gsm8k entre los datasets de referencia.
- Seguimiento de instrucciones, heredado del ajuste de Llama-3.1-8B-Instruct.
- Tokenizacion mejorada para swahili gracias a la expansion de vocabulario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Traduccion swahili-ingles en produccion: el vocabulario expandido reduce la fragmentacion de tokens en swahili, lo que mejora la fidelidad y abarata el coste por token en pipelines de traduccion automatica.
- Atencion al cliente en swahili: el modelo puede gestionar conversaciones multi-turno en kiswahili para mercados de Africa Oriental, con la ventana de contexto heredada de Llama 3.1.
- Generacion de contenido localizado: redaccion de textos divulgativos, comunicados y material educativo en swahili a partir de fuentes en ingles.
- Procesamiento de documentos bilingues: resumen y extraccion de informacion de documentos que mezclan swahili e ingles, frecuentes en administraciones y ONG de la region.
- Asistentes conversacionales para investigacion linguistica: generacion de pares de frases y ejemplos controlados para corpus y estudios de lenguas africanas.
- Despliegue local con llama.cpp u Ollama: los pesos GGUF permiten ejecutar el modelo en hardware modesto para prototipos y demos sin GPU dedicada.
- Fine-tuning posterior sobre dominios especificos en swahili: al ser un modelo de 8B con licencia llama3.1, sirve como base para ajustes verticales (legal, sanitario, agricultura).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache; en la practica se recomienda 24 GB o mas.
- Cuantizacion GGUF: las variantes Q4_K_M rondarian los 5-6 GB y las Q8_0 unos 9-10 GB, lo que permite ejecucion en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y batching; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizaciones GGUF.
- GPU de consumo: si cabe en RTX 4090, RTX 3090 y, con cuantizacion agresiva, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp y ecosistema GGUF (Ollama, LM Studio); vLLM no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Llama-NenoCore-8B | 8,07B | no disponible | sw, en | llama3.1 | gated |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K (familia Llama 3.1) | multilingue | llama3.1 | gated |
| Lugha-Models/Lugha-Llama-8B-wura | ~8B | no disponible | lenguas africanas, en | no disponible | no disponible |

Llama-NenoCore-8B se diferencia de Llama-3.1-8B-Instruct por el vocabulario expandido para swahili y por el ajuste sobre lenguas africanas heredado de Lugha-Llama-8B-wura. Frente a su modelo base, anade la expansion de tokenizer y los datasets de instruccion y matematicas referenciados. No hay datos de rendimiento publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia comunitaria de Llama 3.1, que incluyen restricciones y obligaciones de atribucion.
- Riesgo de alucinacion: como cualquier LLM de 8B, puede generar contenido facticamente incorrecto, especialmente fuera de dominios bien representados.
- Cobertura limitada a swahili e ingles: el rendimiento en otros idiomas no esta garantizado y puede degradarse.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; los datos de entrenamiento pueden introducir sesgos culturales y linguisticos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad que permita validar el modelo frente a alternativas antes de desplegarlo.
- Contexto: la longitud exacta de ventana no se confirma en la informacion proporcionada; conviene verificarla antes de disenar aplicaciones con contexto largo.
- Produccion: al tratarse de un modelo con 0 descargas y 0 likes en el momento de la ficha, carece de validacion comunitaria; se recomienda evaluacion propia antes de uso critico.

## Enlaces

- Hugging Face: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Modelo base (Lugha): https://huggingface.co/Lugha-Models/Lugha-Llama-8B-wura
- Modelo base (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de referencia: https://arxiv.org/abs/2504.06536
- Dataset google/smol: https://huggingface.co/datasets/google/smol
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
