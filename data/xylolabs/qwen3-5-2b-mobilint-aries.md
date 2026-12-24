# Xylolabs/Qwen3.5-2B-Mobilint-ARIES

## Resumen
Qwen3.5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo base Qwen/Qwen3.5-2B, compilado con aries-open-compiler para ejecutarse sobre la aceleradora NPU Mobilint MLA100 mediante aries-open-runtime y aries-open-driver. El modelo base es un transformer híbrido de 2.000 millones de parámetros con arquitectura Gated DeltaNet y atención con compuertas, contexto nativo de 262.144 tokens y 24 capas. Esta variante está pensada específicamente para despliegue en la NPU ARIES (MLA100) y no es, por tanto, un checkpoint genérico para GPU.

La cuantización aplicada es W8A16 con esquema Global8, con un tamaño de 2,94 GB y 1.77 GiB de DRAM ocupada en la NPU. Según la model card, la evaluación sobre WikiText-2 (256 tokens) frente a FP32 de Hugging Face muestra un KL de 0,0017 y un 95,70 % de top-1; en prompts de chat EN+KO 96,48 % de top-1 y KL de 0,0015. El rendimiento medido en MLA100 es de 26,68 tok/s con TTFT de 342 ms para 128 tokens, 23,79 W y 0,892 J/tok.

Su relevancia radica en que la compilación, el empaquetado y el runtime son abiertos (repositorios XylolabsInc), lo que convierte este bundle en una ruta reproducible para ejecutar un LLM de 2B en NPU con documentación de precisión y consumo energético. La licencia es Apache-2.0 y el proyecto es comunitario, no afiliado a Mobilint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet híbrido con atención con compuertas; layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parámetros totales | 2B |
| Parámetros activos | no disponible (la model card del bundle no detalla parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | W8A16, esquema Global8 |
| Idiomas soportados | en, zh, ko, multilingual (el base amplía a 201 lenguas y dialectos; el bundle lista en, zh, ko, multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint MLA100) |

## Arquitectura y entrenamiento
El modelo base sigue una arquitectura híbrida: 24 capas con dimensión oculta de 2048 y FFN de 6144, organizadas en bloques de 3 capas Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión 128) por cada capa de Gated Attention (8 cabezas Q, 2 KV, dimensión 256, RoPE de 64). El vocabulario es de 248.320 tokens (embeddings atados a la salida). Incluye MTP (multi-token prediction) entrenado con varios pasos. La model card de Qwen describe el modelo como multimodal con encoder de visión y entrenamiento de pre-fusión; esta variante empaquetada se publica con pipeline de text-generation.

El bundle ha sido cuantizado a W8A16 con Global8 y compilado con aries-open-compiler para el runtime de la MLA100; el prefill usa 8 núcleos en modo batched con M=64. La model card indica que el modelo debe evaluarse frente a FP32 de Hugging Face sobre WikiText-2 (256 tokens) y prompts de chat EN+KO, con las métricas de precisión mencionadas en el resumen. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades
- Generación de texto en un modelo de 2B con contexto de 262.144 tokens, adecuado para documentos largos y conversaciones extensas.
- Soporte multilingüe: el bundle lista en, zh, ko y multilingual; el base amplía a 201 lenguas y dialectos.
- Razonamiento y codificación heredados del Qwen3.5 base, según destaca la model card.
- Vision: el base incluye encoder de visión y entrenamiento multimodal temprano, aunque este bundle está empaquetado para text-generation.
- Decodificación greedy en el benchmark informado (0,892 J/tok, 23,79 W).
- MTP (multi-token prediction) en el base, entrenado con varios pasos.

