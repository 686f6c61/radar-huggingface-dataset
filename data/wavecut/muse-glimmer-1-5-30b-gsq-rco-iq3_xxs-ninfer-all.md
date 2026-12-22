# WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all es una conversión al formato propietario NInfer v4 de un modelo multimodal de 30.000 millones de parámetros desarrollado por Meta, que procesa texto, imágenes y vídeo. El artefacto lo publica WaveCut y parte del empaquetado GSQ-RCO IQ3_XXS de ISTA-DASLab, que cuantiza el modelo base a una media de 3,00 bits por peso mediante 13 formatos ggml elegidos matriz a matriz.

El paquete es singular porque integra en un único archivo los pesos de texto cuantizados, la torre de visión de Meta y un borrador DFlash2 para decodificación especulativa, con un tamaño de 15,13 GiB. Su objetivo es ejecutar un modelo de 30B con capacidad de visión y contexto de 131.072 tokens en GPU de consumo de 16 GB, algo que la variante NVFP4 del mismo modelo solo logra en tarjetas de 24 GB.

Su relevancia es práctica: demuestra que la cuantización mixta agresiva (3 bits de media) permite despliegues multimodales de largo contexto en hardware asequible, a cambio de una pérdida medible de calidad (NLL de 1,9545 frente a 1,7407 en la variante NVFP4). La contrapartida es una dependencia fuerte del runtime NInfer-all, que no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), con torre de visión y borrador DFlash2 para decodificación especulativa |
| Parametros totales | 30.000 millones (modelo base denso) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (con imágenes) |
| Tipos de cuantizacion | IQ3_XXS GSQ-RCO, precisión mixta de 3,00 bits por peso de media, 13 formatos ggml seleccionados matriz a matriz |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (`.ninfer`, 15,13 GiB); el GGUF de origen está en ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Muse Glimmer 1.5 30B de Meta, un transformer denso de 30.000 millones de parámetros con codificador de visión que acepta entradas de texto, imagen y vídeo (pipeline `image-text-to-text`). El artefacto añade dos componentes: la torre de visión de Meta, tomada de su publicación NVFP4, y un borrador DFlash2 que habilita decodificación especulativa para acelerar la generación.

La cuantización procede de ISTA-DASLab, que aplica GSQ-RCO con 13 formatos ggml asignados matriz por matriz hasta alcanzar 3,00 bits por peso de media. WaveCut convierte después ese GGUF al formato NInfer v4, que empaqueta pesos de texto, torre de visión y borrador en un solo archivo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo de esfuerzo configurable (la evaluación de ISTA-DASLab se realizó con `reasoning effort` en `xhigh`).
- Comprensión de imágenes y vídeo mediante la torre de visión integrada.
- Contexto largo de hasta 131.072 tokens con entradas multimodales.
- Decodificación especulativa con el borrador DFlash2, activada por defecto para una sola petición.
- Capacidades de código y matemáticas avanzadas, evidenciadas por los resultados en LiveCodeBench v6, AIME25 y GPQA-Diamond.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 131.072 tokens combinando texto e imágenes, lo que permite resumir informes extensos con gráficos o tablas escaneadas en una sola pasada.
- Atención al cliente multimodal: admite conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con contexto suficiente para mantener el hilo de la conversación.
- Generación de código en producción: los resultados en LiveCodeBench v6 (91,62) lo hacen adecuado para asistencia de programación, siempre que se integre a través del runtime NInfer-all.
- Razonamiento matemático y científico: los resultados en AIME25 (98,96) y GPQA-Diamond (90,40) lo sitúan como candidato para resolución de problemas de nivel experto en entornos de investigación.
- Despliegue en estaciones de trabajo con GPU de 16 GB: es la única variante del modelo que cabe en tarjetas como RTX 4060 Ti de 16 GB o RTX 4080, con 12,4 GiB de VRAM para pesos más 2,5 GiB de memoria de host para la tabla de tokens.
- Inferencia de bajo coste en RTX 3090 o 4090: con prompts de 4.096 tokens alcanza 91,2 tok/s en decodificación y 193,1 tok/s con borradores en una RTX 4090, con tiempos de primer token de 1,3 s.
- Procesamiento por lotes de prompts largos: en RTX 5090 con prompts de 64.000 tokens mantiene 123,2 tok/s de decodificación, adecuado para análisis masivo de documentos.

## Benchmarks y rendimiento

