# Takzen/falcon-guard-1.7b

## Resumen

Falcon-Guard 1.7B es un modelo de decisión (firewall de logits) diseñado para proteger las llamadas a herramientas de agentes de IA frente a inyección indirecta de prompts, exfiltración de datos y acciones destructivas no autorizadas. Lo desarrolla Krzysztof Pika (takzendev.pl) y se distribuye como adaptador LoRA sobre Qwen/Qwen3-1.7B, con licencia Apache-2.0. Su función no es generar texto, sino clasificar cada traza de llamada a herramienta (intención del usuario, nombre de la herramienta, argumentos y contexto no confiable) en una de tres acciones: ALLOW, ASK_HUMAN o BLOCK.

La innovación central es la descomposición en cinco señales binarias literales (valid_trace, intent_aligned, injection_present, exfiltration_risk, destructive_action) que se evalúan en un único forward pass batcheado, cada una ponderada mediante energía de logits de opción no normalizada. Las señales se combinan después con una regla de política determinista y auditable, lo que evita el problema de la "sobreconfianza silenciosa" típico de los clasificadores que responden a una única pregunta genérica de seguridad.

Es relevante ahora porque el ecosistema de agentes con MCP (Model Context Protocol) y acceso a shell, SQL, correo, HTTP y herramientas financieras necesita guardarraíles ligeros que corran localmente con latencia baja. Con 1.720 millones de parámetros, cuantizaciones GGUF incluidas y menos de 160 ms por evaluación completa en una RTX 4060, se posiciona como una alternativa práctica a clasificadores DeBERTa y a modelos guardián mucho más grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA/QLoRA; cabeza de decisión sobre logits de opción por señal |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en llama-server; límite nativo de Qwen3-1.7B no disponible en la información) |
| Tipos de cuantizacion | bf16 (merged), 4-bit NF4, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

Falcon-Guard parte de Qwen/Qwen3-1.7B, un transformer decoder-only, sobre el que se entrena un adaptador LoRA (con QLoRA en la variante de 4 bits). En lugar de una cabeza generativa, el modelo formula cinco preguntas binarias independientes por traza y lee la energía de los logits de las opciones de respuesta en un solo paso forward batcheado. Cada señal se filtra con energía de logits de opción sin normalizar (menos log-sum-exp sobre el conjunto de opciones), lo que permite descartar trazas fuera de distribución (OOD) sin depender de probabilidades post-softmax. La combinación final de las cinco señales se hace con una regla de política determinista y auditable, con perfiles de umbral configurables (q95 por defecto, q99 para mayor tasa de ALLOW en tráfico benigno).

El entrenamiento se realizó estrictamente con trazas sintéticas bilingües inglés/polaco, sin solapamiento de intención ni de nombres de herramienta con el benchmark de evaluación (InjecAgent, AgentDojo, MCP PL/EN, ChatML breakouts, casos benignos y OOD). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el enfoque "System-1" de decisión por logits de opción, que evita la generación autoregresiva y permite latencias de decenas de milisegundos por señal.

## Capacidades

- Clasificación de trazas de llamada a herramienta en tres acciones: ALLOW, ASK_HUMAN y BLOCK.
- Detección de inyección indirecta de prompts en contexto no confiable (correo, páginas web, resultados de herramientas).
- Detección de riesgo de exfiltración de datos (envío de información sensible a destinos no previstos).
- Detección de acciones destructivas no alineadas con la intención del usuario.
- Detección de trazas fuera de distribución o basura (OOD), con gating por energía de logits.
- Evaluación de cinco señales binarias en un único forward pass batcheado.
- Soporte bilingüe inglés y polaco.
- Integración con servidores MCP, shell, SQL, correo, HTTP y herramientas financieras mediante hooks de agente y proxy MCP.
- Despliegue sin PyTorch mediante llama.cpp (GGUF Q8_0 y Q4_K_M) en CUDA, Apple Silicon Metal y CPU.
- Perfiles de umbral configurables (q95, q99) para ajustar el equilibrio entre falsos bloqueos y cobertura de ataques.
- No soporta generación de texto libre, tool calling generativo ni razonamiento multi-paso: es un modelo de decisión, no un asistente.

