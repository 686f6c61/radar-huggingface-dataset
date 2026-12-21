# Xylolabs/Mistral-7B-v0.3-MLX-6bit

## Resumen
Mistral-7B-v0.3-MLX-6bit es una version cuantizada a 6 bits del modelo base Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs en formato MLX para ejecucion en hardware Apple Silicon. El modelo original es un transformer decoder-only de 7.000 millones de parametros con vocabulario extendido a 32.768 tokens, pensado para generacion de texto autoregresiva.

La relevancia de esta publicacion reside en que ofrece una cuantizacion de 6 bits (6,07 GB) con perdida de calidad medida frente a la referencia BF16: divergencia KL de 0,001082 en WikiText-2 y 98,26 % de acuerdo top-1. Es un punto intermedio entre las versiones de 4 bits (4,20 GB, 93,20 % top-1) y 8 bits (7,70 GB, 98,74 % top-1), util para equipos que necesitan reducir huella de memoria sin degradar notablemente la fidelidad del modelo.

Al ser una conversion de pesos y no un modelo nuevo, hereda las capacidades y limitaciones del Mistral-7B-v0.3 original, con la restriccion adicional de que el formato MLX esta orientado a inferencia en chips Apple (serie M) mediante la libreria mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-v0.3) |
| Parametros totales | 7.000 millones (modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien 8, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo subyacente, Mistral-7B-v0.3, es un transformer decoder-only de 7.000 millones de parametros desarrollado por Mistral AI. La version v0.3 introduce un vocabulario ampliado a 32.768 tokens respecto a v0.2. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta publicacion concreta no entrena un modelo nuevo: convierte y cuantiza los pesos del checkpoint `caa1feb0e54d` de Mistral-7B-v0.3 a 6 bits en formato MLX. El autor reporta metricas de fidelidad frente a la referencia BF16 (KL y acuerdo top-1 en WikiText-2, un conjunto de chat y un conjunto held-out), lo que permite evaluar la degradacion introducida por la cuantizacion.

## Capacidades
- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y respuesta a instrucciones en su version base, sin fine-tuning instruct documentado en esta ficha.
- Generacion de codigo y matematicas como capacidades genericas del modelo base (sin benchmarks publicados en la informacion disponible).
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- Ejecucion optimizada en Apple Silicon mediante MLX.

## Casos de uso
- Prototipado local en Mac: ejecutar generacion de texto directamente en un Mac con chip Apple M mediante `mlx_lm.generate`, aprovechando el formato MLX y los 6,07 GB de pesos para caber en memoria unificada de 16 GB o superior.
- Asistentes de texto sin conexion: desplegar un modelo de 7B en un portatil Apple para tareas de redaccion, resumen o respuesta a preguntas sin depender de la nube.
- Evaluacion de cuantizacion: usar las metricas KL y top-1 publicadas para comparar el equilibrio tamano/calidad entre las variantes de 3, 4, 6 y 8 bits antes de elegir una para produccion.
- Generacion de codigo asistida en entornos locales: el modelo base puede completar fragmentos de codigo en editores o scripts, con la ventaja de no requerir GPU dedicada en hardware Apple.
- Investigacion academica y experimentacion: servir como referencia cuantizada reproducible para estudiar el impacto de la cuantizacion en modelos de 7B.
- Base para fine-tuning ligero: al estar bajo Apache 2.0, puede adaptarse con LoRA u otras tecnicas sobre el modelo base antes de cuantizar.

## Benchmarks y rendimiento
Metricas de fidelidad frente a la referencia BF16 publicadas por el autor:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26 % | 0,000843 | 98,76 % | 0,000899 | 98,35 % | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74 % | 0,000475 | 99,06 % | 0,000659 | 98,86 % | no disponible |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20 % | 0,012895 | 94,82 % | 0,016213 | 93,12 % | no disponible |
| Xylolabs MLX 3-bit | 3,528 GB | 0,057627 | 89,64 % | 0,044853 | 90,94 % | 0,040110 | 90,55 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 6,07 GB de pesos en 6 bits; en memoria unificada de Apple Silicon se recomienda al menos 16 GB para margen de contexto y KV cache.
- Hardware objetivo: chips Apple M (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- No esta pensado para GPU NVIDIA/AMD: el formato MLX no se carga directamente en CUDA; para esas plataformas habria que usar el modelo base o cuantizaciones GGUF/AWQ.
- Despliegue: libreria `mlx-lm` (`mlx_lm.generate`); no se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs Mistral-7B-v0.3 MLX 6-bit | 7B | MLX safetensors | 6,07 GB | Apache 2.0 | 98,26 % top-1 vs BF16 |
| Xylolabs Mistral-7B-v0.3 MLX 8-bit | 7B | MLX safetensors | 7,70 GB | Apache 2.0 | 98,74 % top-1 |
| Xylolabs Mistral-7B-v0.3 MLX 4-bit | 7B | MLX safetensors | 4,20 GB | Apache 2.0 | 93,20 % top-1 |
| Mistral-7B-v0.3 (BF16) | 7B | safetensors | no disponible | Apache 2.0 | Referencia sin cuantizar |

## Limitaciones y advertencias
- Es una cuantizacion: introduce degradacion medible (98,26 % de acuerdo top-1 frente a BF16) que puede afectar a tareas sensibles a la precision.
- El modelo base no incluye mecanismos de moderacion; no debe desplegarse en entornos que requieran filtrado de contenido sin capas adicionales.
- Riesgo de alucinacion propio de un modelo de 7B sin alineacion instruct documentada.
- Restriccion de plataforma: el formato MLX solo es utilizable en hardware Apple; no es portable a CUDA sin reconversion.
- Idiomas soportados no documentados; el modelo base esta orientado principalmente al ingles.
- Longitud de contexto no disponible en la informacion proporcionada.
- Recuento de parametros sin verificar segun la metadata de Hugging Face.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
