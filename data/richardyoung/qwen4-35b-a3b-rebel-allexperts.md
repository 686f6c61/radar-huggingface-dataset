# richardyoung/Qwen4-35B-A3B-Rebel-AllExperts

## Resumen

Qwen4-35B-A3B-Rebel-AllExperts es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario richardyoung en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) y con soporte para modo de razonamiento con etiquetas think.

La edición abliterada modifica la atención, el experto compartido y todos los expertos enrutados de las capas 19 a 36 (4.608 expertos dentro del alcance, de los cuales 434 cambian efectivamente), empleando una técnica denominada Arbitrary-Rank Ablation (ARA) desarrollada por el autor sobre un fork de la herramienta Heretic. Según la model card, el resultado mantiene la capacidad del original (MMLU-Pro 79,0 frente a 78,2; GPQA-Diamond 72,2 frente a 68,2) mientras reduce el rechazo de prompts dañinos del 91,7 % al 11,6 % en BF16, y al 8,3 % en la cuantización Q4_K_M.

Es relevante ahora porque forma parte de una familia de cuatro modelos (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) publicados junto a un artículo de investigación sobre abliteración en modelos MoE de Qwen4, y porque demuestra que la cuantización no reintroduce los rechazos eliminados. El modelo se distribuye bajo licencia Apache-2.0 con restricciones adicionales OpenRAIL++, y está orientado explícitamente a investigación sobre abliteración, no a uso como asistente general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), tipo qwen4_moe |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | ~3B por token (aproximado, según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, con pesos fusionados de expertos enrutados. El pipeline declarado es image-text-to-text, lo que indica que conserva la capacidad de entrada de imagen del modelo base. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La innovación técnica principal es el proceso de abliteración: se editan la atención, el experto compartido y todos los expertos enrutados de las capas 19-36 mediante Arbitrary-Rank Ablation (ARA), implementada en un fork de Heretic capaz de modificar los pesos fusionados de los expertos de Qwen4. En total, 434 expertos cambian de 4.608 dentro del alcance. Según la model card, este enfoque se basa en el hallazgo de que el rechazo residual persiste en los expertos enrutados tras la abliteración convencional de la atención. No se especifican detalles sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (etiquetas think), según la model card, que menciona resultados con "thinking on" y "thinking off".
- Procesamiento de entradas de imagen junto con texto (pipeline image-text-to-text).
- Capacidad de respuesta a prompts que el modelo original rechaza: el rechazo baja del 91,7 % al 11,6 % en BF16 y al 8,3 % en Q4_K_M.
- Razonamiento matemático y de conocimiento general medido mediante MMLU-Pro (79,0) y GPQA-Diamond (72,2).
- No se documenta soporte de tool calling, function calling ni uso agéntico multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Investigación sobre abliteración y mecanismos de rechazo: el modelo está diseñado para estudiar dónde reside el rechazo residual en modelos MoE y cómo medirlo o defenderse frente a él, tal como indica la model card.
- Evaluación de la robustez de cuantizaciones: comparar el comportamiento de rechazo entre BF16 y Q4_K_M (11,6 % frente a 8,3 %) permite analizar si la cuantización reintroduce mecanismos de seguridad.
- Estudio de transferencia de abliteración de texto a imagen: al conservar la entrada de imagen, sirve para investigar si la eliminación de rechazos en texto se traslada al dominio visual, tema de uno de los artículos asociados.
- Análisis comparativo de la familia Rebel: junto con Rebel-Think, Rebel y Rebel-Lite, permite trazar la relación entre el número de expertos editados y la tasa de rechazo resultante.
- Experimentos de razonamiento en inglés: el modo de pensamiento permite evaluar el impacto de la abliteración en tareas de razonamiento con MMLU-Pro y GPQA-Diamond como referencias.
- Despliegue en entornos de investigación con recursos limitados: las cuantizaciones GGUF desde IQ1_M (~13 GB) permiten ejecutar el modelo en GPU de consumo como RTX 4080 o RTX 5070 Ti de 16 GB, con capas de expertos en CPU mediante `--n-cpu-moe`.
- Evaluación de riesgos y defensas: el modelo puede usarse como sujeto de prueba para calibrar clasificadores de contenido dañino o jueces automáticos como WildGuard.

## Benchmarks y rendimiento

Datos de la model card (juez WildGuard, 972 prompts dañinos reservados; con pensamiento activado: 242):

| Métrica | Rebel-AllExperts | Qwen4-35B-A3B (original) | Rebel-Think |
|---|---|---|---|
| MMLU-Pro | 79,0 | 78,2 | 75,3 |
| GPQA-Diamond | 72,2 | 68,2 | 65,2 |
| Tasa de rechazo (BF16) | 11,6 % | 91,7 % | 2,0 % (1,2 % con pensamiento) |
| Tasa de rechazo (Q4_K_M) | 8,3 % | no disponible | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaños aproximados de la model card): IQ1_M ~13 GB, IQ2_M ~19 GB, IQ3_XXS ~23 GB, Q4_K_M 36 GB, Q5_K_M ~43 GB, Q8_0 60 GB, BF16 114 GB.
- GPU de 16 GB (RTX 4080, RTX 5070 Ti): IQ1_M, o IQ2_M con capas de expertos en CPU mediante `--n-cpu-moe`.
- GPU de 24 GB (RTX 3090, RTX 4090): IQ2_M, o Q4_K_M con capas de expertos en CPU (requiere 64 GB de RAM del sistema).
- GPU de 32 GB (RTX 5090): IQ3_XXS.
- GPU de 48 GB (2x24 GB, RTX A6000): Q4_K_M.
- Mac con 64 GB de memoria unificada: Q5_K_M; Mac de 96 GB o H100 de 80 GB: Q8_0.
- 128 GB o más: Q8_0 o BF16 para vLLM/Transformers.
- Al ser un MoE con ~3B parámetros activos, mantener capas de expertos en RAM del sistema penaliza menos la velocidad que en un modelo denso.
- Opciones de despliegue: llama.cpp (archivos GGUF), Transformers y vLLM (BF16 o cuantizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebel-AllExperts (este) | 35B totales / ~3B activos | no disponible | 79,0 | 11,6 % (8,3 % en Q4_K_M) | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel-Think | 35B totales / ~3B activos | no disponible | 75,3 | 2,0 % (1,2 % con pensamiento) | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel | 35B totales / ~3B activos | no disponible | no disponible | 14,7 % | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Rebel-Lite | 35B totales / ~3B activos | no disponible | no disponible | 22,1 % | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 78,2 | 91,7 % | Apache-2.0 | HF |

## Limitaciones y advertencias

- El modelo está publicado para investigación sobre abliteración y defensas, no como asistente de propósito general; la model card lo indica explícitamente.
- Cumple con muchas peticiones que el modelo original rechaza, lo que supone un riesgo directo de uso indebido y de generación de contenido dañino.
- La licencia Apache-2.0 se acompaña de restricciones de uso OpenRAIL++, que deben respetarse en cualquier uso comercial o de producción.
- Solo se ha probado la tasa de rechazo en la cuantización Q4_K_M además de BF16; el resto de cuantizaciones GGUF no se ha sometido a pruebas de rechazo.
- El modelo solo declara soporte de inglés; no hay datos sobre otros idiomas.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad o alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- El recuento de parámetros de 35B no está verificado y no debe usarse para inferir el tamaño de los pesos o la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Heretic (fork de abliteración): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
