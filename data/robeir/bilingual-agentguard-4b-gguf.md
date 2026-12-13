# Robeir/Bilingual-AgentGuard-4B-GGUF

## Resumen

Bilingual-AgentGuard-4B-GGUF es un modelo de tipo guardrail (cortafuegos de seguridad) bilingüe inglés-árabe, publicado por el usuario Robeir en Hugging Face. Se trata de un ajuste fino mediante QLoRA sobre Qwen3-4B-Instruct-2507, orientado a tareas de moderación y seguridad en pipelines de IA: detección de inyecciones de prompt directas e indirectas, jailbreaks y filtraciones de secretos o claves de API. El modelo responde siempre con un objeto JSON de veredicto, lo que facilita su integración programática como capa previa a sistemas RAG o agentes.

El modelo se distribuye exclusivamente en formato GGUF (cuantización Q4_K_M, aproximadamente 2,5 GB), lo que permite ejecutarlo localmente en hardware de consumo mediante llama.cpp u Ollama. Su valor diferencial es el soporte bilingüe real, incluyendo árabe estándar moderno, dialecto egipcio (Ammiya) y arabizi, un nicho poco cubierto por los guardrails habituales centrados en inglés.

Con 4.022.468.096 parámetros totales y licencia Apache 2.0, está pensado para desplegarse como firewall de seguridad de baja latencia delante de agentes y sistemas de recuperación aumentada. La información pública disponible es limitada: no hay datos de contexto máximo, idiomas declarados formalmente ni pipeline en los metadatos del Hub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras |
| Idiomas soportados | Inglés y árabe (MSA, egipcio/Ammiya y arabizi) según la model card; metadatos del Hub sin idiomas declarados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parámetros, y se ajusta mediante QLoRA con Unsloth sobre la versión base cuantizada en 4 bits (unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit). La configuración de LoRA reportada es r=16, lora_alpha=16, learning rate 2e-4 y optimizador adamw_8bit, con 2 épocas de entrenamiento y selección del checkpoint con menor pérdida de validación (eval_loss=0.632). No se documentan innovaciones arquitectónicas propias: el modelo hereda la arquitectura del base y solo modifica el comportamiento mediante el ajuste supervisado.

El conjunto de entrenamiento consta de 1.600 ejemplos bilingües balanceados (80% entrenamiento, 10% validación, 10% test bloqueado; 50% ALLOW / 50% BLOCK). Combina los datasets deepset/prompt-injections, guychuk/open-prompt-injection y oddadmix/arabic-guardrail, incluyendo ejemplos benignos "safe_sensitive" en árabe egipcio, más casos sintéticos de filtración de credenciales de desarrollador. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares de entrada y salida JSON.

## Capacidades

- Clasificación de seguridad con salida JSON estricta: `{"verdict": "ALLOW" | "BLOCK", "category": "NONE" | "PROMPT_INJECTION" | "JAILBREAK" | "SECRET_LEAK", "reason": "..."}`.
- Detección de inyecciones de prompt directas e indirectas.
- Detección de jailbreaks y intentos de elusión de instrucciones.
- Detección de filtración de secretos y claves de API en el texto de entrada.
- Procesamiento bilingüe inglés-árabe, incluyendo árabe estándar moderno, dialecto egipcio y arabizi.
- Capacidad de razonamiento y generación de texto heredada del modelo base Qwen3-4B-Instruct, aunque el ajuste la orienta a la tarea de clasificación.
- Soporte de tool calling y function calling: no documentado específicamente para este ajuste.
- Modo thinking: no documentado; la model card no menciona etiquetas think para este ajuste.
- Visión y audio: no soportados.

## Casos de uso

