# nishitaKatepallewar/sob4-v10p

## Resumen

sob4-v10p es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario nishitaKatepallewar en Hugging Face. El modelo parte de la arquitectura qwen3_5 y conserva la tarea de pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Cuenta con 4.659.865.088 parametros totales segun los pesos en safetensors, y el repositorio ocupa 9,3 GB.

El ajuste se ha realizado con Unsloth y la libreria TRL de Hugging Face, segun indica el autor, lo que acelera el entrenamiento aproximadamente el doble. La model card es muy escueta: no documenta el conjunto de datos de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La licencia declarada es Apache 2.0 y el unico idioma indicado es el ingles.

Su relevancia es limitada en el ecosistema actual: se trata de un modelo derivado de un base de 4B con cero descargas y cero likes en el momento de la consulta, y con una documentacion minima. Resulta util como ejemplo de ajuste ligero con Unsloth sobre la familia Qwen3.5, pero no como modelo de referencia para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_5 del base Qwen/Qwen3.5-4B, orientada a tareas multimodales de imagen y texto. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el codificador visual integrado, ya que la model card no los documenta.

En cuanto al entrenamiento, el autor solo indica que el ajuste fino se realizo con Unsloth y TRL, sin especificar el dataset, el volumen de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO. La model card menciona un comportamiento de inferencia peculiar: el modelo escribe una seccion breve etiquetada como "Working:" y a continuacion el objeto JSON, y recomienda ejecutarlo con generacion simple, sin decodificacion restringida por esquema JSON, y parsear la salida con la funcion `extract_json` de SOB (regex `\{.*\}`) para descartar esa seccion previa. Este detalle sugiere que el ajuste esta orientado a producir salidas estructuradas en JSON.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Generacion de salidas estructuradas en JSON, precedidas de una seccion breve de razonamiento etiquetada como "Working:".
- Razonamiento de multiples pasos limitado al formato de salida descrito; no se documentan modos de pensamiento extendido.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Capacidades de audio: no disponible.

## Casos de uso

- Extraccion de datos estructurados a partir de documentos con imagenes: el modelo puede recibir una captura o un formulario escaneado junto con una instruccion y devolver un objeto JSON, gracias a su ajuste orientado a ese formato de salida y al parseo con `extract_json`.
- Prototipado rapido de asistentes conversacionales en ingles: al ser un modelo de 4,66B, se puede desplegar en una unica GPU consumer para pruebas de concepto de chatbots con entrada de imagen.
- Experimentacion academica con Unsloth: sirve como referencia para reproducir un pipeline de ajuste fino de Qwen3.5-4B con TRL y comparar hiperparametros.
- Clasificacion y etiquetado de imagenes con justificacion textual: la seccion "Working:" previa al JSON permite revisar el razonamiento del modelo antes de consumir la salida estructurada.
- Generacion de descripciones de imagenes en ingles para catalogos o accesibilidad, siempre que se valide la calidad con un conjunto de prueba propio.
- Base para nuevos ajustes especificos: al estar bajo Apache 2.0, se puede partir de estos pesos para tareas de dominio con datos propios, aunque conviene comparar con el base original antes de adoptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9,3 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 12 y 16 GB.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos, viable en GPUs de 8-12 GB.
- Cuantizacion a 4 bits: alrededor de 3 GB de pesos, viable en GPUs consumer de 6-8 GB, aunque no se distribuyen pesos GGUF oficiales en el repositorio.
- GPUs recomendadas: A100 o H100 para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPUs consumer: si, en modelos con 8 GB o mas de VRAM aplicando cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta del repo), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sob4-v10p (este modelo) | 4,66B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | aproximadamente 4B | no disponible | Apache 2.0 | Hugging Face, oficial |
| Qwen2.5-VL-3B | aproximadamente 3B | no disponible | Apache 2.0 | Hugging Face, ampliamente usado |

La comparacion con alternativas se limita a datos estructurales, ya que no hay benchmarks publicados de este ajuste. Frente al base Qwen/Qwen3.5-4B, la diferencia principal es el ajuste para salida JSON con seccion "Working:", sin evidencia publica de mejora en tareas generales. Frente a otros modelos multimodales pequenos de la familia Qwen, la falta de documentacion y de adopcion por la comunidad hace recomendable evaluar el base oficial antes de optar por este derivado.

## Limitaciones y advertencias

- Documentacion minima: no se detalla el dataset de entrenamiento, los hiperparametros ni el proceso de evaluacion, lo que impide reproducir el ajuste.
- Riesgo de alucinacion: al ser un modelo de 4,66B ajustado sobre un base general, puede inventar contenido en tareas de extraccion o descripcion de imagenes sin validacion posterior.
- Sesgos: no se documenta ningun analisis de sesgos; al entrenarse solo en ingles, el comportamiento en otros idiomas es incierto.
- Limitacion de idioma: solo se declara soporte de ingles, por lo que el rendimiento en castellano no esta garantizado.
- Formato de salida fragil: la necesidad de parsear con una regex concreta y de evitar la decodificacion restringida por esquema JSON implica un acoplamiento fuerte a un pipeline especifico.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin senales de uso en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas sin conocer la ventana real del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishitaKatepallewar/sob4-v10p
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
