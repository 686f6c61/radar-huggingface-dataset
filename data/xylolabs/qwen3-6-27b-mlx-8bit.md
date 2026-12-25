# Xylolabs/Qwen3.6-27B-MLX-8bit

## Resumen

Qwen3.6-27B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo multimodal Qwen/Qwen3.6-27B, publicada por Xylolabs el 1 de diciembre de 2026. El modelo base es un modelo de la familia Qwen 3.6 con capacidad de entrada de imagen y texto y pipeline `image-text-to-text`, del que se han convertido los pesos a MLX y cuantizado a 8 bits para su ejecucion en la libreria `mlx-lm` (0.32.2 o superior) y en `oMLX` sobre hardware de Apple Silicon.

El problema que resuelve esta ficha es la necesidad de ejecutar un modelo de 27.000 millones de parametros en Macs con memoria unificada, manteniendo una fidelidad numerica casi identica al modelo en BF16: con 29,08 GB de pesos, la divergencia KL sobre WikiText-2 es de 0,002949 y la tasa de coincidencia top-1 del 98,00 %. El modelo activa razonamiento por defecto y soporta decodificacion especulativa mediante un drafter MTP de 500 MB incluido en el repositorio.

El repositorio es relevante ahora porque ofrece una tabla de cuantizaciones (3, 4, 6 y 8 bits) con metricas de degradacion medidas frente al BF16, lo que permite elegir el compromiso entre tamano y precision, y porque apunta a la libreria `mlx-lm` y a `oMLX` como vias de despliegue local sin GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformers multimodales basados en `qwen3_5` (detalle de variante no disponible) |
| Parametros totales | 27B (segun el nombre del modelo base Qwen/Qwen3.6-27B; recuento sin verificar) |
| Parametros activos | no disponible (no se indica en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) en este repositorio; la serie de Xylolabs incluye tambien 6, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX, mas un drafter MTP en `model-mtp.safetensors` (500 MB) |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3.6-27B, es un transformer multimodal etiquetado con la familia `qwen3_5` y la tarea de entrada imagen-texto, de unos 27.000 millones de parametros. El repositorio no publica detalles sobre la arquitectura interna del modelo base, el numero de capas, el mecanismo de atencion ni el esquema de vision, por lo que estos datos figuran como no disponibles. Lo que si se detalla es que Qwen3.6-27B razona por defecto y que el chat template admite desactivar este comportamiento.

Xylolabs ha realizado una conversion de pesos a MLX y una cuantizacion a 8 bits refinada con OBS/GPTQ. El repositorio tambien mantiene una version de 4 bits en la que las proyecciones sensibles usan 6 bits: `mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63, lo que confirma una red con al menos 64 capas. En el caso de la version de 8 bits no se especifica la distribucion exacta de bits por capa.

Destaca el drafter MTP (multi-token prediction) de 29 tensores `language_model.mtp.*`, procedente del commit `1cda14dd71` y con un tamano de 500 MB, que permite decodificacion especulativa en `oMLX` 0.8.6rc1 o superior cuando se activa `mtp_enabled = true`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entradas imagen-texto segun la etiqueta de pipeline `image-text-to-text`.
- Modo de razonamiento activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Decodificacion especulativa mediante el drafter MTP incluido, para reducir la latencia en `oMLX`.
- Ejecucion local en Apple Silicon con `mlx-lm` 0.32.2 o superior.
- No se documentan en la informacion disponible soporte de tool calling, capacidades de agente, audio ni cobertura multilingue concreta.

## Casos de uso

- Asistente de chat local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` para conversaciones generales en un portatil o sobremesa con Apple Silicon y, segun el tamano de 29,08 GB, en equipos con 36 GB o 48 GB o 64 GB de memoria unificada.
- Analisis de imagenes en escritorio: las etiquetas de pipeline indican entrada de imagen y texto, por lo que sirve para describir imagenes, extraer texto de capturas o responder preguntas sobre documentos escaneados sin salir del equipo.
- Generacion de documentacion tecnica asistida: el modo de razonamiento por defecto favorece tareas de sintesis y explicacion de conceptos; el drafter MTP reduce el coste por token en respuestas largas.
- Evaluacion de cuantizaciones y estudios de fidelidad: el repositorio publica KL y coincidencia top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite usarlo como caso de estudio en investigacion sobre cuantizacion.
- Prototipado en aplicaciones `oMLX`: el flujo `hf download` seguido de `omlx serve` permite exponer el modelo como servidor local para pruebas de integracion.
- Comparacion con el modelo base BF16: usar la cuantizacion de 8 bits como sustituto cercano (98,00 % de top-1 en WikiText-2) cuando no cabe o no conviene cargar el modelo en precision completa.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,08 GB | 0,002949 | 98,00 % | 0,001016 | 98,56 % |
| Xylolabs MLX 6-bit | 22,36 GB | 0,005205 | 97,564 % | 0,003258 | 98,029 % |
| Xylolabs MLX 4-bit | 16,00 GB | 0,028544 | 93,564 % | 0,036375 | 94,108 % |
| Xylolabs MLX 3-bit | 13,90 GB | 0,081288 | 88,784 % | 0,114786 | 88,716 % |

Medicion realizada frente al mismo modelo en BF16: WikiText-2 con 80 bloques de 512 tokens y texto held-out con 40 bloques de 512 tokens. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Espacio en disco para los pesos: 29,1 GB segun el tamano del repositorio; el drafter MTP anade 500 MB.
- Memoria unificada recomendada para inference: por encima de los 29,1 GB de pesos, mas overhead de KV cache; orientativamente 48 GB o 64 GB en Apple Silicon, dado que la memoria de GPU y CPU es compartida.
- Hardware compatible: Apple Silicon con soporte MLX (series M1, M2, M3, M4). No aplica a GPUs NVIDIA ni AMD con CUDA, ya que el formato es MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX` 0.8.6rc1 o superior con `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Variantes alternativas para equipos con menos memoria: la version de 4 bits (16,0 GB) y la de 3 bits (13,9 GB) del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Tamaño en disco |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 29,08 GB |
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 22,36 GB |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | no disponible | Apache-2.0 | MLX safetensors | 16,00 GB |
| Qwen/Qwen3.6-27B (base BF16) | 27B | no disponible | no disponible en la informacion | safetensors | no disponible |

La comparativa frente a modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: frente al BF16 se pierde un 2 % de coincidencia top-1 en WikiText-2 con 8 bits, y la perdida crece de forma marcada en 4 y 3 bits.
- Los pesos son exclusivos de MLX; no son cargables en vLLM, llama.cpp, Ollama ni TGI sin reconvertir. Si se necesita GGUF o CUDA, este repositorio no sirve.
- La model card indica que los pesos son de texto, mientras que el pipeline declarado es `image-text-to-text`; conviene verificar si las capacidades de vision funcionan en MLX antes de dependender de ellas.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- El modo de razonamiento activado por defecto incrementa el numero de tokens generados; en produccion conviene evaluar `enable_thinking: false` si la latencia y el coste de contexto son criticos.
- No se documentan sesgos concretos ni tasas de alucinacion; al ser una conversion de pesos sin reentrenamiento, se heredan las caracteristicas del modelo base Qwen3.6-27B.
- La licencia es Apache-2.0 para este repositorio; las condiciones de uso del modelo base Qwen/Qwen3.6-27B no aparecen en la informacion disponible y deben verificarse antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante de 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
