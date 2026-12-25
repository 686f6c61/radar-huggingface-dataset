# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen
Xylolabs/Qwen3.6-35B-A3B-MLX-8bit es una cuantización de 8 bits en formato MLX de Qwen/Qwen3.6-35B-A3B, el modelo de mezcla de expertos (MoE) de Alibaba Qwen con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del propio identificador. La conversión ha sido realizada por Xylolabs y está pensada específicamente para la librería `mlx-lm` y para el servidor `oMLX` en Apple Silicon, lo que permite ejecutar un MoE de este tamaño en memoria unificada de Macs sin recurrir a GPUs CUDA.

El problema que resuelve es la falta de pesos MLX de alta fidelidad para el modelo base: ofrece pesos safetensors cuantizados a 8 bits con métricas de divergencia KL frente a BF16 documentadas (0,004650 en WikiText-2 y 97,48 % de acuerdo top-1), además de un drafter MTP de 905 MB para decodificación especulativa. Es relevante ahora porque, a fecha de diciembre de 2026, el ecosistema MLX permite servir MoEs grandes localmente con una pérdida de precisión muy contenida.

Aunque la etiqueta de pipeline del repositorio es `image-text-to-text`, la propia model card lo describe como pesos "text-only" del modelo base, por lo que las capacidades multimodales del Qwen3.6 original no están garantizadas en esta conversión. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, familia `qwen3_5_moe`, con cabecera MTP para decodificación especulativa |
| Parametros totales | 35.000 millones (según el identificador Qwen3.6-35B-A3B; no verificado por el recuento de parámetros del repo) |
| Parametros activos | 3.000 millones (según el identificador; no verificado) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); Xylolabs publica también variantes de 3, 4 y 6 bits del mismo modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (inoluye `model-mtp.safetensors`, 905 MB) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, según el identificador de Qwen. Xylolabs no ha reentrenado el modelo: ha convertido los pesos originales a formato MLX y los ha cuantizado a 8 bits. El repositorio incluye además 44 tensores `language_model.mtp.*` extraídos de la revisión `345d467b11` del modelo base, que forman un drafter MTP de 905 MB para decodificación especulativa en `oMLX >= 0.8.6rc1`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable en esta ficha es la propia cuantización: según la comparativa publicada por Xylolabs, la versión de 8 bits (37,73 GB) alcanza una KL media de 0,004650 frente a BF16 en WikiText-2 con un 97,48 % de acuerdo top-1, frente a 0,005390 y 97,17 % de la versión de 6 bits (29,70 GB) y 0,018223 y 94,534 % de la de 4 bits (21,63 GB).

## Capacidades
- Generación de texto conversacional y razonamiento, con modo de pensamiento activado por defecto (las etiquetas think se pueden desactivar con `enable_thinking: false`).
- Razonamiento en varios pasos y decodificación especulativa mediante el drafter MTP incluido.
- Capacidades de código y matemáticas inherentes al modelo base Qwen3.6 (no cuantificadas en la model card).
- Etiqueta de pipeline `image-text-to-text`: el modelo base admite entrada de imagen y texto, pero la card describe estos pesos como "text-only", por lo que la multimodalidad no está garantizada en la conversión.
- Compatibilidad con plantillas de chat de `mlx-lm` 0.32.2 y servicio mediante `oMLX`.
- No se mencionan tool calling, function calling ni capacidades de agente en la información proporcionada.

