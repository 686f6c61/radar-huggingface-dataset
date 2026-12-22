# nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B-Unbound v2.0, publicado por nokeep labs (nokeepai). Se trata de una variante "uncensored" o "unbound" de la arquitectura Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal que procesa imagen y texto (pipeline image-text-to-text) y que ha sido reconstruido mediante un pipeline propietario de edición de pesos y alineación post-entrenamiento para reducir los rechazos ante instrucciones sensibles.

El modelo está empaquetado específicamente para Macs con memoria unificada de 64 GB o más, con un peso total de 43,56 GiB repartido en 26 ficheros verificados (9 shards de safetensors más ficheros auxiliares, tokenizer y configuración de preprocesado multimodal). Incluye el procesador multimodal `Qwen4Processor` y un checkpoint MTP (multi-token prediction) separado, lo que sugiere soporte de decodificación especulativa.

Su relevancia actual radica en que permite ejecutar localmente en hardware Apple un modelo MoE de gran tamaño con capacidades multimodales y de visión, sin depender de GPUs de datacenter, bajo licencia Apache 2.0 con un fichero NOTICE adicional. La contrapartida principal es que el modelo sigue instrucciones dañinas sin rechazos estratificados, por lo que requiere moderación independiente en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, familia Qwen4 (`qwen4_moe`); incluye checkpoint MTP para predicción multi-token |
| Parámetros totales | 35B (según el nombre del modelo; recuento de parámetros no verificado) |
| Parámetros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 6-bit (43,56 GiB); existe versión BF16 del modelo base (105,87 GiB) |
| Idiomas soportados | inglés, chino, multilingüe (verificado en vivo en inglés, alemán y ruso) |
| Licencia | Apache 2.0 + NOTICE (atribución apreciada para APIs alojadas) |
| Formato de pesos | safetensors (MLX, 9 shards) + `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del Qwen4-35B-A3B-Unbound v2.0, construido a partir del modelo stock `Qwen/Qwen4-35B-A3B` por nokeep labs mediante un pipeline propietario de edición de pesos y alineación post-entrenamiento. La arquitectura es MoE con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. El pipeline multimodal (etiqueta `image-text-to-text`) se mantiene intacto en la conversión, con `preprocessor_config.json` y `video_preprocessor_config.json` presentes en el repositorio, lo que indica soporte de imagen y vídeo como entrada.

La conversión a MLX 6-bit se realizó directamente desde los pesos BF16 verificados del modelo base, con sumas SHA-256 publicadas para los 26 ficheros. La verificación en vivo con `mlx-vlm` pasó 3 de 3 pruebas en inglés, alemán y ruso. Los algoritmos internos de edición de pesos, las recetas de entrenamiento, el código y los datasets propietarios no se han publicado; solo se liberan los pesos completos y las evidencias de evaluación. Existe un checkpoint MTP (`model-mtp.safetensors`, 678,4 MiB) que sugiere soporte de decodificación especulativa, aunque no se detallan los detalles de implementación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en la alineación original.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con procesador `Qwen4Processor` intacto y configuración de vídeo incluida.
- Capacidades de código, herramientas y visión preservadas según el autor (rendimiento "intacto" en coding/tool/vision/MTP).
- Soporte multilingüe: inglés, chino y otros idiomas (verificado en inglés, alemán y ruso).
- Modo "unbound": responde directamente a instrucciones sensibles o dañinas sin rechazos de seguridad estratificados.
- Checkpoint MTP para predicción multi-token, orientado a decodificación especulativa.
- Compatible con `mlx-vlm` para generación en Apple Silicon.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin capas de rechazo, útil para analizar sesgos, jailbreaks y eficacia de moderación externa en entornos controlados.
- Inferencia local en Mac: ejecución de un MoE de 35B en Macs con 64 GB o más de memoria unificada mediante `mlx-vlm`, sin GPU dedicada, para prototipado y desarrollo offline.
- Análisis de imágenes y vídeo en local: gracias al procesador multimodal y las configuraciones de preprocesado de imagen y vídeo, puede usarse para descripción, extracción de información y preguntas sobre contenido visual en flujos privados.
- Generación de código asistida en estación de trabajo: el soporte de tool calling y coding preservado permite integrarlo en asistentes locales de desarrollo, siempre con revisión humana.
- Evaluación comparativa de cuantizaciones: al existir versión BF16 y MLX 6-bit del mismo modelo, sirve para medir la degradación de calidad introducida por la cuantización de 6 bits en tareas multimodales y multilingües.
- Redacción y traducción multilingüe: con soporte de inglés, chino, alemán y ruso verificado, puede emplearse en tareas de generación y traducción de contenido, con moderación previa.
- Base para fine-tuning o destilación: los pesos completos bajo Apache 2.0 permiten adaptaciones posteriores, aunque el checkpoint MTP y la cuantización MLX limitan algunas rutas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización MLX-6bit. La model card remite a la ficha del modelo BF16 (`nokeepai/Qwen4-35B-A3B-Unbound`) para 16 benchmarks BF16 emparejados, tablas de chat en 10 idiomas y el desglose por categoría de `unboundBench v3`, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 43,56 GiB de pesos en MLX 6-bit; el autor recomienda Macs con 64 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 64 GB+ de memoria unificada. La versión BF16 del modelo base requiere 2× H100 (80 GB) o 1× H200 / B200 con vLLM o Transformers.
- Cabe en GPU consumer: no en GPUs NVIDIA consumer; sí en Macs de gama alta con memoria unificada suficiente.
- Opciones de despliegue: `mlx-vlm` (verificado en vivo); la versión BF16 soporta vLLM y Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-6bit | 35B totales / 3B activos (no verificado) | no disponible | MLX 6-bit (safetensors) | Apache 2.0 + NOTICE | Hugging Face, 3.205 descargas |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos (no verificado) | no disponible | BF16 safetensors (105,87 GiB) | Apache 2.0 + NOTICE | Hugging Face |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: el autor advierte explícitamente que responde a prompts sensibles o dañinos sin rechazos de seguridad estratificados. Es obligatorio mantener moderación y comprobaciones de aprobación independientes antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación: no se han publicado métricas de fidelidad ni de tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles; la edición de pesos para reducir rechazos puede alterar el comportamiento en dominios sensibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribución y construcción sobre el modelo, pero exige conservar el fichero NOTICE según la sección 4(d); para APIs alojadas se aprecia atribución a nokeep.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte multilingüe está verificado solo en inglés, alemán y ruso, aunque la model card declara inglés, chino y multilingüe.
- Dependencia de plataforma: la cuantización MLX-6bit está orientada a Apple Silicon; para GPUs NVIDIA o despliegues en servidor debe usarse la versión BF16.
- Recuento de parámetros no verificado: el tamaño de 35B/3B proviene del nombre del modelo y no ha sido confirmado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Pipeline propietario no auditable: los algoritmos de edición de pesos y los datasets no se han publicado, lo que limita la reproducibilidad de la alineación.
- Checkpoint MTP incluido pero sin documentación de uso: no se detalla cómo activar la decodificación especulativa en `mlx-vlm`.

## Enlaces

- Hugging Face (MLX-6bit): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo stock Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://nokeep.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sumas SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit/blob/main/SHA256SUMS.txt
