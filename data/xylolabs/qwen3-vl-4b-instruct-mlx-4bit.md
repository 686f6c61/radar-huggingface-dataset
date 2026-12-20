# Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo original, desarrollado por Alibaba Qwen, es un modelo de vision-lenguaje de aproximadamente 4.000 millones de parametros que procesa imagenes y texto para generar respuestas conversacionales. Esta version cuantizada reduce el peso del repositorio a 2,3 GB, lo que permite desplegar el modelo en equipos Mac con memoria unificada de 16 GB o superior.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y local para tareas de image-text-to-text en hardware de consumo Apple, sin necesidad de GPUs dedicadas. La cuantizacion se realizo con calibracion Hessian OBS en 4 bits (por debajo de 4,5 bits por peso) y se evaluo frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2, conversacion y prosa reservada. El resultado es un compromiso entre huella de memoria y fidelidad numerica: la divergencia KL media se situa en torno a 0,056 y el acuerdo top-1 entre el 88 % y el 90 %.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y se integra con la libreria mlx-lm de Apple. La model card incluye una tabla comparativa con las variantes de 3, 6 y 8 bits del mismo autor, lo que permite elegir el nivel de cuantizacion segun las restricciones de memoria del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL, multimodal vision-lenguaje) |
| Parametros totales | aproximadamente 4.000 millones (segun el nombre del modelo base; no verificado en la informacion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (Hessian OBS, por debajo de 4,5 bpw); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3-VL-4B-Instruct en la informacion proporcionada. Por el nombre y la etiqueta de pipeline (image-text-to-text), se trata de un modelo multimodal de vision-lenguaje de la familia Qwen3-VL, con aproximadamente 4.000 millones de parametros segun la denominacion del modelo base. No se confirma si emplea atencion lineal, decodificacion especulativa ni otras innovaciones tecnicas concretas.

En cuanto a la cuantizacion, la model card indica que esta version MLX 4-bit se genero con calibracion Hessian OBS en 4 bits y se evaluo frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en tres conjuntos: WikiText-2, conversacion y prosa reservada. El autor publica ademas variantes de 3, 6 y 8 bits con las mismas metricas, lo que permite comparar el impacto de la precision en la fidelidad de la salida.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento multimodal: el modelo base Qwen3-VL esta disenado para tareas de vision-lenguaje, aunque la model card no detalla capacidades especificas.
- Conversacion multi-turno, segun la etiqueta conversational del repositorio.
- Ventana de contexto de 32K tokens, segun la tabla de hardware de la model card.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; el repositorio no lista idiomas.
- Modo thinking, vision o audio especificos: no disponible en la informacion.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y una pregunta en texto para generar descripciones o responder preguntas sobre el contenido visual, ejecutandose integramente en un Mac con 16 GB de memoria unificada gracias a su huella de 2,3 GB.
- Asistente conversacional multimodal en portatil: con 32K tokens de contexto, el modelo puede mantener conversaciones multi-turno que incluyan referencias a imagenes previas, adecuado para prototipos y demos en Apple Silicon.
- Clasificacion y extraccion de informacion de documentos escaneados: el pipeline image-text-to-text permite formular preguntas sobre capturas o fotos de documentos y obtener respuestas en texto, sin enviar datos a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite a investigadores medir el impacto de la cuantizacion en tareas reales antes de elegir una variante.
- Prototipado de aplicaciones de accesibilidad: el modelo puede convertir imagenes en descripciones textuales para lectura en voz alta, ejecutandose en local en un MacBook Air o Mac mini de 16 GB.
- Integracion en pipelines de mlx-lm: al usar la libreria mlx-lm, puede invocarse mediante `mlx_lm.generate` para tareas por lotes de generacion imagen-texto en entornos de desarrollo Apple.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1), no benchmarks de tareas estandar como MMLU o HumanEval.

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,318 | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | - |
| Xylolabs MLX 8-bit | 4,274 | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | - |
| Xylolabs MLX 6-bit | 3,437 | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | - |
| Xylolabs MLX 3-bit | 2,061 | 0,102170 | 87,72 % | 0,095687 | 88,61 % | 0,080917 | 86,22 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB o superior en Apple Silicon. La model card indica que la variante 4-bit cabe con 32K de contexto en MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra desde 16 GB hasta 256 GB.
- GPU recomendadas: hardware Apple Silicon (M-series). No se mencionan GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de consumo con 16 GB o mas de memoria unificada.
- Opciones de despliegue: libreria mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit --prompt "Hello"`), y el run guide de Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | ~4B | 32K | MLX safetensors | Apache 2.0 | 2,318 GB | Cuantizacion 4-bit, KL 0,056 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | ~4B | 32K | MLX safetensors | Apache 2.0 | 3,437 GB | Cuantizacion 6-bit, KL 0,0039 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | ~4B | 32K | MLX safetensors | Apache 2.0 | 4,274 GB | Cuantizacion 8-bit, KL 0,0023 |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit | ~4B | 32K | MLX safetensors | Apache 2.0 | 2,061 GB | Cuantizacion 3-bit, KL 0,102 |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible | safetensors | Apache 2.0 | no disponible | Modelo base BF16 de referencia |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia KL media de aproximadamente 0,056 y un acuerdo top-1 de aproximadamente el 88 % frente a BF16, lo que implica degradacion numerica apreciable en comparacion con las variantes de 6 y 8 bits (KL inferior a 0,004 y top-1 superior al 97 %).
- El modelo esta pensado para configuraciones con memoria limitada; si hay memoria suficiente, las variantes de 6 u 8 bits ofrecen mayor fidelidad.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3-VL-4B-Instruct antes de desplegarlo en produccion.
- El formato MLX esta orientado a Apple Silicon; no es directamente compatible con ecosistemas CUDA, vLLM o llama.cpp sin conversion adicional.
- El repositorio tiene 206 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- No se han publicado benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en aplicaciones reales no esta verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
