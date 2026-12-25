# trannhiem/TranNhiem-DeepCompression-Qwen3.6-27B

## Resumen

TranNhiem-DeepCompression-Qwen3.6-27B es una versión cuantizada con precisión mixta del modelo multimodal y de razonamiento Qwen/Qwen3.6-27B, publicada por el usuario trannhiem dentro de su colección Collaborative Deep Compression. Se trata de un modelo denso híbrido de 27B de parámetros con 64 capas, que combina atención lineal Gated-DeltaNet con atención completa y acepta texto, imagen y vídeo como entrada.

El problema que resuelve es el coste de memoria de un VLM de esta talla: reduce el peso en disco de 52,0 GiB (bf16) a 24,26 GiB (–53,3%, 2,14× menor) y un 16,5% por debajo de una cuantización FP8 completa, sin perder precisión en MMLU (+0,00 puntos porcentuales) y reteniendo el 99,5% de media en un conjunto de ocho benchmarks.

Es relevante porque demuestra una asignación selectiva de precisión guiada por sensibilidad ΔKL: en lugar de cuantizar todos los MLP a 4 bits, mantiene en FP8 las 24 capas MLP con mayor reducción de KL multimodal y envía el resto a NVFP4 W4A4. El formato compressed-tensors resultante está pensado para GPUs Blackwell con vLLM ≥ 0.30.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (64 capas: Gated-DeltaNet `linear_attn` + `self_attn` completa), con vision tower; clase `Qwen3_5ForConditionalGeneration` |
| Parámetros totales | 27B (según el nombre y el modelo base; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Precisión mixta `compressed-tensors`: FP8 W8A8 en toda la atención y en las 24 capas MLP con mayor ΔKL (6, 8–9, 11–31); NVFP4 W4A4 (GPTQ v2, `p99.9`) en las 40 capas MLP restantes; bf16 en vision tower, embeddings y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, ~26,1 GB de repo; 24,26 GiB en disco) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer denso de 64 capas con hidden size 5.120 y dimensión intermedia de MLP 17.408, que alterna capas de atención lineal Gated-DeltaNet (`linear_attn`) con capas de atención completa (`self_attn`). El modelo es vision-language: acepta texto, imagen y vídeo, e incluye un modo de razonamiento nativo que se controla mediante etiquetas think.

Este release no es un reentrenamiento, sino una cuantización del modelo base. El pipeline aplicado (pilar C de Collaborative Deep Compression) consta de tres pasos: cuantizar toda la atención a FP8 W8A8; mantener en FP8 las 24 capas MLP con mayor ΔKL (`KL_NVFP4 − KL_FP8`), concretamente las capas 6, 8–9 y 11–31; y cuantizar las 40 capas MLP restantes a NVFP4 W4A4 mediante GPTQ v2 con `actorder` por grupo de hardware, propagación secuencial del error, búsqueda de escalas por bloque fiel al almacenamiento y recorte de activaciones `p99.9` calibrado en datos mixtos de texto y multimodal. El vision tower, los embeddings y el `lm_head` se mantienen en bf16 como guardas de precisión. No se aplican poda (pilar A) ni clustering con peso compartido (pilar B).

El calibrado se hizo con tres semillas distintas (`s0`, `s1`, `s2`), con los 6 shards safetensors verificados como diferentes; esta publicación sube la semilla 0.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento nativo conmutable (etiquetas think).
- Comprensión multimodal de imagen y vídeo, además de texto (pipeline `image-text-to-text`).
- Razonamiento multimodal: los benchmarks incluyen MMMU, MMStar, AI2D, ChartQA y MMBench.
- Comprensión de vídeo, evaluada con MVBench.
- OCR y lectura de documentos, evaluada con OCRBench.
- Conversacional multi-turno (`conversational` en los tags).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Análisis de gráficos y tablas en informes financieros**: el modelo retiene un 99,4% en ChartQA (89,15% frente a 89,68% del bf16), por lo que puede extraer series y valores de gráficos en documentos escaneados sin degradación apreciable respecto al modelo original.
- **Lectura y digitalización de documentos (OCR)**: con un 99,17% en OCRBench (frente a 89,20% del bf16), es adecuado para pipelines de extracción de texto y campos estructurados en facturas, formularios y PDFs escaneados.
- **Comprensión de vídeo para catalogación o moderación**: MVBench de 76,17% (frente a 76,35%) permite clasificar y describir contenido de vídeo en tareas de etiquetado automático.
- **Razonamiento multimodal con modo think**: en tareas que requieren varios pasos sobre imagen y texto (por ejemplo, resolución de problemas de diagramas técnicos), el modo de razonamiento nativo es estadísticamente equivalente al bf16 según el autor (−0,19 pp, p = 0,75).
- **Generación asistida en entornos con memoria limitada**: al ocupar 24,26 GiB en disco, el modelo cabe en una GPU de 32+ GB en lugar de requerir 52 GiB, lo que hace viable su despliegue dedicado frente al modelo bf16.
- **Servicio de alto rendimiento en Blackwell**: con vLLM ≥ 0.30.1 sobre GB200, el autor reporta +47% de decodificación en un solo flujo, +37% de throughput con lote de 64 y 1,59× tokens por julio, lo que lo hace apropiado para APIs de inferencia multimodal con muchos usuarios.
- **Evaluación de estrategias de compresión**: como referencia reproducible (con tres semillas de calibrado) para investigadores que comparan cuantización mixta FP8/NVFP4 frente a FP8 uniforme.

