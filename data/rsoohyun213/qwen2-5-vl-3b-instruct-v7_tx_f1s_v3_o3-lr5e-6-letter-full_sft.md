# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v3_o3-lr5e-6-letter-full_SFT

## Resumen

Este modelo es un ajuste fino (SFT) de Qwen2.5-VL-3B-Instruct, el modelo multimodal de vision-lenguaje de 3.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. Lo publica el usuario rsoohyun213 en Hugging Face y se ha entrenado mediante Supervised Fine-Tuning con la libreria TRL, partiendo de los pesos oficiales de Qwen.

El nombre del repositorio y de la model card apunta a un entrenamiento orientado a razonamiento espacial (la ejecucion de Weights & Biases se llama "spatial_reasoning@SFT-full") y a una tarea concreta de procesamiento de letras o texto sobre imagenes ("letter-full"). Es, por tanto, un modelo especializado y experimental, no un lanzamiento generalista.

Su relevancia es limitada: se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados, y con un repositorio de 75,1 GB que sugiere la presencia de multiples checkpoints intermedios. Resulta util unicamente como referencia para quien reproduzca experimentos de SFT multimodal sobre Qwen2.5-VL-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-lenguaje, base Qwen/Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye el campo "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Tamano del repositorio | 75,1 GB |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Metodo de entrenamiento | SFT con TRL 1.3.0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 3.000 millones de parametros, disenado para tareas de imagen-a-texto. No se introduce ninguna modificacion arquitectonica nueva; el ajuste consiste en SFT sobre los pesos del modelo base.

El entrenamiento se realizo con TRL 1.3.0 sobre Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2. El nombre del run en Weights & Biases ("spatial_reasoning@SFT-full") y el sufijo del checkpoint ("v7_tx_F1s_v3_o3-lr5e-6-letter-full_SFT") indican una tasa de aprendizaje de 5e-6 y un dataset orientado a razonamiento espacial y a tareas con letras. No se proporcionan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Razonamiento visual y espacial, segun el nombre del run de entrenamiento.
- Procesamiento de texto y letras presentes en imagenes ("letter-full").
- Conversacion multi-turno en formato chat, segun el ejemplo de la model card con `pipeline("text-generation")`.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Capacidades de tool calling, agentes, modo thinking, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reconocimiento de caracteres y lectura de texto en imagenes: el ajuste "letter-full" sugiere un entrenamiento especifico para transcribir o interpretar letras en escenas visuales, aprovechable en tareas de OCR acotadas.
- Razonamiento espacial sobre imagenes: el run "spatial_reasoning" indica que el modelo puede emplearse en preguntas sobre posiciones, relaciones y disposicion de objetos en una escena.
- Investigacion academica en SFT multimodal: sirve como punto de partida reproducible para comparar hiperparametros (lr 5e-6, configuracion "cfalse_g1") en experimentos de ajuste fino sobre Qwen2.5-VL-3B.
- Evaluacion de pipelines de vision-lenguaje en entornos de laboratorio: al ser un modelo de 3B, permite iterar rapidamente en GPUs de gama media antes de escalar a modelos mayores.
- Generacion de descripciones de imagenes en prototipos internos: el pipeline image-text-to-text permite integrarlo en demos con `transformers` sin infraestructura adicional.
- Asistencia conversacional con entrada visual en entornos controlados: el formato chat de la model card permite montar un asistente que reciba imagenes y responda preguntas sobre ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia del modelo base Qwen2.5-VL-3B-Instruct (3B parametros), la inferencia en BF16 requiere del orden de 6-8 GB de VRAM, y en cuantizacion de 4 bits del orden de 2-3 GB; estos valores son estimaciones del modelo base, no datos declarados en el repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4, A100 y H100.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 8 GB o mas en BF16 y con 4 GB o mas en cuantizacion de 4 bits (estimacion basada en el modelo base, no verificada).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles de Hugging Face. No se declaran variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v3_o3-lr5e-6-letter-full_SFT | 3B | no disponible | no disponible | Hugging Face (0 descargas) | SFT especializado en razonamiento espacial/letras |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (oficial) | Modelo base generalista de Qwen |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (oficial) | Version superior del mismo linaje |
| Otros modelos vision-lenguaje de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 likes, sin validacion comunitaria ni benchmarks publicados.
- Licencia no declarada de forma explicita ("licence: license" en la model card), lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Qwen2.5-VL-3B-Instruct antes de cualquier uso en produccion.
- Idiomas soportados no declarados; el ajuste puede haber degradado capacidades multilingues del modelo base.
- Especializacion estrecha: el entrenamiento en razonamiento espacial y letras puede reducir el rendimiento en tareas generales respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de 3B y a los ajustes SFT sobre datasets pequenos o especializados.
- Longitud de contexto no especificada en la informacion disponible.
- Repositorio de 75,1 GB, probablemente con multiples checkpoints intermedios; la descarga completa es costosa y puede contener pesos no necesarios para inferencia.
- No se declaran variantes cuantizadas, lo que limita el despliegue en entornos con poca VRAM sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F1s_v3_o3-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Run de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/qbpfyjat
- Repositorio TRL: https://github.com/huggingface/trl
