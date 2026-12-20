# Xylolabs/medgemma-2-26B-A4B-it-NVFP4

## Resumen

Xylolabs/medgemma-2-26B-A4B-it-NVFP4 es una cuantizacion NVFP4 (4 bits en punto flotante) del modelo multimodal medico google/medgemma-2-26B-A4B-it, publicada por Xylolabs. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token (de ahi el sufijo A4B), disenado para tareas de imagen-a-texto y conversacion en el ambito sanitario.

La cuantizacion se ha realizado con NVIDIA ModelOpt y emplea NVFP4 con esquema W4A4 y W4A16: los expertos MoE enrutados usan NVFP4 con grupos de 16, mientras que el codificador de vision, la atencion, el MLP compartido, los routers, las normalizaciones y los embeddings permanecen en BF16. El resultado es un checkpoint de 18,788 GB pensado para servirse con vLLM, TensorRT-LLM y CUDA.

Su relevancia radica en que reduce el peso del modelo base a menos de la mitad manteniendo una fidelidad alta frente a la referencia BF16 (KL media de 0,218 en W4A16 y 0,291 en W4A4, con 87,49 % y 84,59 % de acuerdo top-1 respectivamente), lo que facilita desplegar un modelo medico multimodal de 26B en GPUs de centro de datos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal (imagen-texto), familia gemma4 |
| Parametros totales | 26B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | 4B (segun sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 y W4A16) con grupos de 16 en expertos MoE; BF16 en vision encoder, atencion, MLP compartido, routers, norms y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (license: other) |
| Formato de pesos | safetensors (checkpoint ModelOpt, 18,8 GB) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it es un transformer MoE multimodal de la familia Gemma 4 con 26B parametros totales y 4B activos, orientado a tareas de imagen-a-texto y conversacion. Esta ficha corresponde a la version cuantizada por Xylolabs con ModelOpt: los expertos MoE enrutados se almacenan en NVFP4 (grupos de 16) en modos W4A4 y W4A16, y el resto de componentes (codificador de vision, atencion, MLP compartido, routers, normalizaciones y embeddings) se mantienen en BF16 para preservar la precision en las partes mas sensibles.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se evaluo en una NVIDIA H200 usando PyTorch BF16 como referencia, midiendo divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y texto reservado.

## Capacidades

- Generacion de texto y conversacion multimodal (image-text-to-text): el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento y respuesta conversacional en el dominio medico-sanitario, segun el proposito del modelo base MedGemma.
- Procesamiento de imagenes medicas mediante el codificador de vision, que se conserva en BF16 en la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Triaje asistido de imagenes medicas: el modelo puede recibir una imagen (radiografia, dermatoscopia, etc.) junto con una consulta en texto y generar una descripcion o sugerencia preliminar, aprovechando el codificador de vision en BF16 y los expertos MoE cuantizados para reducir el coste de inferencia.
- Generacion de informes clinicos preliminares: a partir de imagenes y notas del facultativo, el modelo puede redactar borradores estructurados que el profesional revisa, con un checkpoint de 18,8 GB desplegable en vLLM.
- Asistente conversacional sanitario multi-turno: el modelo base esta orientado a dialogo (sufijo -it), por lo que puede gestionar conversaciones con contexto textual e imagenes; la longitud exacta de contexto no esta disponible.
- Investigacion en vision por computador medica: como referencia cuantizada para comparar el impacto de NVFP4 W4A4 frente a W4A16 en tareas de imagen-texto, usando las metricas KL y top-1 publicadas.
- Despliegue en produccion con vLLM: el checkpoint se sirve directamente con `vllm serve Xylolabs/medgemma-2-26B-A4B-it-NVFP4 --dtype bfloat16`, integrable en pipelines de inferencia con TensorRT-LLM o CUDA.
- Evaluacion de cuantizacion en hardware NVIDIA: util para equipos que quieran medir la degradacion de un modelo medico multimodal de 26B al pasar a FP4 antes de adoptar la cuantizacion en un entorno clinico.
- Prototipado en entornos con memoria limitada: al ocupar 18,8 GB en disco frente al modelo base en BF16, permite cargar el modelo en GPUs con menos VRAM que la version sin cuantizar.

## Benchmarks y rendimiento

Resultados de fidelidad frente a la referencia PyTorch BF16, medidos en NVIDIA H200 (segun la model card):

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans (33+7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,788 GB | 0,409437 | 0,045684 | 0,198071 | 0,217731 | 87,49 % | 33/33 + 7/7 |
| Xylolabs NVFP4 (W4A4) | 18,788 GB | 0,537658 | 0,070901 | 0,264804 | 0,291121 | 84,59 % | 33/33 + 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para la version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 18,788 GB; en vLLM con `--dtype bfloat16` hay que sumar la cache KV y el overhead del runtime, por lo que se recomienda al menos 24 GB de VRAM y, para contextos largos o lotes grandes, 40-80 GB.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion de precision), H100, A100 40/80 GB y GPUs con soporte nativo de FP4 como la serie Blackwell.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (por ejemplo RTX 4090) para lotes pequenos y contextos cortos, siempre que el runtime soporte NVFP4; el modelo base no esta pensado para GPUs sin aceleracion FP4.
- Opciones de despliegue: vLLM (comando oficial de la model card), TensorRT-LLM y CUDA. Existen formatos alternativos del mismo autor: GGUF, MLX 8/6/4/3 bits y Tenstorrent Tensix/tt-model.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-26B-A4B-it-NVFP4 | 26B totales / 4B activos | no disponible | NVFP4 (W4A4/W4A16), 18,788 GB | Health AI Developer Foundations | Hugging Face (160 descargas) |
| google/medgemma-2-26B-A4B-it | 26B totales / 4B activos | no disponible | BF16 (original) | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-26B-A4B-it-GGUF | 26B totales / 4B activos | no disponible | GGUF | Health AI Developer Foundations | Hugging Face |
| Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit/6bit/4bit/3bit | 26B totales / 4B activos | no disponible | MLX 8/6/4/3 bits | Health AI Developer Foundations | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos medicos multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion respecto al BF16: la KL media pasa de la referencia a 0,218 (W4A16) y 0,291 (W4A4), y el acuerdo top-1 baja al 87,49 % y 84,59 % respectivamente; en W4A4 la perdida es mayor.
- El modelo base es de ambito medico y puede alucinar contenido clinico; cualquier salida debe ser revisada por un profesional sanitario antes de usarse en un contexto real.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo medico, son previsibles sesgos de dominio y de datos de entrenamiento no documentados aqui.
- Idiomas soportados: no disponibles; la model card no declara cobertura multilingue.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en conversaciones largas.
- Restricciones de licencia: Health AI Developer Foundations Terms of Use, que impone condiciones especificas para uso comercial y sanitario; es obligatorio revisar los terminos enlazados antes de desplegar.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM; el dato fiable de tamano es el del repositorio (18,8 GB).
- Requiere runtime con soporte NVFP4 (vLLM, TensorRT-LLM o CUDA con ModelOpt); no es directamente compatible con runtimes que solo aceptan BF16/FP16 o GGUF.
- El modelo se publico en diciembre de 2026 y tiene 160 descargas y 1 like, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Benchmarks detallados: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- MLX 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- MLX 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- MLX 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- MLX 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Tenstorrent Tensix: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Tenstorrent tt-model: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-tt-model
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
