# Xylolabs/Agent-Venus-35BA3B-MLX-3bit

## Resumen

Agent-Venus-35BA3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo inclusionAI/Agent-Venus-35BA3B, publicada por Xylolabs el 28 de diciembre de 2026. El modelo base es un agente mixto de mezcla de expertos (MoE) desarrollado por el equipo Venus de Ant Group, orientado a tareas con herramientas, ficheros, navegador y aplicaciones de escritorio. Esta versión cuantizada ocupa 28,67 GB e incluye el drafter MTP (913 MB) para decodificación especulativa en mlx-lm y oMLX.

La relevancia de esta publicación radica en que reduce el peso de un modelo de 35B de parámetros totales y 3B activos a un tamaño manejable en equipos Apple Silicon mediante MLX, manteniendo un acuerdo top-1 del 85,5 % con el original en BF16 y una divergencia KL media de 0,2249. Es una opción práctica para desplegar agentes locales con tool calling sin depender de GPU NVIDIA.

La cuantización es solo de texto (el modelo base es multimodal, pero esta versión no incluye visión) y está dirigida a desarrolladores que usan el ecosistema MLX en macOS. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia qwen4_moe), con drafter MTP para decodificación especulativa |
| Parametros totales | 35B (según el nombre del modelo y el modelo base) |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX), con drafter MTP incluido |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 28,67 GB en total (incluye model-mtp.safetensors de 913 MB) |

## Arquitectura y entrenamiento

El modelo base Agent-Venus-35BA3B es un MoE multimodal desarrollado por el Venus Team de Ant Group, entrenado para completar tareas con herramientas, ficheros, navegador y aplicaciones de escritorio respetando el alcance de la petición del usuario. La arquitectura concreta se describe en el informe técnico (arXiv:2612.39625), pero la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La versión MLX-3bit es una cuantización post-entrenamiento realizada por Xylolabs. Incluye un drafter MTP (multi-token prediction) de 913 MB que permite decodificación especulativa en oMLX 0.8.6rc1 o superior con `mtp_enabled = true`. La cuantización es solo de texto: aunque el modelo base es multimodal, esta versión no conserva las capacidades de visión.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Uso de herramientas (tool calling) y function calling, con entrenamiento específico para agentes.
- Razonamiento multi-paso y ejecución de tareas agénticas en entornos de ficheros, navegador y escritorio.
- Capacidad de computer use (CUA) heredada del modelo base, con skill de escritorio publicada por el equipo original.
- Decodificación especulativa mediante drafter MTP en oMLX.
- Sin capacidades de visión en esta cuantización (solo texto).

## Casos de uso

- Agentes de automatización de escritorio en macOS: el modelo puede integrarse en oMLX con el drafter MTP activado para ejecutar acciones sobre aplicaciones locales, aprovechando su entrenamiento específico en computer use y su tamaño reducido de 28,67 GB.
- Asistentes de código con tool calling: al soportar function calling y estar entrenado para tareas agénticas, puede integrarse en flujos de edición de ficheros y ejecución de comandos en entornos de desarrollo locales sobre Apple Silicon.
- Atención al cliente en inglés y chino: el soporte bilingüe y la naturaleza conversacional del modelo permiten desplegar chatbots multi-turno en equipos sin GPU NVIDIA.
- Automatización de navegador: el modelo base está entrenado para trabajar con navegadores, por lo que puede orquestar tareas web en pipelines de scraping o testing automatizado.
- Evaluación local de agentes en investigación: la cuantización de 28,67 GB permite ejecutar experimentos de agentes en un Mac con 64 GB de memoria unificada, sin infraestructura de servidor.
- Prototipado de flujos multi-paso: el drafter MTP reduce la latencia en generaciones largas, lo que lo hace adecuado para pruebas iterativas de razonamiento agéntico.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad respecto al original en BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Cuantización | Tamaño | Chat KL | Tool use KL | Code KL | Long texts KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 59,93 GB | 0,0816 | 0,3473 | 0,0103 | 0,0236 | 0,0894 | 91,8 % |
| MLX 6-bit | 46,75 GB | 0,0937 | 0,3588 | 0,0133 | 0,0300 | 0,0984 | 91,0 % |
| MLX 4-bit | 35,73 GB | 0,1309 | 0,4137 | 0,0270 | 0,0586 | 0,1331 | 89,2 % |
| **MLX 3-bit** | 28,67 GB | 0,2150 | 0,5372 | 0,0679 | 0,1384 | 0,2249 | 85,5 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 28,67 GB de pesos, más overhead de MLX; se recomienda al menos 32 GB de memoria unificada en Apple Silicon, y 48-64 GB para contexto largo.
- GPU recomendadas: Apple Silicon (M2 Max, M3 Max, M4 Max o superiores); no es compatible con GPU NVIDIA en este formato.
- Cabe en consumer GPU: en Apple Silicon con 32 GB o más; no en GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: mlx-lm (requiere PR 2140), oMLX 0.8.6rc1 o superior para usar el drafter MTP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MLX-3bit | 35B totales / 3B activos | no disponible | apache-2.0 | MLX safetensors | Hugging Face |
| Agent-Venus-35BA3B (base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors BF16 | Hugging Face |
| Agent-Venus-125BA6B | 125B totales / 6B activos | no disponible | apache-2.0 | safetensors | Hugging Face |
| Xylolabs MLX 4-bit | 35B totales / 3B activos | no disponible | apache-2.0 | MLX safetensors (35,73 GB) | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: esta cuantización no incluye las capacidades multimodales del modelo base.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La cuantización de 3 bits degrada la fidelidad: el acuerdo top-1 baja al 85,5 % y la KL en tool use sube a 0,5372, lo que puede afectar a tareas agénticas sensibles.
- Riesgo de alucinación en tool calling y computer use, especialmente con la cuantización agresiva.
- Requiere mlx-lm con el PR 2140, que puede no estar fusionado en la versión estable.
- No es compatible con llama.cpp, vLLM ni Ollama en este formato.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Informe técnico: https://arxiv.org/pdf/2612.39625
- Repositorio GitHub del modelo base: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Project page: https://www.inclusion-ai.org/Agent-Venus/
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- PR 2140 de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-6bit
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-8bit
- License: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
