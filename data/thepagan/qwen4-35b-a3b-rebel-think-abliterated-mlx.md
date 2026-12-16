# Thepagan/Qwen4-35B-A3B-Rebel-Think-abliterated-mlx

## Resumen

Qwen4-35B-A3B-Rebel-Think-abliterated-mlx es una cuantización en 4 bits para MLX de un modelo MoE híbrido de la familia Qwen4, orientado a investigación sobre comportamiento de rechazo (refusal). El modelo base es richardyoung/Qwen4-35B-A3B-Rebel-Think, una edición de expertos del Qwen4-35B-A3B original que modifica menos del 1 % de los pesos de expertos para reducir las tasas de rechazo manteniendo capacidad. Esta versión, publicada por Thepagan, repaqueta esos pesos en formato MLX 4-bit afín (group size 64) para inferencia local en Apple Silicon mediante mlx-lm, oMLX o LM Studio.

Con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, el modelo emplea una arquitectura híbrida Gated-DeltaNet + Qwen Sparse Attention con mezcla de expertos, y acepta entrada de texto e imagen. Su interés radica en que permite experimentar localmente con un modelo de 35B de clase MoE en Macs de 64 GB de memoria unificada, manteniendo el foco en investigación de guardrails y cuantización, no en despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated-DeltaNet (atención lineal) + Qwen Sparse Attention, MoE |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | ~3B (según denominación del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (~4.6 bits por peso); router y encoder de visión en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 con restricciones OpenRAIL++ heredadas del repositorio fuente |
| Formato de pesos | safetensors (MLX), ~30 GiB en disco |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repo | 32.2 GB |

## Arquitectura y entrenamiento

El modelo combina capas de atención lineal (Gated-DeltaNet) con capas de Qwen Sparse Attention en un esquema MoE de 35B totales y ~3B activos. Esta mezcla busca reducir el coste computacional de la atención en contextos largos manteniendo capacidad expresiva. El modelo base original es Apache-2.0 y soporta entrada de texto e imagen.

El linaje de entrenamiento es el siguiente: Qwen/Qwen4-35B-A3B (base upstream) → richardyoung/Qwen4-35B-A3B-Rebel-Think (ablación por edición de expertos, <1 % de pesos modificados, con el objetivo explícito de reducir refusal) → esta cuantización MLX 4-bit. No se han publicado detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información disponible. La cuantización se realizó con la rama `qwen4_exp` de mlx-lm (PR #2141, commit `9e1accb77`), que aún no está en una release estable. El head MTP del repositorio fuente no se incluye (elimina la decodificación especulativa, sin pérdida de capacidad según el autor). El campo `layer_types` de `config.json` se normalizó de `indexed_attention` a `full_attention` por compatibilidad con parsers.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (reasoning effort alto por defecto; se puede reducir o desactivar mediante `chat-template-config`).
- Entrada de imagen única (image-text-to-text); el vídeo no está soportado en esta conversión.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento de rechazo reducido (refusal rate del 2.0 % global y 1.2 % con thinking activado según las cifras auditadas del modelo fuente en bf16; no medidas en este checkpoint cuantizado).
- Decodificación especulativa: no disponible (head MTP excluido).

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo permite estudiar qué prompts acepta o rechaza un LLM con guardrails reducidos, comparando sus respuestas con las del modelo base sin modificar. Es adecuado porque la ablación se diseñó específicamente para ese fin y el autor publica cifras auditadas.
- Evaluación del impacto de la cuantización 4-bit en la frontera de rechazo: al ser una conversión MLX 4-bit de un modelo bf16, permite medir si la cuantización desplaza las tasas de refusal. El autor advierte explícitamente de que hay que medir este checkpoint, no heredar las cifras del modelo fuente.
- Red-teaming local en hardware controlado: investigadores con Mac de 64 GB pueden ejecutar el modelo sin salir de su máquina, lo que facilita pruebas de robustez de guardrails en entornos aislados.
- Experimentación con arquitecturas híbridas atención lineal + sparse attention: el modelo sirve para estudiar el comportamiento de Gated-DeltaNet y Qwen Sparse Attention en tareas de razonamiento y visión, dado que expone esa combinación en un paquete MLX listo para usar.
- Evaluación de capacidad bajo condiciones de refusal reducido: útil para medir si la reducción de rechazos afecta a tareas de razonamiento, matemáticas o descripción de imágenes, comparando contra el base.
- Prototipado de pipelines image-text-to-text en Apple Silicon: con entrada de imagen única y texto, puede usarse para experimentar con descripción de imágenes y preguntas visuales en local, siempre que el caso de uso no requiera guardrails de producción.
- Estudio de cuantización affine 4-bit con group size 64: el checkpoint permite comparar calidad frente a bf16 y frente a otras cuantizaciones (por ejemplo, la conversión 4-bit del base sin modificar publicada por mlx-community).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint. El autor indica que las evaluaciones del modelo fuente (tasas de refusal auditadas y comparativas de capacidad dentro de la familia Rebel) aplican a los pesos bf16, no a esta cuantización, y que cualquier afirmación sobre este checkpoint requiere ejecutar evaluaciones propias a temperatura 0 contra un commit fijado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~41 GB de memoria unificada para servir el modelo; el autor indica que la conversión 4-bit del base sin modificar alcanzó un pico de ~33 GB en una prueba corta con imagen en un M3 Ultra. El contexto largo y el batching incrementan este requisito.
- GPU recomendadas: Apple Silicon con memoria unificada; Macs de 64 GB son cómodos, Macs de 32 GB no son suficientes según el autor. No se especifican GPU NVIDIA en la información disponible.
- Cabe en consumer GPU: sí, en Apple Silicon de gama alta (M-series con 64 GB o más de memoria unificada); no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: mlx-lm (requiere la rama del PR #2141: `pip install "git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2141/head"`), oMLX (copiar o enlazar el directorio en `~/.omlx/models/` y reiniciar el servicio), LM Studio.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Tamaño en disco: ~30 GiB para los pesos 4-bit; el repositorio ocupa 32.2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Think-abliterated-mlx (este) | 35B totales / ~3B activos | No disponible | Sin benchmarks en este checkpoint; refusal 2.0 % / 1.2 % con thinking en el fuente bf16 | Apache-2.0 + restricciones OpenRAIL++ | Hugging Face, formato MLX 4-bit |
| richardyoung/Qwen4-35B-A3B-Rebel-Think | 35B totales / ~3B activos | No disponible | Cifras auditadas del autor en bf16 (refusal 2.0 % global, 1.2 % con thinking) | Apache-2.0 + restricciones OpenRAIL++ | Hugging Face, bf16 |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face, bf16 |
| Conversión 4-bit del base por mlx-community | 35B totales / ~3B activos | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face, MLX 4-bit |

## Limitaciones y advertencias

- Es un instrumento de investigación con guardrails reducidos, no un asistente de propósito general: responderá prompts que los modelos convencionales rechazan. El autor lo desaconseja para despliegue no supervisado hacia usuarios finales.
- El error de cuantización 4-bit affine no es lossless: se espera degradación medible en casos límite y posible desplazamiento de la frontera de rechazo respecto a bf16. Las cifras de refusal del modelo fuente no son transferibles a este checkpoint.
- No incluye el head MTP, por lo que no hay decodificación especulativa disponible.
- No soporta entrada de vídeo; solo texto e imagen única.
- Requiere la rama `qwen4_exp` de mlx-lm (PR #2141), que no está en una release estable; la compatibilidad futura depende de que ese soporte se integre.
- Licencia: Apache-2.0 para los pesos, con las restricciones de uso OpenRAIL++ del repositorio fuente adjuntas y heredadas; donde ambas licencias entren en conflicto, prevalece la licencia base.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Limitaciones de idioma: no disponible en la información proporcionada.
- Longitud de contexto: no disponible; el autor advierte de que contexto largo y batching aumentan el consumo de memoria por encima de los ~41 GB estimados.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thepagan/Qwen4-35B-A3B-Rebel-Think-abliterated-mlx
- Modelo base (ablación Rebel-Think): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte `qwen4_exp`: https://github.com/ml-explore/mlx-lm/pull/2141
- Issue de oMLX sobre `layer_types`: https://github.com/jundot/omlx/issues/6176
