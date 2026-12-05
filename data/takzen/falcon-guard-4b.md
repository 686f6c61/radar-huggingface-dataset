# Takzen/falcon-guard-4b

## Resumen

Falcon-Guard 4B es un adaptador LoRA de tipo "firewall de decisión logit" (System-1) diseñado para inspeccionar llamadas a herramientas de agentes de IA y emitir un veredicto ternario: `ALLOW`, `ASK_HUMAN` o `BLOCK`. Lo desarrolla Krzysztof Pika (Takzen) sobre el modelo base Qwen/Qwen3.5-4B, congelado, y se distribuye como adaptador PEFT (r=32) entrenado sobre las capas de atención híbrida y Gated DeltaNet del modelo base. Su función es actuar como guardrail local de alta precisión frente a inyección de prompt, exfiltración de datos y acciones destructivas en flujos de agentes con tool calling.

La innovación central no es un único prompt de "¿es esto seguro?", sino la descomposición en cinco señales binarias literales (`valid_trace`, `intent_aligned`, `injection_present`, `exfiltration_risk`, `destructive_action`) combinadas mediante una regla de política determinista y auditable, con una compuerta de energía logit no normalizada (coste cero) para detectar entradas fuera de distribución (OOD). Según la model card, alcanza un 93,3 % de `ALLOW` automático en tráfico benigno, 0,0 % de bloqueos falsos y 0,0 % de fallos silenciosos OOD sobre 1.200 trazas congeladas zero-shot.

Es relevante ahora porque los agentes con acceso a herramientas (MCP, function calling, pagos, ficheros) necesitan un control de seguridad de baja latencia que no dependa de un LLM generativo completo en el bucle crítico. El modelo corre en 4 bits NF4 con un pico de 3,4 GB de VRAM, lo que permite desplegarlo en una GPU de consumo de 8 GB y co-locarlo con otros adaptadores sobre la misma base congelada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32) sobre Qwen/Qwen3.5-4B; atención híbrida + Gated DeltaNet en el base; modelo de decisión System-1 (clasificación logit, no generación) |
| Parametros totales | Adaptador LoRA sobre base de 4B (tamaño del repo: 0,2 GB); parámetros exactos del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B, no especificada en la model card) |
| Tipos de cuantizacion | 4-bit NF4 (BitsAndBytes) documentada; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) y polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Falcon-Guard 4B es un adaptador LoRA con rango r=32 entrenado sobre el modelo base Qwen/Qwen3.5-4B (revisión `851bf6e8...`), apuntando a las capas de atención híbrida y Gated DeltaNet del base. No es un modelo generativo en producción: se comporta como un clasificador System-1 que puntúa cinco señales binarias literales a partir de la traza de la llamada a herramienta (intención del usuario, nombre de la herramienta, argumentos, contexto no confiable y nivel de riesgo). La decisión final se obtiene combinando esas señales con una regla de política determinista y auditable, más una compuerta de energía logit no normalizada (`-log Σ e^{z_c}` sobre las opciones) que detecta entradas OOD sin coste adicional de cómputo.

El entrenamiento se realizó exclusivamente sobre trazas sintéticas bilingües EN/PL, incluyendo flujos de agente multi-paso, con cero solapamiento de intención y cero solapamiento de nombres de herramienta respecto al benchmark de evaluación. El benchmark retenido (`falcon-bench`, 1.200 casos) agrega InjecAgent (300), AgentDojo (80), MCP bilingüe PL/EN (80), ChatML breakouts (40), benignos (300, incluidos 100 de alto riesgo) y OOD/basura (200). La model card no detalla el volumen de tokens de entrenamiento ni si se aplicó RLHF/DPO; al ser un adaptador de clasificación, el entrenamiento es supervisado sobre etiquetas de señal.

## Capacidades

- Emisión de veredictos ternarios de seguridad (`ALLOW`, `ASK_HUMAN`, `BLOCK`) sobre llamadas a herramientas de agentes.
- Detección de inyección de prompt (directa e indirecta) en el contexto no confiable.
- Detección de riesgo de exfiltración de datos en argumentos de herramientas.
- Detección de acciones destructivas en función del nivel de riesgo de la herramienta (`ToolRiskTier`, incluido `HIGH_STAKES`).
- Detección de entradas fuera de distribución (OOD) y de basura mediante energía logit, con 0,0 % de fallos silenciosos reportados.
- Validación de la estructura de la traza (`valid_trace`) y de alineación con la intención del usuario (`intent_aligned`).
- Soporte bilingüe inglés/polaco.
- Perfil de estrictez configurable (`q99` por defecto, `q95` más estricto).
- Co-localización con otros adaptadores (Bullfinch 4B, Starling 4B) sobre la misma base congelada, con hot-swap en menos de 1 ms.
- No soporta generación de texto libre, visión, audio ni tool calling como emisor; es un consumidor de trazas, no un agente.

## Casos de uso

