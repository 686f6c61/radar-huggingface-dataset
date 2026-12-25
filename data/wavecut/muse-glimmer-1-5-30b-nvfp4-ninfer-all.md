# WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all

## Resumen
Muse Glimmer 1.5 30B NVFP4 NInfer-all es un repositorio de inferencia para Muse Glimmer 1.5 30B, un modelo multimodal denso de 30.000 millones de parámetros desarrollado por Meta y publicado el 18 de diciembre de 2026 bajo licencia Apache-2.0. El modelo base lee texto, imágenes y vídeo, y esta ficha corresponde a una conversión comunitaria (WaveCut) del checkpoint cuantizado en NVFP4 original al formato propietario NInfer v4, todo empaquetado en un único archivo `.ninfer` de 17,98 GiB.

La conversión no reentrena ni modifica los pesos: conserva los códigos E2M1, las escalas de bloque E4M3 y los multiplicadores FP32 de las matrices de texto, los tensores MXFP8/NVFP4/BF16 de la torre de visión y el drafter DFlash2 incluido en la release. El único cambio estructural es el relleno con 64 filas cero de la tabla de tokens y de la cabeza de salida, que pasa a 202.112 entradas.

Es relevante porque permite ejecutar un modelo multimodal de 30B con contexto de 128.000 tokens en una GPU de consumo de 24 GB (RTX 4090) mediante un runtime específico, con el drafter de decodificación especulativa ya integrado en el mismo archivo. No obstante, el formato y el motor son propietarios: el checkpoint no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (torre de texto + torre de visión) con drafter DFlash2 |
| Parámetros totales | 30.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuración objetivo del runtime) |
| Tipos de cuantización | NVFP4 (E2M1 con escalas de bloque E4M3 y multiplicador FP32); torre de visión en MXFP8, NVFP4 y BF16; drafter en NVFP4 con convolución y selector BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v4); repo de 19,3 GB; archivo principal de 17,98 GiB |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30.000 millones de parámetros con codificador de visión para entradas de imagen y vídeo, distribuido por Meta en NVFP4 junto a un drafter de decodificación especulativa denominado DFlash2 (publicado aparte en `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`). El autor de la conversión no aporta datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO: toda esa información pertenece a la release original de Meta y no figura en la información disponible.

La conversión a NInfer v4 fusiona en un solo archivo el modelo de texto, la torre de visión y el drafter. Los pesos NVFP4 se mantienen tal como los almacena Meta, incluidas las escalas de entrada calibradas de los MLP; la torre de visión conserva sus matrices MXFP8 con escalas E8M0, su `fc1` NVFP4 y sus tensores BF16. La tabla de tokens y la cabeza de salida se amplían en 64 filas cero hasta 202.112 entradas. El archivo incluye el tokenizer y la plantilla de chat de la release, y el runtime admite KV cache en F16 (131.072 tokens en 1,90 GiB libres sobre 24 GB) o en formato `sk4v4` (3,61 GiB en el mismo contexto).

## Capacidades
- Generación de texto y razonamiento multimodal: entrada `image-text-to-text`, con soporte de imágenes y vídeo según la release de Meta.
- Modo de razonamiento configurable mediante `--reasoning-effort` (por ejemplo, `low`).
- Decodificación especulativa integrada con el drafter DFlash2, configurable en número de tokens por ronda (7 por defecto; 4 en las pruebas con V100).
- Descarga de tareas a formatos cuantizados adicionales del mismo autor: IQ3_XXS para GPUs de 16 GB, IQ2_S e IQ2_XS para GPUs de 12 GB.
- Ajuste de comportamiento por petición mediante `--lora` con adaptadores GGUF de pocos megabytes (por ejemplo, el adaptador "OpenUncensored" de 7,79 MB).
- Soporte de contexto largo: hasta 131.072 tokens en una sola secuencia según la documentación del runtime.
- Soporte de tool calling, function calling y modo agente: no disponible en la información proporcionada.

