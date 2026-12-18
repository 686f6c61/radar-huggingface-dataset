# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, desarrollado por Qwen. Esta ficha corresponde a un artefacto cuantizado de terceros: WaveCut empaqueta el GGUF IQ3_S de ISTA-DASLab (3,50 bits por peso) en el formato propietario NInfer v3, pensado para ejecutarse en GPUs de consumo como la RTX 3090.

El modelo base combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa con ocho activos más un experto compartido, un tower de visión y un bloque MTP para decodificación especulativa. La cuantización GSQ-RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño, y el motor multiplica los bloques directamente en memoria.

Su relevancia práctica es acotada: permite inferencia multimodal (imagen-texto) de un MoE de 35B en hardware consumer, pero el artefacto solo funciona con el fork NInfer-all de WaveCut, no con NInfer estándar ni con llama.cpp, Ollama o vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con bloque MTP y tower de visión |
| Parámetros totales | 35B |
| Parámetros activos | ~3B (8 de 256 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 (mixta por tensor; media de 3,50 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; repo de 54,2 GB) |

## Arquitectura y entrenamiento

El modelo base es una MoE de 35B con 40 capas: 30 usan Gated DeltaNet (atención lineal con estado recurrente) y 10 usan atención dispersa QSA. Cada capa dispone de 256 expertos enrutados, de los que se activan ocho más un experto compartido, lo que sitúa la activación en torno a 3B parámetros. Incluye además un hashed n-gram embedding, un tower de visión para entrada imagen-texto y un bloque MTP (multi-token prediction) con cabeza de propuesta para decodificación especulativa.

La cuantización GSQ-RCO asigna a cada tensor un tipo ggml concreto bajo un presupuesto global de tamaño. En este artefacto, los expertos enrutados conservan sus bloques GGUF originales (predominantemente IQ3_S en 27 de 40 capas para gate/up y 37 para down), los expertos compartidos van en Q8_0, las proyecciones de atención y DeltaNet en Q4_K/Q5_K/Q6_K/IQ4_XS, y routers, proyecciones PLE y claves/valores en BF16. Las matrices de hyper-connection se recuantizan a Q8_0. La cabeza de propuesta usa 131.072 filas de la cabeza de salida en Q6_K. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Procesamiento multimodal imagen-texto mediante el tower de visión incluido.
- Decodificación especulativa con bloque MTP y cabeza de propuesta, más un drafter DFlash2 de RadixArk.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 3090: el artefacto está dimensionado para 24 GB de VRAM con cuantización IQ3_S, lo que permite ejecutar un modelo de esta escala en una GPU de consumo.
- Análisis de imágenes con descripción textual: el tower de visión integrado permite tareas de image-text-to-text en local, útil para prototipado de pipelines multimodales sin depender de API.
- Aceleración de generación mediante decodificación especulativa: el bloque MTP y el drafter DFlash2 reducen la latencia en cargas de generación larga, aprovechando la cabeza de propuesta de 131.072 filas.
- Investigación sobre cuantización mixta: el artefacto sirve para evaluar el impacto de GSQ-RCO (asignación de tipos por tensor bajo presupuesto) frente a cuantizaciones uniformes.
- Experimentación con arquitecturas híbridas: las capas Gated DeltaNet y QSA permiten estudiar el comportamiento de atención lineal frente a atención dispersa en un modelo real.
- Benchmarking de motores de inferencia: útil para comparar el rendimiento de NInfer-all frente a otros motores en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 54,2 GB, pero el artefacto IQ3_S está etiquetado para RTX 3090; con 3,50 bits por peso sobre 35B, los pesos rondan los 15-16 GB, más overhead de contexto y tower de visión. No se dispone de cifra oficial de VRAM pico.
- GPU recomendadas: RTX 3090 (etiqueta explícita del autor). No se especifican A100, H100 ni otras.
- GPU de consumo: sí, cabe en RTX 3090 (24 GB) según la etiqueta del artefacto.
- Despliegue: exclusivamente NInfer-all (fork de iamwavecut), build compatible 2026-12-17.4 o superior, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar rechaza el archivo; no hay soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, GGUF estándar |
| Este artefacto (WaveCut NInfer v3) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Solo NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor propietario: el archivo solo funciona con NInfer-all; NInfer estándar lo rechaza y no hay soporte en llama.cpp, Ollama, vLLM ni TGI. Esto limita su portabilidad y mantenimiento.
- Riesgo de alucinación: no evaluado en la información disponible; aplica el riesgo habitual de modelos de lenguaje.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: la longitud de contexto no está indicada.
- Licencia Apache 2.0: permite uso comercial, pero el motor NInfer-all y el drafter DFlash2 pueden tener condiciones propias no detalladas aquí.
- Actualización del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque antiguo y deben volver a descargarse; las cachés de contexto y perfiles de expertos previos no son compatibles.
- Cuantización agresiva: IQ1_M e IQ2_XXS en algunas capas de expertos pueden degradar la calidad frente al modelo en BF16; no hay benchmarks que cuantifiquen la pérdida.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649 (no verificables en la información disponible)
