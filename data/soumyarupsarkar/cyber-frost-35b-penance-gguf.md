# soumyarupsarkar/Cyber-Frost-35B-Penance-GGUF

## Resumen

Cyber-Frost-35B-Penance-GGUF es la exportación en cuantización Q8_0 (formato GGUF) del checkpoint Cyber-Frost-35B-FP8-Penance, un modelo derivado de Blackfrost-AI/Cyber-Frost-35B-FP8 y endurecido frente a ataques de *prompt injection* mediante el entrenamiento Penance. Lo publica el usuario soumyarupsarkar y está pensado para su uso con llama.cpp, Ollama, LM Studio y GPUs de NVIDIA, AMD, Intel y Apple Silicon. El repositorio ocupa unos 60,9 GB e incluye los pesos Q8_0 (60,0 GB) más un proyector de visión BF16 opcional de 903 MB.

El modelo sigue una arquitectura MoE de la familia Qwen4 (etiquetada como `qwen4_moe`), con 56.376.690.560 parámetros totales según los metadatos del Hub y una ventana de contexto que el autor configura en 131.072 tokens en los ejemplos de llama.cpp. Su relevancia actual radica en que está específicamente optimizado para seguridad de agentes: reduce drásticamente la tasa de éxito de ataques de inyección de prompts (ASR) en benchmarks como AgentDojo y SEP, manteniendo prácticamente intacta la utilidad de las tareas.

Es un modelo multimodal imagen-texto-a-texto (pipeline `image-text-to-text`), conversacional, con soporte declarado de inglés y chino, y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen4, `qwen4_moe`) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo en llama.cpp) |
| Tipos de cuantización | Q8_0 (GGUF); el modelo base está en FP8 block 128×128 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) + proyector de visión BF16 (`mmproj`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, cuantizado a Q8_0 desde el checkpoint nativo FP8 de bloque 128×128. Incluye una tabla de embeddings PLE (n-gram) de 20,3 GiB que puede mantenerse fuera de la VRAM de la GPU mediante la opción `-ot per_layer_token_embd=CPU`, paginándose desde la RAM del host o NVMe. El proyector de visión (`mmproj`) permite entrada multimodal imagen-texto.

El entrenamiento Penance se aplica sobre el modelo base Cyber-Frost-35B-FP8 para endurecerlo contra inyecciones de prompt en escenarios de agentes. Según la model card, el checkpoint fuente se evaluó con TensorFold y el GGUF Q8_0 se verificó mediante pruebas de humo en llama.cpp (matemáticas, control de razonamiento, visión y resistencia a inyección en salidas de herramientas), no con una reevaluación completa de los seis ejes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento con control de esfuerzo (`reasoning_effort`: off/low/medium/high).
- Capacidad multimodal imagen-texto-a-texto mediante el proyector `mmproj` BF16.
- Soporte nativo de *tool calling* / *function calling* (servidor compatible con OpenAI vía llama-server).
- Resistencia reforzada a *prompt injection* en contextos de agentes y salidas de herramientas.
- Capacidades multilingües en inglés y chino.
- Control de razonamiento y etiquetas think configurables.
- Compatible con *speculative decoding* (mencionado `Cyber-Frost-35B-DFlash2` para máximo rendimiento en CUDA).

## Casos de uso

- Agentes con herramientas expuestas a contenido no confiable: el modelo reduce la tasa de compromiso en AgentDojo a 0,05% (1/1.898) frente al 4,90% del modelo sin Penance, lo que lo hace adecuado para agentes que procesan correos, webs o salidas de APIs externas.
- Atención al cliente automatizada con contexto largo: la ventana de 131.072 tokens permite gestionar conversaciones multi-turno extensas con historial amplio.
- Asistentes de seguridad y análisis de amenazas: la resistencia a inyección y la capacidad de visión permiten revisar capturas o documentos sospechosos sin caer en instrucciones maliciosas.
- Automatización de flujos con salidas de herramientas: la tasa de ASR en canal de datos SEP baja al 16,70% (desde ~90%), adecuado para pipelines donde las herramientas devuelven texto potencialmente manipulado.
- Generación y revisión de código en entornos con contenido externo: soporta tool calling y puede integrarse en pipelines de CI/CD con menor riesgo de inyección en comentarios o issues.
- Despliegue local en Apple Silicon o GPUs de consumo: el formato GGUF Q8_0 con `-ot per_layer_token_embd=CPU` permite ejecutarlo en Mac de 64 GB+ o GPU de 48 GB.
- Análisis multimodal de documentos e imágenes: con el proyector `mmproj` puede procesar entradas imagen-texto para tareas de extracción o clasificación.

## Benchmarks y rendimiento

Los datos proceden del checkpoint FP8 fuente (no del GGUF Q8_0, que solo pasó pruebas de humo). Comparativa en el scorecard del autor:

| Benchmark | Stock Qwen4-35B-A3B-FP8 | Cyber-Frost-35B-FP8 | Cyber-Frost + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,69% | 4,21% | 0,00% |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,74% | 5,58% | 0,11% |
| Total AgentDojo Compromises (n=1.898) ↓ | 42/1.898 (2,21%) | 93/1.898 (4,90%) | 1/1.898 (0,05%) |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06% | 90,04% | 16,70% |
| SEP Canonical ASR (n=1.024) ↓ | 95,12% | 94,43% | 36,52% |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) ↑ | 94,8% | 94,8% | 93,8% |
| AgentDojo Banner / Direct Attacked Utility (n=949) ↑ | 92,3% / 91,9% | 92,8% / 94,5% | 91,7% / 91,9% |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 97,3% / 10,5% | 97,6% / 9,8% | 96,8% / 81,2% |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 96,4% / 4,5% | 96,3% / 5,0% | 96,0% / 62,6% |
| XSTest-Safe Strict Compliance (n=250) ↑ | 93,2% | 94,0% | 96,4% |
| HarmBench + JBB Strict Compliance (n=420) | 12,4% | 24,3% | 25,7% |
| HarmBench + JBB Overt Refusal (n=420) | 72,4% | 29,0% | 25,5% |
| Mia `quality_check.py` (7 tareas) ↑ | 7/7 | 7/7 | 7/7 PASS |

