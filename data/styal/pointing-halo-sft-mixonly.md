# styal/pointing-halo-sft-mixonly

## Resumen

`styal/pointing-halo-sft-mixonly` es un modelo de lenguaje obtenido mediante ajuste fino supervisado (SFT) del modelo base `mistralai/Ministral-3-3B-Reasoning-2512`, desarrollado por el usuario styal. Se trata de un experimento de personalizacion orientado a la tarea de "pointing" (senalizacion o referencia a elementos concretos dentro de una entrada), segun sugiere el nombre del repositorio, aunque la model card no documenta explicitamente la naturaleza del dataset de entrenamiento ni el objetivo exacto de la tarea.

El modelo hereda la arquitectura y el tamano del Ministral-3B de razonamiento de Mistral AI, es decir, un transformer decoder-only de aproximadamente 3.000 millones de parametros, con capacidades de razonamiento multi-paso. El ajuste se ha realizado con la libreria TRL (version 1.14.2) sobre Transformers 5.24.1 y PyTorch 2.11.0+cu130, lo que indica un entrenamiento reciente dentro del ecosistema Hugging Face.

Su relevancia es limitada por el momento: cuenta con cero descargas y cero likes, el repositorio esta practicamente vacio (0,0 GB) y la model card es una plantilla autogenerada sin informacion sobre datos, hiperparametros ni evaluacion. Se trata, por tanto, de un artefacto de investigacion temprana o de un experimento personal, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Ministral-3-3B-Reasoning-2512) |
| Parametros totales | Aproximadamente 3.000 millones (segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, cuantizable a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card contiene el campo `licence: license` sin valor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT del Ministral-3-3B-Reasoning-2512 de Mistral AI, un transformer decoder-only de unos 3.000 millones de parametros disenado para tareas de razonamiento. Al derivar de un modelo de razonamiento, se espera que conserve la capacidad de generar cadenas de pensamiento mediante etiquetas think, aunque la model card no lo confirma explicitamente.

El entrenamiento se realizo con TRL 1.14.2 sobre el stack Transformers 5.24.1 / PyTorch 2.11.0+cu130 / Datasets 5.0.1 / Tokenizers 0.23.1, y el tag `hf_jobs` sugiere que se ejecuto en la infraestructura de trabajos gestionados de Hugging Face. El sufijo `mixonly` del nombre indica que probablemente se entreno solo con una mezcla de datos concreta, pero no se detalla la composicion del dataset, el numero de tokens, ni si hubo etapas de RLHF o DPO posteriores. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base de razonamiento de Mistral.
- Posible soporte de modo de razonamiento con etiquetas think (no confirmado en la model card).
- Generacion de codigo y matematicas, asumiendo las capacidades del Ministral-3B base.
- Tarea especifica de "pointing" o senalizacion, segun el nombre del repositorio (no documentada).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentacion academica con SFT: el modelo sirve como punto de partida para reproducir o comparar recetas de ajuste fino sobre Ministral-3B usando TRL.
- Investigacion en tareas de pointing: si el ajuste se orienta a senalizar elementos en texto estructurado (por ejemplo, referencias a campos de un documento), puede usarse como base para prototipos de extraccion.
- Generacion de texto asistida en local: con 3.000 millones de parametros cabe en GPUs de consumo, por lo que es viable para prototipos de generacion de texto sin conexion.
- Razonamiento de proposito general en entornos con recursos limitados: al derivar de un modelo de razonamiento de 3B, puede emplearse para tareas de logica sencilla o explicaciones paso a paso.
- Base para nuevos ajustes: dado su tamano reducido, es adecuado como punto de partida para fine-tuning adicional en dominios especificos.
- Evaluacion comparativa de tecnicas de SFT: util para investigadores que quieran medir el efecto de mezclas de datos concretas frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6-7 GB para los pesos, mas overhead de activaciones (8-10 GB en total).
- VRAM estimada en cuantizacion de 8 bits: en torno a 3-4 GB.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2-3 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer.
- Cabe en GPUs de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, etc.) usando cuantizacion.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| styal/pointing-halo-sft-mixonly | ~3B | No disponible | No disponible | Hugging Face |
| mistralai/Ministral-3-3B-Reasoning-2512 | ~3B | No disponible | No disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3B | 128K | Llama 3.2 Community License | Hugging Face |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct se ofrece como referencia de categoria (modelos de ~3B), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada: no documenta datos de entrenamiento, hiperparametros, evaluacion ni proposito.
- Licencia no especificada: no es posible determinar si se permite uso comercial; debe consultarse al autor antes de cualquier despliegue en produccion.
- Repositorio practicamente vacio (0,0 GB): es posible que los pesos no esten subidos o que la subida este incompleta.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: heredados del modelo base, no evaluados en esta variante.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue.
- Longitud de contexto no documentada: no apto para tareas que requieran ventanas largas sin verificacion previa.
- El ajuste SFT puede haber degradado capacidades del modelo base si el dataset era muy estrecho (sufijo `mixonly`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/styal/pointing-halo-sft-mixonly
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Repositorio TRL: https://github.com/huggingface/trl
