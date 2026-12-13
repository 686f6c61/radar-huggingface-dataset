# Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128

## Resumen

Qwen4-35B-A3B-HyperQwen-int4-g128 es una conversión cuantizada del modelo multimodal Qwen4-35B-A3B del equipo Qwen, publicada por el usuario Pentium95. Se trata de un checkpoint empaquetado para el stack de inferencia HyperQwen (syv-ai) en el que los expertos enrutados del bloque MoE se almacenan en int4 GPTQ con grupo de 128, en lugar del formato NVFP4 que usa la conversión original de HyperQwen. El objetivo es reducir el peso en VRAM lo suficiente como para que el modelo quepa en una única tarjeta de 24 GB, como una RTX 3090 o una RTX 4090.

El modelo base es un transformer de mezcla de expertos con capacidades de imagen y texto (pipeline image-text-to-text), con 56.823.261.843 parámetros totales según los safetensors del repositorio, aunque la nomenclatura del nombre (35B-A3B) sugiere un esquema de aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos por token. La conversión mantiene en int8 las capas densas y el LM head, en NVFP4 el embedding y la capa MTP, e incorpora una torre de visión en bf16, además de una tabla PLE n-gram en FP8 y un sidecar int4 para las proyecciones GDN.

La relevancia de esta ficha es práctica: demuestra el estado del arte de las técnicas de cuantización mixta (GPTQ por grupo, NVFP4, int8 selectivo) aplicadas a un MoE multimodal de gran tamaño para llevarlo a hardware de consumo. La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 42,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Qwen4-35B-A3B con capas densas, expertos enrutados, capa MTP, torre de vision y proyecciones GDN |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura del base: 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados int4 GPTQ simetrico, grupo 128, sin act-order; capas densas y LM head int8; embedding NVFP4; capa MTP NVFP4 (expertos); tabla PLE n-gram FP8; sidecar int4 para proyecciones GDN; torre de vision bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HyperQwen) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal del equipo Qwen, con una torre de visión separada y una capa MTP (multi-token prediction) que permite decodificacion especulativa. Esta ficha no reentrena el modelo: solo recuantiza los pesos. La conversión usa GPTQModel 7.14 en modo 4 bits simetrico sin act-order, calibrado con enrutamiento real sobre aproximadamente 600.000 tokens de un corpus mixto que incluye páginas de documentos como imágenes, chats agénticos, prosa y código.

El resto del empaquetado sigue el esquema de HyperQwen: capas densas y LM head en int8, embedding en NVFP4, expertos de la capa MTP en NVFP4, tabla PLE n-gram en FP8, sidecar int4 para las proyecciones GDN y torre de visión en bf16. Los expertos int4 ocupan 15,5 GiB frente a los 16,9 GiB de la variante NVFP4. La calidad medida como NLL por token sobre un conjunto de evaluación mixto es 1,9111, frente a 1,8991 de los expertos NVFP4, es decir, una degradación de aproximadamente 0,012 puntos. La variante con grupo 64, más cercana a NVFP4 a cambio de 0,46 GiB adicionales, se publica en un repositorio hermano.

## Capacidades

- Generacion de texto y razonamiento en un modelo de gran tamano con arquitectura MoE.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en bf16.
- Decodificacion especulativa mediante la capa MTP incluida en el checkpoint.
- Soporte de conversaciones agénticas segun el corpus de calibracion empleado (chats agénticos).
- Generacion de codigo y prosa (presentes en el corpus de calibracion).
- Capacidades multilingues: no disponible en la informacion.
- Tool calling / function calling: no disponible en la informacion.
- Modo thinking con etiquetas think: no disponible en la informacion.

## Casos de uso

- Despliegue local en una sola GPU de 24 GB: el checkpoint está pensado para caber en una RTX 3090 o RTX 4090, lo que permite ejecutar un MoE multimodal de gran tamano en una estación de trabajo sin multi-GPU.
- Asistente multimodal de escritorio: al conservar la torre de visión en bf16, puede procesar capturas, páginas de documentos o imágenes junto con texto en un flujo conversacional local.
- Procesamiento de documentos escaneados: el corpus de calibracion incluye páginas de documentos como imágenes, por lo que el modelo es adecuado para tareas de extraccion y resumen sobre documentos visuales.
- Generacion de código asistida en local: el checkpoint conserva el LM head en int8 y los expertos en int4, lo que permite integrarlo en editores o pipelines de desarrollo sin depender de la nube.
- Prototipado de agentes: la capa MTP y el soporte de chats agénticos en la calibracion lo hacen util para experimentar con razonamiento multi-paso y decodificacion especulativa.
- Evaluacion de cuantizacion: sirve como referencia para comparar la pérdida de calidad de int4 GPTQ grupo 128 frente a NVFP4 (NLL 1,9111 frente a 1,8991) en cargas multimodales reales.
- Servicio de inferencia con HyperQwen: se puede levantar con `MODE=mtp` y `VISION=1` usando el parche `moe-int4-experts` del PR syv-ai/HyperQwen#521.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de calidad proporcionado es la NLL por token sobre un conjunto de evaluación mixto:

| Metrica | int4 GPTQ g128 (este modelo) | NVFP4 (conversion HyperQwen) |
|---|---|---|
| NLL por token (eval mixto) | 1,9111 | 1,8991 |
| Peso de expertos | 15,5 GiB | 16,9 GiB |

## Requisitos de hardware

- VRAM estimada: diseñado para una única tarjeta de 24 GB (RTX 3090, RTX 4090). El repositorio ocupa 42,6 GB en disco, pero el empaquetado HyperQwen reduce el peso en VRAM para caber en 24 GB.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) como objetivo principal; no se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB según el autor.
- Despliegue: requiere el parche `moe-int4-experts` (`INT4_PB_WO`, Marlin WNA16) de HyperQwen, PR syv-ai/HyperQwen#521. Arranque con `MODE=mtp MODEL=<directorio> bash qwen4/serve.sh`; para imágenes, añadir `VISION=1`.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HyperQwen-int4-g128 (este) | 56,8B totales (safetensors) | no disponible | int4 GPTQ g128 + int8 + NVFP4 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-HyperQwen-int4-g64 | no disponible | no disponible | int4 GPTQ g64, 0,46 GiB mas | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nomenclatura) | no disponible | bf16 original | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion int4 introduce una pérdida de calidad medible: NLL 1,9111 frente a 1,8991 de NVFP4, y la variante g64 queda más cerca del original.
- Requiere un parche específico de HyperQwen (`moe-int4-experts`, PR #521); no funciona con un servidor vLLM o TGI estándar sin ese soporte.
- El autor advierte que sin `VISION=1` la torre de visión se omite, por lo que hay que configurar el arranque correctamente para tareas de imagen.
- Riesgo de alucinacion: no documentado en la informacion; aplicable el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponibles en la informacion.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache-2.0, heredada del modelo base, lo que permite uso comercial con las condiciones de dicha licencia.
- Repositorio con muy pocas descargas (58) y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial del equipo Qwen.
- El nombre del modelo (35B-A3B) y el recuento real de safetensors (56,8B) no coinciden; conviene verificar el esquema de parametros activos antes de dimensionar el hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g128
- Variante grupo 64: https://huggingface.co/Pentium95/Qwen4-35B-A3B-HyperQwen-int4-g64
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
- PR del parche int4: https://github.com/syv-ai/HyperQwen/pull/521
- Equipo Qwen: https://huggingface.co/Qwen
