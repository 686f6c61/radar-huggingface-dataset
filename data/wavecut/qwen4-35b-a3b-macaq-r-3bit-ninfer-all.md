# WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all

## Resumen

Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all es un artefacto de inferencia de tipo GGUF, empaquetado por WaveCut para NInfer-all, un fork del motor NInfer, a partir de la cuantización MACaQ-R de 3 bits de Huawei Computing Systems Lab sobre el modelo Qwen4-35B-A3B. El modelo subyacente es un mixture of experts multimodal (image-text-to-text) de 35.000 millones de parámetros, del cual se activan unos 3.000 millones por token. Este artefacto resuelve el problema de ejecutar un MoE multimodal de gran tamaño en hardware de consumo: en concreto, está orientado y etiquetado para GPU RTX 4090 y ocupa unos 14,6 GB en el repositorio.

La relevancia del artefacto es doble. Por un lado, integra la metodología MACaQ (arXiv:2611.10649) de Huawei-CSL, que asigna tipos ggml propios a los expertos de cada capa (3,00 bits por peso o menos en promedio en el decoder) y refina pesos seleccionados dentro de esos formatos. Por otro, incluye el bloque MTP (multi-token prediction) de Qwen y una cabeza de propuesta de 131.072 filas para decodificación especulativa. El resultado es una cuantización mixta que, según los datos de la ficha, consigue la perplejidad más baja (6,211) de las tres variantes NInfer-all de 3 bits comparadas, aunque no la mayor velocidad.

