# Xylolabs/Qwen3-VL-8B-Instruct-NVFP4

## Resumen

Qwen3-VL-8B-Instruct-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 (W4A16) del modelo vision-lenguaje Qwen3-VL-8B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba y cuantizado por Xylolabs. El objetivo es reducir el peso de los pesos del decodificador de lenguaje a aproximadamente 7,55 GB manteniendo una fidelidad numerica muy alta respecto al modelo BF16 original, de modo que el modelo pueda desplegarse en GPUs con menos memoria sin degradar de forma apreciable la calidad de las respuestas.

La cuantizacion afecta exclusivamente a las 252 proyecciones lineales del decodificador (36 capas) y deja intactos los 351 tensores de la torre visual, los embeddings, las normas y el `lm_head`, que permanecen identicos en BF16. Esto preserva la capacidad multimodal del modelo base, que acepta entradas de imagen y texto y genera respuestas conversacionales.

Es relevante ahora porque el formato NVFP4 es el que aceleran de forma nativa las GPU Blackwell (SM100/SM120) y, con emulacion, las Hopper (SM90). El autor publica metricas de divergencia KL frente a BF16 y frente a otras cuantizaciones NVFP4, lo que permite evaluar el coste real de calidad de la compresion antes de adoptarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), decodificador de 36 capas con torre visual |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 E2M1 con escalas de grupo FP8 E4M3 (grupo 16), W4A16, formato `compressed-tensors` `nvfp4-pack-quantized` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards, 7.549.866.696 bytes), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal con una torre visual y un decodificador de lenguaje de 36 capas. Esta version no reentrena ni ajusta el modelo: aplica cuantizacion post-entrenamiento solo a las proyecciones lineales del decodificador, usando el esquema NVFP4 (pesos en FP4 E2M1 con escalas de grupo de 16 elementos en FP8 E4M3 y una escala global en FP32). La activacion se mantiene en BF16 (W4A16), y el autor descarta explicitamente la variante W4A4 porque su divergencia KL medida (0,057305) superaba el umbral de calidad que se habia fijado (1,50x respecto a Q4_K_M).

Toda la torre visual (116 capas lineales listadas en el campo `ignore`), los embeddings de tokens, las normas y el `lm_head` se conservan bit a bit en BF16, con `max_abs_diff = 0.0` declarado por el autor. La evaluacion se realizo en una NVIDIA H200 con PyTorch y `transformers`, usando desquantizacion exacta en FP32 a BF16, y la referencia de texto se midio con `llama.cpp` (commit `a96a04d`, `-ngl 99`). No se detallan datos de entrenamiento adicionales porque el proceso es de cuantizacion, no de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno e instrucciones en formato chat.
- Comprension de imagenes y respuesta texto-a-texto a partir de entradas imagen+texto (pipeline `image-text-to-text`).
- Razonamiento sobre contenido visual: el autor verifica una descripcion de imagen (cuadrado rojo y circulo azul sobre fondo blanco) con coincidencia exacta respecto a BF16.
- Respuestas factuales cortas: verificacion con pregunta sobre la capital de Australia con salida exacta a BF16.
- Capacidad de seguir instrucciones de formato (por ejemplo, "responde en una frase corta").
- Capacidades del modelo base Qwen3-VL-8B-Instruct (tool calling, agentes, multilingue, thinking mode) presumiblemente heredadas, aunque no se detallan en la model card de esta cuantizacion.

## Casos de uso

- Descripcion y analisis de imagenes en produccion: el modelo acepta imagen y texto y genera descripciones o respuestas; la torre visual se mantiene en BF16, por lo que la calidad perceptiva no se ve afectada por la cuantizacion.
- Asistentes conversacionales multimodales: al conservar el decodificador una divergencia KL baja (0,018354 de media), es adecuado para dialogos multi-turno donde se adjuntan capturas o fotos.
- Despliegue en GPU Blackwell con memoria limitada: el peso de 7,55 GB permite ejecutar un modelo de 8,7B parametros multimodales en GPUs de 16-24 GB, liberando VRAM para el contexto y las imagenes.
- Extraccion de informacion de documentos escaneados o capturas: combinacion de OCR implicito y razonamiento textual en una sola pasada.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de NVFP4 frente a GGUF Q4_K_M o AutoRound en tareas de vision-lenguaje.
- Prototipado e investigacion en entornos con una sola GPU: el tamano reducido y la licencia Apache 2.0 facilitan experimentos reproducibles sin infraestructura dedicada.
- Integracion en pipelines de `transformers` con `compressed-tensors`: al ser un checkpoint estandar, se puede cargar con `Qwen3VLForConditionalGeneration` sin conversiones adicionales.

