# nhkt-vila2b/nhkt-qwen2vl2b-lora-v1

## Resumen

nhkt-qwen2vl2b-lora-v1 es un ajuste fino (fine-tuning) del modelo multimodal Qwen2-VL-2B-Instruct, desarrollado por el usuario nhkt-vila2b (vinhaq06 en la model card). Se trata de un adaptador LoRA entrenado sobre la version cuantizada en 4 bits del modelo base de Unsloth, lo que permite reproducir el entrenamiento con requisitos de VRAM reducidos y una velocidad aproximadamente el doble de rapida que el entrenamiento convencional gracias a las optimizaciones de Unsloth.

El modelo hereda la arquitectura transformer multimodal de Qwen2-VL-2B, con aproximadamente 2.000 millones de parametros y capacidad para procesar texto e imagenes. El ajuste fino se ha realizado con la libreria TRL y el ecosistema Unsloth, y los pesos resultantes se publican en formato safetensors compatibles con transformers y text-generation-inference.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino personal con cero descargas y sin documentacion adicional sobre el dataset, los hiperparametros o los resultados obtenidos. Resulta util como referencia para quien quiera replicar un pipeline de fine-tuning LoRA sobre Qwen2-VL-2B con Unsloth, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL), ajuste fino LoRA |
| Parametros totales | ~2.000 millones (heredados del modelo base Qwen2-VL-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | el modelo base se distribuye en 4 bits (bnb-4bit); el adaptador se publica en safetensors |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-2B-Instruct, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de comprension de imagenes y texto. Sobre esa base se aplico un ajuste fino con LoRA (Low-Rank Adaptation) usando Unsloth, que segun la model card permite entrenar "2x mas rapido" que un pipeline estandar. El entrenamiento se realizo con TRL y se publica como un repositorio de 0,3 GB, coherente con un adaptador de bajo rango sobre un modelo de 2B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni sobre innovaciones tecnicas adicionales mas alla del uso de Unsloth y la cuantizacion 4-bit del modelo base. La model card es minima y no documenta hiperparametros ni proceso de evaluacion.

## Capacidades

- Generacion de texto y comprension de imagenes, heredadas del modelo base Qwen2-VL-2B-Instruct.
- Razonamiento multimodal basico: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este ajuste).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base Qwen2-VL soporta mas idiomas.
- No se documentan capacidades especiales adicionales (thinking mode, audio, etc.) en la informacion disponible.

## Casos de uso

- Prototipado de asistentes visuales: el modelo puede usarse para experimentar con preguntas y respuestas sobre imagenes en entornos de desarrollo, aprovechando su tamano reducido para iterar rapidamente.
- Fine-tuning reproducible con Unsloth: sirve como ejemplo practico de como ajustar Qwen2-VL-2B con LoRA en 4 bits y TRL, util para equipos que quieran montar su propio pipeline.
- Educacion e investigacion: adecuado para demostraciones academicas de ajuste fino multimodal con recursos limitados de GPU.
- Pruebas de concepto de clasificacion de imagenes con texto: se puede adaptar para tareas de etiquetado o descripcion en dominios concretos, siempre que se valide su calidad.
- Base para experimentos de cuantizacion y despliegue: al publicarse en safetensors, puede convertirse a GGUF y probarse en llama.cpp u Ollama para inferencia local.
- Evaluacion comparativa de adaptadores LoRA: util como referencia para comparar tecnicas de fine-tuning sobre modelos multimodales pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en cuantizacion 4 bits, y en torno a 8-10 GB en fp16 para el modelo base de 2B.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag incluido), vLLM; conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nhkt-qwen2vl2b-lora-v1 | ~2B (LoRA) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct | ~2B | no disponible en esta ficha | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2-VL-7B-Instruct | ~7B | no disponible en esta ficha | apache-2.0 | Hugging Face |
| SmolVLM-2B | ~2B | no disponible en esta ficha | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental sin documentacion sobre dataset, hiperparametros ni evaluacion; no recomendado para produccion sin validacion previa.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 2B, especialmente en tareas de razonamiento complejo o lectura precisa de imagenes.
- Idiomas soportados declarados: solo ingles; el rendimiento en castellano no esta verificado.
- Sesgos desconocidos: al no documentarse el dataset de ajuste fino, no se pueden evaluar sesgos especificos introducidos por el entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia de uso o validacion por parte de la comunidad.
- El adaptador se publica sobre un modelo base cuantizado en 4 bits, lo que puede limitar la precision respecto a un ajuste sobre pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/nhkt-vila2b/nhkt-qwen2vl2b-lora-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
