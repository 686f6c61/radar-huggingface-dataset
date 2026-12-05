# schift-io/Qwen4-35B-A3B-schift-patched-FP8

## Resumen

Qwen4-35B-A3B-schift-patched-FP8 es una cuantización en FP8 publicada por schift-io a partir del modelo Qwen4-35B-A3B de Qwen. Se trata de una variante "patched" del modelo base, con arquitectura mezcla de expertos (MoE) de 35 mil millones de parámetros totales, de los cuales aproximadamente 3 mil millones están activos por token. El modelo mantiene capacidades multimodales, ya que se clasifica en el pipeline image-text-to-text, es decir, acepta imágenes y texto como entrada para generar texto.

La relevancia de esta ficha radica en la combinación de un modelo MoE eficiente (solo 3B de parámetros activos) con cuantización FP8, lo que reduce significativamente los requisitos de VRAM y mejora el throughput de inferencia en hardware compatible. Los tags indican capacidad de razonamiento (reasoning) y soporte para coreano e inglés. No obstante, la información disponible en la model card es muy limitada: no se han publicado benchmarks, detalles de entrenamiento ni datos de rendimiento, por lo que varias secciones de esta ficha indican datos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal) |
| Parámetros totales | 35B (aproximados, según denominación) |
| Parámetros activos | 3B (aproximados, según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 |
| Idiomas soportados | coreano (ko), inglés (en), según tags |
| Licencia | Apache 2.0 (según tags; la model card indica "no disponible") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe de su modelo base, Qwen/Qwen4-35B-A3B. Se trata de una arquitectura transformer con mezcla de expertos (MoE), en la que por cada token solo se activan unos 3 mil millones de parámetros del total de 35 mil millones, lo que permite combinar la capacidad de un modelo grande con la latencia y coste de uno pequeño. La etiqueta image-text-to-text indica que incorpora un componente de visión para procesar imágenes junto con texto.

Esta variante de schift-io aplica una cuantización FP8 ("patched"), presumiblemente con parches o correcciones sobre la implementación original para compatibilidad con infraestructuras de inferencia. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre los detalles de los parches aplicados por schift-io.

## Capacidades

- Generación de texto en inglés y coreano, según los tags del repositorio.
- Comprensión multimodal: acepta imágenes y texto como entrada (pipeline image-text-to-text).
- Razonamiento: el tag "reasoning" sugiere soporte de razonamiento, posiblemente mediante etiquetas think, aunque la model card no lo detalla.
- Arquitectura MoE con activación de ~3B de parámetros, adecuada para inferencia eficiente.
- No hay información disponible sobre soporte de tool calling, function calling, capacidades de agentes, código o matemáticas.

## Casos de uso

- Atención al cliente en coreano e inglés: gracias al soporte bilingüe indicado en los tags, podría gestionar conversaciones multi-turno con costes de inferencia reducidos por la MoE.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite enviar capturas de pantalla, gráficos o documentos escaneados junto con instrucciones en texto para extraer información o generar descripciones.
- Asistentes de razonamiento: el tag "reasoning" sugiere utilidad en tareas que requieren descomposición de problemas, como resolución de dudas técnicas o análisis lógico.
- Despliegue en infraestructura con GPU modernas: la cuantización FP8 reduce la VRAM necesaria, siendo adecuado para servidores con GPUs compatibles con FP8 (H100, H200, L4).
- Chatbots con coste por token optimizado: al activar solo ~3B de parámetros por token, el throughput y el coste por consulta mejoran frente a modelos densos equivalentes de 35B.
- Generación de contenido bilingüe: redacción, resumen o traducción entre coreano e inglés en flujos de trabajo editoriales o de marketing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Como referencia aproximada, un modelo MoE de 35B en FP8 requeriría del orden de 35-40 GB de VRAM para alojar todos los pesos, aunque los parámetros activos por token (~3B) permiten una inferencia relativamente rápida.
- GPUs recomendadas: hardware compatible con FP8, como NVIDIA H100, H200 o L4; no disponible una lista oficial.
- Consumer GPU: probablemente no cabe en GPUs de consumo de 24 GB (RTX 4090) si se cargan los 35B completos en FP8; no disponible confirmación oficial.
- Opciones de despliegue: compatible con la librería transformers y formato safetensors con "endpoints_compatible". No hay datos sobre soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Cuantización | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-schift-patched-FP8 | 35B | 3B | no disponible | FP8 | Apache 2.0 (según tags) |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | BF16 (presumido) | no disponible |
| Qwen3-30B-A3B (referencia de categoría similar) | 30B | 3B | 128K | BF16/FP8/GGUF | Apache 2.0 |

Nota: los datos de los modelos de comparación distintos del de esta ficha son aproximados y deben verificarse en sus model cards oficiales.

## Limitaciones y advertencias

- La model card es muy escasa: no incluye benchmarks, instrucciones de uso, detalles de los parches aplicados ni ejemplos, lo que dificulta evaluar el modelo antes de desplegarlo.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que carece de validación por parte de la comunidad.
- Al ser una cuantización FP8 de terceros, pueden existir degradaciones de calidad respecto al modelo base en precisión FP16/BF16 que no están documentadas.
- Riesgo de alucinación: inherente a los grandes modelos de lenguaje; no hay datos específicos disponibles.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: los tags indican Apache 2.0, que permite uso comercial, pero la model card indica "licencia no disponible", por lo que conviene verificar la licencia efectiva antes de uso comercial.
- Soporte de idiomas limitado a lo indicado en tags (coreano e inglés); el rendimiento en castellano no está documentado.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/schift-io/Qwen4-35B-A3B-schift-patched-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
