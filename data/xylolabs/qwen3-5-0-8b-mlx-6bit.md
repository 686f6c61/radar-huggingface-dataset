# Xylolabs/Qwen3.5-0.8B-MLX-6bit

## Resumen

Qwen3.5-0.8B-MLX-6bit es una distribucion cuantizada a 6 bits de los pesos del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs mediante su pipeline OBS/GPTQ para el ecosistema Apple MLX. El modelo original lo desarrolla el equipo Qwen de Alibaba y combina procesamiento de texto e imagen (pipeline `image-text-to-text`), por lo que hereda la capacidad de recibir imagenes y texto y generar respuestas en lenguaje natural. Esta version mantiene la torre de vision en BF16 mientras cuantiza el resto de pesos, un compromiso habitual para preservar la calidad perceptiva sin disparar el tamano del repositorio.

El interes practico de esta ficha esta en que permite ejecutar un modelo multimodal de 0,8 B de parametros en hardware Apple Silicon con un peso en disco de aproximadamente 0,81 GB, lo que lo hace adecuado para prototipado local, aplicaciones de escritorio y entornos con memoria unificada limitada. La cuantizacion a 6 bits se situa entre la variante de 4 bits (0,63 GB) y la de 8 bits (1,00 GB) del mismo autor, ofreciendo un equilibrio entre fidelidad y tamano.

La licencia Apache 2.0 del modelo base se mantiene en esta conversion, lo que facilita su uso comercial. No obstante, la informacion disponible no incluye detalles sobre la arquitectura interna del modelo original, la composicion del dataset de entrenamiento ni resultados de benchmarks estandar, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 multimodal; detalles de la arquitectura interna no publicados en la informacion disponible) |
| Parametros totales | no disponible (el ID sugiere 0,8 B, dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (esta variante); el autor publica tambien 4 bits y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible describe esta publicacion como una conversion cuantizada del modelo base Qwen/Qwen3.5-0.8B mediante el pipeline OBS/GPTQ de Xylolabs para MLX. La cuantizacion se aplica a 6 bits y se preserva la torre de vision en BF16, lo que indica que el modelo base es multimodal con un codificador visual separado del cuerpo del lenguaje. No se detalla en la informacion proporcionada la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El aspecto tecnico destacable es el proceso de cuantizacion con calibracion, que el autor evalua frente a la referencia BF16 midiendo divergencia KL y acuerdo top-1 en tres conjuntos (WikiText-2, chat y held-out). Esta metodologia permite cuantificar la perdida de fidelidad introducida por la cuantizacion, algo poco habitual en publicaciones de pesos cuantizados. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta `conversational`.
- Procesamiento de entrada imagen-texto (`image-text-to-text`), lo que permite describir, analizar o razonar sobre imagenes junto con instrucciones textuales.
- Capacidad de razonamiento y respuesta a instrucciones heredada del modelo base Qwen3.5-0.8B.
- Ejecucion nativa en Apple MLX, lo que facilita su integracion en aplicaciones para macOS con Apple Silicon.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado local de asistentes multimodales en macOS: gracias a su tamano de 0,81 GB y a la libreria MLX, se puede cargar en un Mac con memoria unificada y probar flujos de imagen y texto sin depender de la nube.
- Descripcion automatica de imagenes en aplicaciones de escritorio: el modelo puede recibir una imagen y una instruccion textual para generar descripciones o resumenes, util en herramientas de catalogacion o accesibilidad.
- Clasificacion y extraccion de informacion de capturas o documentos escaneados: al combinar vision y lenguaje, permite responder preguntas sobre el contenido visual de una imagen en un pipeline local.
- Chat de soporte ligero en entornos con recursos limitados: su tamano reducido permite desplegarlo en dispositivos de borde o en portatiles para conversaciones multi-turno sin infraestructura dedicada.
- Educacion y demostraciones: sirve como modelo de referencia para ensenar cuantizacion, evaluacion de divergencia KL y despliegue en MLX en cursos o talleres.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 4, 6 y 8 bits con metricas de fidelidad, lo que permite usar esta version como punto medio en estudios de compromiso entre tamano y calidad.
- Integracion en aplicaciones de investigacion que requieran un modelo multimodal pequeno y reproducible con licencia permisiva.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o GSM8K.

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 0,81 GB | 0,004391 | 96,00% | 0,005776 | 95,62% | 0,005256 | 95,62% | 6/7 |
| MLX 4-bit | 0,63 GB | 0,063234 | 84,86% | 0,082466 | 84,34% | 0,076741 | 84,17% | 6/7 |
| MLX 8-bit | 1,00 GB | 0,001132 | 97,99% | 0,001239 | 98,09% | 0,001217 | 97,89% | 6/7 |

La variante de 6 bits reduce la divergencia KL en mas de un orden de magnitud respecto a la de 4 bits y se queda a menos de 0,005 puntos de la de 8 bits, con un ahorro de aproximadamente 0,19 GB frente a esta ultima.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma oficial; el repositorio ocupa 0,81 GB, por lo que en la practica requiere al menos ese espacio mas el overhead de ejecucion de MLX.
- GPU recomendadas: Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores). No se indica compatibilidad con CUDA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx_lm.generate` segun la model card; tambien puede usarse a traves de la libreria MLX y herramientas compatibles con MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | no disponible (ID sugiere 0,8 B) | no disponible | safetensors MLX | apache-2.0 | Hugging Face, 59 descargas |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | no disponible | no disponible | safetensors MLX | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | no disponible | no disponible | safetensors MLX | apache-2.0 | Hugging Face |

Las tres variantes proceden del mismo modelo base y solo difieren en el nivel de cuantizacion. No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia medible frente a la referencia BF16 (KL de 0,004391 en WikiText-2 y acuerdo top-1 del 96,00%), por lo que puede degradar tareas sensibles a la precision numerica.
- El modelo base es de 0,8 B de parametros, un tamano muy reducido que limita su capacidad de razonamiento complejo, conocimiento factual y coherencia en contextos largos frente a modelos mayores.
- No se han publicado datos sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible; conviene validar estos aspectos antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente al modelo base Qwen/Qwen3.5-0.8B.
- Esta variante esta pensada para MLX y Apple Silicon; no es directamente utilizable en entornos CUDA sin conversion adicional.
- El recuento de parametros del ID no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de memoria.
- La fecha de creacion del repositorio (2026-12-07) y la referencia al modelo Qwen3.5 sugieren que la informacion puede corresponder a una publicacion futura o a datos no contrastados; conviene verificar la procedencia antes de confiar en ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit/blob/main/BENCHMARKS.md
