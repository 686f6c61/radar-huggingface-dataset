# onocloud/onoai-onyx-2.6-pro

## Resumen

OnoAI Onyx 2.6 Pro es un ajuste fino (finetune) del modelo multimodal Qwen2.5-VL-7B-Instruct, publicado por el usuario onocloud bajo licencia Apache 2.0. Se trata de un modelo de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida. El modelo parte de la version cuantizada en 4 bits publicada por Unsloth (unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit) y fue entrenado con la libreria Unsloth y TRL de Hugging Face, lo que el autor describe como un entrenamiento "2x mas rapido".

La relevancia de esta ficha es limitada: el repositorio no incluye informacion sobre el dataset de entrenamiento, el proceso de ajuste, los hiperparametros ni resultados de evaluacion. La model card es practicamente la plantilla por defecto que genera Unsloth al subir un modelo ajustado, sin documentacion tecnica adicional. El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos podrian no estar subidos o que la informacion esta incompleta en el momento de la consulta.

Por todo ello, esta ficha recoge los datos disponibles y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado. Se recomienda precaucion antes de usar este modelo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen2_5_vl), vision-language model |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-7B soporta hasta 128K tokens, pero el autor no lo confirma para este finetune) |
| Tipos de cuantizacion | El modelo base de partida esta en 4 bits (bnb-4bit); el autor no especifica el formato de cuantizacion de los pesos finales |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (segun los tags del repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct, un transformer multimodal con un codificador visual y un decodificador de lenguaje, disenado para tareas de image-text-to-text. El ajuste fino se realizo sobre la version cuantizada en 4 bits de Unsloth, lo que implica que el entrenamiento partio de pesos ya comprimidos.

El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni los hiperparametros utilizados. La unica informacion tecnica es que se emplearon Unsloth y TRL, y que el entrenamiento fue "2x mas rapido" gracias a Unsloth. No se describen innovaciones tecnicas adicionales ni cambios en la arquitectura respecto al modelo base.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen + texto).
- Comprension de imagenes y respuesta en lenguaje natural (image-text-to-text).
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct, aunque el autor no las detalla ni confirma que se conserven tras el finetune.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en).
- Capacidades especiales (thinking mode, vision, audio): vision confirmada por el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Descripcion de imagenes: el modelo puede recibir una imagen y generar una descripcion textual, aprovechando su pipeline image-text-to-text.
- Extraccion de informacion de documentos escaneados: al ser un modelo vision-lenguaje, podria procesar capturas o fotos de documentos y devolver texto estructurado, aunque el autor no documenta fine-tuning especifico para OCR.
- Asistencia en tareas de vision por computador asistida: preguntas y respuestas sobre el contenido de una imagen en un contexto conversacional.
- Prototipado rapido de aplicaciones multimodales: al estar disponible en formato transformers y safetensors, puede integrarse en pipelines de Hugging Face con TGI.
- Experimentacion e investigacion: util como punto de partida para comparar finetunes sobre Qwen2.5-VL-7B.
- Despliegue en entornos con recursos limitados: al derivar de una version en 4 bits, podria ejecutarse en GPUs de gama consumer, aunque el autor no confirma los requisitos.

Nota: dado que el autor no documenta el dataset de entrenamiento ni las capacidades resultantes, estos casos son hipoteticos y deben validarse empiricamente antes de usarse en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 7B en 4 bits suele requerir en torno a 5-6 GB de VRAM para los pesos, mas overhead de contexto y del codificador visual; en FP16 serian aproximadamente 14-16 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar compatibilidad con GPUs consumer de 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070) en cuantizacion 4 bits, y con A100/H100 para despliegues en FP16, pero el autor no lo confirma.
- Cabe en consumer GPU: probablemente si en cuantizacion 4 bits, segun el tamano del modelo base; no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| onocloud/onoai-onyx-2.6-pro | 7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | hasta 128K (segun documentacion del modelo base) | Apache 2.0 | Hugging Face |
| unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit | 7B (4 bits) | hasta 128K (heredado) | Apache 2.0 | Hugging Face |

El rendimiento comparado no esta disponible porque el autor no publica benchmarks. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el finetune.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no cuantificado por el autor.
- Idiomas declarados: solo ingles (en), lo que limita su uso en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-VL conviene revisar las condiciones del modelo base.
- El repositorio aparece con tamano 0.0 GB, lo que sugiere que los pesos podrian no estar disponibles o que la informacion esta incompleta; verificar antes de descargar.
- El finetune parte de una version cuantizada en 4 bits, lo que puede degradar la calidad respecto al modelo base en FP16.
- Sin resultados de benchmarks ni validacion independiente; no recomendable para produccion sin evaluacion previa.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onocloud/onoai-onyx-2.6-pro
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