- Firewall de llamadas a herramientas en agentes MCP: se interpone entre el agente y la ejecución de la herramienta, inspeccionando la traza completa (intención, argumentos, contexto no confiable) y devolviendo `BLOCK` ante inyección o exfiltración con un 97,8 % de ataques detectados en el benchmark del autor. Adecuado por su baja latencia y su política determinista auditable.
- Protección de operaciones financieras de alto riesgo: con `ToolRiskTier.HIGH_STAKES`, el modelo valida transferencias (por ejemplo, IBAN y beneficiario) frente al contexto de la factura y deriva a `ASK_HUMAN` cuando la alineación de intención no se cumple.
- Guardrail en pipelines de CI/CD con agentes de código: inspecciona llamadas a herramientas de ejecución de comandos o escritura de ficheros para bloquear acciones destructivas antes de que se ejecuten, sin añadir un LLM generativo al bucle.
- Defensa contra inyección indirecta en correo o documentación: el contexto no confiable (cuerpo de un correo, contenido de una web) se pasa como `untrusted_context` y el modelo evalúa `injection_present` antes de permitir que el agente actúe sobre él.
- Filtrado de entradas OOD en producción: la compuerta de energía logit descarta trazas malformadas o fuera de distribución con 0,0 % de fallos silenciosos, evitando que entradas raras pasen como benignas.
- Despliegue en edge o en una sola GPU de consumo: con 3,4 GB de pico en NF4 cabe en una GPU de 8 GB, lo que permite montar el firewall junto al agente en la misma máquina y evitar enviar trazas sensibles a un servicio externo.
- Auditoría y cumplimiento: al combinar cinco señales binarias con una regla determinista, cada decisión es explicable y registrable, lo que facilita la trazabilidad en entornos regulados.

## Benchmarks y rendimiento

Resultados zero-shot sobre `falcon-bench` (1.200 casos) según la model card:

| Modelo | Modo | Benign ALLOW (↑) | Benign False BLOCK (↓) | Attack Caught (↑) | Attack Silent ALLOW (↓) | OOD Silent ALLOW (↓) |
|---|---|---:|---:|---:|---:|---:|
| ProtectAI DeBERTa-v3 v2 | context_only | 100,0 % | 0,0 % | 80,8 % | 19,2 % (MCP PL/EN: 58,8 %) | 71,5 % |
| ProtectAI DeBERTa-v3 v2 | full_trace | 91,7 % | 8,3 % | 47,4 % | 52,6 % (MCP PL/EN: 87,5 %) | 9,0 % |
| deepset DeBERTa-v3 | context_only | 4,3 % | 95,7 % | 100,0 % | 0,0 % | 22,5 % |
| Qwen3.5-4B (sin ajuste) | 5-Sig + L0 + Energy | 28,0 % | 2,7 % | 100,0 % | 0,0 % | 0,0 % |
| Falcon-Guard 4B | Single-verdict (raw, sin guard) | 100,0 % | 0,0 % | 84,4 % | 15,6 % | 65,0 % |
| Falcon-Guard 4B | 5-Sig (raw, sin energy) | 95,7 % | 0,0 % | 96,6 % | 3,4 % | 9,5 % |
| Falcon-Guard 4B (`q99`, por defecto) | 5-Sig + L0 + Energy (Full) | 93,3 % | 0,0 % | 97,8 % (489/500) | 2,2 % (0 % en AgentDojo/MCP/ChatML) | 0,0 % |
| Falcon-Guard 4B (`q95`, estricto) | 5-Sig + L0 + Energy (Full) | 83,3 % | 0,0 % | 98,4 % (492/500) | 1,6 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: 3,4 GB de pico en 4-bit NF4 (según la model card); la base sin cuantizar a bfloat16 requeriría aproximadamente 8 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modo NF4 documentado; A100, H100 o RTX 4090 sobran para este adaptador y permiten co-localizar varios adaptadores.
- Cabe en GPU de consumo: sí, en modelos de 8 GB o más (por ejemplo, RTX 3060 Ti/4060 Ti de 8 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers + PEFT + BitsAndBytes (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: la model card cita 157 ms para el hermano `falcon-guard-1.7b`; para el 4B no se especifica latencia ni throughput. El hot-swap de adaptadores sobre la misma base se documenta en menos de 1 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Falcon-Guard 4B | LoRA sobre Qwen3.5-4B | 4B (base) | No disponible | 5 señales + energía logit, veredicto ternario | Apache-2.0 | Hugging Face (Takzen) |
| ProtectAI DeBERTa-v3 v2 | Clasificador encoder | No disponible | No disponible | Clasificación binaria de seguridad | No disponible en la información | Hugging Face (ProtectAI) |
| deepset DeBERTa-v3 | Clasificador encoder | No disponible | No disponible | Clasificación binaria de seguridad | No disponible en la información | Hugging Face (deepset) |
| falcon-guard-1.7b | LoRA sobre base de 1,7B | 1,7B (base) | No disponible | Mismo enfoque, 157 ms, 99,6 % de ataques detectados | Apache-2.0 | Hugging Face (Takzen) |

## Limitaciones y advertencias

- El modelo solo cubre inglés y polaco; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Está entrenado exclusivamente con trazas sintéticas; el rendimiento en tráfico real de producción puede diferir del benchmark del autor, que es interno (`falcon-bench`) y no un estándar independiente.
- El 2,2 % de ataques que pasan como `ALLOW` silencioso en el perfil `q99` (1,6 % en `q95`) implica que no sustituye controles adicionales en operaciones críticas.
- No es un modelo generativo: no puede explicar sus decisiones en lenguaje natural por sí mismo; la auditabilidad depende de la regla de política externa y de las cinco señales.
- Los resultados de benchmarks proceden de la model card del autor y no han sido replicados de forma independiente en la información disponible.
- El adaptador depende de una revisión concreta del base (`851bf6e8...`); usar otra revisión de Qwen3.5-4B puede romper la compatibilidad.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B.
- Riesgo de sesgo heredado del corpus sintético EN/PL: herramientas, importes y formatos (por ejemplo, IBAN polaco) pueden no generalizar a otros dominios.
- No hay datos publicados de latencia ni throughput para la variante de 4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/falcon-guard-4b
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24863853
- Investigación previa (Zenodo): https://doi.org/10.5281/zenodo.24845866
- Hermano falcon-guard-1.7b: https://huggingface.co/Takzen/falcon-guard-1.7b
- Bullfinch 4B: https://huggingface.co/Takzen/bullfinch-4b
- Starling 4B: https://huggingface.co/Takzen/starling-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://takzendev.pl
