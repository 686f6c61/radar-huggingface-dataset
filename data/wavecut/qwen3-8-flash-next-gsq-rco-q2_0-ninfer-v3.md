# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Q2_0 NInfer v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer, derivado por cuantización del modelo Qwen3.8-Flash-Next en su variante GSQ-RCO Q2_0 de ISTA-DASLab. Se trata de un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales, con 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token, lo que resulta en aproximadamente 6.000 millones de parámetros activos. El artefacto empaqueta los pesos en un único fichero de 41.048.606.208 bytes (38,23 GiB) con una precisión media de 2,40 bits por peso sobre los pesos del transformer.

El modelo es multimodal (image-text-to-text) e incluye una torre de visión heredada de Qwen3.5/3.6, además de un bloque MTP (multi-token prediction) y un drafter especulativo DFlash2 de incoai. El propósito del artefacto es permitir ejecutar un modelo de 125B en GPUs de consumo como RTX 3090, RTX 4090, RTX 5090 o RTX PRO 6000, gracias a la cuantización agresiva Q2_0 y a un motor de inferencia especializado que opera directamente sobre los bloques ggml sin descomprimir.

La relevancia actual radica en que demuestra la viabilidad de servir modelos MoE de gran escala en hardware de gama alta de consumo, combinando cuantización mixta por tensor, decodificación especulativa y reutilización de prefijos de prompt. No obstante, el artefacto exige una compilación específica de NInfer (rama `master` desde el commit `5395ec30b`), por lo que no es compatible con builds estándar del motor ni con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA), con proyecciones de hiperconexión |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (6B) por token; 10 de 512 expertos enrutados activos por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (expertos enrutados y mayoría de tensores), Q3_K, Q4_0, Q4_K, Q5_0, Q5_K, Q6_K, Q8_0, IQ4_XS, IQ4_NL (expertos compartidos y otras capas); BF16/FP32 para router, normas, convolución, `A_log`, `dt_bias`; Q8_0 para proyecciones de hiperconexión; media de 2,40 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer); deriva de GGUF |
| Tamano del artefacto | 41.048.606.208 bytes (38,23 GiB) |
| Torre de visión | mmproj Qwen3.5/3.6 en BF16, 27 bloques de ancho 1152, fusión de parches 2×2 sobre 2560 |
| Drafter especulativo | DFlash2 de incoai en Q4_0 GGUF (339 MB), 5 capas de ventana deslizante de ancho 2560 |
| Tabla n-gram | externa, publicada por separado (SHA-256 `dd55c289…6cc3`) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención lineal Gated DeltaNet (36 capas) con capas de atención dispersa QSA (12 capas), sobre un esqueleto MoE con 48 capas y 512 expertos enrutados cada una, de los que se activan 10 por token. Incluye proyecciones de hiperconexión, un router en BF16 y un bloque MTP (multi-token prediction) que permite la decodificación especulativa nativa. La torre de visión es la de Qwen3.5/3.6, con 27 bloques de ancho 1152 que fusionan parches 2×2 sobre la dimensión 2560 del modelo de texto, e incluye preprocesadores de imagen y vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El artefacto es una cuantización del modelo GSQ-RCO Q2_0 de ISTA-DASLab, que a su vez es una variante cuantizada del Qwen3.8-Flash-Next original. La innovación técnica destacable es el motor NInfer, que multiplica los bloques ggml en su sitio sin descomprimir, soporta hasta ocho peticiones concurrentes, reutilización de prefijos de prompt, salida estructurada y decodificación especulativa con DFlash2 (que redacta a partir de los estados ocultos del propio modelo).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (longitud exacta no disponible).
- Comprensión de imágenes y vídeo mediante la torre de visión integrada (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidad inferida de la familia Qwen; sin benchmarks publicados en la información disponible).
- Decodificación especulativa con DFlash2 para acelerar la generación.
- Soporte de salida estructurada (structured output) a través del motor NInfer.
- Reutilización de prefijos de prompt para cargas de trabajo con contexto compartido.
- Servicio concurrente de hasta ocho peticiones simultáneas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en GPUs de consumo: el artefacto cabe en 38,23 GiB, por lo que puede ejecutarse en una RTX 5090 o RTX PRO 6000, permitiendo procesar imágenes y texto en un único flujo sin infraestructura de centro de datos.
- Atención al cliente automatizada: el motor NInfer soporta hasta ocho peticiones concurrentes y reutilización de prefijos de prompt, lo que reduce el coste de prompts de sistema largos en conversaciones multi-turno.
- Generación de código asistida en local: un MoE de 6B activos con cuantización Q2_0 ofrece un equilibrio entre calidad y huella de memoria adecuado para entornos de desarrollo con una sola GPU.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o formularios combinándola con generación de texto estructurado.
- Investigación en cuantización extrema: el artefacto sirve como referencia reproducible para estudiar el impacto de 2,40 bits por peso en un MoE de 125B, con informe de conversión y sumas SHA256 incluidas.
- Despliegue de bajo coste con decodificación especulativa: el drafter DFlash2 de 339 MB acelera la generación en hardware limitado, útil para prototipos y demos interactivas.
- Análisis de vídeo ligero: los preprocesadores de imagen y vídeo incluidos permiten tareas de descripción o resumen de clips cortos en una estación de trabajo.