## Benchmarks y rendimiento

Resultados del autor sobre vLLM 0.30.1rc1 con `enable_thinking=False`, en GB200. La columna de este modelo es la media pareada de tres semillas de calibrado; la publicación sube la semilla 0.

| Modelo | MMLU | AI2D | ChartQA | MMBench | MMMU | MMStar | OCRBench | MVBench (vídeo) |
|---|---|---|---|---|---|---|---|---|
| Original bf16 | 85,36 | 90,25 | 89,68 | 92,03 | 71,00 | 71,67 | 89,20 | 76,35 |
| Este modelo (media 3 semillas) | 85,36 | 89,87 | 89,15 | 92,05 | 69,19 | 71,51 | 89,17 | 76,17 |
| Rendimiento retenido | 100,0% | 99,6% | 99,4% | 99,8% | 97,5% | 99,8% | 99,9% | 99,8% |

Datos adicionales citados por el autor: retención media del 99,5% en los ocho benchmarks, paridad exacta en MMLU (+0,00 ± 0,09 pp frente a −0,28 pp de FP8 uniforme) y comparación con una mezcla ingenua (NVFP4 en todos los MLP + FP8 en atención), que pierde 2,49 pp en MMMU. También se menciona una caída de 0,21 pp en Visual Reliance en una suite Tier-2 de 28 benchmarks, frente a 0,19 pp de FP8 uniforme.

## Requisitos de hardware

- Peso en disco de 24,26 GiB (6 shards safetensors, repo de 26,1 GB); el autor indica que cabe cómodamente en una GPU única de 32+ GB.
- GPU nativas requeridas para NVFP4 W4A4: Blackwell (B200, GB200, B300, RTX PRO 6000 Blackwell, DGX Spark GB10, serie RTX 50). Las generaciones anteriores carecen de núcleos tensoriales FP4 nativos.
- Toda la medición del autor se hizo en GB200 con vLLM ≥ 0.30.1 (`vllm-2026-Oct-02-nightly` o posterior).
- Configuración de despliegue indicada por el autor: variable `VLLM_DISABLED_KERNELS=FlashInferFP8ScaledMMLinearKernel` y `--gpu-memory-utilization >= 0.50` para los bloques de caché híbridos Gated-DeltaNet.
- Rendimiento relativo frente al bf16 en GB200: +47% de decodificación en un solo flujo, +37% en lote de 64 y 1,59× tokens por julio.
- Soporte en llama.cpp, Ollama o TGI: no disponible en la información proporcionada. El formato compressed-tensors mixto FP8/NVFP4 no está soportado de forma genérica por esos motores según lo indicado.
- Latencia absoluta en milisegundos y throughput absoluto en tokens/s: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso en disco | Precisión | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B (bf16, base) | 27B | 52,0 GiB | bf16 | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.6-27B FP8 completo | 27B | 29,07 GiB | FP8 W8A8 | No disponible | Apache 2.0 | No disponible |
| Qwen3.6-27B NVFP4 en todos los MLP + FP8 en atención | 27B | No disponible | Mixto | No disponible | Apache 2.0 | No disponible |
| Este modelo | 27B | 24,26 GiB | FP8 + NVFP4 W4A4 | No disponible | Apache 2.0 | Hugging Face |

Las diferencias de calidad medidas por el autor son: el FP8 completo pierde 0,28 pp en MMLU, la mezcla ingenua NVFP4 pierde 2,49 pp en MMMU y este release no pierde nada en MMLU. No hay otros modelos comparables fuera de la familia Qwen3.6 reportados en la información disponible.

## Limitaciones y advertencias

- Requiere hardware Blackwell para el formato NVFP4 W4A4; en GPUs anteriores a Blackwell el modelo no es utilizable con el rendimiento y la precisión previstos.
- Depende de vLLM ≥ 0.30.1 con un kernel específico desactivado; verificar compatibilidad del stack de servicio antes de producir.
- Mediante la ventana de contexto: no disponible, por lo que no se puede garantizar el comportamiento en entradas muy largas.
- MMMU es el benchmark donde se concentra la mayor pérdida: 97,5% de retención (69,19 frente a 71,00), el descenso más marcado de la suite.
- Riesgo de alucinación: no disponible de forma específica; el modelo base es un VLM de razonamiento, por lo que conviene validar salidas en tareas factuales.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible, por lo que no se puede asumir cobertura de idiomas concreto sin pruebas propias.
- El recuento de parámetros del repo está marcado como no verificado; no inferir tamaño de pesos ni VRAM de él.
- Licencia Apache 2.0: permite uso comercial, pero conservar los avisos de copyright y la referencia al modelo base Qwen/Qwen3.6-27B y a su LICENSE.
- Las cifras se midieron con `enable_thinking=False`; el modo think tiene mediciones propias (estadísticamente equivalentes según el autor) que conviene validar en el caso de uso concreto.
- Publicación con 0 descargas y 0 likes en el momento de redactar la ficha: es un release reciente sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.6-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE
- Colección Collaborative Deep Compression: https://huggingface.co/collections/trannhiem/collaborative-deep-compression-models
- Paper *Collaborative Deep Compression for Foundation Models*: enlace pendiente de publicación («link coming soon»)
- Repositorio o demo: no disponible en la información proporcionada
