# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se distribuye aquí en formato MLX cuantizado a 8 bits, una variante pensada para ejecución local sobre silicio Apple mediante la librería MLX. El modelo resuelve el problema del razonamiento y la codificación agéntica en entornos locales: combina una arquitectura MoE dispersa con un total de 55.518.000.128 parámetros según los safetensors del repositorio, de los cuales aproximadamente 3.000 millones se activan por token.

La arquitectura es un transformer híbrido de 40 capas que alterna atención lineal Gated DeltaNet con atención completa dispersa QSA en proporción 3:1, sobre una autopista de Hyper-Connection de 4 flujos, e incorpora una recurrencia central de tres pasadas embebida en las capas L12..27. El modelo integra de forma nativa identidad sin system prompt, alineamiento calibrado de rechazo y soporte de tool calling sobre los 19 tools canónicos del protocolo MCP de Hanzo.

Es relevante ahora porque representa una de las primeras propuestas de modelo frontera abierto con capacidades agénticas y de codificación integradas en los pesos, sin adaptadores externos, y con un ecosistema de ejecución propio (hanzo-engine) que incluye kernels Metal, decodificación especulativa por difusión de bloques DFlash 2 y atención dispersa latente. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE dispersa: 40 capas (3:1 Gated DeltaNet linear attention + QSA sparse full attention), Hyper-Connection de 4 flujos, recurrencia central de 3 pasadas en L12..27 |
| Parametros totales | 55.518.000.128 (según safetensors) |
| Parametros activos | ~3B (MoE con 256 expertos enrutados, top-8 routing + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante MLX); existe variante MLX 4-bit y GGUF en el ecosistema |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 8-bit); tamaño del repo 59,1 GB |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8 más un experto compartido denso, lo que da unos 3.000 millones de parámetros activos por token sobre un total de 55.518.000.128. Las 40 capas son híbridas: combinan atención lineal Gated DeltaNet con atención completa dispersa QSA en proporción 3:1, montadas sobre una autopista de Hyper-Connection de 4 flujos. Además, incorpora una recurrencia central de tres pasadas embebida en las capas L12..27, materializada en `zen7_loop_weights.safetensors` y configurada en `config.json["zen7_loop"]`.

El modelo integra en los pesos la identidad Zen 7 sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y un alineamiento de rechazo calibrado (`zen7_align`) que reduce los rechazos excesivos en tareas técnicas y de seguridad benignas manteniendo la seguridad estricta ante peticiones dañinas. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esos datos no están disponibles. Como innovaciones técnicas destacan el soporte nativo de `<tool_call>` sobre los 19 tools MCP canónicos, el modo Freehand de ejecución con harness mínimo (~165 palabras de prompt de runtime, timeouts fijados por el modelo, contexto autogestionado y medidor por turno) y la ejecución nativa en hanzo-engine con kernels Metal, prefill MoE con binning por GPU, decodificación especulativa por difusión de bloques DFlash 2 y Latent Sparse Attention (LSA).

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Codificación agéntica con soporte nativo de `<tool_call>` sobre 19 tools MCP canónicos: fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo.
- Ejecución en modo Freehand con harness mínimo y gestión autónoma de contexto y timeouts.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento de rechazo calibrado para tareas técnicas y de seguridad benignas.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Razonamiento y planificación mediante los tools think y plan.
- Memoria y gestión de tareas a través de los tools memory y tasks.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Agente de codificación en local: el modelo puede operar sobre repositorios mediante los tools fs, code, git y exec, ejecutando ciclos de edición y prueba en una máquina Apple con MLX, sin depender de la nube.
- Automatización de pipelines de CI/CD: con soporte nativo de tool calling puede invocar comandos de shell, inspeccionar diffs y proponer correcciones dentro de un flujo de integración continua.
- Asistente de investigación técnica: el tool research combinado con fetch y browser permite recopilar y sintetizar información de fuentes web manteniendo el contexto de la tarea.
- Gestión de tareas y planificación: los tools plan, tasks y tracker permiten descomponer objetivos complejos en pasos y hacer seguimiento del progreso en un agente autónomo.
- Atención al cliente multilingüe: el soporte de inglés, chino y otros idiomas, junto con la identidad nativa sin system prompt, permite desplegar conversaciones multi-turno con contexto gestionado por el propio modelo en modo Freehand.
- Ejecución local con privacidad de datos: la variante MLX 8-bit permite correr el modelo en hardware Apple sin enviar información sensible a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Desarrollo de herramientas MCP: sirve como banco de pruebas para integraciones con el protocolo MCP de Hanzo, validando los 19 tools canónicos en escenarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio MLX 8-bit ocupa 59,1 GB, por lo que se requiere memoria unificada o VRAM de al menos ~60 GB para cargar los pesos completos; la variante MLX 4-bit reduce el requisito aproximadamente a la mitad.
- GPU recomendadas: el formato MLX está diseñado para silicio Apple (memoria unificada de chips M-series con 64 GB o más); la model card menciona ejecución nativa en hanzo-engine con soporte Metal, CUDA y ROCm, pero esta variante concreta es MLX.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o menos en formato 8-bit; la variante 4-bit podría aproximarse en equipos con 32 GB de memoria unificada, aunque no se confirma en la información disponible.
- Opciones de despliegue: hanzo-engine (`hanzo-engine serve -m zenlm/zen7-35b-a3b-mlx-8bit --port 36900`), mlx-lm (`mlx_lm.generate`), y variantes GGUF para llama.cpp u Ollama en el ecosistema Zen 7.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La propia model card sitúa a Zen 7 frente a sus hermanos de familia (zen6-nano de 2B/4B/9B para edge, zen7-coder como especialista en codificación y zen7-max de 2T+ en roadmap), pero no ofrece comparaciones cuantitativas con modelos de terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (35B-A3B) | 55.518.000.128 totales / ~3B activos | no disponible | apache-2.0 | MLX 8-bit, MLX 4-bit, GGUF |
| zen6-nano (2B/4B/9B) | 2B / 4B / 9B | no disponible | no disponible | MLX |
| zen7-coder | no disponible | no disponible | no disponible | próximamente |
| zen7-max | 2T+ | no disponible | no disponible | roadmap |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan métricas de fidelidad ni de tasas de alucinación.
- La longitud de contexto no está especificada, lo que dificulta planificar despliegues con ventanas largas.
- El soporte idiomático declarado se limita a inglés, chino y multilingüe sin detalle de cobertura; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del ecosistema hanzo-engine y de los tools MCP asociados antes de integrarlos en producción.
- El formato MLX 8-bit está orientado a hardware Apple; el despliegue en GPU NVIDIA o AMD requiere otras variantes (GGUF u otras) no incluidas en este repositorio.
- El alineamiento de rechazo calibrado reduce falsos rechazos, pero no elimina el riesgo de respuestas inseguras ni de sobre-rechazo en casos límite.
- El modelo depende de un ecosistema propietario (hanzo-engine, protocolo MCP de Hanzo) para aprovechar al máximo sus capacidades agénticas; fuera de él, el rendimiento puede diferir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- zen6-nano 2B MLX: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- zen6-nano 4B MLX: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- zen6-nano 9B MLX: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Hanzo HIPs: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo ZIPs: https://zips.zoo.ngo