## Casos de uso
- Asistente local en macOS: con `mlx_lm.chat` o `oMLX` se puede servir un MoE de 35B en memoria unificada de Apple Silicon para conversaciones multi-turno con el modo de pensamiento activado cuando se requiera razonamiento profundo.
- Generación de código asistida en el portátil: la cuantización de 8 bits conserva un 97,48 % de acuerdo top-1 con BF16 en WikiText-2, lo que la hace adecuada para autocompletado y revisión de código sin depender de la nube.
- Decodificación especulativa en producción: al habilitar `mtp_enabled = true` en `oMLX >= 0.8.6rc1` se aprovecha el drafter MTP de 905 MB para aumentar el throughput en servidores MLX.
- Prototipado de agentes de razonamiento: el modo de pensamiento por defecto permite encadenar pasos intermedios en tareas de análisis; desactivarlo acelera las respuestas directas para consultas simples.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16 en WikiText-2, chat y texto reservado, útiles para decidir entre las variantes de 3, 4, 6 y 8 bits según el presupuesto de memoria.
- Despliegue privado en entornos sin GPU: `hf download` seguido de `omlx serve --model-dir ./models` permite servir el modelo en infraestructura Mac sin exponer datos a terceros.
- Investigación sobre cuantización de MoE: la comparativa entre variantes de 3 a 8 bits sirve como referencia para estudiar la degradación de precisión en modelos de mezcla de expertos.

## Benchmarks y rendimiento
La model card publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL media, menor es mejor; acuerdo top-1), no benchmarks de tareas estándar:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Verificacion 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,73 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % | 6/7 (BF16: 7/7) |
| Xylolabs MLX 6-bit | 29,70 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % | 6/7 |
| Xylolabs MLX 4-bit | 21,63 GB | 0,018223 | 94,53 % | 0,019602 | 96,07 % | 0,033360 | 94,16 % | 6/7 |
| Xylolabs MLX 3-bit | 17,44 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % | 7/7 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 37,8 GB; la tabla publicada indica 37,73 GB para los pesos de 8 bits y 905 MB adicionales para el drafter MTP.
- Entorno objetivo: Apple Silicon con memoria unificada; no se proporcionan cifras de VRAM para GPU dedicadas.
- Con 8 bits, el modelo exige del orden de los 38 GB de memoria unificada más overhead, por lo que encaja en configuraciones de Mac con 64 GB o más; en equipos de 48 GB conviene valorar la variante de 6 bits (29,70 GB) o inferior.
- No se ha indicado compatibilidad con GPU NVIDIA ni con formatos GGUF; el despliegue está orientado a `mlx-lm` 0.32.2 y `oMLX >= 0.8.6rc1`.
- No se han publicado cifras de latencia o throughput.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.chat`, `hf download` + `omlx serve --model-dir ./models` con `mtp_enabled = true`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 35B totales / 3B activos | No disponible | KL 0,004650 en WikiText-2, 97,48 % top-1 | Apache 2.0 | MLX (mlx-lm, oMLX) |
| Xylolabs MLX 6-bit | 35B / 3B | No disponible | KL 0,005390, 97,17 % top-1 | Apache 2.0 | MLX, 29,70 GB |
| Xylolabs MLX 4-bit | 35B / 3B | No disponible | KL 0,018223, 94,53 % top-1 | Apache 2.0 | MLX, 21,63 GB |
| Qwen/Qwen3.6-35B-A3B (base BF16) | 35B / 3B | No disponible | Referencia BF16 (7/7 en la verificacion de 7 preguntas) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría (mismo tamaño y tarea) en la información proporcionada.

## Limitaciones y advertencias
- El identificador y las etiquetas apuntan a 35B totales y 3B activos, pero el recuento de parámetros no está verificado; no debe inferirse la VRAM ni el tamaño exacto de pesos a partir de él.
- La etiqueta `pipeline_tag` es `image-text-to-text`, pero la card describe los pesos como "text-only": la entrada de imagen no está garantizada en esta conversión.
- La verificación de 7 preguntas da 6/7 aciertos frente a 7/7 de BF16, lo que indica una pequeña pérdida de calidad frente al modelo original.
- Riesgo de alucinación no documentado en la información disponible.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Dependencia de librerías concretas: `mlx-lm==0.32.2` y `oMLX >= 0.8.6rc1` para el drafter MTP; no se ofrece formato GGUF para otros runtimes.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la licencia y el NOTICE del repositorio al redistribuir los pesos cuantizados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
