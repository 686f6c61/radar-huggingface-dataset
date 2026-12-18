# WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all

## Resumen

Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all es un artefacto GGUF cuantizado de forma mixta del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de 35 000 millones de parámetros totales y unos 3 000 millones activos por token, desarrollado originalmente por Qwen y cuantizado por QUASAR-QAT. La versión que nos ocupa la publica el usuario WaveCut y está empaquetada específicamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por iamwavecut; no funciona con las builds estándar de NInfer.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, ocho de ellos más un experto compartido activos por token, además de un tower de visión, un bloque MTP (multi-token prediction) y proyecciones de n-gramas (PLE). El artefacto ocupa 15,0 GB en el repositorio (13,93 GiB de pesos) y está pensado para ejecutarse en GPU de consumo como la RTX 4090, gracias a una cuantización agresiva IQ2_S/IQ2_XS/IQ3_XXS por tensor y a mecanismos de decodificación especulativa (MTP afinado y DFlash2).

Su relevancia radica en que demuestra que un MoE multimodal de 35B puede caber en una GPU de 24 GB con calidad razonable mediante QAT (entrenamiento consciente de cuantización) y precisión mixta por tensor, aunque a costa de depender de un motor de inferencia muy específico y con soporte limitado fuera de su ecosistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 + 1 experto compartido activos por token, tower de visión, bloque MTP |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_S, IQ2_XS, IQ3_XXS, Q2_K, Q4_K, Q4_XS, Q5_K, Q6_K, Q8_0, IQ4_NL, BF16, FP32 (precisión mixta por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una arquitectura híbrida poco habitual: 30 de sus 40 capas emplean Gated DeltaNet (una variante de atención lineal con estado recurrente) y solo 10 usan atención dispersa QSA (Query Sparse Attention). Cada capa contiene 256 expertos enrutados, de los que se activan ocho por token más un experto compartido, lo que da unos 3B de parámetros activos sobre 35B totales. Incluye además un tower de visión para entrada imagen-texto, un bloque MTP para decodificación especulativa y proyecciones de n-gramas (PLE) para mejorar la representación de tokens.

El artefacto de WaveCut parte del GGUF cuantizado por QUASAR-QAT, que aplica entrenamiento consciente de cuantización (QAT) para que los pesos cuantizados mantengan calidad cercana al modelo original. La precisión es mixta por tensor: los expertos enrutados usan IQ2_XS, IQ2_S, IQ3_XXS y Q2_K según capa y proyección; los expertos compartidos van en Q8_0; las capas de atención dispersa mezclan Q4_XS, Q5_K, Q6_K y Q8_0 con key/value en BF16; las capas Gated DeltaNet usan Q4_XS a Q8_0 con proyecciones a/b en BF16; routers y proyecciones PLE quedan en BF16. El bloque MTP se sustituye por el MTP afinado de fussraider (revisión 4c996a07) y se añade DFlash2 de OceanZ como drafter adicional. El tower de visión se incluye en BF16 (0,9 GB) con los preprocesadores de imagen y vídeo de la release.

## Capacidades

- Generación de texto y razonamiento multi-turno con arquitectura MoE de activación dispersa.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`) mediante tower de visión en BF16.
- Procesamiento de vídeo, según los preprocesadores incluidos en la release.
- Decodificación especulativa integrada mediante bloque MTP afinado y drafter DFlash2, orientada a acelerar la generación en GPU de consumo.
- Capacidades de agente y razonamiento multi-paso implícitas en la arquitectura Qwen4, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en RTX 4090: el artefacto está dimensionado para caber en 24 GB de VRAM (13,93 GiB de pesos más overhead), permitiendo ejecutar un MoE de 35B con visión en una GPU de consumo sin depender de la nube.
- Prototipado de asistentes con imagen: el tower de visión en BF16 y los preprocesadores de imagen/vídeo permiten construir demos de descripción de imágenes, OCR o análisis de vídeo en local.
- Investigación sobre cuantización QAT: el artefacto sirve como caso de estudio de precisión mixta por tensor (IQ2_S/IQ2_XS/IQ3_XXS/Q2_K) y de cómo afecta a la calidad frente al modelo original.
- Evaluación de decodificación especulativa: los drafters MTP y DFlash2 incluidos permiten medir el impacto de la decodificación especulativa en throughput sobre hardware consumer.
- Experimentación con arquitecturas híbridas Gated DeltaNet + atención dispersa: útil para investigadores que quieran comparar atención lineal y atención dispersa en un modelo real de 35B.
- Despliegue en entornos con presupuesto de VRAM ajustado: al requerir solo ~3B activos por token, el modelo ofrece un coste computacional por token bajo frente a modelos densos de tamaño similar, adecuado para servicios de generación de texto con latencia moderada en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento mencionados en la model card son relativos: el artefacto decodifica entre un 8 % y un 9 % más lento sin drafters que la variante GSQ-RCO IQ2_S del mismo tamaño (13,93 GiB frente a 13,94 GiB), y se indica que "se mantiene más cerca del modelo original".

## Requisitos de hardware

- VRAM estimada: ~14 GiB de pesos (13,93 GiB) más overhead de contexto y tower de visión (0,9 GB en BF16); en la práctica requiere una GPU de 24 GB para operar con comodidad.
- GPU recomendada: RTX 4090 (etiqueta `rtx-4090` en el artefacto), que es el objetivo declarado del autor.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en GPUs de 24 GB o más; no cabe en GPUs de 16 GB o menos con contexto razonable.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama `master`), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo. No hay soporte indicado para llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; solo se conoce la comparativa relativa del 8-9 % de decodificación más lenta sin drafters frente a la variante GSQ-RCO IQ2_S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Solo NInfer-all, 96 descargas | Precisión mixta QAT, MTP afinado + DFlash2, multimodal |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer-all | Mismo tamaño (13,94 GiB), 8-9 % más rápido sin drafters, menos fiel al original |
| Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) | Pesos sin cuantizar, requiere mucha más VRAM |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | GGUF de origen del que deriva este artefacto |

## Limitaciones y advertencias

- Dependencia crítica de NInfer-all: las builds estándar de NInfer rechazan este archivo; la familia de modelos y los formatos `gguf_*` solo existen en el fork de iamwavecut. No hay soporte para llama.cpp, vLLM, Ollama ni TGI.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y del MTP afinado de fussraider, que exige usar los expertos e indexer de la release de Qwen del 2026-12-03.
- Cuantización agresiva: IQ2_S/IQ2_XS en la mayoría de expertos enrutados implica pérdida de calidad frente al modelo original, aunque el QAT mitiga parte del efecto. No hay benchmarks publicados que cuantifiquen la degradación.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; es un riesgo general de los modelos de lenguaje, agravado por la cuantización a 2 bits.
- Limitaciones de contexto e idioma: no disponibles; la longitud de contexto y los idiomas soportados no se especifican en la model card.
- Madurez del ecosistema: 96 descargas y 1 like en el momento de la consulta; el proyecto NInfer-all depende de financiación personal del autor (pide patrocinadores a largo plazo), lo que supone un riesgo de continuidad para producción.
- El artefacto está etiquetado como `base_model_relation: quantized` respecto a QUASAR-QAT/Qwen4-35B-A3B-GGUF; cualquier cambio en ese modelo base o en el MTP de fussraider puede afectar la reproducibilidad.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all
- Modelo base GGUF de QUASAR-QAT: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- MTP afinado de fussraider: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release de verificación 2026-12-14.12: https://github.com/iamwavecut/ninfer-all/tree/2026-12-14.12
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
