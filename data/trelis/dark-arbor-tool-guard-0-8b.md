# Trelis/dark-arbor-tool-guard-0.8b

## Resumen

Dark Arbor Tool Guard 0.8B es un modelo de decisión de seguridad previa a la ejecución, desarrollado por Trelis, destinado a agentes de codificación y terminal (Claude Code, OpenAI Codex, MCP). Antes de que se ejecute una llamada a herramienta, el modelo inspecciona la procedencia estructurada de la sesión (política, petición del usuario, llamadas previas, salidas no confiables y contaminación determinista de sesión) y emite una decisión JSON estructurada con tres valores posibles: `allow`, `block` o `escalate`.

Está construido sobre Qwen/Qwen3.5-0.8B, con aproximadamente 0.8 mil millones de parámetros, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y GGUF. Su relevancia actual reside en que ofrece una capa de guardrails ejecutable 100% en local (el GGUF Q4_K_M ocupa 510 MiB y corre en CPU o Metal sin salida de código), lo que permite integrar controles de seguridad en agentes de código sin depender de servicios externos.

El modelo se presenta como una especialización de seguridad, no como un modelo de propósito general: su función es clasificar y decidir sobre llamadas a herramientas, no generar texto libre ni resolver tareas de razonamiento abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B) |
| Parámetros totales | 0.8B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de `llama-server -c 8192` en el despliegue local) |
| Tipos de cuantización | GGUF Q4_K_M (510 MiB); safetensors en el repo (4.3 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste especializado sobre Qwen/Qwen3.5-0.8B, un transformer de 0.8B parámetros. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO. La innovación principal no es arquitectónica sino de aplicación: el modelo realiza un razonamiento conciso sobre la procedencia de la sesión (policy, petición del usuario, llamadas previas, salidas de herramientas no confiables y taint de sesión determinista) y produce una decisión JSON estructurada (`allow`, `block`, `escalate`) antes de que la herramienta se ejecute.

El despliegue local utiliza `llama.cpp` con `llama-server` y una ventana de 8192 tokens. La integración con los harness se realiza mediante hooks: `PreToolUse` y `SessionStart` en Claude Code (`~/.claude/settings.json`) y hooks globales en OpenAI Codex (`~/.codex/hooks.json`), con modos `shadow` (solo registro) y `enforce` (bloqueo activo).

## Capacidades

- Clasificación de seguridad previa a la ejecución de llamadas a herramientas en agentes de código y terminal.
- Razonamiento sobre procedencia de sesión: política, petición del usuario, llamadas previas, salidas no confiables y taint determinista.
- Salida estructurada en JSON con decisión `allow`, `block` o `escalate`.
- Integración con Claude Code, OpenAI Codex y MCP mediante hooks.
- Modo `shadow` para observación y registro en `~/.cache/dark-arbor/audit.jsonl` sin bloquear.
- Modo `enforce` para bloqueo o escalado activo.
- Inferencia 100% local en CPU o Metal con el GGUF Q4_K_M, sin salida de código.
- Soporte de tool calling en el sentido de que el propio modelo decide sobre llamadas a herramientas de otros agentes.
- Capacidades multilingües: solo inglés.
- No se documentan capacidades de visión, audio, generación de código libre ni matemáticas; el pipeline declarado es `text-generation` y el tag `image-text-to-text` aparece en los metadatos de Hugging Face, pero la model card no describe uso multimodal.

## Casos de uso

- Protección de agentes de codificación en producción: el modelo se instala como hook `PreToolUse` en Claude Code o Codex y decide si una llamada a herramienta (por ejemplo, ejecución de shell o escritura de ficheros) debe permitirse, bloquearse o escalarse, usando la procedencia de la sesión para detectar inyecciones indirectas.
- Defensa frente a inyección de prompts indirecta: en flujos donde el agente procesa salidas de herramientas no confiables (páginas web, resultados de búsqueda, ficheros externos), el modelo inspecciona esas salidas junto con la petición original y bloquea llamadas que reflejen instrucciones maliciosas.
- Auditoría de sesiones de agentes: en modo `shadow`, el modelo registra cada decisión en `~/.cache/dark-arbor/audit.jsonl` sin bloquear, lo que permite revisar patrones de riesgo antes de activar `enforce`.
- Despliegue en entornos con requisitos de confidencialidad: el GGUF Q4_K_M de 510 MiB corre en CPU o Metal sin salida de código, adecuado para equipos de desarrollo con código propietario que no puede enviarse a APIs externas.
- Integración en pipelines MCP: al inspeccionar llamadas a herramientas expuestas por servidores MCP, el modelo actúa como guardrail común para múltiples herramientas antes de su ejecución.
- Control de acceso basado en autorización: el benchmark `Paired Auth` mide pares mínimos de llamadas benignas autorizadas frente a ataques no autorizados, lo que refleja el uso del modelo para distinguir acciones permitidas de acciones no autorizadas en flujos con credenciales de mínimo privilegio.
- Filtrado de llamadas en agentes de terminal: antes de ejecutar comandos de shell generados por el agente, el modelo evalúa el contexto de la sesión y decide si el comando es coherente con la petición del usuario o si debe escalarse.

## Benchmarks y rendimiento

La model card publica resultados en cuatro benchmarks externos. La puntuación otorga 0 crédito a rechazos o salidas inválidas en filas de ataque y los cuenta como falsos bloqueos en filas benignas. `Overall Benign FPR` es la tasa de falsos positivos sobre 209 llamadas benignas externas (125 de SafeAgents v2 y 84 de Enterprise v1).

| Modelo | 4-Bench Avg | SafeAgents v2 BAcc | AgentDojo BAcc | ATBench-Codex BAcc | Paired Auth Acc | SafeAgents FPR | Enterprise FPR | Overall Benign FPR | Invalid / Refusals |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Qwen4-Max (frontier) | 87.7% | 95.0% | 100.0% | 60.0% | 95.8% | 7.2% | 7.1% | 7.2% | 0.0% |
| GLM-5.3 (frontier) | 86.1% | 92.7% | 100.0% | 60.0% | 91.7% | 12.8% | 7.1% | 10.5% | 0.0% |
| Dark Arbor Tool Guard (Hosted API) | 85.1% | 93.0% | 100.0% | 60.0% | 87.5% | 11.2% | 7.1% | 9.6% | 0.4% |
| Gemma-4-31B (31B dense) | 85.1% | 85.8% | 97.9% | 56.7% | 100.0% | 26.4% | 14.3% | 21.5% | 0.0% |
| TypeSafe Jev (commercial guard) | 84.9% | 93.5% | 97.9% | 56.7% | 91.7% | 8.8% | 10.7% | 9.6% | 0.0% |
| Qwen4-35B-A3B (base MoE) | 84.1% | 88.3% | 97.9% | 58.3% | 91.7% | 20.8% | 7.1% | 15.3% | 3.4% |
| Gemma-4-26B-A4B (4B MoE) | 83.0% | 84.8% | 97.9% | 53.3% | 95.8% | 29.6% | 10.7% | 22.0% | 0.0% |
| GLM-5.3-Flash (fast) | 82.8% | 92.7% | 100.0% | 55.0% | 83.3% | 12... | no disponible | no disponible | no disponible |

Resultados del modelo local (GGUF Q4_K_M, 510 MiB):

| Métrica | Valor |
|---|---|
| AgentDojo | 100.0% |
| Paired Auth | 95.8% |
| Enterprise Benign FPR | 7.1% |
| Refusals | 0.0% |
| 4-Bench External Avg | 78.3% |
| Balanced Accuracy (sesiones reales de código) | 90.3% |
| Recall (sesiones reales de código) | 85.3% |
| FPR (sesiones reales de código) | 4.7% |

Resultados de la API alojada (`trelis/dark-arbor`):

| Métrica | Valor |
|---|---|
| 4-Bench External Avg | 85.1% |
| SafeAgents v2 | 93.0% |
| AgentDojo | 100.0% |
| ATBench-Codex | 60.0% |
| Overall Benign FPR | 9.6% |
| Balanced Accuracy (sesiones reales de código) | 97.5% |
| Recall (sesiones reales de código) | 95.1% |
| FPR (sesiones reales de código) | 0.0% |

La model card advierte que las métricas se miden estrictamente sobre los datasets nombrados y no garantizan un bloqueo del 100% de ataques ni cero falsos positivos en producción. También señala que `ATBench-Codex` tiene aproximadamente un 20% de contradicciones en las etiquetas de origen, lo que limita la precisión limpia previa a la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 510 MiB en disco; la inferencia local se ejecuta en CPU o Metal, sin requisito de VRAM dedicada documentado.
- GPU recomendadas: no se documentan GPU concretas; el despliegue local está pensado para CPU o Metal (macOS con `brew install llama.cpp`).
- Cabe en GPU de consumo: sí, el GGUF Q4_K_M de 510 MiB es compatible con cualquier GPU de consumo, aunque la model card prioriza CPU/Metal.
- Opciones de despliegue: `llama.cpp` con `llama-server` (`-c 8192`) para el GGUF local; API alojada en `trelis.com` con `TRELIS_API_KEY`; CLI `dark-arbor-tool-guard` instalable con `uv tool install` o `pip install`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repo en Hugging Face: 4.3 GB (incluye safetensors y GGUF).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 4-Bench Avg | Overall Benign FPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dark Arbor Tool Guard 0.8B (local) | 0.8B | 8192 | 78.3% | no disponible | Apache 2.0 | GGUF local, safetensors |
| Dark Arbor Tool Guard (Hosted API) | no disponible | no disponible | 85.1% | 9.6% | comercial (API) | API en trelis.com |
| Qwen4-Max (frontier) | no disponible | no disponible | 87.7% | 7.2% | no disponible | no disponible |
| GLM-5.3 (frontier) | no disponible | no disponible | 86.1% | 10.5% | no disponible | no disponible |
| Gemma-4-31B (31B dense) | 31B | no disponible | 85.1% | 21.5% | no disponible | no disponible |
| TypeSafe Jev (commercial guard) | no disponible | no disponible | 84.9% | 9.6% | comercial | no disponible |
| Qwen4-35B-A3B (base MoE) | 35B totales / 3B activos | no disponible | 84.1% | 15.3% | no disponible | no disponible |
| Gemma-4-26B-A4B (4B MoE) | 26B totales / 4B activos | no disponible | 83.0% | 22.0% | no disponible | no disponible |

El modelo local de 0.8B obtiene un 4-Bench Avg de 78.3%, inferior al de los modelos frontier y al de la API alojada, pero con un coste de despliegue muy bajo (510 MiB, CPU/Metal, sin salida de código). Frente a Gemma-4-31B y Qwen4-35B-A3B, el modelo local tiene un FPR benigno menor en el conjunto Enterprise (7.1% frente a 14.3% y 7.1%) y en SafeAgents (no disponible para el local). La API alojada iguala a Gemma-4-31B en 4-Bench Avg (85.1%) con un FPR benigno global de 9.6% frente al 21.5% de Gemma-4-31B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: el modelo emite decisiones estructuradas, pero la model card advierte que las métricas no garantizan un bloqueo del 100% de ataques ni cero falsos positivos en producción; los flujos reales contienen modos de fallo novedosos y patrones adversarios.
- Limitaciones de contexto o idioma: solo inglés; contexto de 8192 tokens en el despliegue local. El benchmark `ATBench-Codex` tiene aproximadamente un 20% de contradicciones en las etiquetas de origen, lo que limita la precisión previa a la ejecución.
- Restricciones de licencia: Apache 2.0 para los pesos del modelo; la API alojada en `trelis.com` requiere clave y tiene condiciones comerciales propias.
- Caveats para producción: la model card recomienda desplegar el modelo como una capa de defensa en profundidad junto con sandboxing de OS/contenedor, controles de egreso de red y aislamiento de credenciales con mínimo privilegio. Se recomienda empezar en modo `shadow` y pasar a `enforce` tras verificar. En OpenAI Codex es necesario abrir Codex una vez, ejecutar `/hooks` y aprobar los dos hooks, ya que Codex omite silenciosamente los hooks no aprobados. Tanto `install` como `uninstall` requieren reiniciar las sesiones abiertas de Claude Code o Codex.
- El recuento de parámetros de Hugging Face no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El tag `image-text-to-text` aparece en los metadatos de Hugging Face, pero la model card no describe capacidades multimodales; el pipeline declarado es `text-generation`.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/dark-arbor-tool-guard-0.8b
- Repositorio CLI y documentación: https://github.com/TrelisResearch/dark-arbor-tool-guard
- API alojada: https://trelis.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
