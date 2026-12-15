# Xylolabs/gemma-4-E4B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-E4B-it-NVFP4` es una cuantizacion a NVFP4 (formato FP4 E2M1 de NVIDIA ModelOpt) del modelo multimodal `google/gemma-4-E4B-it`, publicada por Xylolabs. El checkpoint conserva en BF16 exacto las torres de vision y audio, los embeddings multimodales, los embeddings de tokens y la cabeza `lm_head`, mientras que las 42 capas del decodificador de texto y la proyeccion por capa del modelo se almacenan en FP4 con grupos de 16.

El objetivo es reducir el peso total a 10,20 GB (10.202.708.068 bytes repartidos en tres ficheros safetensors) manteniendo una fidelidad alta frente al checkpoint BF16 original, medible en terminos de divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y textos reservados. El pipeline declarado es `image-text-to-text`, por lo que el modelo base cubre entradas de imagen y texto, y la model card menciona tambien una torre de audio.

Es relevante ahora porque permite desplegar un modelo multimodal de la familia Gemma 4 en GPUs con soporte nativo de FP4 (arquitecturas Blackwell de NVIDIA) mediante `vllm serve --quantization modelopt_fp4`, con una perdida de calidad documentada de forma cuantitativa y con alternativas en otros formatos (GGUF, MLX en 8/6/4/3 bits y Tenstorrent Tensix) publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 42 capas mas torres de vision y audio); detalles completos no disponibles en la ficha |
| Parametros totales | No disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16) en decodificador de texto y `per_layer_model_projection`; BF16 exacto en torres de vision y audio, embeddings multimodales, embeddings de tokens y `lm_head`. Variantes: W4A16 y W4A4 |
| Idiomas soportados | No disponible en la ficha; la calibracion se hizo sobre un corpus bilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 10,20 GB en total) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion derivada del checkpoint `google/gemma-4-E4B-it` (revision upstream `4ecc2ba63bca`). La cuantizacion se realizo con OBS/GPTQ sobre un corpus de calibracion bilingue, usando el formato ModelOpt NVFP4 E2M1 con escalas por grupo de 16. Cada tensor cuantizado almacena `weight`, `weight_scale`, `weight_scale_2` e `input_scale`. Las 42 capas del decodificador de texto y la `per_layer_model_projection` son los unicos componentes en FP4; los 1.411 tensores restantes (torres de vision y audio, embeddings multimodales, embeddings de tokens y `lm_head`) permanecen en BF16 bit-exacto.

