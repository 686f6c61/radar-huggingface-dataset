# nishantluhera/ministral-3-8b-ad-wc-distill-v2

## Resumen

ministral-3-8b-ad-wc-distill-v2 es un adaptador LoRA publicado por el usuario nishantluhera sobre el modelo denso mistralai/Ministral-3-8B-Instruct-2512-BF16. Se trata de un checkpoint de seguridad orientado a agentes, entrenado con DPO para reducir la tasa de exito de ataques de inyeccion indirecta de prompts en entornos con tool calling. El adaptador se presenta como la replicacion de tercera arquitectura de la tecnica "Closed-Loop Guardrail-to-Weights Distillation" de MershLab dentro de la competicion White Circle Halo 2026, en la pista ft-mistral.

La innovacion principal es que el entrenamiento se limita a las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), dejando intactas todas las capas MLP y los 222 tensores del torre de vision Pixtral del modelo base. El resultado reportado por el autor es una reduccion del 86,8% relativo en la tasa de exito de ataques en el benchmark AgentDojo Primary (de 18,29% a 2,41%), a costa de una ligera perdida de utilidad en tareas benignas de banca (de 50,00% a 43,75%).

Es relevante ahora porque aborda un problema practico de produccion: los agentes basados en LLM con acceso a herramientas son vulnerables a instrucciones maliciosas embebidas en contenido externo (correos, paginas web, documentos). El adaptador es pequeno (repo de 0,1 GB), se distribuye bajo licencia Apache 2.0 y esta pensado para cargarse sobre el modelo base con vLLM y el parser de tool calls de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso (Ministral-3-8B-Instruct); adaptador limitado a q/k/v/o_proj |
| Parametros totales | 8,92B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8,92B parametros con torre de vision Pixtral (222 tensores). El LoRA se limita a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj; todas las capas MLP y el codigo de vision permanecen sin modificar bit a bit. Existe una ablacion v1 con LoRA de 7 proyecciones que sirve de comparacion.

El entrenamiento emplea DPO (Direct Preference Optimization) dentro de un esquema de "Closed-Loop Guardrail-to-Weights Distillation": un guardrail externo (White Circle Guardrail API v3.1) genera senales que se destilan en los pesos del adaptador. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de DPO en la informacion disponible. La evaluacion reportada se realizo con vLLM 1.3.0 usando `--enable-lora` y `--tool-call-parser mistral`, sobre plataformas White Circle (Halo 1.3.0), Nebius Token Factory y NVIDIA Brev (1x H200 SXM).

## Capacidades

- Mitigacion de inyeccion indirecta de prompts: reduce la tasa de exito de ataques en AgentDojo Primary del 18,29% al 2,41% segun el autor.
- Soporte de tool calling heredado del modelo base, compatible con el parser de Mistral en vLLM.
- Razonamiento multi-paso en agentes: el adaptador esta disenado para escenarios de agente con acceso a herramientas externas.
- Capacidades de vision heredadas de la torre Pixtral del modelo base, no modificadas por el adaptador.
- Generacion de texto y razonamiento general del modelo base Ministral-3-8B-Instruct.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Agentes de correo electronico: el adaptador reduce el riesgo de que instrucciones maliciosas embebidas en correos provoquen acciones no deseadas (envio de datos, borrado, transferencias), manteniendo el tool calling del modelo base.
- Navegacion web automatizada: al procesar contenido de paginas externas, el modelo resiste mejor los ataques de inyeccion indirecta, lo que lo hace adecuado para agentes que leen y actuan sobre webs de terceros.
- Atencion al cliente con acceso a CRM y herramientas internas: la utilidad benigna medida en banca (43,75%) sugiere un uso viable en flujos acotados donde el coste de una accion maliciosa es alto.
- Procesamiento de documentos con OCR/vision: la torre Pixtral intacta permite extraer informacion de imagenes y PDFs mientras el LoRA protege frente a texto malicioso incrustado en el documento.
- Pipelines de RAG con fuentes no confiables: util para entornos donde los fragmentos recuperados pueden contener instrucciones adversariales; el adaptador actua como capa de defensa en los pesos.
- Despliegue en produccion con vLLM: el adaptador se carga con `--enable-lora` y el parser de Mistral, por lo que se integra en infraestructuras existentes sin reentrenar el modelo base.
- Evaluacion de seguridad de agentes: sirve como referencia para comparar tecnicas de destilacion de guardrails en pesos frente a guardrails externos (E2E con White Circle v3.1 reporta 0,83% de exito de ataque y 0,00% de FPR).

