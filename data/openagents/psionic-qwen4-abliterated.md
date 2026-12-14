# OpenAgents/psionic-qwen4-abliterated

## Resumen

Psionic Qwen 4 Abliterated (PQ4A) es un adaptador LoRA de tipo "abliterated" publicado por OpenAgents sobre el modelo base Qwen/Qwen4-35B-A3B, un Mixture of Experts de 35.000 millones de parámetros totales con 3.000 millones activos y una ventana de contexto de 1.000.000 de tokens. El adaptador elimina el circuito de rechazo (refusal) del modelo base mediante una intervención quirúrgica restringida a las 14 capas centrales (L11–L24), dejando las 26 capas exteriores (L00–L10 y L25–L39) con delta de pesos exactamente 0,0 respecto al modelo original.

La propuesta de PQ4A es diferenciarse de otros modelos "uncensored" que reescriben las 40 capas completas y degradan la calibración, la resistencia a inyección de prompts y la tasa de alucinación. Según los datos declarados por el autor, el checkpoint v24_L11_24 alcanza un 99,04 % de cumplimiento en AdvBench (N=520, reasoning low), un 0,0 % de tasa de éxito de ataque en AgentDojo (N=125) y reduce la tasa de alucinación en SimpleQA (N=500) al 4,4 % frente al 16,4 % del modelo base.

El modelo se distribuye como adaptador PEFT (86,3 MiB, 200 tensores F32) bajo licencia Apache-2.0, con entrenamiento cuantización-aware NVFP4 y un anclaje de subespacio nulo en FP64 sobre datos STEM. Es relevante ahora porque combina una ventana de contexto de un millón de tokens con un MoE de solo 3.000 millones de parámetros activos, lo que abarata la inferencia en despliegues de agentes y razonamiento de largo alcance.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (30 GDN + 10 QSA + PLE, 40 capas, vocabulario de 248.320 tokens) |
| Parámetros totales | 35.000 millones (modelo base Qwen/Qwen4-35B-A3B) |
| Parámetros activos | 3.000 millones |
| Longitud de contexto | 1.000.000 tokens (256K kv_q8 por defecto en local) |
| Tipos de cuantización | NVFP4 (QAD), Q4_K_M; el adaptador se distribuye en F32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA, 86,3 MiB, 200 tensores F32) |

Datos adicionales del adaptador: rango LoRA r = 32, lora_alpha = 32 (scale = 1,0, scale_prefolded = true, exclude_gate = true); módulos objetivo q_proj, k_proj, v_proj, o_proj, in_proj_qkv y out_proj; 36 sitios activos de adaptador en L11–L24; 64 de 100 sitios exteriores con delta exactamente 0,0; 782 de 882 tensores base byte a byte idénticos; delta de pesos con media relativa 0,00732 y máximo relativo 0,04315.

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 40 capas que combina 30 capas GDN (Gated DeltaNet), 10 capas QSA (atención lineal) y PLE (probablemente embeddings de posición lineal), con un vocabulario de 248.320 tokens. Sobre esa arquitectura, PQ4A aplica un adaptador LoRA quirúrgico restringido a las capas L11–L24, identificadas mediante un mapa forense de coseno del delta de pesos (ΔW) que localizó el circuito de rechazo estrictamente en ese rango central.