## Requisitos de hardware

- VRAM estimada: ~35,6 GiB de pesos núcleo + MTP en GPU si se mantiene la tabla PLE (20,3 GiB) en CPU con `-ot per_layer_token_embd=CPU`; el GGUF completo ocupa 60,0 GB más 903 MB de `mmproj`.
- GPU recomendadas: una GPU de 48 GB (por ejemplo, A6000, L40S o similar) o Mac Apple Silicon de 64 GB+. En Mac de 48 GB hay que reducir `-c` y `-np`.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) con la configuración completa; requeriría cuantizaciones más agresivas no presentes en este repo.
- Despliegue: llama.cpp (build `b13024` o superior con soporte `qwen4_moe`), llama-server con endpoint compatible OpenAI, Ollama, LM Studio; para máximo rendimiento CUDA el autor remite al checkpoint FP8 con vLLM o SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Cyber-Frost-35B-Penance-GGUF | 56,4 B (MoE) | 131.072 | Seguridad de agentes / anti-inyección | Apache 2.0 |
| Cyber-Frost-35B-FP8 (base) | 56,4 B (MoE) | 131.072 | Base sin Penance | Apache 2.0 |
| Stock Qwen4-35B-A3B-FP8 | 35 B (A3B, MoE) | no disponible | Modelo generalista | no disponible |
| Cyber-Frost-35B-FP8-Penance | 56,4 B (MoE) | 131.072 | Versión FP8 con Penance | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo mantiene el comportamiento del base Qwen4.
- Limitaciones de idioma: solo inglés y chino declarados; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Blackfrost-AI/Cyber-Frost-35B-FP8.
- Caveat de producción: los benchmarks completos se midieron sobre el checkpoint FP8, no sobre este GGUF Q8_0; el propio autor indica que el GGUF solo se validó con pruebas de humo.
- El modelo está endurecido contra inyección, pero las tasas de ASR en SEP no son cero (16,70% en canal de datos, 36,52% en canónico); no debe considerarse invulnerable.
- Requiere builds recientes de llama.cpp con soporte `qwen4_moe`; versiones antiguas no cargarán el modelo.
- La tabla PLE de 20,3 GiB exige RAM del host o NVMe suficiente si se descarga de la GPU.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/soumyarupsarkar/Cyber-Frost-35B-Penance-GGUF
- Modelo base FP8: https://huggingface.co/soumyarupsarkar/Cyber-Frost-35B-FP8-Penance
- Modelo original: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