## Benchmarks y rendimiento

La información proporcionada incluye una única métrica de perplejidad sobre WikiText (primeros 40 KB, KV en INT8):

| Metrica | Resultado |
|---|---|
| Perplejidad WikiText (tabla n-gram propia) | 2,542153 |
| Perplejidad WikiText (tabla n-gram FP8 de Edge0) | 2,531971 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 38,23 GiB; se necesita algo más para el contexto KV y el drafter DFlash2 (339 MB), por lo que se recomienda al menos 48 GB de VRAM.
- GPU recomendadas: RTX PRO 6000 (96 GB), RTX 5090 (32 GB, insuficiente para el fichero completo sin offload), RTX 4090 (24 GB, requiere offload a host), RTX 3090 (24 GB, requiere offload a host).
- El etiquetado del autor menciona explícitamente RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000, lo que sugiere soporte con offload de expertos a host en las GPUs de 24 GB.
- Opciones de despliegue: exclusivamente NInfer (rama `master` desde el commit `5395ec30b` o posterior); los builds estándar de NInfer rechazan estos ficheros. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO Q2_0 NInfer v3 (este) | 125B | ~6B | no disponible | qwen-community-license-1.0 | `.ninfer` / NInfer |
| ISTA-DASLab Qwen3.8-Flash-Next GSQ-RCO GGUF (base) | 125B | ~6B | no disponible | qwen-community-license-1.0 | GGUF / llama.cpp y derivados |
| Qwen3.8-Flash-Next original | 125B | ~6B | no disponible | qwen-community-license-1.0 | safetensors / transformers |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer `master` desde el commit `5395ec30b`; los builds estándar rechazan el fichero.
- La cuantización a 2,40 bits por peso puede degradar la calidad en tareas sensibles; la perplejidad reportada es solo sobre los primeros 40 KB de WikiText y no es representativa de todos los dominios.
- La tabla n-gram es externa y debe descargarse por separado; sin ella el modelo carece de ese componente.
- La licencia qwen-community-license-1.0 impone restricciones que deben revisarse antes de uso comercial; el campo `license: other` en los metadatos obliga a consultar el fichero LICENSE incluido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada; no se debe asumir una ventana concreta sin verificarla en el repositorio base.
- El artefacto depende de hardware con suficiente VRAM o de offload a host, lo que puede degradar la latencia.
- El proyecto NInfer se financia mediante patrocinio y podría no tener soporte a largo plazo.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Tabla n-gram FP8 de Edge0: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Contacto del autor: https://selit.ski/#contact
- Paper referencia 1: arxiv:2604.18556
- Paper referencia 2: arxiv:2605.00649
