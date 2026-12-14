# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantización extrema (2,25 bits por peso) del modelo multimodal Qwen4-35B-A3B desarrollada por Xylolabs mediante su formato propietario STQ (Sushi Tensor Quantization). El modelo base es un transformer híbrido de tipo Mixture of Experts con arquitectura Qwen4, que combina atención lineal y atención dispersa para ofrecer una ventana de contexto nativa de 1.000.000 de tokens, junto con un torre de visión y un drafter MTP para decodificación especulativa. Esta versión cuantizada reduce el peso residente en GPU a 12,1 GiB, lo que permite ejecutar un modelo de 35B parámetros totales en equipos Apple Silicon con 16-24 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra la viabilidad de desplegar modelos MoE multimodales de gran tamaño en hardware de consumo mediante técnicas de cuantización mixta por clase de tensor, manteniendo una fidelidad razonable respecto al modelo en BF16 (KL medio de 0,1307 y acuerdo top-1 del 83,91% en WikiText-2). Está pensada para desarrolladores que necesitan inferencia local en macOS con Apple Silicon y no disponen de GPUs de datacenter.

El modelo se distribuye bajo licencia Apache 2.0 y requiere el runtime `sushi` (beamivalice/sushi) con soporte para Qwen4 STQ PAIR1/SPEC1. No se han publicado datos sobre idiomas soportados ni sobre benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa, torre de visión y drafter MTP |
| Parametros totales | 35B (según nombre del modelo base; alcance no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card del base) |
| Tipos de cuantizacion | STQ 2,25 bpw: PAIR1 (K=1,5 a 3,5) en expertos routed, SPEC1 (K=6,0) en atención densa/DeltaNet/shared experts/PLE, 8-bit group_size=64 affine (OBS) en embeddings/LM head/router, BF16 en normas y torre de visión, PAIR1 K=4,0 en drafter MTP, BF16 lossless en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (múltiples shards: model-trunk, layer-0..39, mtp-0, ngram-00000..00010) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal con capas de atención dispersa, diseñada para reducir el footprint de caché KV y acelerar la inferencia en secuencias largas. Incorpora además embeddings n-gram por capa (tabla BF16 de 40,6 GiB en esta cuantización) que mejoran la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. La variante incluye una torre de visión (`model-trunk.safetensors`) que habilita la modalidad image-text-to-text, y un drafter MTP (`mtp-0.safetensors`) para decodificación especulativa.

La cuantización STQ de Xylolabs aplica precisión mixta por clase de tensor: los expertos routed usan PAIR1 con K entre 1,5 y 3,5 mediante asignación asimétrica global MCKP sobre 5-6 grupos; las capas de atención densa, DeltaNet, shared experts y proyecciones PLE usan SPEC1 con K=6,0; embeddings, LM head, router y proyecciones pequeñas se cuantizan a 8 bits con group_size=64 y optimización OBS; las normas, conv1d y la torre de visión permanecen en BF16/FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 1.000.000 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Razonamiento de largo horizonte y capacidades agénticas, según los highlights del modelo base Qwen4.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación.
- Uso de embeddings n-gram por capa para mejorar la calidad sin coste adicional de cómputo.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 16-24 GB de memoria unificada (12,1 GiB de pesos GPU residentes y 9,2 GB de shards de expertos routed), lo que permite ejecutar un MoE de 35B en un MacBook Pro o Mac Studio sin GPU dedicada.
- Asistente conversacional de contexto largo: la ventana nativa de 1.000.000 tokens permite mantener conversaciones con documentos extensos o historiales prolongados sin truncamiento, adecuado para atención al cliente o análisis de expedientes.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas combinándolos con texto en la misma ventana de contexto.
- Prototipado de agentes de largo horizonte: el drafter MTP y la arquitectura híbrida reducen la latencia en cadenas de razonamiento multi-paso, útil para experimentar con flujos agénticos en local antes de desplegar en la nube.
- Investigación sobre cuantización extrema: sirve como referencia para estudiar la degradación de calidad (KL medio 0,1307, top-1 83,91% en WikiText-2) al bajar a 2,25 bpw en arquitecturas MoE multimodales.
- Despliegue educativo y demos offline: al no requerir GPU de datacenter ni conexión, es adecuado para talleres, demos en ferias o entornos con conectividad limitada donde se necesite un modelo multimodal de gran contexto.
- Evaluación comparativa de packs de cuantización: la model card incluye comparativas con los packs de 3 bpw y 4 bpw del mismo autor, lo que facilita elegir el equilibrio calidad/memoria para cada hardware.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a BF16, no benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación:

| Pack | Pesos GPU | Shards routed | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| 4 bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| 3 bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| 2,25 bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 12,1 GiB de pesos GPU residentes más 9,2 GB de shards de expertos routed; el repositorio completo ocupa 50,25 GiB (54,0 GB) e incluye una tabla n-gram BF16 de 40,6 GiB que se transmite desde disco.
- Hardware objetivo: Apple Silicon con 16-24 GB de memoria unificada (según la model card).
- GPU dedicadas (NVIDIA/AMD): no disponible; el runtime `sushi` está diseñado para macOS sobre Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 16-24 GB; no se indica compatibilidad con RTX 4090, A100 o H100.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi) con soporte Qwen4 STQ PAIR1/SPEC1; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales / ~3B activos | 1.000.000 | 2,25 bpw STQ | Apache 2.0 | Hugging Face, requiere `sushi` en Apple Silicon |
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1.000.000 | BF16 | Apache 2.0 | Hugging Face, compatible con Transformers, vLLM, SGLang, TokenSpeed |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales / ~3B activos | 1.000.000 | 3 bpw STQ | Apache 2.0 | Hugging Face, requiere `sushi` |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales / ~3B activos | 1.000.000 | 4 bpw STQ | Apache 2.0 | Hugging Face, requiere `sushi` |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal con contexto de 1M) en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,25 bpw degrada la fidelidad respecto a BF16: KL medio de 0,1307 y acuerdo top-1 del 80,66% en held-out, frente al 88,80% del pack de 4 bpw. No se recomienda para tareas que requieran máxima precisión.
- El autor indica explícitamente que los packs por debajo de 4,5 bpw están pensados para entornos con memoria limitada.
- Requiere el runtime `sushi` en macOS sobre Apple Silicon; no es compatible con Transformers, vLLM, SGLang ni otras herramientas estándar sin conversión adicional.
- El repositorio completo ocupa 50,25 GiB y la tabla n-gram BF16 (40,6 GiB) se transmite desde disco, lo que puede afectar a la latencia si el almacenamiento no es rápido.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No se han publicado benchmarks de capacidad (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su rendimiento real frente a otras alternativas.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen4-35B-A3B.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos o VRAM a partir del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de 3 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Pack de 4 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
