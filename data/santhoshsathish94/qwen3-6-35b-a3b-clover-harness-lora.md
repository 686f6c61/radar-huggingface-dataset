# Santhoshsathish94/Qwen3.6-35B-A3B-Clover-Harness-LoRA

## Resumen

Qwen3.6-35B-A3B-Clover-Harness-LoRA es un adaptador LoRA (PEFT) de rango 32 y alpha 64 publicado por el usuario Santhoshsathish94 sobre el modelo base Qwen/Qwen3.6-35B-A3B. No es un modelo completo, sino un adaptador de 42,3 millones de parametros entrenables que modifica las proyecciones de atencion, Gated-DeltaNet y expertos compartidos del modelo base, con un peso total en el repositorio de 0,2 GB en formato safetensors.

El adaptador esta orientado a tareas de agentes de codigo: fue entrenado con SFT enmascarado al asistente sobre trazas de tool-calling de Qwen3 (procedentes de SWE-smith), planes tacticos comprimidos a 45 tokens o menos, handoffs de contexto del framework Clover (AGENTS.md), llamadas `tools/call_batch` de MCP 2.0 y rechazos ante manipulacion de `safeagents`. La perdida de SFT paso de 1,4930 a 0,0699 en 160 pasos, seguida de 60 pasos de RL online con GRPO (G=4, temperatura 0,8).

Su relevancia radica en que muestra un patron de especializacion barata (0,2 GB de adaptador) sobre un modelo MoE grande para flujos de agentes con protocolo MCP y gestion de contexto, aunque la documentacion publica es muy escasa y no hay benchmarks ni demos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen3.6-35B-A3B (incluye Gated-DeltaNet y expertos compartidos) |
| Parametros totales | Adaptador: 42,3 M entrenables; modelo base: no disponible en la informacion proporcionada |
| Parametros activos | No disponible (el nombre del base sugiere 3B activos, no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 para entrenamiento; el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA), libreria `peft` |
| Rango LoRA / alpha | 32 / 64 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo Mixture-of-Experts (Qwen3.6-35B-A3B) e inyecta matrices de bajo rango en las proyecciones de atencion, en las capas Gated-DeltaNet (mecanismo de estado recurrente lineal del base) y en las proyecciones de los expertos compartidos. El entrenamiento se realizo en BF16 exacto con el flag `--language-model-only`, es decir, sin componentes multimodales.

El proceso tuvo dos fases. Primero, 160 pasos de SFT con enmascaramiento al asistente sobre trayectorias: trazas de tool-calling de Qwen3 extraidas de SWE-smith comprimidas a planes tacticos de hasta 45 tokens, handoffs de contexto del framework Clover (AGENTS.md, transicion Context->Growth), llamadas `tools/call_batch` del protocolo MCP 2.0 y respuestas de rechazo frente a intentos de manipulacion en `safeagents`. La perdida bajo de 1,4930 a 0,0699. Despues, 60 pasos de RL online con GRPO (4 muestras por prompt, temperatura 0,8) para refinar el comportamiento de agente. No se documentan el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo DPO.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3.6-35B-A3B (capacidades heredadas no verificadas en la ficha).
- Tool calling y function calling orientado a agentes, con enfasis en el protocolo MCP 2.0 y llamadas por lotes (`tools/call_batch`).
- Ejecucion de planes tacticos cortos (hasta 45 tokens) como paso intermedio en flujos de agente de codigo.
- Gestion de contexto mediante handoffs tipo AGENTS.md del framework Clover.
- Rechazo de instrucciones sospechosas o manipuladas (comportamiento entrenado sobre `safeagents`).
- Soporte de agentes multi-paso mediante trayectorias SFT y refinamiento GRPO.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Agentes de resolucion de incidencias en repositorios (estilo SWE-bench): el adaptador fue entrenado sobre trazas de SWE-smith, por lo que encaja en pipelines donde el agente recibe un issue, genera un plan tactico corto y ejecuta ediciones mediante tool calling.
- Orquestacion de herramientas MCP 2.0: el modelo aprende a emitir `tools/call_batch` para agrupar llamadas a servidores MCP, reduciendo el numero de turnos en flujos con muchas herramientas.
- Automatizacion de revision de codigo en CI: integrado como paso de un pipeline, el adaptador puede analizar diffs y proponer cambios o comentarios estructurados usando el formato de plan tactico aprendido.
- Asistentes de desarrollo dentro de OpenCode u otros entornos de IDE: el adaptador esta alineado con el ecosistema OpenCode y AGENTS.md, por lo que se puede cargar sobre el base para asistencia en edicion de codigo con contexto de proyecto.
- Gestion de contexto entre subagentes: los handoffs Context->Growth de Clover permiten pasar estado resumido entre etapas de un agente jerarquico sin saturar la ventana.
- Defensa frente a prompt injection en agentes: el entrenamiento con rechazos de `safeagents` lo hace adecuado como capa de filtrado o comportamiento por defecto en agentes que ejecutan herramientas con permisos.
- Prototipado rapido de adaptadores: al ocupar 0,2 GB, sirve como ejemplo reproducible de especializacion LoRA + GRPO sobre un MoE grande para equipos que quieran replicar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de SFT (1,4930 -> 0,0699 en 160 pasos) y la configuracion de GRPO (G=4, T=0,8, 60 pasos), sin evaluaciones en MMLU, HumanEval, GSM8K, SWE-bench ni similares.

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base Qwen3.6-35B-A3B, cuyos requisitos no se detallan en la informacion proporcionada. El adaptador en si ocupa 0,2 GB en disco y se fusiona o carga junto al base.
- GPU recomendadas: no disponible en la informacion proporcionada; para un MoE de ~35B en BF16 se requiere hardware de centro de datos (A100/H100) o cuantizacion agresiva en consumer.
- Cabe en GPU consumer: no disponible; el adaptador es ligero, pero el base determina la viabilidad.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Clover-Harness-LoRA | Adaptador LoRA sobre MoE | 42,3 M entrenables (base ~35B) | No disponible | Apache 2.0 | Especializado en agentes MCP/OpenCode |
| Qwen/Qwen3.6-35B-A3B (base) | Modelo MoE completo | ~35B (activos no confirmados) | No disponible | No indicada en la ficha | Modelo base sin especializacion de agente |
| Adaptadores LoRA comunitarios sobre Qwen3 | Adaptador LoRA | Variable | Heredado del base | Variable | No hay comparativa directa publicada |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la comparativa se limita a tipo, tamano y licencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes; el comportamiento en produccion es incierto.
- El adaptador esta entrenado para un formato muy especifico (planes tacticos <=45 tokens, MCP 2.0, AGENTS.md); fuera de ese esquema puede degradar el rendimiento del base.
- Riesgo de alucinacion en tool calling: no hay datos sobre tasas de llamadas erroneas o argumentos invalidos.
- Idiomas soportados no documentados; el entrenamiento SFT parece centrado en trazas en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 60 descargas y 0 likes; no hay senales de validacion por la comunidad.
- No se documenta la longitud de contexto efectiva tras el ajuste ni el impacto de la cuantizacion del base sobre el adaptador.
- El entrenamiento GRPO con solo 60 pasos y G=4 puede no haber convergido a un comportamiento estable.

## Enlaces

- Hugging Face: https://huggingface.co/Santhoshsathish94/Qwen3.6-35B-A3B-Clover-Harness-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Framework Clover: https://cloverframework.com/hg-format/
- Repositorio SWE-smith (dataset de trazas citado): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del adaptador: no disponible