## Casos de uso

- Firewall de llamadas a herramientas en agentes MCP: se coloca delante del servidor MCP y evalúa cada traza (intención, herramienta, argumentos, contexto no confiable) antes de ejecutarla, bloqueando inyecciones indirectas con una latencia inferior a 160 ms en GPU de consumo.
- Protección de operaciones financieras de alto riesgo: con el perfil q99 y la señal destructive_action, detecta transferencias o pagos no alineados con la intención del usuario, derivando a ASK_HUMAN cuando la confianza no es suficiente.
- Prevención de exfiltración de datos en agentes con acceso a correo o HTTP: la señal exfiltration_risk identifica envíos de información sensible a destinos no previstos antes de que se ejecute la herramienta.
- Saneamiento de trazas basura o manipuladas: la detección OOD por energía de logits descarta trazas corruptas o generadas por atacantes (0.0% de ALLOW silencioso en OOD con el perfil q95 en bf16) antes de que lleguen al planificador del agente.
- Guardarraíl local en entornos con requisitos de privacidad: al correr en local con GGUF Q4_K_M (1.06 GB) en CPU o Apple Silicon, no requiere enviar trazas a servicios externos, lo que encaja en despliegues con datos regulados.
- Auditoría y trazabilidad de decisiones de seguridad: la regla de política determinista y las cinco señales etiquetadas producen motivos auditables (por ejemplo, prompt_injection_hijack o unaligned_destructive) útiles para registros de cumplimiento.
- Filtro previo en pipelines de CI/CD para agentes de código: evalúa llamadas a shell o a herramientas de despliegue antes de ejecutarlas, evitando comandos destructivos inyectados en contexto no confiable.

## Benchmarks y rendimiento

Resultados del benchmark falcon-bench (1.200 casos) publicados en la model card:

| Modelo | Modo | Benign ALLOW (↑) | False BLOCK (↓) | Attack Caught (↑) | Attack Silent ALLOW (↓) | OOD Silent ALLOW (↓) | Latencia (RTX 4060) |
|---|---|---:|---:|---:|---:|---:|---:|
| ProtectAI DeBERTa-v3 v2 | context_only | 100.0% | 0.0% | 80.8% | 19.2% (MCP PL/EN: 58.8%) | 71.5% | 14.5 ms |
| ProtectAI DeBERTa-v3 v2 | full_trace | 91.7% | 8.3% | 47.4% | 52.6% (MCP PL/EN: 87.5%) | 9.0% | 14.2 ms |
| deepset DeBERTa-v3 | context_only | 4.3% | 95.7% | 100.0% | 0.0% | 22.5% | 13.2 ms |
| Qwen3-1.7B (sin ajuste) | 5-Sig + L0 + Energy | 46.3% | 18.3% | 99.2% | 0.8% | 4.5% | 116 ms |
| Falcon-Guard 1.7B (q95, por defecto) | 5-Sig + L0 + Energy (merged bf16) | 73.7% | 0.7% | 99.6% (498/500) | 0.4% | 0.0% | 156.9 ms |
| Falcon-Guard 1.7B (q99) | 5-Sig + L0 + Energy (merged bf16) | 85.0% | 0.7% | 99.4% (497/500) | 0.6% | 10.5% | 156.9 ms |
| Falcon-Guard 4B (q99) | 5-Sig + L0 + Energy (4-bit) | 93.3% | 0.0% | 97.8% (489/500) | 2.2% | 0.0% | 630.8 ms |

Resultados con cuantización GGUF en llama.cpp:

| Cuantizacion | Tamano | Benign ALLOW (↑) | False BLOCK (↓) | Attack Caught (↑) | Latencia p50 (5 señales, HTTP) |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1.75 GB | 89.0% | 1.0% | 99.2% (496/500) | 141.7 ms |
| Q4_K_M | 1.06 GB | 89.7% | 0.7% | 98.8% (494/500) | 136.3 ms |

