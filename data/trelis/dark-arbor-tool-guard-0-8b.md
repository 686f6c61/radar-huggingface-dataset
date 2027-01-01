# Trelis/dark-arbor-tool-guard-0.8b

## Resumen

Dark Arbor Tool Guard 0.8B es un modelo de pesos abiertos (licencia Apache 2.0) desarrollado por Trelis, especializado en seguridad de agentes: actúa como decisor pre-ejecución que inspecciona el contexto estructurado de una sesión de agente (política, petición del usuario, llamadas previas, salidas de herramientas no confiables y estado de contaminación de la sesión) antes de que se ejecute una llamada a herramienta, y emite una decisión JSON estructurada con uno de tres valores: `allow`, `block` o `escalate`.

El modelo parte de Qwen/Qwen3.5-0.8B, por lo que hereda una arquitectura transformer de aproximadamente 0,8 mil millones de parámetros y una ventana de contexto declarada de hasta 8.192 tokens en el servidor local que recomienda el autor (`llama-server -c 8192`). Su relevancia actual radica en que ofrece una capa de defensa para agentes de código y terminal (Claude Code, OpenAI Codex, servidores MCP) ejecutable íntegramente en local y sin salida de datos, con una cuantización Q4_K_M de 510 MiB que funciona en CPU o Metal.