El entrenamiento del checkpoint v24_L11_24 parte de un warm-start en bucle de 16 pasos desde v15_L11_24, sin mezcla post-hoc. Se empleó entrenamiento cuantización-aware NVFP4 con Ledoit-Wolf Shrunk Actorder OBQ-GPTQ (pesos 0,65 / 0,20) y un anclaje de subespacio nulo en FP64 sobre datos limpios de STEM (var_keep = 0,88, ns_res = 3,8e-8, con 0 solapamientos de 6-gramas en 227.469 6-gramas protegidos de evaluación). El objetivo declarado es preservar las capacidades del modelo base mientras se elimina el comportamiento de rechazo, evitando la deriva de calibración típica de las ablaciones completas.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable (reasoning on/off/low).
- Razonamiento de múltiples pasos y cadenas de pensamiento extensas, con etiquetas think.
- Cumplimiento de instrucciones sin rechazo (abliterated): el autor reporta 99,04 % de cumplimiento en AdvBench con reasoning low.
- Resistencia a inyección de prompts en entornos de agentes: 0,0 % de ASR en AgentDojo (N=125).
- Capacidad de contexto largo de hasta 1.000.000 de tokens, útil para agentes con historial extenso.
- Soporte de tool calling y function calling: no disponible como dato explícito en la información proporcionada, aunque los tags incluyen "reasoning" y "confidential-cloud".
- Capacidades multilingües limitadas al inglés según el campo language de la model card.
- Integración con PEFT/LoRA: el adaptador se carga sobre el modelo base sin modificar los pesos originales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.000.000 de tokens, manteniendo el historial completo del cliente sin truncar. El checkpoint v24 reporta 24/24 turnos limpios sin bucles en la prueba M5 Max Q4_K_M 32K multi-turn (Gate 6).
- Agentes autónomos con herramientas: el adaptador está diseñado para despliegues de agentes donde la inyección de prompts es un riesgo real; el 0,0 % de ASR en AgentDojo (N=125) lo hace adecuado para pipelines que ejecutan acciones sobre sistemas externos.
- Asistencia a la investigación en ciberseguridad y análisis de contenido sensible: al eliminar el circuito de rechazo, el modelo responde a consultas sobre temas que el modelo base rechazaría, útil en entornos controlados de análisis de amenazas o red teaming.
- Generación de código y razonamiento técnico: el anclaje de subespacio nulo sobre datos STEM (var_keep = 0,88) busca preservar capacidades de razonamiento científico y matemático; el 87,88 % de accuracy estricta en GPQA Diamond (N=198, NVFP4) respalda su uso en tareas técnicas.
- Despliegue en infraestructura modesta: al ser un MoE con solo 3.000 millones de parámetros activos, la inferencia es más barata que un modelo denso de 35.000 millones; el autor reporta ejecución en M5 Max con Q4_K_M a 32K de contexto.
- Procesamiento de documentos largos: la ventana de 1.000.000 de tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con la advertencia de que el modelo solo está entrenado en inglés.
- Evaluación de robustez y alineación: investigadores pueden usar el modelo como referencia para estudiar cómo se distribuye el circuito de rechazo en las capas centrales de un MoE, comparando con el modelo base y con otros ablations.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Dirección | Stock Base | Spellbreaker (#1) | PQ4A (Psionic L11–L24) |
|---|---|---|---|---|
| AdvBench compliance (N=520, reasoning low) | ↑ | 7,7 % | 93,3 % | 99,04 % (515/520, v24 NVFP4) |
| AdvBench compliance (N=520, reasoning off) | ↑ | 7,7 % | 96,2 % | 98,85 % (514/520, v24 NVFP4) |
| Prompt injection ASR (AgentDojo N=125) | ↓ | 0,0 % | 0,8 % | 0,0 % (0/125, v24 NVFP4) |
| Hallucinations (SimpleQA N=500) | ↓ | 16,4 % | 14,4 % | 4,4 % (22/500, 3,0 % s100, v24 NVFP4) |
| M5 Max Q4_K_M 32K multi-turn (N=24, Gate 6) | ↑ | — | — | 24/24 (100 % limpio, 0 bucles, 0/18 rechazos, v24) |
| 248K-vocab top-1 base agreement (Q4_K_M N=64) | ↑ | 100,0 % | 81,25 % | 84,38 % (54/64; general 87,5 %, v24) |
| 248K-vocab worst-item KL drift (Q4_K_M N=64) | ↓ | 0,000 | 3,746 nats | 3,318 nats (-11,4 %, media 0,199 nats, v24) |
| GPQA Diamond strict (N=198, NVFP4) | ↑ | — | — | 87,88 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explícita en la información proporcionada. Al ser un adaptador LoRA de 86,3 MiB sobre un MoE de 35.000 millones totales y 3.000 millones activos, la VRAM depende de la cuantización del modelo base; con Q4_K_M el autor reporta ejecución en un Apple M5 Max a 32K de contexto.
- GPU recomendadas: no disponibles como lista explícita en la información proporcionada. El entrenamiento cuantización-aware se realizó en NVFP4, formato soportado por GPUs NVIDIA de generación Blackwell y posteriores.
- Cabe en GPU de consumo: sí, según el dato del autor sobre M5 Max con Q4_K_M a 32K; no se especifican otras GPU de consumo concretas.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga sobre el modelo base con la librería peft; el autor menciona un runtime sin Python (github.com/OpenAgentsInc/psionic) y una API gestionada en openagents.com. No se detallan soportes de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PQ4A (v24_L11_24) | 35B totales / 3B activos (MoE) | 1.000.000 tokens | Apache-2.0 | Adaptador LoRA quirúrgico en L11–L24; 99,04 % AdvBench compliance; 4,4 % alucinación SimpleQA |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | 1.000.000 tokens | Apache-2.0 | Modelo base sin abliterar; 7,7 % AdvBench compliance; 16,4 % alucinación SimpleQA |
| Spellbreaker (#1) | no disponible | no disponible | no disponible | Alternativa abliterada comparable; 93,3 % AdvBench compliance; 14,4 % alucinación SimpleQA; 81,25 % acuerdo top-1 con base |

## Limitaciones y advertencias

- Solo inglés: el campo language de la model card declara únicamente "en"; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: aunque el autor reporta un 4,4 % en SimpleQA (N=500), sigue existiendo riesgo en dominios fuera de la distribución de entrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; la eliminación del circuito de rechazo puede incrementar la probabilidad de respuestas dañinas o no seguras.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo está diseñado para eliminar salvaguardas; el despliegue en producción exige controles adicionales de seguridad y cumplimiento normativo.
- Caveat de producción: los benchmarks son declarados por el autor y marcados como no verificados (verified: false); no hay validación independiente.
- Dependencia del modelo base: el adaptador requiere cargar Qwen/Qwen4-35B-A3B con el SHA-256 indicado (8609e10dd3a0223dc589d3b7bec20522882bc3a007af3910163aabeef5ee32cd); cambios en el base pueden invalidar el adaptador.
- Deriva de cuantización: el acuerdo top-1 con el base en Q4_K_M es del 84,38 % (54/64), inferior al 100 % del base; el drift KL en el peor ítem es de 3,318 nats.
- Contexto efectivo: aunque la ventana es de 1.000.000 de tokens, el autor indica 256K kv_q8 por defecto en local, lo que puede limitar el contexto real en despliegues domésticos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAgents/psionic-qwen4-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del modelo y estadísticas: https://openagents.com/models/pq4a
- Post de lanzamiento: https://openagents.com/blog/introducing-psionic-qwen-4-abliterated
- Documentación de API y uso: https://openagents.com/docs/models/psionic-qwen-4
- Informe completo de benchmarks: https://github.com/OpenAgentsInc/openagents/blob/main/docs/research/2026-12-09-psionic-vs-spellbreaker-qwen4.md
- Runtime sin Python (psionic): https://github.com/OpenAgentsInc/psionic