Es un artefacto restringido al ecosistema NInfer-all: las builds estándar de NInfer no pueden cargarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), Vision tower y bloque MTP |
| Parámetros totales | 35B |
| Parámetros activos | ~3B por token (8 expertos enrutados de 256 más 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta MACaQ-R 3bit (≤3,00 bits/peso de media en decoder): routed experts en IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S; shared experts y proyecciones a/b en Q8_0; proyecciones QSA en Q6_K con indexador BF16; GDN en Q5_K/Q6_K; cabeza de salida Q6_K e IQ4_NL; routers/PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF empaquetado para NInfer (NInfer-all v3 artifact); tamaño de repo 14,6 GB |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B es un mixture of experts con 40 capas: 30 capas de Gated DeltaNet (una alternativa lineal/SSM con puertas, de tipo recurrence lineal) y 10 capas de sparse attention QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido presente en todas las capas, lo que da aproximadamente 3B parámetros activos sobre 35B totales. El modelo incorpora además un n-gram hashed embedding (PLE), una torre de visión para entrada imagen-texto (pipeline `image-text-to-text`) y un bloque MTP (multi-token prediction) de Qwen.

Sobre esa base, Huawei-CSL aplica la cuantización MACaQ-R de 3 bits: asigna a los expertos de cada capa y proyección un tipo ggml específico (gate y up en IQ2_XS en 24 capas e IQ2_S en 16; down en IQ2_S en 6, IQ3_XXS en 18 e IQ3_S en 16), mantiene los expertos compartidos en Q8_0 y el resto de proyecciones en Q5_K, Q6_K, Q8_0 o BF16 según su sensibilidad. La innovación del artefacto de WaveCut es que la engine NInfer-all multiplica los bloques GGUF en su sitio, sin requerir despaquetado; además añade una cabeza de propuesta de 131.072 filas (las filas más frecuentes de la cabeza Q6_K según el corpus de ranking del repositorio) para borradores de decodificación especulativa validados por la cabeza completa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre el uso de RLHF/DPO en el modelo Qwen4-35B-A3B.

## Capacidades

- Generación de texto y razonamiento multi-turno en un modelo híbrido de 35B con ~3B activos.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante la torre de visión integrada.
- Decodificación especulativa mediante bloque MTP y cabeza de propuesta de 131.072 filas; los datos de la ficha indican 253 tok/s sin borradores y 352 tok/s con dos borradores MTP en la variante NInfer-all.
- Cuantización de precisión mixta por capa y por proyección de expertos (MACaQ-R, ≤3 bits/peso de media en el decoder).
- Ejecución orientada a GPU de consumo (tag `rtx-4090`).
- Soporte de tool calling, function calling, capacidades de agente, thinking mode, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local multimodal en RTX 4090: el artefacto ocupa ~14,6 GB y está etiquetado para RTX 4090, lo que permite ejecutar un MoE de 35B (3B activos) con entrada de imagen en una GPU de 24 GB.
- Asistente de visión por computadora en local: análisis de capturas, documentos escaneados o imágenes de interfaz con generación de texto asociada, aprovechando el pipeline image-text-to-text y la activación dispersa de 3B parámetros.
- Decodificación acelerada en servidores de bajo coste: la combinación de MTP y cabeza de propuesta reduce el coste por token (352 tok/s con dos borradores frente a 253 sin ellos), útil para despliegues con SLA de baja latencia.
- Prototipado de agentes multimodales: la arquitectura MoE con 3B activos reduce el coste computacional por token frente a un dense de 35B, adecuado para ciclos iterativos de razonamiento de varios pasos.
- Investigación en cuantización: este artefacto permite contrastar MACaQ-R frente a QUASAR y GSQ-RCO (las otras dos variantes NInfer-all del mismo modelo) con perplejidades de 6,211, 6,860 y 6,275 respectivamente.
- Benchmarking de motores de inferencia: comparar NInfer-all frente a otros motores GGUF (llama.cpp u otros) en la misma carga cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento provistos son de la ficha del autor:

| Variante NInfer-all | Tamaño | Perplejidad | Tok/s sin borradores | Tok/s con 2 borradores MTP |
|---|---|---|---|---|
| Qwen4-35B-A3B MACaQ-R 3bit (este artefacto) | ~14 GiB | 6,211 | 253 | 352 |
| GSQ-RCO IQ2_S | 13,94 GiB | 6,275 | 285 | 418 |
| QUASAR IQ2_S | 13,93 GiB | 6,860 | 253 | 383 |
| UD-IQ4_XS (referencia de tamaño) | 20,15 GiB | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 14,6 GB, y el artefacto se describe como el más pequeño de los tres NInfer-all con ~14 GiB; el uso total de VRAM dependerá del contexto y del runtime, no disponible con cifra exacta en la ficha.
- GPU recomendadas: RTX 4090 (tag explícito `rtx-4090`). La imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` se indica para CUDA 13.4 y `cuda12.9` para Pascal y Volta, lo que sugiere soporte desde esas arquitecturas.
- Cabe en consumer GPU: sí, en la RTX 4090 de 24 GB (y previsiblemente en GPUs con ≥16 GB, dato no confirmado en la ficha).
- Opciones de despliegue: únicamente NInfer-all (fork de NInfer, rama `master`), vía releases de GitHub o imagen Docker; las builds estándar de NInfer rechazan este archivo. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 253 tok/s sin borradores y 352 tok/s con dos borradores MTP en la configuración probada por el autor (no se especifica la GPU concreta del test).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MACaQ-R 3bit (este) | 35B / ~3B activos | no disponible | Apache-2.0 | GGUF / NInfer | Perplejidad 6,211; 352 tok/s con 2 borradores |
| Qwen4-35B-A3B GSQ-RCO IQ2_S | 35B / ~3B activos | no disponible | Apache-2.0 | GGUF / NInfer-all | Perplejidad 6,275; 418 tok/s con 2 borradores |
| Qwen4-35B-A3B QUASAR IQ2_S | 35B / ~3B activos | no disponible | Apache-2.0 | GGUF / NInfer-all | Perplejidad 6,860; 383 tok/s con 2 borradores |
| Qwen4-35B-A3B UD-IQ4_XS | 35B / ~3B activos | no disponible | no disponible | GGUF / NInfer-all | 20,15 GiB; referencia de cuantización de mayor precisión |

Todos comparten el mismo modelo base (huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF). Las comparativas frente a modelos de otros laboratorios (p. ej., Mixtral o Llama) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Restricción de motor: solo funciona con NInfer-all; las builds estándar de NInfer la rechazan. Se comprobó con la release 2026-12-15.1, por lo que versiones anteriores pueden no soportarla.
- Cuantización de 3 bits con expertos en IQ2_XS/IQ2_S: riesgo de degradación de calidad frente al modelo original. La ficha advierte explícitamente que la menor perplejidad no demuestra ser el más cercano al modelo original.
- Sin drafter DFlash2: este artefacto solo incluye el primer bloque MTP de Qwen, por lo que es más lento que las variantes con drafters más nuevos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no hay evaluación publicada).
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar el comportamiento en contextos largos o idiomas específicos.
- Licencia Apache-2.0: permite uso comercial, pero el ecosistema de ejecución es un fork comunitario (iamwavecut/ninfer-all) cuyo mantenimiento depende de financiación del autor; se advierte en la ficha que el proyecto busca patrocinadores a largo plazo.
- En producción, la dependencia de una imagen Docker concreta (`cuda13.4` o `cuda12.9` según GPU) implica fijar la versión del runtime y el driver CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all
- Modelo base (GGUF): https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-15.1: https://github.com/iamwavecut/ninfer-all/tree/2026-12-15.1
- NInfer upstream: https://github.com/Neroued/ninfer
- MACaQ (código): https://github.com/huawei-csl/MACaQ
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Variante QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
