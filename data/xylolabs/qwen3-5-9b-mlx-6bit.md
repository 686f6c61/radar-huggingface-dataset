# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen/Qwen3.5-9B, desarrollada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un transformer hibrido de Qwen que combina Gated DeltaNet (atencion lineal) con atencion con compuerta y capas FFN, disenado para inferencia de alto rendimiento con baja latencia.

La cuantizacion se ha realizado con OBS/GPTQ sobre el checkpoint BF16 del modelo base, produciendo pesos de 7,566 GB (6,50 bits por peso) en dos ficheros safetensors. La ficha incluye evaluaciones de divergencia KL y acuerdo top-1 frente al modelo BF16, asi como un mapa de precision por capas que mantiene embeddings y LM head en 8 bits y las normalizaciones RMSNorm en BF16.

Es relevante para desarrolladores que necesiten desplegar un modelo de 9B con capacidades multimodales (vision-lenguaje unificada) y soporte para 201 idiomas en equipos con memoria unificada de Apple, donde MLX ofrece un runtime nativo optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), con Vision Encoder |
| Parametros totales | 9B (modelo base); dimension oculta 4096, 32 capas, embedding de 248320 tokens |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX affine (group size 64, OBS/GPTQ); embeddings y LM head en 8-bit affine; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 ficheros: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128) con bloques de Gated Attention clasica (16 cabezas para Q, 4 para KV, dimension de cabeza 256, RoPE de dimension 64). El layout completo es 8 repeticiones de 3 bloques Gated DeltaNet-FFN seguidos de 1 bloque Gated Attention-FFN. Incluye un Vision Encoder con fusion temprana de tokens multimodales, entrenado de forma que iguala a Qwen3 en tareas de texto y supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con RL escalado a entornos de millones de agentes, segun la model card de Qwen. La cuantizacion de Xylolabs aplica OBS/GPTQ con precision mixta: proyecciones de atencion, recurrencia y MLP en 6 bits (grupo 64), embeddings y LM head en 8 bits, y RMSNorm en BF16. El checkpoint esta fijado al commit c20223623576 del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Comprension visual y multimodal (Vision Encoder integrado en el modelo base).
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de agentes y entornos multi-agente (RL entrenado con scaffolds de agentes).
- Capacidades multilingues en 201 idiomas y dialectos.
- Soporte de tool calling / function calling (heredado del modelo base Qwen3.5).
- Decodificacion especulativa MTP en oMLX >= 0.8.6rc1 (mtp_enabled = true).
- Etiquetas think para modos de razonamiento extendido (segun model card del modelo base).

## Casos de uso

- Asistentes conversacionales en local para Apple Silicon: el modelo puede ejecutarse con mlx-lm en Macs con memoria unificada, gestionando conversaciones multi-turno sin depender de la nube.
- Analisis de documentos con imagenes: gracias al Vision Encoder del modelo base, puede extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo locales.
- Generacion de codigo en entornos de desarrollo: soporta tool calling y puede integrarse en asistentes de IDE o pipelines de revision de codigo ejecutandose en estaciones de trabajo Apple.
- Agentes autonomos de automatizacion: el entrenamiento con RL en entornos multi-agente lo hace adecuado para tareas de planificacion y ejecucion de pasos multiples con herramientas.
- Atencion al cliente multilingue: los 201 idiomas soportados permiten desplegar un chatbot que atienda usuarios en su lengua materna sin modelos adicionales.
- Prototipado rapido de aplicaciones de IA: la cuantizacion de 6 bits (7,566 GB) permite cargar el modelo en Macs de gama alta con 16-32 GB de memoria unificada para experimentacion.
- Procesamiento de texto a gran escala en local: la arquitectura hibrida con atencion lineal reduce el coste computacional en secuencias largas, adecuada para resumen y clasificacion de documentos.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al modelo base BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,566 GB de pesos en 6 bits; con overhead de runtime MLX, se recomienda al menos 10-12 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones con 16 GB o mas de memoria unificada). El formato MLX no esta disenado para GPUs NVIDIA.
- Cabe en consumer hardware: si, en Macs con 16 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), oMLX >= 0.8.6rc1 (con soporte de decodificacion especulativa MTP), y cualquier runtime compatible con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion 6-bit OBS/GPTQ, 7,566 GB |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | no disponible | Apache 2.0 | MLX safetensors | 9,805 GB, KL 0,000573 |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | no disponible | Apache 2.0 | MLX safetensors | 5,990 GB, KL 0,024386 |
| Qwen/Qwen3.5-9B (BF16) | 9B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia KL de 0,003068 frente al BF16 en WikiText-2, con un 97,27 % de acuerdo top-1; puede degradar tareas sensibles a precision.
- El answer check de 6/7 indica que una de las siete respuestas de verificacion difiere del modelo base.
- Exclusivo para Apple Silicon: el formato MLX no es compatible con GPUs NVIDIA ni con vLLM/TGI estandar.
- La longitud de contexto no esta especificada en la informacion disponible; debe consultarse la model card del modelo base.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de conocimiento factual.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5 puede tener terminos adicionales que deben revisarse antes de uso comercial.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse VRAM a partir de el.
- La model card del modelo base menciona etiquetas think para razonamiento extendido; su comportamiento en la version cuantizada no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
