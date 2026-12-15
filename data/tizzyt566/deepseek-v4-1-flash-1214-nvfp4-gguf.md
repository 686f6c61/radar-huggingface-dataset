# TizzyT566/DeepSeek-V4.1-Flash-1214-NVFP4-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4-GGUF es una conversión a formato GGUF del checkpoint `LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4`, publicada por el usuario TizzyT566. El modelo subyacente pertenece a la familia DeepSeek-V4.1-Flash, una arquitectura de tipo Mixture-of-Experts (MoE) con capacidades multimodales de entrada (texto e imagen), según indica el pipeline `image-text-to-text`. El repositorio pesa 428 GB y los metadatos del Hub registran 551.880.840.304 parámetros totales.

La relevancia de esta publicación radica en que permite ejecutar un modelo de más de 550.000 millones de parámetros en llama.cpp manteniendo los pesos cuantizados en FP4 de forma bit-exacta: los expertos enrutados se conservan como NVFP4 nativo y las tablas Engram / n-gram como MXFP4 nativo, sin recalibración ni matriz de importancia. Se distribuye en tres ficheros GGUF (texto, Engram y proyector de visión) y conserva la plantilla de chat del checkpoint original.

La licencia declarada es MIT, heredada del checkpoint fuente. No obstante, el autor remite a la model card de `deepseek-ai/DeepSeek-V4.1-Flash-1214` para los términos del modelo subyacente, por lo que conviene verificar las condiciones reales antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con tablas Engram / n-gram y encoder de visión |
| Parametros totales | 551.880.840.304 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP4 (tablas Engram), BF16 (pesos densos), F32/BF16 (norms, routers, gate) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del checkpoint fuente) |
| Formato de pesos | GGUF (3 ficheros: texto 300,5 GiB, Engram 97,3 GiB, mmproj 0,9 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de gran escala. Según la información de la model card, contiene 40 capas con 384 expertos enrutados por capa, además de expertos compartidos, atención densa y capas FFN densas. Incorpora un componente denominado Engram: tablas de n-gram por capa almacenadas en un GGUF separado, junto con una puerta (*engram gate*) en FP32/BF16. Dispone también de un encoder de visión y proyector (`deepseek41v`) para entrada de imagen.

En cuanto a la conversión, el autor indica que los expertos enrutados se reempaquetaron bit-exactamente a `NVFP4` (E2M1 con escalas de bloque E4M3) y las tablas Engram a `MXFP4` (E2M1 empaquetado con escalas E8M0). Los pesos densos originales en FP8-E4M3 con escalas de bloque E8M0 32×32 se de-cuantizaron exactamente a BF16, ya que GGUF no dispone de un tipo FP8 con escalas de bloque. La conversión se realizó con llama.cpp en el commit `bbad387cf9a58ed19722e3a14ea7bdf35331f067` (2026-12-12).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (la plantilla de chat de DeepSeek-V4.1 está embebida en el GGUF de texto).
- Entrada multimodal imagen-texto: el fichero `mmproj` aporta el encoder de visión y el proyector `deepseek41v`.
- Razonamiento y generación de código: capacidades esperables en la familia DeepSeek-V4.1, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el Hub no lista idiomas).
- Recuperación mediante tablas Engram / n-gram por capa, con puerta dedicada.

## Casos de uso

- Inferencia local de un MoE de más de 550.000 millones de parámetros con llama.cpp: el formato GGUF y la preservación bit-exacta de NVFP4/MXFP4 permiten desplegar el modelo sin recalibrar, usando los tres ficheros con `llama-cli` o `llama-server`.
- Análisis de documentos con imagen: el pipeline `image-text-to-text` y el proyector `mmproj` habilitan tareas de descripción de imágenes, extracción de información de capturas o lectura de gráficos combinadas con texto.
- Asistente conversacional de largo alcance: la plantilla de chat embebida y la arquitectura MoE permiten servir conversaciones multi-turno, siempre que se verifique la ventana de contexto real (no disponible en esta ficha).
- Evaluación de fidelidad de cuantización: el repositorio sirve como referencia para comparar el comportamiento de NVFP4/MXFP4 nativo frente al checkpoint original en FP8, gracias a la conversión bit-exacta documentada.
- Investigación sobre tablas Engram / n-gram: al separar las tablas en un GGUF propio (`--ple`), se pueden estudiar o sustituir de forma independiente del resto de pesos.
- Integración en pipelines de inferencia con endpoints compatibles: el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar, aunque el despliegue real exige hardware de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros suman aproximadamente 398,7 GiB (300,5 GiB de texto + 97,3 GiB de Engram + 0,9 GiB de mmproj); el repo completo ocupa 428 GB. La inferencia requiere cargar texto y Engram conjuntamente, por lo que se necesita memoria agregada en ese orden de magnitud, repartida entre GPU y RAM del sistema.
- GPU recomendadas: no hay datos específicos en la información proporcionada; por volumen de pesos, el despliegue exige configuraciones multi-GPU de gama数据中心 (A100/H100/H200 o equivalentes) o descarga parcial a RAM.
- GPU de consumo: no cabe en una GPU consumer individual (RTX 4090, 24 GB) ni en varias sin descarga a memoria del sistema.
- Opciones de despliegue: llama.cpp (conversión realizada con su convertidor y comando `llama-cli` documentado); el tag `endpoints_compatible` indica compatibilidad con endpoints estándar. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a lo verificable:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-NVFP4-GGUF (este) | 551.880.840.304 | no disponible | MIT (heredada) | GGUF (NVFP4/MXFP4/BF16) | Conversión bit-exacta para llama.cpp |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | no disponible | checkpoint original | Modelo base de esta conversión |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Checkpoint de referencia citado en la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados en esta ficha.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Licencia: se declara MIT, pero el autor remite a los términos de `deepseek-ai/DeepSeek-V4.1-Flash-1214`; conviene revisar la licencia del modelo subyacente antes de uso comercial.
- Requisitos de memoria muy elevados (≈399 GiB de pesos): el despliegue práctico exige hardware de centro de datos o descarga parcial a RAM, con la penalización de latencia correspondiente.
- Dependencia de una versión concreta de llama.cpp (commit `bbad387cf9a58ed19722e3a14ea7bdf35331f067`): versiones anteriores pueden no soportar los tipos NVFP4/MXFP4 o la carga separada de Engram (`--ple`).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- Los pesos densos se de-cuantizan de FP8 a BF16, lo que aumenta el tamaño en disco respecto al checkpoint original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TizzyT566/DeepSeek-V4.1-Flash-1214-NVFP4-GGUF
- Modelo base (LibertAIDAI): https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Model card de referencia DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- llama.cpp: https://github.com/ggml-org/llama.cpp
