# Xylolabs/Muse-Glimmer-30B-MLX-4bit

## Resumen

Muse-Glimmer-30B-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo multimodal meta-models/Muse-Glimmer-30B, publicada por Xylolabs. El modelo original es un image-text-to-text de 30.000 millones de parametros (segun la nomenclatura del identificador; el recuento de parametros aparece sin verificar en la ficha de Hugging Face), y esta version lo adapta para ejecutarse en Apple Silicon mediante la libreria mlx-lm, con un peso total de 16,1 GB en el repositorio.

La cuantizacion emplea una mezcla de precisiones 4-bit, 6-bit y 8-bit con calibracion OBS (Optimal Brain Surgeon) basada en el Hessiano, escalas y sesgos en BF16 y un tamano de grupo de 64. Segun la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,019384 con un 94,56 % de acuerdo top-1, lo que la situa como una opcion practica para desplegar un modelo de 30B con capacidades de vision en equipos Apple con 24 GB o mas de memoria unificada.

Su relevancia actual radica en que permite ejecutar localmente un modelo multimodal de gran tamano en hardware de consumo de Apple, algo que en BF16 requeriria del orden de 60 GB de memoria. La licencia Apache 2.0 facilita el uso comercial y la redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K segun la tabla de hardware de la model card (8K en configuracion de 24 GB) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos con calibracion OBS (Hessian), affine con grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Muse-Glimmer-30B (tipo de transformer, atencion, componentes multimodales, etc.), ni sobre los datos de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el modelo emplea mezcla de expertos.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion: Xylolabs aplica una calibracion OBS (Optimal Brain Surgeon) basada en el Hessiano para asignar precisiones mixtas de 4, 6 y 8 bits, manteniendo normas, escalas y sesgos en BF16. La evaluacion de fidelidad se realiza comparando la distribucion de salida frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2 y en prosa reservada. El repositorio se publica junto a una variante de 8 bits (Xylolabs/Muse-Glimmer-30B-MLX-8bit) de 29,6 GB para quienes necesiten mayor fidelidad.

## Capacidades

- Generacion de texto conversacional en formato multimodal image-text-to-text (entrada de imagen y texto, salida de texto).
- Comprension de imagenes combinada con instrucciones en lenguaje natural.
- Razonamiento y generacion de texto de proposito general, segun la categoria del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Asistente local de vision en Mac: el modelo puede recibir una imagen y una pregunta en lenguaje natural y responder en local, sin enviar datos a la nube, gracias a su pipeline image-text-to-text y a que cabe en un MacBook Pro de 36 GB o mas.
- Analisis de documentos y capturas en escritorio: integrado en una aplicacion macOS mediante mlx-lm, permite extraer informacion de capturas de pantalla, facturas o graficos con un contexto de hasta 32K tokens.
- Prototipado de agentes multimodales en Apple Silicon: con 16,1 GB de peso, se puede cargar junto a otros componentes en equipos de 48-64 GB para experimentar con pipelines de vision y lenguaje sin GPU dedicada.
- Atencion al cliente con soporte de imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta fotos de productos o errores, aprovechando la ventana de contexto de hasta 32K tokens en configuraciones de 36 GB o superiores.
- Investigacion academica con recursos limitados: permite reproducir experimentos de evaluacion multimodal en hardware de consumo Apple, con una fidelidad medida del 94,56 % top-1 frente a BF16.
- Generacion de descripciones y etiquetado de imagenes por lotes: se puede invocar desde scripts con `mlx_lm.generate` para procesar lotes de imagenes y generar texto asociado en un flujo local.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de la cuantizacion 4-bit frente a la variante de 8 bits en tareas concretas antes de decidir el despliegue.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 16,07 GB | 0,019384 | 94,56 % | 0,019767 | 94,45 % |
| Xylolabs MLX 8-bit | 29,6 GB | 0,001146832482268759 | 98,63235294117646 % | 0,0011553904334736262 | 98,6764705882353 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,1 GB de pesos en 4 bits; la model card recomienda al menos 24 GB de memoria unificada para un contexto de 8K y 32 GB o mas para 32K.
- Hardware Apple Silicon soportado segun la model card:
  - MacBook Pro / Mac mini con 24 GB: cabe con contexto de 8K.
  - MacBook Pro con 36 GB: cabe con contexto de 32K.
  - MacBook Pro / Mac mini con 48 GB: cabe con contexto de 32K.
  - MacBook Pro / Mac Studio con 64 GB: cabe con contexto de 32K.
  - Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: cabe con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. No hay datos de despliegue en CUDA.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate --model Xylolabs/Muse-Glimmer-30B-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 30B (sin verificar) | hasta 32K | 16,07 GB | apache-2.0 | Cuantizacion 4-bit OBS para MLX; KL 0,019384 en WikiText-2 |
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 30B (sin verificar) | no disponible | 29,6 GB | apache-2.0 | Misma base en 8 bits; KL 0,001147, top-1 98,63 % |
| meta-models/Muse-Glimmer-30B | 30B (sin verificar) | no disponible | no disponible | no disponible | Modelo base en BF16; referencia de fidelidad |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida medible de fidelidad: 94,56 % de acuerdo top-1 y KL de 0,019384 frente a BF16 en WikiText-2, con un deterioro adicional en prosa reservada (94,45 % top-1). Para tareas sensibles a la precision conviene evaluar la variante de 8 bits.
- El recuento de parametros de 30B procede del identificador del modelo y aparece sin verificar en la ficha de Hugging Face; no debe usarse para inferir el tamano exacto de pesos o VRAM.
- La model card no detalla sesgos conocidos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla de la tabla de hardware.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA o en servidores x86 convencionales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia y las condiciones del modelo base meta-models/Muse-Glimmer-30B, cuyo detalle no esta disponible en la informacion proporcionada.
- No hay datos publicados de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar su calidad con otros modelos de 30B sin evaluaciones propias.
- El contexto maximo practico depende de la memoria unificada disponible: en equipos de 24 GB se reduce a 8K tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/muse-glimmer-30b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit/blob/main/BENCHMARKS.md