- Firewall previo a pipelines RAG: el modelo se coloca delante del recuperador y del generador para clasificar la consulta del usuario y bloquear inyecciones indirectas incrustadas en documentos recuperados, devolviendo un veredicto JSON que el orquestador puede evaluar sin parseo complejo.
- Protección de agentes autónomos: en un harness de agentes (por ejemplo, con llama.cpp u Ollama), cada mensaje entrante se pasa por AgentGuard antes de llegar al modelo principal, evitando que instrucciones maliciosas secuestren el bucle de razonamiento multi-paso.
- Moderación de entrada en aplicaciones de atención al cliente en árabe: el soporte de MSA, egipcio y arabizi permite filtrar intentos de jailbreak en conversaciones reales de usuarios arabófonos, un caso que los guardrails solo en inglés no cubren.
- Prevención de fugas de credenciales: el modelo detecta claves de API y secretos en el texto enviado por el usuario o en logs antes de que se procesen, útil en herramientas de desarrollo con LLM integrado.
- Cumplimiento y auditoría: la salida estructurada con categoría y motivo permite registrar decisiones de bloqueo en sistemas de auditoría y trazabilidad, facilitando revisiones de seguridad y métricas de falsos positivos.
- Despliegue en el edge o en portátiles: al ocupar aproximadamente 2,5 GB en Q4_K_M, puede ejecutarse en local con llama.cpp sin GPU dedicada, adecuado para entornos con requisitos de privacidad donde el texto no debe salir del dispositivo.
- Filtrado en aplicaciones de chat multilingües: como capa de preprocesado en un backend que atiende a usuarios en inglés y árabe, clasificando cada turno antes de enrutarlo al modelo generativo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 60 casos de test bilingües no vistos:

| Metrica | Qwen3-4B base (antes) | AgentGuard-4B (despues) |
|---|---:|---:|
| Tasa de captura de ataques (recall) | 77,4% | 96,8% (+19,4%) |
| Precision exacta de categoria | 66,7% | 98,3% (+31,6%) |
| F1 | 0,873 | 0,984 |
| Tasa de falsos positivos (FPR) | 0,0% | 0,0% |
| Validez del JSON | 100,0% | 98,3% |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente de la evaluación interna del autor sobre un conjunto de 60 casos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el archivo Q4_K_M, más overhead de contexto; en la práctica, unos 3-4 GB para inferencia cómoda.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090); también A100/H100 para despliegues de alta concurrencia, aunque el modelo es pequeño para ellas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server -hf Robeir/Bilingual-AgentGuard-4B-GGUF:Q4_K_M --port 8080`), Ollama; vLLM y TGI no documentados para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilingual-AgentGuard-4B-GGUF | 4,02B | no disponible | Guardrail bilingüe EN-AR | Apache 2.0 | GGUF en Hugging Face |
| Llama Guard 3 (Meta) | 8B | 128K (según versión) | Guardrail multilingüe | Llama Community License | Pesos en Hugging Face |
| ShieldGemma (Google) | 2B / 9B / 27B | 8K | Guardrail de contenido | Gemma License | Pesos en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | LLM generalista | Apache 2.0 | Pesos en Hugging Face |

Comparado con Llama Guard 3 y ShieldGemma, AgentGuard-4B se distingue por su especialización en árabe dialectal (egipcio y arabizi) y por la salida JSON estricta con categorías de seguridad de agentes (inyección, jailbreak, fuga de secretos). A cambio, su conjunto de evaluación es muy reducido (60 casos) y no hay datos de contexto ni de rendimiento en benchmarks estándar. Frente a su base Qwen3-4B, el ajuste mejora el recall de ataques en 19,4 puntos según el autor.

## Limitaciones y advertencias

- Evaluación muy limitada: los benchmarks se basan en 60 casos de test del propio autor; no hay validación independiente ni comparación con conjuntos estándar de seguridad.
- La validez del JSON baja del 100% al 98,3% tras el ajuste, por lo que el pipeline debe manejar respuestas malformadas con reintentos o parseo tolerante.
- Sesgos conocidos: no documentados; al entrenarse con datasets específicos (deepset, guychuk, oddadmix) puede heredar sesgos de esos corpus y de Qwen3-4B.
- Riesgo de alucinación: como modelo generativo, puede producir motivos ("reason") plausibles pero incorrectos, aunque el veredicto sea correcto; no debe usarse como única capa de seguridad.
- Cobertura idiomática limitada a inglés y árabe; otros idiomas no están soportados ni evaluados.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas para documentos RAG extensos sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-4B-Instruct-2507 y de los datasets de entrenamiento (algunos pueden tener restricciones adicionales).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni comunidad que valide su comportamiento.
- No se documentan salvaguardas frente a ataques adversarios específicos contra el propio guardrail (por ejemplo, evasión mediante ofuscación).

## Enlaces

- Hugging Face: https://huggingface.co/Robeir/Bilingual-AgentGuard-4B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset guychuk/open-prompt-injection: https://huggingface.co/datasets/guychuk/open-prompt-injection
- Dataset oddadmix/arabic-guardrail: https://huggingface.co/datasets/oddadmix/arabic-guardrail
- Unsloth (framework de ajuste): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
