# Xylolabs/gemma-4-E4B-it-MLX-8bit

## Resumen

gemma-4-E4B-it MLX 8-bit es una cuantizacion en 8 bits del modelo multimodal google/gemma-4-E4B-it, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo base es la variante "E4B" de la familia Gemma 4 de Google, orientada a tareas de imagen-texto-a-texto (image-text-to-text) y conversacion, con un total de 7.463.013.376 parametros segun los pesos safetensors del repositorio.

El problema que resuelve esta version es el de ejecutar un modelo multimodal de ~7.500 millones de parametros en hardware Apple Silicon con una perdida de calidad minima frente al original en bfloat16. La cuantizacion es de tipo afino de 8 bits con grupo de 64 y escalas y normas en bfloat16, lo que reduce el peso del repositorio a 8,0 GB (7,93 GB de pesos) frente a los aproximadamente 15 GB que ocuparia el modelo en BF16.

Es relevante ahora porque MLX es la via nativa de Apple para inferencia eficiente en Mac, y esta publicacion ofrece pesos listos para `mlx-lm` con metricas de divergencia KL y acuerdo top-1 documentadas frente al modelo base, algo poco habitual en cuantizaciones comunitarias. La licencia declarada es Apache 2.0, la misma que el modelo base segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; transformer multimodal imagen-texto) |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64, escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por el pipeline declarado (image-text-to-text) y la nomenclatura de la familia Gemma, se trata de un modelo transformer multimodal capaz de procesar imagenes y texto y generar texto. El dato de parametros totales (7.463.013.376) corresponde a los pesos del repositorio cuantizado, no a una especificacion publicada por el autor original.

Respecto al proceso de cuantizacion, la model card indica cuantizacion afina de 8 bits con grupo de 64 y escalas y normas en bfloat16, calibrada contra la revision `google/gemma-4-E4B-it@4ecc2ba6`. Se documentan metricas de divergencia KL y acuerdo top-1 frente al modelo en BF16 en tres conjuntos: WikiText-2, Chat y Held-out. No se aporta informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (`mlx_lm.chat`).
- Procesamiento de imagen y texto de entrada con salida de texto (pipeline image-text-to-text).
- Generacion de texto general a partir de prompts (`mlx_lm.generate`).
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Modo thinking, vision o audio: vision confirmada por el pipeline; modo thinking y audio no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` sobre MLX, lo que permite desplegar un multimodal de ~7.500 millones de parametros en un portatil o Mac Studio sin GPU dedicada, con pesos de 7,93 GB.
- Asistentes conversacionales con entrada de imagen: al ser un modelo image-text-to-text, puede recibir una captura o fotografia junto a una pregunta y devolver una respuesta textual, util para prototipos de asistencia visual.
- Prototipado rapido de aplicaciones de vision-lenguaje: la integracion con `mlx_lm.chat` permite iterar sobre prompts multimodales desde linea de comandos antes de integrar en una aplicacion mayor.
- Evaluacion de cuantizaciones en produccion: las metricas de KL y top-1 publicadas permiten comparar la perdida de calidad del 8-bit frente al 4-bit y decidir el compromiso tamano/calidad para un despliegue concreto.
- Entornos con requisitos de privacidad: al ejecutarse en local sobre hardware Apple, los datos de imagen y texto no salen del dispositivo, adecuado para prototipos con datos sensibles.
- Docencia e investigacion en eficiencia de modelos: sirve como caso de estudio de cuantizacion post-entrenamiento con calibracion y evaluacion de divergencia KL frente al modelo original.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente al modelo en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 7,93 GB | 0,006640 | 96,75% | 0,002836 | 98,28% | 0,004860 | 97,49% |
| MLX 4-bit | 5,28 GB | 0,037543 | 92,06% | 0,021029 | 94,96% | 0,031886 | 93,65% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 7,93 GB de pesos en 8 bits; con overhead de MLX y cache KV, prever del orden de 10-12 GB de memoria unificada (estimacion, no publicada por el autor).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (serie M con 16 GB o mas); no aplica a GPU NVIDIA o AMD, ya que MLX es exclusivo de Apple.
- Cabe en consumer hardware: si, en Mac con Apple Silicon y al menos 16 GB de memoria unificada; en configuraciones de 8 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`). vLLM, llama.cpp, Ollama y TGI no son compatibles con estos pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-MLX-8bit | 7.463.013.376 | no disponible | safetensors MLX 8-bit | apache-2.0 | Hugging Face, 45 descargas |
| Xylolabs/gemma-4-E4B-it-MLX-4bit | no disponible | no disponible | safetensors MLX 4-bit | apache-2.0 | Hugging Face |
| google/gemma-4-E4B-it (BF16) | no disponible | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos comparables. Frente al 4-bit, el 8-bit ocupa 7,93 GB frente a 5,28 GB y reduce la divergencia KL en WikiText-2 de 0,037543 a 0,006640, con un acuerdo top-1 de 96,75% frente a 92,06%.

## Limitaciones y advertencias

- Exclusividad de plataforma: los pesos estan en formato MLX y solo se ejecutan en hardware Apple con `mlx-lm`; no son utilizables en CUDA, ROCm ni en despliegues convencionales.
- Perdida de calidad por cuantizacion: aunque baja, existe divergencia frente al BF16 (KL de 0,006640 en WikiText-2 y acuerdo top-1 del 96,75%), por lo que no es identico al modelo original.
- Sesgos conocidos: no documentados en la informacion disponible; heredables del modelo base google/gemma-4-E4B-it.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas: el campo de idiomas no esta poblado, por lo que no hay garantia documentada de cobertura multilingue.
- Contexto: la longitud de contexto no esta documentada en esta ficha.
- Licencia: se declara apache-2.0, con los cambios listados en `NOTICE`; conviene verificar los terminos del modelo base google/gemma-4-E4B-it antes de uso comercial.
- Madurez: repositorio con 45 descargas y 0 likes, publicado el 2026-12-01; trazabilidad y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Metricas completas: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit/blob/main/accuracy-by-size.csv