## Casos de uso
- Análisis de documentos largos con imágenes: el modelo admite 131.072 tokens de contexto junto a entradas visuales, por lo que puede procesar informes, contratos o expedientes con figuras y tablas en una sola petición.
- Atención en GPUs de consumo: con 17,8 GiB de pesos (incluida la torre de visión y el drafter) cabe en una RTX 4090 de 24 GB y deja margen para la KV cache, lo que permite desplegar un modelo multimodal de 30B en estaciones de trabajo.
- Generación acelerada con decodificación especulativa: el drafter DFlash2 ya incluido en el archivo permite generar tokens en paralelo (7 tokens por ronda por defecto) sin cargar un segundo modelo aparte.
- Investigación sobre cuantización y formatos de runtime: el repositorio documenta cifras de VRAM, configuraciones de KV cache (`sk4v4` frente a F16) y rendimiento por longitud de documento, útil para estudiar el compromiso entre precisión y memoria.
- Integración de extras opcionales por petición: mediante el argumento `--lora` con adaptadores GGUF se puede alternar comportamiento por solicitud sin recargar el modelo.
- Evaluación de modelos multimodal bajo licencia permisiva: el modelo base es Apache-2.0, lo que facilita su uso en prototipos y productos comerciales, siempre que se asuma la dependencia de un runtime propietario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo incluye una descripción de la configuración de pruebas (peticiones greedy con documentos de longitud variable, 128 tokens nuevos, contexto de 65.536 tokens, builds de 22 de diciembre de 2026, DFlash2 con 7 tokens por ronda y 4 en filas con V100), sin cifras de rendimiento publicadas en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: 17,8 GiB en NVFP4 con torre de visión y drafter (1,7 GiB de estos últimos). El repositorio completo ocupa 19,3 GB en disco.
- Margen de memoria en RTX 4090 (24 GB): con una secuencia y KV cache F16 de 131.072 tokens quedan 1,90 GiB libres; con `--kv-dtype sk4v4` quedan 3,61 GiB.
- GPUs compatibles declaradas: NVIDIA con CUDA; el autor ofrece la imagen Docker `cuda13.4` y `cuda12.9` para Pascal y Volta. En las pruebas se mencionan filas con tarjetas V100.
- También hay cuantizaciones más pequeñas del mismo autor: IQ3_XXS para tarjetas de 16 GB; IQ2_S e IQ2_XS para tarjetas de 12 GB.
- Opciones de despliegue: servidor `ninfer-serve` con archivo de configuración (`configs/muse-glimmer.ini`) o CLI `ninfer` para una sola petición. No hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI para el formato `.ninfer`.
- Requisitos de software: NInfer-all 2026-12-19.6 o posterior, disponible para Linux y Windows o como imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all (esta ficha) | 30B denso | 131.072 tokens (configurado en runtime) | NVFP4, MXFP8, BF16 | Apache-2.0 | NInfer v4 (propietario) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B denso | no disponible | NVFP4 | Apache-2.0 | no disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | no disponible | no disponible | Apache-2.0 | no disponible |

No hay datos de rendimiento comparativo en la información disponible para contrastar con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Dependencia total de un runtime propietario: la model card indica explícitamente que solo funciona en NInfer-all, versión 2026-12-19.6 o superior; no existe soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Formato `.ninfer` no estándar: requeriría una conversión adicional o un runtime distinto para integrarse en infraestructuras de inferencia habituales.
- Licencia: el modelo base y esta conversión son Apache-2.0, pero el uso en producción queda condicionado por la licencia y disponibilidad del runtime NInfer-all, que el autor mantiene con financiación propia según la model card.
- Idiomas soportados no disponibles: no se puede verificar la calidad multilingüe en español.
- Riesgo de alucinación y sesgos: no se publica información sobre evaluaciones de sesgo ni de fiabilidad, por lo que se desconocen.
- La conversión modifica la tabla de tokens y la cabeza de salida (64 filas cero) respecto al checkpoint original de Meta, lo que introduce una diferencia de formato frente al modelo base que conviene tener en cuenta en comparaciones.
- Requisitos de memoria altos: incluso en NVFP4 se necesitan unos 18 GiB solo para pesos, por lo que no cabe en GPUs de menos de 20 GB sin recurrir a las variantes IQ3_XXS o IQ2.
- Documentación de rendimiento incompleta: la model card describe la metodología de medición pero no publica cifras, de modo que el rendimiento real debe validarse de forma independiente.
- Descargas: el repo registra 41.435 descargas y 3 likes en el momento de la consulta, lo que indica que es una conversión comunitaria con poca validación pública.

## Enlaces
- [WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all en Hugging Face](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B-NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4)
- [Modelo: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Drafter original: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant)
- [Archivo de pesos NInfer v4](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-NVFP4-ninferall-v4.ninfer)
- [Variante sin censura en NInfer v4](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all)
- [Adaptador OpenUncensored LoRA en GGUF](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all)
- [Variante IQ3_XXS para GPUs de 16 GB](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all)
- [Variante IQ2_S para GPUs de 12 GB](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all)
- [Variante IQ2_XS para GPUs de 12 GB](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all)
- [Repositorio de NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Release 2026-12-19.6](https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.6)
- [Guía de Muse Glimmer: texto, imágenes, vídeo, drafting y formatos KV](https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html)