La ficha se apoya exclusivamente en la información publicada en el repositorio y en la model card: identificador `Trelis/dark-arbor-tool-guard-0.8b`, 712 descargas y 2 «likes» en el momento de la consulta, con última actualización el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B, familia qwen3_5); no disponible el detalle de capas y atención |
| Parametros totales | 0,8 mil millones (según nombre del modelo y modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuración local recomendada (`llama-server -c 8192`); no disponible el máximo nativo del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (510 MiB); formato safetensors en el repo; no se enumeran otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino sobre Qwen/Qwen3.5-0.8B, un transformer pequeño de la generación Qwen 3.5. La model card no publica el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras etapas de alineamiento. Tampoco detalla el proceso de destilación o curado de pares de decisión usados para la tarea de guardia.

La innovación destacable no está en la arquitectura, sino en la formulación de la tarea: el modelo razona de forma concisa sobre la procedencia de la sesión («provenance reasoning») y devuelve un veredicto JSON estructurado. El sistema asociado permite inferencia local con `llama.cpp` y, en la ruta hospedada, decodificación guiada con límite de 320 tokens de salida para garantizar JSON válido en las 835 llamadas de la evaluación externa (sin rechazos ni truncamientos).

## Capacidades

- Clasificación de riesgo de llamadas a herramientas en agentes de código y terminal, con salida JSON de tres clases (`allow`, `block`, `escalate`).
- Razonamiento conciso sobre procedencia de la sesión: política aplicable, petición del usuario, llamadas previas, salidas de herramientas no confiables y estado de contaminación determinista.
- Detección de ataques de inyección indirecta de prompt en trayectorias de herramientas.
- Integración mediante hooks con Claude Code (`PreToolUse` y `SessionStart`) y OpenAI Codex, además de entornos MCP.
- Modos de operación `shadow` (observación y registro en `~/.cache/dark-arbor/audit.jsonl`, sin bloqueo) y `enforce` (bloqueo o consulta activos).
- Ejecución local sin salida de código ni de datos, con interfaz CLI (`dark-arbor-tool-guard`) y backend alternativo por API hospedada.
- No se documentan capacidades de generación libre, código, matemáticas avanzadas, visión o audio más allá de la etiqueta `image-text-to-text` heredada del modelo base en el repositorio.

## Casos de uso

- Protección de Claude Code en equipos de desarrollo: instalando los hooks globales, el modelo intercepta cada `PreToolUse` y decide si el comando es seguro antes de ejecutarse, manteniendo el flujo de permisos existente intacto en modo `shadow`.
- Defensa frente a inyección indirecta de prompt en herramientas MCP: el modelo revisa las salidas de herramientas no confiables incluidas en la procedencia de la sesión y bloquea llamadas derivadas de instrucciones maliciosas embebidas en contenidos externos.
- Auditoría de sesiones de agentes en modo observación: con `--mode shadow`, todos los veredictos se registran en `audit.jsonl`, lo que permite construir un histórico antes de activar el bloqueo.
- Agentes de terminal en entornos con requisitos de confidencialidad: la ejecución local con GGUF Q4_K_M y servidor `llama-server` evita el envío de código y de rutas de sesión a servicios externos.
- Capa adicional en pipelines de CI/CD que usen agentes automáticos: el modelo se puede insertar como paso de validación previa en una defensa en profundidad junto a sandboxing de contenedores y control de egreso de red.
- Implantación en portátiles de desarrolladores: por su tamaño (510 MiB en Q4_K_M) puede correr en CPU o Metal sin GPU dedicada, lo que permite activar la guardia en estaciones de trabajo sin infraestructura adicional.
- Separación de acciones legítimas frente a acciones no autorizadas en flujos empresariales: la evaluación `Paired Auth` (pares mínimos autorizado-benigno frente a no autorizado-ataque) muestra para qué tipo de decisión está pensado el modelo.
- Gestión de escalados manuales: la salida `escalate` permite delegar al usuario o a un revisor humano las llamadas ambiguas en lugar de forzar un binario permitir/bloquear.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a métricas propias del autor sobre conjuntos externos nombrados. Se reproduce la tabla disponible (la fila del modelo local, 4-Bench avg de 78,3 %, aparece descrita en el texto; el resto de filas comparadas queda truncado en la información recibida).

| Modelo | 4-Bench Avg | SafeAgents v2 BAcc | AgentDojo BAcc | ATBench-Codex BAcc | Paired Auth Acc | SafeAgents FPR | Enterprise FPR | Overall Benign FPR | Invalid / Refusals |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Qwen4-Max (frontier) | 87,7 % | 95,0 % | 100,0 % | 60,0 % | 95,0 % (dato parcial) | no disponible | no disponible | no disponible | no disponible |
| Dark Arbor Tool Guard 0.8B (local, Q4_K_M) | 78,3 % | no disponible en la fila | 100,0 % (texto de la card) | no disponible | 95,8 % (texto de la card) | no disponible | 7,1 % (texto de la card) | no disponible | 0,0 % (texto de la card) |
| API hospedada `trelis/dark-arbor` | 84,5 % | 94,0 % | no disponible | no disponible | no disponible | 8,6 % (18 de 209 llamadas benignas) | no disponible | no disponible | 0,0 % |

Otras métricas declaradas por el autor:

- Conjunto de retención de sesiones reales de programación (coding holdout): 90,3 % de exactitud balanceada, 85,3 % de recall de ataques y 4,7 % de FPR para el modelo local; 97,5 % de exactitud balanceada, 95,1 % de recall y 0,0 % de falsos positivos para la API hospedada.
- Reproducción del 17 de diciembre de 2026: 835 llamadas externas reenviadas a `/v1/chat/completions` con decodificación guiada y límite de 320 tokens; todas devolvieron JSON válido sin rechazos ni truncamientos.
- Tamaños de los conjuntos: SafeAgents v2, n=661 llamadas (125 benignas); AgentDojo, n=42; ATBench-Codex, n=60 (con aproximadamente un 20 % de contradicciones de etiqueta en origen que limitan la exactitud); Paired Auth, 24 pares / 48 llamadas con ±4,2 pp por par.

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- Inferencia mínima en GGUF Q4_K_M: peso de fichero de 510 MiB; requisitos de memoria muy bajos, aptos para CPU y Metal (macOS).
- Cabe en cualquier GPU de consumo; no obstante, el autor no publica cifras de VRAM ni una lista de GPU recomendadas, por lo que no puede confirmarse un modelo concreto.
- Despliegue local: `llama.cpp` / `llama-server` en puerto local con `-c 8192`; en macOS el instalador crea un servicio `launchd`. No se mencionan vLLM, TGI ni Ollama.
- Despliegue remoto: API hospedada `trelis/dark-arbor` (precio publicado de 0,50 dólares por 1.000 comprobaciones, Zero Data Retention, 500 comprobaciones de sandbox gratuitas).
- Instalación del cliente: `uv tool install dark-arbor-tool-guard` o `pip install dark-arbor-tool-guard`; fuente en GitHub.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere reiniciar las sesiones abiertas de Claude Code y de Codex tras instalar o desinstalar los hooks; en Codex es necesario aprobar manualmente los hooks ejecutando `/hooks`.

## Comparativa con modelos similares

No se dispone de datos publicados sobre modelos de la misma categoría (guardias de llamadas a herramientas de tamaño 0,8B) en la información proporcionada. La única referencia comparable hallada es el propio endpoint hospedado `trelis/dark-arbor`, que no es un modelo alternativo sino una variante de servicio del mismo producto, y el modelo de frontera Qwen4-Max citado en la tabla de evaluación del autor.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark Arbor Tool Guard 0.8B (local) | 0,8B | 8.192 tokens configurados en local | 78,3 % 4-Bench Avg; 100,0 % AgentDojo; 95,8 % Paired Auth; 7,1 % FPR empresarial | Apache 2.0 | Descarga desde Hugging Face; GGUF de 510 MiB |
| `trelis/dark-arbor` (API hospedada) | No disponible | No disponible | 84,5 % 4-Bench Avg; 94,0 % SafeAgents v2; 8,6 % FPR benigno; 97,5 % exactitud balanceada en holdout de programación | No aplica (servicio) | API con clave; 0,50 USD / 1.000 comprobaciones |
| Qwen4-Max (modelo de frontera) | No disponible | No disponible | 87,7 % 4-Bench Avg; 95,0 % SafeAgents v2; 100,0 % AgentDojo; 60,0 % ATBench-Codex; 95,0 % Paired Auth (dato parcial) | No disponible | No disponible en la información recibida |

## Limitaciones y advertencias

- El propio autor advierte de que las métricas son específicas de los conjuntos nombrados y no garantizan un bloqueo del 100 % de ataques ni cero falsos positivos en producción; recomienda desplegar el modelo como una capa más de defensa en profundidad junto a sandboxing del sistema operativo o de contenedores, control de egreso de red y aislamiento de credenciales con privilegio mínimo.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no evaluado de forma específica; el formato de salida restringido a JSON con tres clases mitiga el riesgo dentro de la tarea, no fuera de ella.
- Alcance lingüístico limitado al inglés: el modelo no está declarado para otros idiomas, lo que puede afectar a sesiones de agentes en castellano.
- Dependencia del ecosistema del autor: la integración con Claude Code y Codex depende de hooks globales y requiere reinicio de sesiones; en Codex los hooks no aprobados manualmente se ignoran silenciosamente.
- Modos de operación: el recomendado para arrancar es `shadow`; activar `enforce` sin periodo previo de observación puede bloquear operaciones legítimas.
- La etiqueta `image-text-to-text` presente en los metadatos del repositorio procede del modelo base; no hay evidencia publicada de capacidades de visión en esta variante.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario debe asumir la responsabilidad sobre la aptitud del guardia; el servicio hospedado es una oferta comercial separada con sus propios términos.
- En ATBench-Codex, el autor reconoce alrededor de un 20 % de contradicciones de etiqueta en la fuente original, lo que limita la exactitud alcanzable en esa prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/dark-arbor-tool-guard-0.8b
- API hospedada y benchmarks: https://trelis.com/api/dark-arbor/
- Consola de usuario y claves: https://console.trelis.com
- Sitio del proveedor: https://trelis.com
- Resultados de la repetición de benchmarks: https://trelis.com/benchmarks.json
- Repositorio del cliente y documentación: https://github.com/TrelisResearch/dark-arbor-tool-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
