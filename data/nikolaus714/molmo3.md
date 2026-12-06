# nikolaus714/molmo3

## Resumen

Molmo3 es una familia de modelos multimodales de tipo image-text-to-text desarrollada por el Allen Institute for AI (Ai2). Esta ficha describe la variante publicada por el usuario nikolaus714 en Hugging Face, que consiste en cuantizaciones no oficiales de los modelos base Molmo3-4B y Molmo3-8B, distribuidas en formato Transformers con cuantizacion NF4 de bitsandbytes sobre las capas lineales del decodificador de lenguaje. No se trata de un modelo nuevo ni de un fine-tuning, sino de una conversion de pesos que reduce el uso de memoria manteniendo el computo en BF16.

La relevancia de esta publicacion radica en que facilita el despliegue de un modelo multimodal de 4B y 8B de parametros en GPUs con memoria limitada, como una NVIDIA L4, sin necesidad de recurrir a formatos GGUF ni a runtimes de inferencia alternativos. El repositorio incluye dos variantes (4b-nf4 y 8b-nf4) con informes de validacion y sumas de comprobacion de pesos.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa: la model card remite a las tarjetas de los modelos originales de Ai2 para esos detalles, por lo que en esta ficha se indica "no disponible" en los campos que no aparecen explicitamente en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + codificador de vision), segun la model card; detalles internos no disponibles |
| Parametros totales | Variantes de 4B y 8B (segun los modelos base Molmo3-4B y Molmo3-8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes) en capas lineales de atencion y MLP del decodificador, con computo en BF16; codificador de vision, conector y cabezas de pointing y segmentacion sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints Transformers); no es GGUF |

## Arquitectura y entrenamiento

La model card describe un modelo multimodal con un decodificador de lenguaje que contiene capas lineales de atencion y MLP, un codificador de vision, un conector y cabezas especificas de pointing y segmentacion. Esta variante cuantiza unicamente las capas lineales del decodificador a NF4 con bitsandbytes, manteniendo el computo en BF16; el resto de componentes (vision, conector, cabezas) permanece sin cuantizar. Los checkpoints son de tipo Transformers e incluyen el codigo personalizado de Ai2 necesario para cargarlos, con `trust_remote_code=True`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas de decodificacion en la informacion proporcionada. La model card indica explicitamente que no hay fine-tuning y que se trata de una conversion de pesos de los modelos base de Ai2, por lo que las caracteristicas de entrenamiento deben consultarse en las tarjetas de `allenai/Molmo3-4B` y `allenai/Molmo3-8B`.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text, segun el pipeline declarado (`image-text-to-text`).
- Procesamiento de imagenes junto con prompts de texto mediante `AutoProcessor` y `AutoModelForImageTextToText`.
- Soporte de salidas estructuradas de grounding: la model card remite a las tarjetas de Ai2 para prompts de imagen y decodificacion de salidas de grounding estructuradas, lo que implica capacidades de pointing y segmentacion.
- Capacidades de razonamiento, codigo y matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en GPU de gama media: la variante 4b-nf4 ocupa 4,53 GB de pesos y alcanza un pico de 5,25 GiB de memoria asignada en una NVIDIA L4, lo que permite desplegar un modelo de vision-lenguaje en GPUs con 8-16 GB de VRAM.
- Prototipado de aplicaciones de descripcion de imagenes: el modelo acepta pares imagen-texto y genera respuestas de texto, adecuado para entornos de investigacion y educacion segun las notas de Ai2.
- Tareas de grounding visual: las cabezas de pointing y segmentacion, que no se cuantizan, permiten generar salidas estructuradas de localizacion de objetos descritos en el prompt.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye informes de validacion y sumas de comprobacion, util para medir el impacto de NF4 frente a los pesos originales en BF16.
- Despliegue en pipelines de Transformers existentes: al ser checkpoints Transformers con codigo personalizado incluido, se integran en flujos que ya usan `AutoModelForImageTextToText` sin necesidad de runtimes GGUF.
- Investigacion academica con requisitos de memoria ajustados: la variante 8b-nf4 (7,41 GB de pesos, 8,36 GiB de pico) permite trabajar con el modelo de 8B en una sola GPU L4, algo inviable en BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los casos de prueba (smoke cases) no constituyen un benchmark ni una afirmacion de paridad de calidad con los modelos originales.

| Variante | Pesos | Pico de memoria GPU asignada | GPU de prueba |
|---|---:|---:|---|
| 4b-nf4 | 4,53 GB | 5,25 GiB | NVIDIA L4 |
| 8b-nf4 | 7,41 GB | 8,36 GiB | NVIDIA L4 |

## Requisitos de hardware

- VRAM estimada: 5,25 GiB de pico para la variante 4b-nf4 y 8,36 GiB para la 8b-nf4, medidos en una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (validada por el autor); cualquier GPU CUDA con al menos 6-9 GB de VRAM libre segun la variante.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para la variante 4b-nf4 y con 10-12 GB o mas para la 8b-nf4, siempre que se disponga de soporte CUDA y bitsandbytes.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `AutoProcessor`, `trust_remote_code=True`, `device_map={"": 0}` y `dtype=torch.bfloat16`; requiere Python 3.11 y una build de PyTorch con CUDA. No es compatible con runtimes GGUF ni Vulkan.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota sobre ROCm: la model card senala que la ruta Windows ROCm en Radeon 860M es un objetivo de validacion futuro, no una afirmacion de compatibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nikolaus714/molmo3 (4b-nf4) | 4B | no disponible | NF4 + BF16 | Apache 2.0 | Hugging Face |
| nikolaus714/molmo3 (8b-nf4) | 8B | no disponible | NF4 + BF16 | Apache 2.0 | Hugging Face |
| allenai/Molmo3-4B | 4B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| allenai/Molmo3-8B | 8B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor indica que son cuantizaciones no oficiales y que los casos de prueba no demuestran paridad de calidad con los modelos originales de Ai2.
- Restricciones de licencia: los pesos se distribuyen bajo Apache 2.0, pero Ai2 senala que los modelos estan pensados para investigacion y educacion y que algunos datasets de entrenamiento de terceros tienen restricciones academicas o no comerciales; debe consultarse la tarjeta original antes de un uso comercial.
- Compatibilidad limitada: no son archivos GGUF y no cargan en runtimes GGUF con Vulkan; requieren Transformers con codigo personalizado y `trust_remote_code=True`.
- Dependencia de CUDA: la ruta validada es NVIDIA CUDA; ROCm en Windows no esta validada.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; deben evaluarse sobre los modelos base de Ai2.
- Idiomas soportados: no disponibles, lo que impide garantizar un rendimiento multilingue concreto.
- Longitud de contexto: no disponible, por lo que no puede planificarse su uso en escenarios de contexto largo sin consultar las tarjetas originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/nikolaus714/molmo3
- Modelo base Molmo3-4B: https://huggingface.co/allenai/Molmo3-4B
- Modelo base Molmo3-8B: https://huggingface.co/allenai/Molmo3-8B
- Variante 4b-nf4: https://huggingface.co/nikolaus714/molmo3/tree/main/4b-nf4
- Variante 8b-nf4: https://huggingface.co/nikolaus714/molmo3/tree/main/8b-nf4