## Casos de uso
- **Ordenador personal con NPU MLA100**: ejecución local de un LLM de 2B con 26,68 tok/s y 23,79 W medidos en un sistema Ryzen 5 9600X con 64 GB DDR5, sin GPU dedicada.
- **Resumen y diálogo sobre documentos largos**: el contexto de 262.144 tokens permite analizar manuales, expedientes o hilos extensos sin troceado, con TTFT de 342 ms a 128 tokens en la MLA100.
- **Atención al cliente multilingüe**: cubre inglés, chino, coreano y otros idiomas del base, con prompts de chat EN+KO que muestran un 96,48 % de top-1 frente a FP32.
- **Asistentes de análisis de código**: hereda las capacidades de programación del base, útil en herramientas de revisión de parches o generación de tests ejecutadas localmente.
- **Prototipado y fine-tuning en investigación**: la model card del base recomienda su uso para prototipado, fine-tuning por tarea e investigación; el bundle permite además comparar precisión cuantizada contra FP32.
- **Monitorización energética de despliegues**: las métricas de 0,892 J/tok y 23,79 W sirven para dimensionar instalaciones con presupuesto térmico o eléctrico limitado.
- **Pipelines embebidos con NPU**: el runtime aries-rt y el driver aries-open-driver permiten invocar inferencia mediante CLI (`aries-rt pack-llm`) sin stack CUDA.
- **Evaluación de cuantización W8A16**: comparar KL y top-1 de WikiText-2 (0,0017 y 95,70 %) con variantes de otros checkpoints en el mismo hardware.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| WikiText-2 KL vs FP32 | 0,0017 | 256 tokens, decodificación greedy |
| WikiText-2 top-1 | 95,70 % | 256 tokens |
| Chat EN+KO KL vs FP32 | 0,0015 | prompts de chat EN+KO |
| Chat EN+KO top-1 | 96,48 % | prompts de chat EN+KO |
| Throughput MLA100 | 26,68 tok/s | Ryzen 5 9600X, PCIe 4.0 x8, fw 1.2.8, Ubuntu 26.04.1 |
| TTFT a 128 tokens | 342 ms | Global8, prefill M=64 |
| Consumo | 23,79 W, 0,892 J/tok | misma configuración |
| Tamaño del fichero | 2,94 GB | `.mxqpack` W8A16 Global8 |
| DRAM en NPU | 1.77 GiB | MLA100 |

No hay resultados de benchmarks públicos del tipo MMLU o HumanEval en la información proporcionada; la model card remite a BENCHMARKS.md y al repositorio npu-benchmarks.

## Requisitos de hardware
- **NPU objetivo**: Mobilint MLA100 (ARIES), interfaz PCIe 4.0 x8, firmware 1.2.8 en las pruebas.
- **Memoria del dispositivo**: 1.77 GiB de DRAM de la NPU para el bundle Global8; fichero de 2,94 GB en disco.
- **CPU de pruebas**: AMD Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- **GPU**: no aplica; este bundle es `.mxqpack` y requiere aries-rt, no está soportado en CUDA.
- **Software**: aries-rt v0.1.5 o superior, aries-open-driver y aries-open-runtime sobre `/dev/aries0`.
- **Latencia y throughput observados**: 26,68 tok/s, TTFT 342 ms a 128 tokens, 0,892 J/tok.
- **Otras vías de despliegue**: el modelo base Qwen/Qwen3.5-2B, no este bundle, es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | 262.144 | Safetensors (Transformers/vLLM/SGLang/KTransformers) | Apache-2.0 | GPU/CPU |
| Qwen3.5-2B-Mobilint-ARIES | 2B | 262.144 | `.mxqpack` W8A16 Global8 | Apache-2.0 | NPU Mobilint MLA100 |
| Qwen3.5 base (variantes multimodal) | 2B | 262.144 | no disponible | Apache-2.0 | GPU (encoder de visión incluido) |

La comparativa se limita a las variantes de la propia familia Qwen3.5; no se incluyen resultados de modelos de otros fabricantes por no estar disponibles en la información suministrada.

## Limitaciones y advertencias
- **Dependencia de plataforma**: el bundle solo es ejecutable en NPU Mobilint MLA100 con `aries-rt` v0.1.5+ y `aries-open-driver`; no funciona en GPU ni en llama.cpp/Ollama.
- **Versiones antiguas del runtime**: `aries-rt` inferiores a v0.1.5 rechazan ciertos textos en hindi, bengalí y vietnamita/coreano descompuestos.
- **Cuantización**: W8A16 introduce una deriva frente a FP32; la model card reporta KL de 0,0017 en WikiText-2 y 0,0015 en chat EN+KO, por lo que puede degradarse en tareas sensibles al detalle.
- **Estado del proyecto**: es un proyecto comunitario de Xylolabs Inc. y Jiyong Youn (hletrd), no afiliado ni patrocinado por Mobilint; Mobilint y ARIES son marcas de Mobilint, Inc.
- **Capacidades no verificadas**: el bundle está marcado como text-generation; las capacidades de visión del base no se declaran disponibles aquí.
- **Riesgo de alucinación**: inherente a todo LLM de 2B, agravado por la cuantización; no se reportan mitigaciones específicas.
- **Idiomas**: el listado del bundle cubre en, zh, ko y multilingual; no se garantiza el rendimiento en los 201 idiomas del base.
- **Uso comercial**: la licencia Apache-2.0 permite uso comercial, pero el aviso de marcas debe respetarse al distribuir el bundle.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- Repositorio aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación del bundle: BENCHMARKS.md y MANIFEST dentro del repositorio de Hugging Face.