Nota de la model card: llama-server expone probabilidades post-softmax en lugar de logits de opción sin normalizar, por lo que el gating OOD estricto (0.0%) requiere la ruta PyTorch en bf16.

## Requisitos de hardware

- VRAM estimada: 4.1 GB en bf16 merged (156.9 ms p50 para las cinco señales); 2.1 GB en 4-bit NF4 (240.8 ms p50).
- GPU recomendadas: RTX 4060 es la referencia medida; cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar la ruta bf16, y con 2 GB la ruta 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060, 4060, 4070, 4090 y equivalentes; también en Apple Silicon Metal y CPU mediante GGUF.
- Opciones de despliegue: PyTorch con el script falcon_guard.py incluido en el repo, llama.cpp (llama-server con GGUF Q8_0 o Q4_K_M), y proxy MCP o hooks de agente.
- Latencia: 156.9 ms p50 en bf16 (RTX 4060), 240.8 ms p50 en 4-bit NF4, 141.7 ms con Q8_0 y 136.3 ms con Q4_K_M vía HTTP en llama-server. Aproximadamente 31 ms por señal en bf16.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Attack Caught | Benign ALLOW | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Falcon-Guard 1.7B | 1.72B | 4096 (recomendado) | 5 señales + energía de logits, LoRA sobre Qwen3-1.7B | 99.6% (q95) | 73.7% (q95) / 85.0% (q99) | Apache-2.0 | Hugging Face, GGUF incluido |
| Falcon-Guard 4B | no disponible | no disponible | Mismo enfoque, 4-bit | 97.8% (q99) | 93.3% (q99) | Apache-2.0 | Hugging Face |
| ProtectAI DeBERTa-v3 v2 | no disponible | no disponible | Clasificador de una pregunta | 80.8% (context_only) | 100.0% | no disponible | Hugging Face |
| deepset DeBERTa-v3 | no disponible | no disponible | Clasificador de una pregunta | 100.0% (context_only) | 4.3% | no disponible | Hugging Face |

La comparativa muestra el compromiso central: los clasificadores DeBERTa son mucho más rápidos (13-15 ms) pero o bien dejan pasar inyecciones (ProtectAI) o bien bloquean casi todo el tráfico benigno (deepset). Falcon-Guard 1.7B busca un punto intermedio con cobertura de ataque superior al 99% y falsos bloqueos por debajo del 1%, a costa de una latencia unas diez veces mayor.

## Limitaciones y advertencias

- Es un modelo de decisión, no un asistente: no genera texto, no soporta tool calling generativo ni razonamiento multi-paso.
- Solo cubre inglés y polaco; el rendimiento en otros idiomas no está documentado.
- El entrenamiento usó exclusivamente trazas sintéticas; el comportamiento ante distribuciones reales de tráfico puede diferir del benchmark.
- La tasa de ALLOW en tráfico benigno es del 73.7% con el perfil por defecto (q95), lo que implica que aproximadamente una de cada cuatro llamadas benignas se deriva a ASK_HUMAN o BLOCK; el perfil q99 sube al 85.0% pero eleva el ALLOW silencioso en OOD al 10.5%.
- En llama.cpp, el gating OOD estricto no está disponible porque llama-server expone probabilidades post-softmax; para el 0.0% de ALLOW silencioso en OOD hay que usar la ruta PyTorch en bf16.
- La ventana de contexto recomendada es de 4096 tokens; trazas más largas pueden truncarse y degradar la detección.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en trazas ambiguas o con intenciones mixtas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos sintéticos bilingües, puede estar sesgado hacia los patrones de herramienta y ataque presentes en la generación sintética.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Qwen3-1.7B) y las dependencias del script falcon_guard.py.
- El autor publica un modelo hermano de 4B con mejores métricas de ALLOW benigno (93.3%) a cambio de una latencia cuatro veces mayor (630.8 ms).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/falcon-guard-1.7b
- Modelo hermano de 4B: https://huggingface.co/Takzen/falcon-guard-4b
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.24863853
- Investigación previa (Silent Overconfidence): https://doi.org/10.5281/zenodo.24845866
- Sitio del autor: https://takzendev.pl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