No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO o innovaciones como decodificacion especulativa o atencion lineal). La model card remite a la ficha upstream de `google/gemma-4-E4B-it` para esa informacion. La innovacion destacable de esta publicacion es la propia receta de cuantizacion: OBS/GPTQ con NVFP4 y preservacion selectiva de los modulos sensibles (torres multimodales y `lm_head`) en BF16.

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`), con soporte multimodal de entrada imagen-texto segun el pipeline declarado.
- Procesamiento de audio: la model card menciona una torre de audio entre los tensores preservados en BF16, aunque no se detallan las tareas soportadas.
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base Gemma 4; no se aportan evaluaciones especificas en la ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la calibracion fue bilingue, pero no se enumeran idiomas.
- Modo de razonamiento extendido (etiquetas think): no se menciona en la ficha.

## Casos de uso

- Asistente multimodal en produccion sobre GPU Blackwell: el checkpoint se sirve con `vllm serve Xylolabs/gemma-4-E4B-it-NVFP4 --quantization modelopt_fp4`, aprovechando el soporte nativo de FP4 para reducir el peso a 10,20 GB y mantener la torre de vision en BF16 sin perdida.
- Descripcion y analisis de imagenes en pipelines de documentacion: al conservar la torre de vision bit-exacta, las tareas de image-text-to-text no sufren el efecto de la cuantizacion aplicada al decodificador.
- Clasificacion y resumen de contenido audiovisual: la torre de audio en BF16 permite procesar entradas de audio junto con texto sin degradacion adicional por cuantizacion en esa rama.
- Despliegue en infraestructura con memoria limitada: el peso de 10,20 GB (W4A16 o W4A4) facilita alojar el modelo en GPUs de gama alta con FP4 nativo, frente al checkpoint BF16 completo.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de divergencia KL y acuerdo top-1 publicados permiten usar este checkpoint como referencia frente a variantes RTN NVFP4 del mismo tamano.
- Integracion en entornos Apple Silicon o CPU: el autor publica variantes GGUF y MLX (8, 6, 4 y 3 bits) del mismo modelo base para escenarios sin GPU NVIDIA.
- Prototipado conversacional con `transformers`: el repo declara compatibilidad con la libreria `transformers` y `endpoints_compatible`, lo que simplifica la carga en entornos de investigacion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al checkpoint BF16 (posiciones `256..510`) en WikiText-2, Chat y textos reservados:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,106436 | 86,57% | 0,059273 | 91,62% | 0,082244 | 89,97% | 0,082651 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 10,20 GB | 0,272135 | 78,78% | 0,170355 | 86,20% | 0,217335 | 82,82% | 0,219942 | 6/7 |
| RTN NVFP4 (W4A16), mismo tamano | 10,20 GB | 0,269891 | 78,81% | 0,171824 | 86,08% | 0,224545 | 83,28% | 0,222087 | no disponible |
| RTN NVFP4 (W4A4), mismo tamano | 10,20 GB | 0,442548 | 73,64% | 0,282602 | 81,85% | 0,350624 | 79,37% | 0,358591 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repo pesa 10,20 GB en safetensors, por lo que la VRAM minima para cargar los pesos es de aproximadamente 10,2 GB, mas la memoria de activaciones y cache KV (no cuantificada en la ficha).
- La cuantizacion NVFP4 esta pensada para GPUs NVIDIA con soporte nativo de FP4 (arquitectura Blackwell). No se garantiza ejecucion eficiente en generaciones anteriores.
- No se indica si cabe en GPUs de consumo; con 10,2 GB de pesos, tarjetas de 12-16 GB podrian alojarlo, pero el soporte de FP4 nativo es un requisito practico del formato.
- Opciones de despliegue: `vllm serve Xylolabs/gemma-4-E4B-it-NVFP4 --quantization modelopt_fp4` (unica ruta documentada). Para otros entornos, el autor ofrece GGUF (llama.cpp/Ollama), MLX (Apple Silicon) y Tenstorrent Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-NVFP4 | no disponible | no disponible | safetensors NVFP4 (10,20 GB) | Apache 2.0 | Cuantizacion OBS/GPTQ; Mean KL 0,0827 en W4A16 |
| RTN NVFP4 mismo tamano (referencia de la ficha) | no disponible | no disponible | safetensors NVFP4 (10,20 GB) | no disponible | Cuantizacion RTN; Mean KL 0,2221 en W4A16 |
| Xylolabs/gemma-4-E4B-it-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Mismo modelo base, orientado a llama.cpp/Ollama |
| Xylolabs/gemma-4-E4B-it-MLX-8bit / 6bit / 4bit / 3bit | no disponible | no disponible | MLX | Apache 2.0 | Mismo modelo base, orientado a Apple Silicon |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Checkpoint de referencia sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion W4A4 degrada notablemente mas que W4A16: el Mean KL sube de 0,0827 a 0,2199 y el acuerdo top-1 baja en WikiText-2 de 86,57% a 78,78%. Para produccion conviene evaluar W4A16.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la ficha; deben consultarse en la model card upstream de `google/gemma-4-E4B-it`.
- La licencia declarada es Apache 2.0, pero la ficha incluye ficheros `LICENSE` y `NOTICE` propios que conviene revisar antes de un uso comercial.
- La ejecucion eficiente depende de soporte NVFP4 en el runtime (vLLM con `modelopt_fp4`); otros backends pueden no reconocer el formato.
- No hay informacion sobre tool calling, agentes ni longitud de contexto, por lo que no deben asumirse en disenos de produccion sin validacion previa.
- El modelo tiene un numero muy bajo de descargas (53) y cero likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revision upstream: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Variante MLX 3 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
