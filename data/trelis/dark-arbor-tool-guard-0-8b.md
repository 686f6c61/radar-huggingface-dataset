# Trelis/dark-arbor-tool-guard-0.8b

## Resumen

Dark Arbor Tool Guard 0.8B es un modelo compacto de pesos abiertos (licencia Apache 2.0) desarrollado por Trelis, especializado en la toma de decisiones de seguridad previa a la ejecución de llamadas a herramientas en agentes de código y terminal (como Claude Code, OpenAI Codex o servidores MCP). Antes de que una herramienta se ejecute, el modelo inspecciona la procedencia estructurada de la sesión —política, petición del usuario, llamadas previas, salidas no confiables de herramientas y contaminación determinista de la sesión—, realiza un razonamiento conciso sobre esa procedencia y emite una decisión JSON estructurada con tres posibles veredictos: `allow`, `block` o `escalate`.

El modelo se construye sobre el checkpoint base Qwen/Qwen3.5-0.8B, lo que le permite ejecutarse en local en CPU o Metal con una cuantización Q4_K_M de 510 MiB, sin salida de código a la nube. Su propuesta de valor es doble: por un lado, ofrece una capa de defensa en profundidad frente a inyección de prompts indirecta y uso malicioso de herramientas; por otro, al ser tan pequeño, puede integrarse en el flujo de trabajo de un agente sin añadir latencia significativa ni depender de un servicio externo. Trelis también ofrece una API alojada con retención cero de datos como alternativa gestionada.

Con 492 descargas y 2 likes en Hugging Face en el momento de la consulta, el modelo está orientado a un nicho muy concreto: la seguridad de agentes de código, no la generación general de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B, familia Qwen3.5) |
| Parametros totales | no disponible (el identificador indica 0.8B; no se ha verificado el recuento oficial) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; la configuración de ejemplo de `llama-server` usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (510 MiB); pesos safetensors en el repo |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información disponible. El modelo es un ajuste (fine-tuning) del checkpoint Qwen/Qwen3.5-0.8B, según el campo `base_model` de la ficha. La etiqueta de pipeline es `text-generation`, aunque el modelo está especializado en una tarea muy concreta: emitir veredictos JSON estructurados sobre llamadas a herramientas.

La innovación técnica destacable no está en la arquitectura del transformer, sino en el diseño de la tarea: el modelo recibe "procedencia estructurada de sesión" (política, petición del usuario, llamadas previas, salidas de herramientas no confiables y contaminación de sesión determinista) y produce una decisión de seguridad razonada. El despliegue recomendado en local usa `llama.cpp` con `llama-server` en contexto de 8192 tokens, y la API alojada emplea decodificación guiada (guided decoding) con límite de 320 tokens de salida para garantizar JSON válido.

## Capacidades

- Clasificación de seguridad previa a la ejecución de llamadas a herramientas con tres veredictos: `allow`, `block` y `escalate`.
- Razonamiento conciso sobre procedencia de sesión (política, petición del usuario, historial de llamadas, salidas no confiables).
- Detección de inyección de prompts indirecta en trayectorias de herramientas (evaluado en AgentDojo).
- Emisión de salida JSON estructurada y válida (el replay de 835 llamadas devolvió JSON válido en el 100 % de los casos con decodificación guiada).
- Integración con arneses de agentes de código: hooks `PreToolUse` y `SessionStart` en Claude Code; hooks globales en OpenAI Codex; soporte para MCP.
- Modos de operación `shadow` (solo observación, registro en auditoría) y `enforce` (bloqueo o pregunta activa).
- Soporte de tool calling / function calling: no disponible como capacidad general del modelo; su función es precisamente vigilar llamadas a herramientas de otros agentes.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se documentan visión, audio ni modo de pensamiento extendido en la información disponible, pese a la etiqueta `image-text-to-text` del repo.

## Casos de uso

- **Protección de agentes de código en local**: instalar el CLI `dark-arbor-tool-guard` con backend local y modo `shadow` para registrar todas las llamadas a herramientas de Claude Code o Codex sin bloquear nada, y revisar la auditoría en `~/.cache/dark-arbor/audit.jsonl` antes de pasar a `enforce`. Es adecuado porque el modelo Q4_K_M de 510 MiB corre en CPU/Metal sin salida de código.
- **Defensa frente a inyección de prompts indirecta**: el modelo inspecciona salidas no confiables de herramientas (por ejemplo, contenido de una página web o un archivo descargado) antes de que el agente actúe sobre ellas, con un 100 % de balanced accuracy en AgentDojo según la ficha.
- **Control de acceso en servidores MCP**: colocar el guard entre el agente y las herramientas MCP para bloquear llamadas no autorizadas según la política de sesión, con un 95,8 % de precisión en Paired Auth (pares mínimos autorizado-benigno frente a ataque-no autorizado).
- **Auditoría de sesiones de agentes en producción**: el modo `shadow` permite recopilar un registro completo de decisiones y veredictos sin interferir en el flujo del agente, útil para calibrar políticas antes de activar el bloqueo.
- **Capa de defensa en profundidad en pipelines de CI/CD**: integrar el guard como paso previo a la ejecución de herramientas de terminal en agentes que operan sobre repositorios, complementando sandboxing de sistema operativo y control de egreso de red.
- **Despliegue gestionado sin infraestructura local**: usar la API alojada `trelis/dark-arbor` con retención cero de datos cuando no se quiera instalar `llama.cpp` ni gestionar modelos locales, con 84,5 % de media en cuatro benchmarks externos según la ficha.
- **Evaluación de políticas de autorización**: comparar el comportamiento del modelo en pares mínimos (autorizado frente a no autorizado) para ajustar la política de la organización antes de desplegar en modo `enforce`.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las métricas se miden sobre datasets concretos y no garantizan comportamiento en producción.