## Benchmarks y rendimiento

Metricas de divergencia KL y acierto declaradas por el autor (3 splits de texto: Wiki, Chat y Held):

| Checkpoint | Modo | Tamano de pesos | KL media | Top-1 media | vs Q4_K_M stock | Aciertos 33 items |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 7,550 GB | 0,018354 | 94,76% | 0,59x | 31/33 |
| llama.cpp Q4_K_M stock | GGUF texto | 5,022 GB | 0,031177 | 92,75% | 1,00x | 30/33 |
| RTN NVFP4 mismo tamano | W4A16 | 7,550 GB | 0,045872 | 91,21% | 1,47x | no disponible |
| lhoang8500 NVFP4 | W4A16 | 7,550 GB | 0,045906 | 91,29% | 1,47x | no disponible |
| nm-testing NVFP4 | W4A16 | 7,550 GB | 0,045906 | 91,29% | 1,47x | no disponible |
| kaitchup AutoRound NVFP4 | W4A16 | 7,550 GB | 0,054255 | 91,51% | 1,74x | no disponible |
| JEILDLWLRMA NVFP4 | W4A16 | 7,550 GB | 12,369486 | 0,67% | 396,75x | no disponible |

Desglose por split del checkpoint Xylolabs: Wiki KL 0,017562, Chat KL 0,019235, Held KL 0,018264. Referencia BF16: 30/33 aciertos en la comprobacion de respuestas; el NVFP4 obtiene 31/33, sin perder ninguna respuesta correcta de BF16 y ganando una (`en-reason-ball`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 7,55 GB; con contexto, buffers de activacion y procesamiento de imagen, se recomienda al menos 12-16 GB de VRAM para uso comodo.
- GPU con soporte nativo NVFP4: Blackwell (SM100/SM120) para aceleracion completa; Hopper (SM90) requiere emulacion software de W4A4, que el autor descarta por perdida de calidad (por eso solo se ofrece W4A16).
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB con contexto reducido; en Ampere y Ada la desquantizacion NVFP4 se ejecuta por software, con menor rendimiento que en Blackwell.
- Despliegue: `transformers` con `compressed-tensors` y `Qwen3VLForConditionalGeneration` (verificado por el autor); el formato es estandar y compatible con el ecosistema que soporte `compressed-tensors`.
- Alternativas del mismo autor para otros runtimes: GGUF (para `llama.cpp`/Ollama), MLX en 8/6/4/3 bits (Apple Silicon) y Tenstorrent Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs NVFP4 (este) | 8,77B | no disponible | NVFP4 W4A16, 7,55 GB | Apache 2.0 | Mejor KL del grupo (0,018354) |
| llama.cpp Q4_K_M stock | 8,77B (base) | no disponible | GGUF Q4_K_M, 5,02 GB | Apache 2.0 | Menor tamano, peor KL (0,031177) |
| kaitchup AutoRound NVFP4 | 8,77B | no disponible | NVFP4 W4A16, 7,55 GB | Apache 2.0 | KL 0,054255, peor que este checkpoint |
| nm-testing / lhoang8500 NVFP4 | 8,77B | no disponible | NVFP4 W4A16, 7,55 GB | Apache 2.0 | KL 0,045906, identicos entre si |

La comparativa se limita a cuantizaciones del mismo modelo base; no se dispone de datos frente a otros modelos vision-lenguaje de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia no nula respecto a BF16 (KL media 0,018354); en tareas de alta precision puede haber degradacion sutil no capturada por las 33 comprobaciones del autor.
- La verificacion cualitativa se limita a dos casos (una imagen sintetica y una pregunta factual); no hay evaluacion extensa de vision en benchmarks publicos.
- El rendimiento optimo requiere hardware Blackwell; en arquitecturas anteriores la desquantizacion NVFP4 es por software y el throughput puede ser menor que con GGUF Q4_K_M.
- No se ofrece variante W4A4 porque el autor la considera fuera de su umbral de calidad; los usuarios que necesiten maxima compresion deben usar las versiones GGUF o MLX de 4 bits.
- Sesgos y riesgo de alucinacion: no evaluados en la model card; heredados del modelo base Qwen3-VL-8B-Instruct y no mitigados por la cuantizacion.
- Idiomas soportados: no disponibles en la informacion proporcionada; conviene validar el comportamiento multilingue antes de produccion.
- Longitud de contexto: no disponible; no se debe asumir la del modelo base sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio y del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es inexistente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Version GGUF del autor: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Version MLX 8 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Version MLX 6 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Version MLX 4 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Version MLX 3 bits: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Version Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
