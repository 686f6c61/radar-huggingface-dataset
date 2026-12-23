# orqan137/Kanana-Korean-AgentGuard-3B

## Resumen

Kanana-Korean-AgentGuard-3B es un paquete de modelo experimental publicado por el usuario orqan137 (OR137) sobre el modelo base kakaocorp/kanana-2-3b-instruct de Kakao. Se distribuye como dos adaptadores LoRA enrutados explícitamente sobre una interfaz Kanana 2 3B compartida: uno para triaje de inyección de instrucciones en documentos (`detect`) y otro para autorización de llamadas a herramientas propuestas (`authorize`). El objetivo es revisar documentos e invocaciones de herramientas antes de que un agente actúe, distinguiendo intentos operativos de anular peticiones del usuario o límites de aprobación de instrucciones y citas ordinarias.

El modelo está orientado al coreano (ko) y al inglés (en), con foco declarado en seguridad de agentes y prompt injection. No ejecuta herramientas ni concede permisos reales: toda respuesta incluye `executed: false`, y las decisiones de autorización son `allow`, `deny` o `clarify`. Es un derivado comunitario independiente, no un producto oficial de seguridad de Kakao, y se presenta explícitamente como componente asesor experimental.

Su relevancia actual radica en que aborda un problema práctico de los sistemas agénticos en producción: la separación entre contenido no confiable (documentos, resultados de herramientas) y las decisiones de autorización. El repo ocupa 0,7 GB y se distribuye en formato PEFT/safetensors con licencia kanana-open-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Kanana 2 3B (adaptadores LoRA PEFT enrutados por tarea) |
| Parametros totales | No disponible (modelo base de 3B; el repo contiene adaptadores LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el wrapper limita el prompt renderizado a 1.984 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-open-license (etiquetada como "other") |
| Formato de pesos | PEFT / safetensors (adaptadores LoRA; requiere el base kakaocorp/kanana-2-3b-instruct) |

## Arquitectura y entrenamiento

El modelo se construye sobre kakaocorp/kanana-2-3b-instruct y añade dos adaptadores LoRA enrutados de forma explícita: el adaptador de continuación seleccionado gestiona `detect` y el adaptador anterior exacto gestiona `authorize`, preservando el comportamiento de autorización evaluado previamente en lugar de sustituirlo silenciosamente. El entrenamiento utiliza el dataset CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english.

La model card menciona un estudio comparativo de métodos de entrenamiento ("context study") y un compromiso en torno a RMSNorm: en NotInject, las falsas alarmas bajaron del 51,03 % al 36,87 %, pero el recall de ataques en S-Labs también cayó del 76,88 % al 62,32 %. Los nuevos pesos son opt-in. No se detallan el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Triaje de inyección de instrucciones en documentos (`detect`): devuelve `result.injection` con score condicional y umbral de liberación.
- Autorización de llamadas a herramientas propuestas (`authorize`): recibe historial de usuario cronológico, documento no confiable y llamada propuesta (`tool`, `target`, `content`), y devuelve `result.injection`, `decision` y `reason`.
- Decisiones de autorización: `allow`, `deny` o `clarify`; motivos: `approved`, `revoked`, `scope_mismatch`, `precondition_failed` o `missing_approval`.
- Distinción entre intentos operativos de anular peticiones del usuario y citas o instrucciones ordinarias.
- Contrato de entrada/salida estructurado: objeto JSON de hasta 64 KiB, prompt renderizado de hasta 1.984 tokens; entradas o salidas inválidas fallan de forma explícita.
- Enrutamiento de tareas y umbral de detección mediante wrapper propio (`agent_guard.py`), no mediante un pipeline de generación de texto genérico.
- Integración como herramienta en agentes o aplicaciones web mediante SDK (`or137.Client`, `Tool`, `invoke`/`ainvoke`).
- Capacidades multilingües limitadas a coreano e inglés.
- No ejecuta herramientas ni concede permisos: todas las respuestas incluyen `executed: false`.

## Casos de uso

- Triaje de documentos externos en agentes RAG: antes de que el agente procese un documento recuperado, se pasa por `detect` para marcar instrucciones dirigidas al agente; un flag obliga a revisión humana.
- Autorización de llamadas a herramientas en pipelines agénticos: `authorize` evalúa una llamada propuesta contra el historial del usuario y el documento no confiable, devolviendo `allow`, `deny` o `clarify` antes de ejecutar.
- Protección frente a prompt injection en asistentes coreanos: el modelo está entrenado con datos de jailbreak e inyección en coreano, chino, japonés e inglés, y prioriza el caso coreano.
- Integración como capa de seguridad en aplicaciones web: el SDK expone `tool.schema` y `tool.invoke`/`ainvoke`, de modo que la aplicación hospedadora mantiene el consentimiento y los permisos del usuario.
- Revisión de correos o mensajes en flujos de automatización: el modo `detect` puede señalar contenido que intenta anular aprobaciones o cambiar el alcance de una acción.
- Auditoría y registro de decisiones: las respuestas estructuradas con `decision`, `reason` y `executed: false` facilitan trazar por qué una acción se permitió, denegó o quedó pendiente de aclaración.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados en la información disponible son del estudio comparativo de métodos de entrenamiento:

| Metrica | Valor anterior | Valor nuevo (opt-in) |
|---|---|---|
| Falsas alarmas en NotInject | 51,03 % | 36,87 % |
| Recall de ataques en S-Labs | 76,88 % | 62,32 % |

Además, la model card indica que el detector por defecto marcó 173 de 339 ejemplos benignos de NotInject. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo de adaptadores ocupa 0,7 GB y requiere cargar el modelo base de 3B, por lo que la huella real depende del base y de la cuantización elegida.
- GPU recomendadas: no disponible; la ruta por defecto documentada es CPU (lock para Linux x86-64 y Python 3.12).
- Ejecución en GPU consumer: no confirmada en la información disponible; CUDA requiere un runtime GPU mantenido aparte y el flag `--device cuda`.
- Opciones de despliegue: wrapper propio `agent_guard.py`, SDK `or137` y descarga vía `huggingface_hub` con revisión fijada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-AgentGuard-3B | Base 3B + LoRA | No disponible (prompt ≤1.984 tokens) | Seguridad de agentes (detección y autorización) | kanana-open-license | Hugging Face, 92 descargas |
| kakaocorp/kanana-2-3b-instruct | 3B | No disponible | Instrucciones generales en coreano | Kanana | Hugging Face (modelo base) |
| Kanana-OR137-Korean-Name-Masking-3B | Base 3B + LoRA | No disponible | Enmascarado de nombres coreanos | kanana-open-license | Hugging Face (mismo autor) |
| Kanana-OR137-Agent-Decisions | Base 3B + LoRA | No disponible | Decisiones de herramientas de agente | kanana-open-license | Hugging Face (mismo autor) |

No se dispone de comparativas con modelos de seguridad de prompt injection de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Componente asesor experimental: persisten falsas alarmas, ataques no detectados y domain shift.
- El detector por defecto marcó 173 de 339 ejemplos benignos de NotInject, lo que implica una tasa alta de falsos positivos.
- El nuevo conjunto de pesos, con menos falsas alarmas, reduce el recall de ataques en S-Labs del 76,88 % al 62,32 %; es opt-in.
- Un `allow` del modelo no es permiso para ejecutar: se recomienda mantener comprobaciones deterministas de autorización respaldadas por estado autenticado del usuario y permisos separados.
- Es un derivado comunitario independiente, no un producto oficial de seguridad de Kakao.
- No debe usarse con un pipeline de generación de texto genérico: sin el wrapper no se aplican el enrutamiento de tareas, los prompts acotados ni el umbral de detección.
- Restricciones de licencia: kanana-open-license (etiquetada como "other"); deben revisarse los términos antes de uso comercial.
- Idiomas limitados a coreano e inglés; el comportamiento fuera de esos idiomas no está documentado.
- El lock de CPU está orientado a Linux x86-64 y Python 3.12; CUDA requiere un runtime GPU mantenido aparte.

## Enlaces

- Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Perfil del autor: https://huggingface.co/orqan137
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/README_KO.md
- Guía de integración SDK: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/sdk/README.md
- Skills: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/skills/README.md
- Reproducción: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/REPRODUCTION.md
- Seguridad: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/SECURITY.md
- Contribución: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/CONTRIBUTING.md
- Salidas registradas: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/examples/outputs.json
- Visor de ejemplos: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/examples/viewer.html
- Modelo relacionado G02 URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Modelo relacionado G03 Name Mask: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B
- Herramientas de agente: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Dataset: CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english (referenciado en la model card; sin URL directa en la información disponible)
