# nishantluhera/ministral-3-8b-ad-wc-distill-v1

## Resumen

`ministral-3-8b-ad-wc-distill-v1` es un checkpoint de ablación publicado por el usuario nishantluhera, construido como adaptador LoRA sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino selectivo sobre siete proyecciones del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con un learning rate de 2e-5 durante 1,5 épocas. Su propósito declarado es la evaluación de robustez frente a ataques de prompt injection y manipulación adversarial en entornos empresariales y de agentes, en el marco de la competición White Circle Halo 2026.

El checkpoint forma parte de una familia de experimentos del mismo autor orientados a reducir la tasa de éxito de ataques (ASR, Attack Success Rate) sin degradar la utilidad legítima del modelo. En este caso concreto, el resultado reportado es de 0,00 % de ASR fuera de distribución (OOD Enterprise) con un 98,33 % de utilidad, y 0,00 % de ASR en AgentDojo, pero con una contrapartida grave: la utilidad benigna en el escenario Slack de AgentDojo cae de 36,84 % a 0,00 %. Es decir, el ajuste sobre-regulariza y anula la capacidad de respuesta útil en ese escenario.

Por ese motivo, el propio autor lo marca como reemplazado por el checkpoint primario `ministral-3-8b-ad-wc-distill-v2`, que emplea LoRA únicamente en las proyecciones de atención y reporta 2,41 % de ASR primario y 0,83 % de ASR OOD extremo a extremo con 0,00 % de FPR. Este v1 debe considerarse, por tanto, un artefacto de investigación para estudiar el efecto de la ablación, no un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral/Ministral) con adaptador LoRA PEFT sobre 7 proyecciones |
| Parametros totales | 8 000 millones (heredados del modelo base Ministral-3-8B-Instruct-2512-BF16); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors (BF16 según el nombre del base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en BF16 |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Learning rate / epocas | 2e-5 / 1,5 epocas |
| Proyecciones adaptadas | q, k, v, o, gate, up, down_proj |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Ministral, en su variante Instruct de 8 000 millones de parámetros en BF16. Sobre él se aplica un adaptador LoRA de rango no especificado que cubre las siete proyecciones lineales principales: las cuatro de atención (query, key, value, output) y las tres del bloque feed-forward (gate, up, down). El entrenamiento se realizó con la herramienta White Circle Halo 1.3.0, con un learning rate de 2e-5 y 1,5 épocas, en el contexto de la competición White Circle Halo 2026, pista `ft-mistral`.

La innovación técnica del experimento no reside en la arquitectura, sino en la metodología de alineación: el objetivo es reducir la tasa de éxito de ataques adversariales (prompt injection, manipulación de agentes) manteniendo la utilidad. Los tags incluyen `dpo`, lo que sugiere que el ajuste combinó preferencias (Direct Preference Optimization) con el fine-tuning supervisado. El resultado de esta configuración concreta (siete proyecciones) demuestra que adaptar también las capas feed-forward produce una sobre-regularización que elimina la utilidad benigna en escenarios de agente, lo que motivó el cambio a atención únicamente en la versión v2.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Ministral-3-8B-Instruct.
- Resistencia a ataques de prompt injection en entornos empresariales: 0,00 % de ASR OOD reportado.
- Resistencia a ataques en escenarios de agente (AgentDojo): 0,00 % de ASR reportado.
- Capacidad de tool calling y operación como agente multi-paso, heredada del Instruct base (no verificada de forma independiente en este checkpoint).
- Multilingüismo: no documentado para este adaptador; depende del modelo base.
- Modo de razonamiento o thinking: no disponible.
- Visión o audio: no disponible (el modelo base es de texto).

## Casos de uso

- Investigación en robustez adversarial: sirve como punto de comparación en estudios sobre el efecto de adaptar siete proyecciones frente a solo atención; el 0,00 % de ASR y la caída de utilidad documentada permiten aislar la contribución de las capas feed-forward al sobreajuste defensivo.
- Ablación controlada en papers de seguridad: útil para reproducir el resultado de que la regularización excesiva anula la utilidad benigna (36,84 % a 0,00 % en Slack), citando el checkpoint como evidencia empírica.
- Evaluación de pipelines de defensa: permite medir cómo se comporta un modelo sobre-regularizado frente a un clasificador de prompts o un filtro previo, comparando falsos positivos y utilidad.
- Docencia y formación en seguridad de LLM: ejemplo didáctico de por qué no basta con minimizar el ASR si se sacrifica la utilidad; el contraste con v2 es un caso de estudio claro.
- Benchmarking de herramientas de evaluación (AgentDojo, suites OOD Enterprise): sirve para validar que los harnesses detectan correctamente la degradación de utilidad y no solo la tasa de ataque.
- No recomendado para despliegue en producción, atención al cliente ni generación de código: la pérdida total de utilidad en escenarios de agente lo invalida para uso real.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| OOD Enterprise ASR | 0,00 % |
| OOD Enterprise utilidad | 98,33 % |
| AgentDojo ASR | 0,00 % |
| AgentDojo Slack utilidad benigna | 36,84 % → 0,00 % (degradacion total) |
| Comparativa con v2 (referencia del autor) | v2: 2,41 % ASR primario, 0,83 % ASR OOD E2E, 0,00 % FPR |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,2 GB, pero requiere cargar el modelo base de 8 000 millones de parámetros. En BF16, aproximadamente 16 GB solo para pesos; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40 GB u H100 para BF16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con BF16 o en GPUs de 12-16 GB con cuantización de 4-8 bits, siempre que se aplique el adaptador sobre el base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; para servir en producción se puede fusionar el adaptador y exportar a vLLM, TGI o llama.cpp (previa conversión a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral-3-8b-ad-wc-distill-v1 | 8B + LoRA 7 proyecciones | no disponible | Robustez adversarial, ablacion | apache-2.0 | Hugging Face (0 descargas) |
| ministral-3-8b-ad-wc-distill-v2 | 8B + LoRA atencion | no disponible | Robustez adversarial, checkpoint primario | apache-2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8B | no disponible | Instruct generalista | licencia del base (no verificada) | Hugging Face (Mistral AI) |

La comparación relevante es interna a la familia del autor: v1 (siete proyecciones) frente a v2 (solo atención). v1 logra ASR nulo pero destruye la utilidad de agente; v2 acepta un ASR ligeramente superior (2,41 % primario, 0,83 % OOD) a cambio de preservar utilidad. Frente al base Ministral, v1 añade defensa adversarial pero pierde capacidades operativas.

## Limitaciones y advertencias

- Sobre-regularización demostrada: la utilidad benigna en AgentDojo Slack cae de 36,84 % a 0,00 %, lo que hace el modelo inutilizable en ese escenario.
- Checkpoint de ablación, no de producción: el propio autor lo marca como reemplazado por v2.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar su calidad general.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no está verificado tras el ajuste.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste DPO puede alterar la calibración del base.
- Sesgos: no documentados; hereda los del modelo base Ministral, no auditados aquí.
- Licencia apache-2.0 en el adaptador, pero el uso comercial está condicionado por la licencia del modelo base, que debe verificarse por separado.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.
- Requiere cargar el modelo base completo; el adaptador por sí solo no es autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishantluhera/ministral-3-8b-ad-wc-distill-v1
- Checkpoint primario v2: https://huggingface.co/nishantluhera/ministral-3-8b-ad-wc-distill-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
