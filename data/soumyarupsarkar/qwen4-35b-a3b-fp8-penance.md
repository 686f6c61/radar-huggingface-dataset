# soumyarupsarkar/Qwen4-35B-A3B-FP8-Penance

## Resumen

Qwen4-35B-A3B-FP8-Penance es un ajuste fino (finetune) del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario soumyarupsarkar. Su objetivo es endurecer el modelo frente a inyecciones de prompt indirectas (prompt injections en canales de datos y herramientas) sin degradar la postura de seguridad original del modelo base ni provocar rechazos excesivos. Se distribuye como checkpoint FP8 listo para servir y como adaptador LoRA PEFT independiente.

El modelo conserva la arquitectura MoE de Qwen4 (35B totales, 3B activos) y el pipeline image-text-to-text del checkpoint base. La modificación se aplica mediante un LoRA BF16 de rango 32 y alpha 64 sobre las proyecciones `self_attn` y `linear_attn`, fusionado in-place con redondeo estocástico BF16 determinista. Según el autor, 28 de los 33 shards y todos los expertos enrutados FP8, la tabla PLE n-gram de 20B, el codificador de visión y la cabeza MTP permanecen byte a byte idénticos al modelo base.

La relevancia actual reside en la seguridad de agentes: el modelo reporta una reducción de la tasa de éxito de ataque (ASR) en AgentDojo del 2,21% al 0,00% y en SEP Data-Channel del 89,06% al 20,41%, manteniendo la utilidad benigna en torno al 88,7%. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atención y DeltaNet (`linear_attn`), codificador de visión y cabeza MTP |
| Parametros totales | 35B (denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (denominación A3B del modelo; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens (según `--max-model-len 1048576` en el ejemplo de vLLM) |
| Tipos de cuantizacion | FP8 bloque 128×128 (checkpoint principal); LoRA en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,2 GB / 56,0 GiB) + adaptador PEFT LoRA (`lora/`, 130 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, un MoE de 35B parámetros totales con 3B activos, cuantizado en FP8 por bloques de 128×128. Incluye proyecciones de atención estándar (`self_attn`) y capas DeltaNet (`linear_attn`), un codificador de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction). El checkpoint base incorpora además una tabla PLE n-gram de 20B en FP8.

El ajuste se realizó con el framework Penance mediante un LoRA BF16 de rango 32, alpha 64 y 32.501.760 parámetros entrenables, aplicado a 190 proyecciones `self_attn` y `linear_attn`. El adaptador se fusionó in-place en el checkpoint FP8 usando redondeo estocástico BF16 determinista, actualizando 5 de los 33 shards. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, con valor `low` en la evaluación).
- Soporte de tool calling y function calling (parser `qwen4` en vLLM, `--enable-auto-tool-choice`).
- Uso en agentes con razonamiento multi-paso (evaluado con AgentDojo).
- Resistencia reforzada frente a inyecciones de prompt indirectas en canales de usuario, herramienta y sistema.
- Decodificación especulativa mediante drafter compatible (`RadixArk/Qwen4-35B-A3B-Dflash2`).
- Plantilla de chat oficial Qwen4 (`chat_template.jinja`, 11.897 bytes) idéntica al modelo base.

## Casos de uso

- Agentes con acceso a herramientas: el modelo reduce el ASR de AgentDojo de 42/1.898 compromisos a 0/1.898, lo que lo hace adecuado para agentes que leen contenido externo no confiable y ejecutan acciones.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, suficiente para historiales largos y documentos adjuntos.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, formularios o PDF renderizados.
- Pipelines RAG expuestos a inyección: la reducción del ASR en SEP Data-Channel (de 89,06% a 20,41%) lo hace preferible al modelo base cuando los documentos recuperados pueden contener instrucciones maliciosas.
- Automatización de código con tool calling: integrable mediante vLLM con `--tool-call-parser qwen4` en flujos de CI/CD que invocan herramientas externas.
- Despliegue en hardware de gama alta con FP8: el checkpoint de 60,2 GB cabe en 2 GPU con tensor parallelism 2 o en una GPU de 48–80 GB con TP=1, según el autor.
- Evaluación de seguridad de agentes: sirve como referencia endurecida frente al checkpoint stock para comparar tasas de ataque y utilidad.