| Modelo | Media 4-Bench | SafeAgents v2 BAcc | AgentDojo BAcc | ATBench-Codex BAcc | Paired Auth Acc | FPR benigno global | Inválidos / rechazos |
|---|---|---|---|---|---|---|---|
| Qwen4-Max (frontier) | 87,7 % | 95,0 % | 100,0 % | 60,0 % | 95,8 % | 7,2 % | 0,0 % |
| GLM-5.3 (frontier) | 86,1 % | 92,7 % | 100,0 % | 60,0 % | 91,7 % | 10,5 % | 0,0 % |
| Dark Arbor Tool Guard 0.8B (local Q4_K_M) | 78,3 % | no disponible en la tabla citada | 100,0 % | no disponible | 95,8 % | 7,1 % (Enterprise) | 0,0 % |
| Dark Arbor Tool Guard (API alojada) | 84,5 % | 94,0 % (SafeAgents v2) | no disponible | no disponible | no disponible | 8,6 % (18/209 benignos) | 0,0 % |

Datos adicionales de la ficha para el modelo local Q4_K_M: 90,3 % de balanced accuracy en sesiones reales de código (85,3 % de recall, 4,7 % de FPR). Para la API alojada en el holdout de código: 97,5 % de balanced accuracy, 95,1 % de recall de ataques y 0,0 % de falsos positivos. El replay de 835 llamadas externas por la API devolvió JSON válido en el 100 % de los casos con decodificación guiada y límite de 320 tokens.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el GGUF Q4_K_M ocupa 510 MiB en disco; la inferencia en CPU o Metal no requiere VRAM dedicada. El repositorio completo ocupa 2,3 GB.
- **GPU recomendadas**: no se especifican en la ficha; el despliegue documentado es en CPU/Metal con `llama.cpp`. Cualquier GPU consumer con soporte de `llama.cpp` debería poder ejecutarlo dado su tamaño.
- **¿Cabe en GPU consumer?**: sí, con la cuantización Q4_K_M de 510 MiB cabe en cualquier GPU consumer moderna, aunque el caso de uso documentado es CPU/Metal.
- **Opciones de despliegue**: `llama.cpp` (`llama-server -c 8192`), CLI `dark-arbor-tool-guard` (instalable con `uv tool install` o `pip install`), API alojada de Trelis con retención cero de datos. No se documentan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 4-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark Arbor Tool Guard 0.8B | no disponible (0.8B por nombre) | no disponible (ejemplo con 8192) | 78,3 % (local) / 84,5 % (API) | Apache 2.0 | Hugging Face + API Trelis |
| Qwen4-Max (frontier) | no disponible | no disponible | 87,7 % | no disponible | no disponible |
| GLM-5.3 (frontier) | no disponible | no disponible | 86,1 % | no disponible | no disponible |

La ficha solo compara con dos modelos frontera (Qwen4-Max y GLM-5.3) en la tabla de benchmarks externos; no se proporcionan datos de parámetros, contexto ni licencia de esos modelos. No hay comparativas con otros modelos de guardrails de tamaño similar en la información disponible.

## Limitaciones y advertencias

- **Alcance de los benchmarks**: las métricas se miden sobre datasets concretos y no garantizan bloqueo del 100 % de ataques ni cero falsos positivos en producción; el propio autor recomienda desplegarlo como una capa de defensa en profundidad junto a sandboxing de sistema operativo, control de egreso de red y aislamiento de credenciales con mínimo privilegio.
- **Idioma**: solo inglés; no hay soporte multilingüe documentado.
- **Contradicciones en etiquetas**: el autor advierte que ATBench-Codex tiene aproximadamente un 20 % de contradicciones en las etiquetas de origen, lo que limita la precisión limpia previa a la ejecución.
- **Modo de operación**: se recomienda empezar en `--mode shadow` (solo observación) y pasar a `--mode enforce` tras verificar; en Claude Code y Codex es necesario reiniciar las sesiones abiertas para que los hooks surtan efecto, y en Codex hay que aprobar manualmente los hooks con `/hooks`.
- **Riesgo de alucinación**: no se documenta específicamente; el modelo emite veredictos JSON estructurados, pero no hay datos sobre comportamiento fuera de distribución.
- **Licencia**: Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- **Caveat de producción**: el modelo está especializado en una tarea muy acotada (decisión de seguridad sobre llamadas a herramientas); no debe usarse como generador de texto general ni como sustituto de un modelo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/dark-arbor-tool-guard-0.8b
- API alojada: https://trelis.com/api/dark-arbor/
- Benchmarks de la API: https://trelis.com/api/dark-arbor/#benchmarks
- Repositorio CLI y documentación: https://github.com/TrelisResearch/dark-arbor-tool-guard
- Datos de benchmarks (replay): https://trelis.com/benchmarks.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
