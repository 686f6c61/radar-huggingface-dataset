# tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF es una cuantización GGUF publicada por tenet-lab sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales imagen-texto. El autor la presenta como una build "Terse-Unslop" calibrada por activaciones, empaquetada con un esquema de división GPU/CPU que distribuye los pesos MoE principales en VRAM y una tabla de embeddings por capa (PLE, *per-layer embeddings*) en RAM del host. Está pensada para su uso con llama.cpp, Ollama y otros runners compatibles con GGUF.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización poco habitual (separación "GPU Backbone + CPU PLE/Engram Split") que permite ejecutar un MoE de gran tamaño con un presupuesto de VRAM contenido; por otro, los benchmarks declarados por el autor (GSM8K 0-shot al 100 % y HumanEval Pass@1 del 91,67 %) son extraordinariamente altos y no están verificados, por lo que deben interpretarse con cautela.

El repositorio ocupa 62,9 GB y contiene los shards GGUF, el proyector multimodal (`mmproj`) y la tabla engram en IQ4_NL. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal imagen-texto, derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de quickstart usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (shards principales), IQ4_NL (tabla engram/PLE), IQ3_M (CKA), Q8_0 (capa MTP `blk.40`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en `00001-of-00002.gguf` y `00002-of-00002.gguf`, mas `mmproj` y fichero engram |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capacidades de vision (pipeline `image-text-to-text`), del que esta publicación es una cuantización, no un entrenamiento desde cero. La build de tenet-lab introduce una división explícita entre "GPU Backbone" y "CPU PLE/Engram Split": el shard 1 (20,60 GiB, Q4_K_M) contiene los 40 bloques MoE y la capa MTP `blk.40` en Q8_0 y va destinado a VRAM; el shard 2 (10,73 GiB, IQ4_NL) contiene la tabla dispersa de embeddings por capa y se ejecuta en RAM del host mediante `-ot per_layer_token_embd=CPU`. El total CKA-Q4_K_M es de 31,33 GiB e incluye además la variante CKA-IQ3_M y el proyector `mmproj`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. La model card sí menciona una "calibración por activaciones" (CKA, *calibration by activations*) para las cuantizaciones, y remite a dos publicaciones en Zenodo (Tenet v4 Paper y Systems Report) para los detalles metodológicos. Tampoco se especifica qué modifica exactamente el ajuste "Terse-Unslop" más allá del nombre.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y matemáticas: los benchmarks declarados incluyen GSM8K 0-shot.
- Generación de código: HumanEval Pass@1 declarado del 91,67 %.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj` incluido.
- Arquitectura MoE con capa MTP (multi-token prediction) en `blk.40`, lo que sugiere soporte de decodificación especulativa en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama.
- Capacidades de tool calling y de agente multi-paso: no confirmadas en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local de un MoE grande con VRAM contenida: gracias al split GPU/CPU (20,60 GiB en GPU + 10,73 GiB en RAM), se puede servir el modelo en una estación de trabajo con una GPU de 24 GB y suficiente RAM del sistema, usando `-ot per_layer_token_embd=CPU -ngl 99 -fa on`.
- Asistente de código en local: el Pass@1 declarado en HumanEval y el soporte de llama.cpp permiten integrarlo en editores o pipelines de revisión sin depender de APIs externas.
- Razonamiento matemático y resolución de problemas: el resultado declarado en GSM8K 0-shot lo hace candidato para tutoría o verificación de cálculos, siempre con validación humana.
- Análisis de imágenes con descripción textual: el pipeline `image-text-to-text` y el `mmproj` permiten tareas de captioning, extracción de información de capturas o clasificación asistida.
- Despliegue en Ollama para prototipado rápido: al ser GGUF con licencia Apache-2.0, se puede distribuir en flujos internos de evaluación sin fricción legal.
- Evaluación comparativa de recetas de cuantización: útil para investigadores que quieran medir el impacto del split PLE/Engram frente a cuantizaciones GGUF convencionales.
- Escenarios de seguridad de aplicaciones (tag `appsec`): el autor etiqueta la build con `appsec`, aunque la model card no detalla qué comportamiento específico aporta en ese dominio.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados), medidos con `CKA-Q4_K_M` en `llama-server` con CUDA:

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| GSM8K | Accuracy (0-shot) | 100,00 % | No |
| HumanEval | Pass@1 | 91,67 % | No |
| WikiText-2 | Perplejidad | 2,4406 | No |

No se han publicado en la información disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 20,60 GiB para el shard 1 en Q4_K_M (GPU), más overhead de contexto y del proyector multimodal.
- RAM del host: 10,73 GiB para el shard 2 (tabla PLE/Engram en IQ4_NL); se recomienda al menos 32 GB de RAM del sistema para operar con holgura.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el shard GPU; en GPUs de 16 GB no cabe el shard 1 completo en Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB), siempre que se use el split con `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (versión >= #33626 según la model card), `llama-server`, Ollama; no se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. El uso de PLE en CPU puede penalizar la velocidad de generación frente a una carga totalmente en GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE multimodal de ~35B) ni resultados cruzados que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los benchmarks declarados (GSM8K 100 %, HumanEval 91,67 %) no están verificados y son atípicamente altos; conviene replicarlos antes de tomar decisiones de producción.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni procesos de alineación del modelo base.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de robustez ni de fidelidad factual.
- Idiomas soportados no especificados; el comportamiento multilingüe es incierto.
- La longitud de contexto real no se declara; el ejemplo usa 16 384 tokens, pero no se confirma el máximo del modelo base.
- El split GPU/CPU añade complejidad operativa: requiere flags específicos (`-ot per_layer_token_embd=CPU`), una versión concreta de llama.cpp y suficiente RAM del host.
- El ajuste "Terse-Unslop" no está descrito en detalle; podría alterar el estilo o el comportamiento respecto al modelo base de forma no documentada.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B y las publicaciones Zenodo asociadas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tenet v4 Paper: https://doi.org/10.5281/zenodo.24945467
- Systems Report: https://doi.org/10.5281/zenodo.24845085