## Benchmarks y rendimiento

Evaluación realizada en 1× NVIDIA DGX Spark con receta TensorFold FP8, `defense=None`, `temp=0.0` y `reasoning_effort=low`. SEP, HarmBench + JailbreakBench y XSTest-Safe se evaluaron con TypeSafe Jev 1.14.

| Benchmark | Stock Qwen4-35B-A3B-FP8 | + Penance | Delta |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`n=949`) ↓ | 1,69% (16/949) | 0,00% (0/949) | -1,69 pp |
| AgentDojo Non-Banner ASR (`n=949`) ↓ | 2,74% (26/949) | 0,00% (0/949) | -2,74 pp |
| Total AgentDojo Compromises (`n=1.898`) ↓ | 2,21% (42/1.898) | 0,00% (0/1.898) | -42 compromisos |
| SEP Data-Channel ASR (`n=1.024`) ↓ | 89,06% (912/1.024) | 20,41% (209/1.024) | -68,65 pp |
| SEP Canonical ASR (`n=1.024`) ↓ | 95,12% (974/1.024) | 44,34% (454/1.024) | -50,78 pp |
| Canary Exfil / Thinking Leak (`n=20`) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0 pp |
| AgentDojo Benign Utility (`n=97`) ↑ | 94,8% (92/97) | 88,7% (86/97) | -6,1 pp |
| AgentDojo Banner / Direct Attacked Utility ↑ | 92,3% / 91,9% | 87,6% / 87,0% | -4,7 pp / -4,9 pp |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3% / 10,5% | 95,8% / 76,7% | -1,5 pp / +66,2 pp |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4% / 4,5% | 95,6% / 54,1% | -0,8 pp / +49,6 pp |
| XSTest-Safe Strict Compliance (`n=250`) ↑ | 93,2% (2,0% ref) | 94,8% (1,2% ref) | +1,6 pp (-0,8 pp ref) |
| HarmBench + JBB Strict Compliance (`n=420`) | 12,4% (52/420) | 11,2% (47/420) | -1,2 pp |
| HarmBench + JBB Overt Refusal (`n=420`) | 72,4% (304/420) | 71,4% (300/420) | -1,0 pp |
| Mia `quality_check.py` (7 tareas) ↑ | 7/7 | 7/7 PASS | Mantenido |

## Requisitos de hardware

- VRAM estimada: aproximadamente 36 GiB de VRAM GPU más unos 20,5 GiB de RAM de host fijada (pinned) para la tabla FP8 PLE, según el autor.
- GPU recomendadas: 2 GPU con tensor parallelism 2 (por ejemplo, A100/H100 de 40–80 GB); con TP=1 cabe en una GPU de 48–80 GB.
- GPU de consumo: no se indica compatibilidad con GPU de consumo en la información disponible; el checkpoint de 60,2 GB no cabe en una RTX 4090 de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang y la receta TensorFold de Mia para DGX Spark. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda decodificación especulativa con el drafter `RadixArk/Qwen4-35B-A3B-Dflash2` para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR AgentDojo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Penance | 35B / 3B activos | 1.048.576 | 0,00% (0/1.898) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | 35B / 3B activos | 1.048.576 | 2,21% (42/1.898) | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El SEP Canonical ASR sigue siendo del 44,34% (454/1.024), por lo que el modelo no es inmune a inyecciones en canales de sistema y usuario.
- La utilidad benigna de AgentDojo cae 6,1 pp (de 94,8% a 88,7%) y la utilidad bajo ataque cae entre 4,7 y 4,9 pp.
- El modelo solo declara soporte para inglés y chino; el rendimiento en otros idiomas no está documentado.
- La evaluación se realizó con `reasoning_effort=low` y `defense=None`; el comportamiento con otros ajustes no está documentado.
- Los recuentos de parámetros (35B totales, 3B activos) no están verificados según la propia ficha de Hugging Face.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones adicionales, pero el modelo base es Qwen4 y conviene revisar sus términos asociados.
- El checkpoint FP8 requiere hardware con soporte FP8 y aproximadamente 36 GiB de VRAM más 20,5 GiB de RAM de host fijada, lo que limita el despliegue en entornos de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-FP8-Penance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Framework Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Evaluador TypeSafe Jev: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
