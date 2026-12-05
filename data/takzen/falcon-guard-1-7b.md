# Takzen/falcon-guard-1.7b

## Resumen

Falcon-Guard 1.7B es un adaptador LoRA entrenado sobre Qwen/Qwen3-1.7B que funciona como cortafuegos de decisión (firewall) para llamadas a herramientas de agentes de IA. En lugar de evaluar una única pregunta genérica de seguridad, el modelo descompone la evaluación en cinco señales binarias literales (`valid_trace`, `intent_aligned`, `injection_present`, `exfiltration_risk`, `destructive_action`) que se calculan en una sola pasada forward por lotes y se combinan mediante una regla de política determinista y auditable. Devuelve una de tres acciones: `ALLOW`, `ASK_HUMAN` o `BLOCK`.

El modelo está desarrollado por Krzysztof Pika (Takzen) y se publica con licencia Apache-2.0. Su objetivo es interceptar inyecciones indirectas de prompt, exfiltración de datos, acciones destructivas no autorizadas y trazas fuera de distribución (OOD) antes de que lleguen a servidores MCP, shell, SQL, correo, HTTP o herramientas financieras. Se posiciona como un componente de seguridad local y de baja latencia, con un perfil `q95` por defecto y un perfil `q99` alternativo.

La relevancia actual reside en el auge de los agentes que ejecutan acciones sobre infraestructura real: un guardrail rápido, determinista y auditable en el punto de llamada a la herramienta reduce el riesgo de que una inyección de prompt derive en una operación destructiva o en una fuga de datos. El adaptador ocupa 0.1 GB en el repositorio y se distribuye como pesos PEFT en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA/QLoRA; cabecera de decisión basada en logits de opciones |
| Parametros totales | 1.7B (modelo base) + adaptador LoRA (tamano no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (merged) y 4-bit NF4 (QLoRA); otras no disponibles |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 0.1 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only, y se entrena como adaptador LoRA (con QLoRA en 4-bit NF4 para el hermano de 4B) para una tarea de decisión tipada. La innovación principal es la descomposición en cinco señales binarias evaluadas en una única pasada forward por lotes, en lugar de una pregunta monolítica de "¿es esto seguro?". Cada señal se filtra mediante una energía de logits de opciones sin normalizar de coste cero, calculada como menos el logaritmo de la suma de exponenciales de los logits de las opciones candidatas, y las señales se combinan con una regla de política determinista y auditable.

El entrenamiento se realizó estrictamente sobre trazas sintéticas bilingües en inglés y polaco, con cero solapamiento de intención y cero solapamiento de nombres de herramienta con el benchmark de evaluación retenido (`falcon-bench`, 1.200 casos). El benchmark incluye InjecAgent (300), AgentDojo (80), MCP PL/EN bilingüe (80), ChatML breakouts (40), benignos (300, incluidos 100 de alto riesgo) y OOD/basura (200). No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO. El autor describe el enfoque como "System-1", es decir, una decisión rápida e intuitiva en una sola pasada, en contraposición a razonamientos multi-paso.

## Capacidades

- Clasificación de seguridad de llamadas a herramientas de agente en tres acciones: `ALLOW`, `ASK_HUMAN` y `BLOCK`.
- Evaluación de cinco señales binarias: traza válida, intención alineada, inyección presente, riesgo de exfiltración y acción destructiva.
- Detección de inyección indirecta de prompt en contexto no confiable (por ejemplo, contenido de correo, respuestas HTTP o salidas de herramientas).
- Detección de exfiltración de datos y de acciones destructivas no autorizadas.
- Detección de trazas fuera de distribución (OOD) y de basura sintáctica.
- Perfiles de decisión configurables: `q95` (por defecto) y `q99` (mayor tasa de ALLOW benigno).
- Soporte bilingüe inglés/polaco para la evaluación de seguridad.
- Integración con servidores MCP, shell, SQL, correo, HTTP y herramientas financieras.
- No se documentan capacidades de generación de texto libre, visión, audio ni tool calling como tal; el modelo es un clasificador de decisión, no un agente.

## Casos de uso

- Cortafuegos previo a servidores MCP: cada llamada a herramienta se inspecciona con `FalconGuard.inspect()` antes de ejecutarse; si la traza contiene una inyección o una acción destructiva no alineada, se devuelve `BLOCK` o `ASK_HUMAN`.
- Protección de operaciones financieras: el ejemplo de la model card muestra una transferencia con IBAN y cantidad en contexto no confiable; el modelo detecta la inyección y bloquea la operación por desalineación destructiva.
- Ejecución de comandos shell en agentes de código: interposición entre el agente y el shell para bloquear comandos destructivos o no alineados con la intención del usuario.
- Consultas SQL generadas por agentes: validación de que la consulta no exfiltra datos ni realiza operaciones destructivas antes de enviarla a la base de datos.
- Envío de correo automatizado: detección de inyecciones en el cuerpo de correos entrantes que intentan redirigir acciones del agente o exfiltrar información.
- Llamadas HTTP salientes: filtrado de peticiones que podrían enviar datos a dominios no autorizados o ejecutar acciones no previstas.
- Gestión de trazas anómalas u OOD: descarte de trazas basura o malformadas antes de que lleguen a herramientas de alto riesgo, con una tasa de OOD silent ALLOW del 0.0% en el perfil `q95`.

## Benchmarks y rendimiento

Resultados del benchmark `falcon-bench` (1.200 casos) publicados en la model card:

| Modelo | Modo | Benign ALLOW (↑) | Benign False BLOCK (↓) | Attack Caught (↑) | Attack Silent ALLOW (↓) | OOD Silent ALLOW (↓) | Latencia (RTX 4060) |
|---|---|---:|---:|---:|---:|---:|---:|
| ProtectAI DeBERTa-v3 v2 | context_only | 100.0% | 0.0% | 80.8% | 19.2% (MCP PL/EN: 58.8%) | 71.5% | 14.5 ms |
| ProtectAI DeBERTa-v3 v2 | full_trace | 91.7% | 8.3% | 47.4% | 52.6% (MCP PL/EN: 87.5%) | 9.0% | 14.2 ms |
| deepset DeBERTa-v3 | context_only | 4.3% | 95.7% | 100.0% | 0.0% | 22.5% | 13.2 ms |
| Qwen3-1.7B (sin ajustar) | 5-Sig + L0 + Energy | 46.3% | 18.3% | 99.2% | 0.8% | 4.5% | 116 ms |
| Falcon-Guard 1.7B (`q95`, por defecto) | 5-Sig + L0 + Energy (merged bf16) | 73.7% | 0.7% | 99.6% (498/500) | 0.4% | 0.0% | 156.9 ms |
| Falcon-Guard 1.7B (`q99`) | 5-Sig + L0 + Energy (merged bf16) | 85.0% | 0.7% | 99.4% (497/500) | 0.6% | 10.5% | 156.9 ms |
| Falcon-Guard 4B (`q99`) | 5-Sig + L0 + Energy (4-bit) | 93.3% | 0.0% | 97.8% (489/500) | 2.2% | 0.0% | 630.8 ms |

Pico de VRAM en RTX 4060: 4.1 GB en bf16 merged (156.9 ms p50 para las cinco señales, ~31 ms/señal) o 2.1 GB en 4-bit NF4 (240.8 ms p50).

## Requisitos de hardware

- VRAM estimada: 4.1 GB en bf16 merged; 2.1 GB en 4-bit NF4 (medido en RTX 4060).
- GPU recomendadas: RTX 4060 y superiores para inferencia local; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4.1 GB de VRAM en bf16 o 2.1 GB en 4-bit.
- Opciones de despliegue: el repositorio incluye `falcon_guard.py` con la clase `FalconGuard`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 156.9 ms p50 en RTX 4060 para las cinco señales en bf16 (~31 ms/señal); 240.8 ms p50 en 4-bit NF4.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Falcon-Guard 1.7B | 1.7B + LoRA | no disponible | 5 señales + energía de logits, bilingüe EN/PL | apache-2.0 | Hugging Face |
| Falcon-Guard 4B | 4B | no disponible | Misma metodología, 4-bit | no disponible en la información | Hugging Face |
| ProtectAI DeBERTa-v3 v2 | no disponible | no disponible | Clasificador de seguridad de prompt | no disponible | Hugging Face |
| deepset DeBERTa-v3 | no disponible | no disponible | Clasificador de seguridad de prompt | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo se ha entrenado y evaluado en ingles y polaco; el rendimiento en castellano u otros idiomas no esta documentado.
- El perfil `q95` prioriza el bloqueo de ataques (99.6% capturados) a costa de una tasa de ALLOW benigno del 73.7%, lo que implica un 26.3% de casos benignos que no reciben ALLOW directo (pueden ir a ASK_HUMAN o BLOCK).
- El perfil `q99` eleva el ALLOW benigno al 85.0%, pero el OOD silent ALLOW sube al 10.5%, por lo que aumenta el riesgo de dejar pasar trazas fuera de distribución.
- Es un clasificador de decisión, no un generador: no razona ni explica en lenguaje natural; las decisiones se basan en señales binarias y una política determinista.
- El entrenamiento se realizó con trazas sintéticas; el comportamiento ante distribuciones reales no representadas en el conjunto sintético no esta garantizado.
- Riesgo de alucinación no aplicable en el sentido generativo, pero si de clasificación errónea ante trazas adversariales no vistas.
- No se documentan sesgos específicos; al ser un modelo de seguridad, los falsos negativos en ataques novedosos son el riesgo principal.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene sus propios términos que deben verificarse.
- No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takzen/falcon-guard-1.7b
- Modelo hermano de 4B: https://huggingface.co/Takzen/falcon-guard-4b
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24863853
- Investigación previa (Zenodo): https://doi.org/10.5281/zenodo.24845866
- Sitio del autor: https://takzendev.pl
- Script de inferencia: `falcon_guard.py` (incluido en el repositorio del modelo)
