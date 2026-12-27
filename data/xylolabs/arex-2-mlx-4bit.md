# Xylolabs/AREX-2-MLX-4bit

## Resumen

AREX-2-MLX-4bit es una cuantizacion en 4 bits optimizada para Apple Silicon (formato MLX) del modelo multimodal BAAI/AREX-2, publicada por Xylolabs. El modelo base es de la familia Qwen3.5, segun la etiqueta `qwen3_5` del repositorio, y esta orientado a tareas de image-text-to-text, es decir, entrada combinada de imagen y texto con generacion de texto. La cuantizacion busca reducir el peso del modelo a 15,49 GB para que pueda ejecutarse en equipos Mac con memoria unificada desde 24 GB.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en hardware Apple para un modelo multimodal de BAAI, manteniendo una degradacion medible frente a la referencia BF16: la divergencia KL media en WikiText-2 es de 0,023979 y la coincidencia top-1 es del 93,31%. Xylolabs publica tambien una version de 8 bits (28,58 GB) para escenarios donde prima la fidelidad numerica.

La ficha se centra en los datos verificables de la model card y de la informacion del repositorio; los parametros del modelo base, el contexto nativo y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers de la familia qwen3_5 (segun etiqueta del repo); detalles no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K segun la tabla de hardware (8K en equipos de 24 GB); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixto con cuantizacion affine g=64, normas/scales/biases en BF16 (OBS) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); tamano de cuantizacion 4 bits |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a la familia Qwen3.5, tal y como indica la etiqueta `qwen3_5`, y el pipeline es image-text-to-text, lo que confirma la aceptacion conjunta de imagenes y texto como entrada. No se dispone de informacion sobre el numero de capas, atencion, dimensiones, parametros totales o activos, ni sobre si emplea Mixture of Experts o una arquitectura densa.

El proceso de cuantizacion aplicado por Xylolabs es una cuantizacion mixta que combina pesos de 4, 6 y 8 bits con cuantizacion affine y grupo de tamano 64, manteniendo normas, escalas y biases en BF16 y aplicando un procedimiento OBS (segunda orden) para elegir y corregir los pesos. Los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset y el uso de RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline image-text-to-text).
- Procesamiento conjunto de entradas visuales y textuales, orientado a generacion multimodal.
- Conversacion multi-turno: el tag incluye `conversational`.
- Ejecucion local en Apple Silicon mediante la libreria MLX y el runner `mlx-lm`.
- No hay informacion disponible sobre tool calling, uso de agentes, razonamiento multi-paso, capacidades de audio, ni lista oficial de idiomas soportados.

## Casos de uso

- Descripcion de imagenes en local para usuarios de Mac: el modelo recibe una imagen y texto de peticion y genera una descripcion, sin salida a la nube, con una huella de memoria de 15,49 GB y soporte de hasta 32K de contexto en equipos de 36 GB o mas.
- Prototipado de aplicaciones multimodales en Apple Silicon: un equipo con Mac mini de 48 GB puede ejecutar el modelo con MLX a 32K de contexto, permitiendo iterar sobre prompts y flujos de image-text-to-text sin GPU dedicada.
- Asistente de documentacion con imagen: subir capturas de pantalla o diagramas y pedir resumenes o explicaciones tecnicas; la ventana de 32K permite incluir multiples imagenes y texto de contexto en una misma conversacion.
- Analisis de imagenes para investigacion academica: las condiciones de licencia Apache-2.0 permiten reproducir y adaptar el modelo en entornos academicos, y la cuantizacion 4-bit reduce el coste de almacenamiento a una cuarta parte de la version BF16.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar la referencia 4-bit (KL 0,023979 en WikiText-2) frente a la 8-bit (KL 0,001616) para estudiar el impacto de la cuantizacion en tareas descendentes.
- Flujos conversacionales ligeros en un MacBook Pro de 36 GB: admitir conversaciones multimodales y generacion de resumenes con un consumo aproximado del 40-50% de la memoria unificada del equipo.
- Integracion en un pipeline de captura de pantalla y preguntas: un agente local que recibe una captura y una pregunta y devuelve la respuesta textual, sirviendose del pipeline conversacional del modelo.

## Benchmarks y rendimiento

La model card publica resultados de divergencia KL media y coincidencia top-1 contra la referencia BF16 en WikiText-2 y held-out prose:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16) | 15,49 GB | 0,023979 | 93,31% | 0,047571 | 92,84% |
| Xylolabs MLX 8-bit | 28,58 GB | 0,001616 | 98,42% | 0,001663 | 98,80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada en Apple Silicon, segun la tabla del autor:
  - 24 GB: cabe con contexto de 8K.
  - 36 GB, 48 GB, 64 GB, 128 GB y 256 GB: cabe con contexto de 32K.
- Modelos de Mac indicados: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Tamano de pesos: 15,49 GB para la cuantizacion 4-bit OBS.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor); no hay datos disponibles sobre vLLM, llama.cpp, Ollama o TGI para esta cuantizacion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- No cabe en GPU consumer NVIDIA de forma nativa, ya que el formato es MLX, orientado a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/AREX-2-MLX-4bit | 15,49 GB | hasta 32K | 4/6/8-bit mixto OBS | Apache-2.0 | Hugging Face (275 descargas) |
| Xylolabs/AREX-2-MLX-8bit | 28,58 GB | no disponible en la ficha | 8-bit | Apache-2.0 | Hugging Face |
| BAAI/AREX-2 (BF16) | no disponible | no disponible | BF16 | Apache-2.0 (modelo base) | Hugging Face |

No hay datos disponibles para comparar con otros modelos de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion cuantizada: la coincidencia top-1 del 93,31% en WikiText-2 implica que aproximadamente 6,7% de los tokens predichos difieren de la referencia BF16.
- La cuantizacion 4-bit OBS presenta una divergencia KL de 0,047571 en held-out prose, mas del doble que en WikiText-2; conviene validar tareas concretas antes de llevarla a produccion.
- No hay datos sobre sesgos, tasas de alucinacion, idiomas efectivamente soportados ni rendimiento en tareas de vision, por lo que han de evaluarse antes de desplegar.
- El modelo esta disenado para Apple Silicon con MLX; no es portable directamente a CUDA ni a otros formatos sin reconversion.
- Requiere al menos 24 GB de memoria unificada, y con 24 GB el contexto usable se reduce a 8K.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones de campo de uso, pero el modelo base y el codigo asociado deben seguir las mismas condiciones.
- La model card no detalla las condiciones de seguridad, filtros ni politicas de uso aceptable del modelo base BAAI/AREX-2.

## Enlaces

- [Xylolabs/AREX-2-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/AREX-2-MLX-4bit)
- [BAAI/AREX-2 (modelo base)](https://huggingface.co/BAAI/AREX-2)
- [Xylolabs/AREX-2-MLX-8bit](https://huggingface.co/Xylolabs/AREX-2-MLX-8bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/arex-2-mlx-4bit/)
- [ml-explore/mlx-lm en GitHub](https://github.com/ml-explore/mlx-lm)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