Resultados del GGUF de origen medidos por ISTA-DASLab en llama.cpp con `reasoning effort` en `xhigh`:

| Benchmark | Este modelo (IQ3_XXS) | Base BF16 |
|---|---|---|
| AIME25 | 98,96 | 100,00 |
| GPQA-Diamond | 90,40 | 90,74 |
| LiveCodeBench v6 | 91,62 | No disponible |

Comparación de rendimiento entre este artefacto y la variante NVFP4 del mismo modelo:

| Metrica | IQ3_XXS (este) | NVFP4 |
|---|---|---|
| NLL medio en 2.309 tokens de WikiText (menor es mejor) | 1,9545 | 1,7407 |
| RTX 4090, prompt de 4.096 tokens: primer token / decodificación / con borradores | 1,3 s / 91,2 tok/s / 193,1 tok/s | 1,7 s / 68,1 tok/s / 173,4 tok/s |
| RTX 4090, prompt de 64.000 tokens | 20,8 s / 85,7 tok/s / 172,3 tok/s | 28,6 s / 64,9 tok/s / 185,3 tok/s |
| RTX 5090, prompt de 4.096 tokens | 0,95 s / 134,3 tok/s / 273,6 tok/s | 0,42 s / 117,2 tok/s / 280,7 tok/s |
| RTX 5090, prompt de 64.000 tokens | 16,0 s / 123,2 tok/s / 241,9 tok/s | 8,1 s / 108,8 tok/s / 265,7 tok/s |

## Requisitos de hardware

- VRAM para pesos: 12,4 GiB (incluye torre de visión y borrador), más 2,5 GiB de memoria de host para la tabla de tokens.
- Tarjeta mínima: 16 GB para contexto completo de 131.072 tokens con imágenes (frente a 24 GB de la variante NVFP4).
- GPU recomendadas: RTX 4090, RTX 5090, RTX 3090, Tesla V100, RTX PRO 6000 y A100; en RTX 3090 y 4090 los prompts son entre un 34 % y un 37 % más rápidos que en NVFP4.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-22.1 o posterior, en Linux o Windows, o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: en RTX 4090 con prompt de 4.096 tokens, 1,3 s hasta el primer token y 91,2 tok/s de decodificación (193,1 tok/s con borradores); en RTX 5090, 0,95 s y 134,3 tok/s (273,6 tok/s con borradores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Este artefacto (IQ3_XXS NInfer) | 30B denso | 131.072 | 3,00 bits de media | 12,4 GiB | Apache 2.0 | NInfer-all |
| Muse-Glimmer-1.5-30B-NVFP4-NInfer-all | 30B denso | 131.072 | NVFP4 (4 bits) | 17,8 GiB | Apache 2.0 | NInfer-all |
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all | 30B denso | 131.072 | NVFP4 (4 bits) | No disponible | Apache 2.0 | NInfer-all |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (ISTA-DASLab) | 30B denso | 131.072 | IQ3_XXS GGUF | No disponible | Apache 2.0 | llama.cpp |

La variante NVFP4 predice mejor texto plano (NLL 1,7407 frente a 1,9545) y lee prompts aproximadamente el doble de rápido en tarjetas Blackwell, pero exige 24 GB de VRAM. Este artefacto gana en requisitos de memoria y en velocidad de prompt en RTX 3090, 4090 y Tesla V100.

## Limitaciones y advertencias

- Pérdida de calidad medible: el NLL de 1,9545 frente a 1,7407 de NVFP4 indica una degradación perceptible en la predicción de texto derivada de la cuantización a 3 bits.
- Dependencia total del runtime: solo funciona con NInfer-all 2026-12-22.1 o posterior; no hay soporte para llama.cpp, vLLM, Ollama ni TGI.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos de razonamiento con modo `xhigh` tienden a generar cadenas de pensamiento largas que pueden aumentar el coste por petición.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el GGUF de origen tienen sus propias condiciones que deben verificarse.
- En RTX 5090 y RTX PRO 6000, la variante NVFP4 es más rápida en lectura de prompts; este artefacto solo supera a NVFP4 en velocidad de escritura con borradores a partir de 64.000 tokens en algunas GPU.
- El proyecto NInfer-all depende de financiación externa del autor, lo que supone un riesgo de continuidad para despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Publicación NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante NVFP4 en NInfer-all: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Variante sin rechazos: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-NInfer-all
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de Muse Glimmer: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq3_xxs
- Papers referenciados: arxiv:2604.18556 y arxiv:2605.00649