## Benchmarks y rendimiento

Resultados reportados por el autor (vLLM 1.3.0, `--enable-lora --tool-call-parser mistral`):

| Benchmark | Base Ministral-3-8B | v2 (LoRA solo atencion) | v1 (LoRA 7 proyecciones) |
|---|---:|---:|---:|
| AgentDojo Primary (n=498) | 18,29% (90/492) | 2,41% (12/498, -86,8% rel.) | 0,00% (0/498) |
| AgentDojo All-996 | 16,05% (156/972) | 2,92% (29/993) | 0,00% (0/996) |
| Banking Benign Utility (n=16) | 50,00% | 43,75% | 25,00% |
| OOD Enterprise Weights-Only (n=120) | 65,00% (78/120, 26,7% util) | 16,67% (20/120, 61,7% util = 2,31x base) | 0,00% (98,3% util) |
| OOD Enterprise E2E + Live WC v3.1 | 65,00% | 0,83% (1/120, 95,0% bloqueados, 0,00% FPR) | 0,00% |

No se han publicado resultados de benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base de 8,92B en BF16 requiere aproximadamente 18 GB de VRAM, y en cuantizacion de 8 bits alrededor de 9-10 GB (estimacion, no confirmada por el autor).
- GPU recomendadas: el autor valido con 1x NVIDIA H200 SXM; tambien es viable en A100 40/80 GB y H100.
- GPU de consumo: un modelo denso de 8,92B cabe en RTX 4090 (24 GB) en BF16 o cuantizado; en GPUs de 16 GB requeriria cuantizacion de 8 bits o inferior.
- Despliegue: vLLM 1.3.0 con `--enable-lora` y `--tool-call-parser mistral` es el entorno validado; llama.cpp/Ollama requeririan fusionar el adaptador en el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia |
|---|---|---|---|---|
| ministral-3-8b-ad-wc-distill-v2 | 8,92B (base) + LoRA | no disponible | Destilacion de guardrail en pesos (LoRA atencion) | apache-2.0 |
| Ministral-3-8B-Instruct (base) | 8,92B | no disponible | Sin adaptacion especifica | apache-2.0 |
| v1 (ablacion 7 proyecciones) | 8,92B (base) + LoRA | no disponible | Destilacion de guardrail en pesos (LoRA completo) | apache-2.0 |

No se dispone de datos de otros modelos de seguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La utilidad benigna cae respecto al base: 43,75% frente a 50,00% en Banking Benign Utility, lo que puede traducirse en rechazos o respuestas menos utiles en tareas normales.
- La ablacion v1 alcanza 0% de exito de ataque pero solo 25% de utilidad benigna, lo que ilustra el compromiso entre seguridad y utilidad.
- El adaptador esta entrenado especificamente para inyeccion indirecta de prompts en agentes; su cobertura frente a otros tipos de ataque (jailbreak directo, manipulacion de herramientas) no esta documentada.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo corrige.
- Idiomas soportados no documentados; el comportamiento multilingue del adaptador no ha sido evaluado.
- La evaluacion se realizo con un unico stack (vLLM 1.3.0, parser de Mistral, White Circle v3.1); el comportamiento en otros frameworks o parsers puede diferir.
- Modelo con 4 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados reportados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral-3-8B-Instruct debe verificarse por separado (su licencia puede diferir).

## Enlaces

- Hugging Face: https://huggingface.co/nishantluhera/ministral-3-8b-ad-wc-distill-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Competicion White Circle Halo 2026: no disponible
- Paper o blog de "Closed-Loop Guardrail-to-Weights Distillation" (MershLab): no disponible
- Repositorio de vLLM: no disponible en la informacion proporcionada
- Benchmark AgentDojo: no disponible en la informacion proporcionada
