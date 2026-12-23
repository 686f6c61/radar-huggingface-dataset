# Rudraneel93/mastyf-guard-1.5b-v3

## Resumen

Mastyf-guard-1.5b-v3 es un modelo de guardrails de seguridad para agentes LLM, desarrollado por Rudraneel93 y publicado en Hugging Face. Se construye sobre Qwen/Qwen2-1.5B mediante una tecnica de model soup (fusion de pesos) y esta orientado a la deteccion y mitigacion de prompt injection directa e indirecta, asi como a la aplicacion de control de acceso basado en capacidades e invariantes relacionales en flujos con tool calling y Model Context Protocol (MCP).

El modelo resuelve un problema concreto: dotar a sistemas de agentes de una capa de defensa ligera (1.543.714.304 parametros) que inspeccione entradas y llamadas a herramientas antes de que el agente ejecute acciones. Su relevancia actual radica en el auge de arquitecturas agenticas con MCP y tool calling, donde los ataques de prompt injection indirecta a traves de contenido externo son un vector de riesgo en produccion.

Es un modelo unicamente en ingles, con acceso restringido (gated) en el Hub y licencia propia "mastyf-developer-license", lo que condiciona su evaluacion y despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado por model soup de Qwen/Qwen2-1.5B |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos) y GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | mastyf-developer-license (campo license: other en el Hub) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2-1.5B, un transformer decoder-only con atencion causal estandar. Segun los metadatos del Hub, la version v3 se obtiene mediante model soup, es decir, la fusion de los pesos de varios checkpoints ajustados sobre la misma base. No se dispone de informacion publica sobre el numero de checkpoints fusionados, el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

Las etiquetas del repositorio indican que el ajuste se orienta a tareas de seguridad: agent-security, agent-defense, prompt-injection, indirect-prompt-injection, capability-based-access-control, relational-invariants y guardrails. Esto sugiere un entrenamiento supervisado sobre ejemplos de ataques y de llamadas a herramientas legitimes, aunque no se documenta el procedimiento exacto. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion y deteccion de prompt injection directa e indirecta en entradas de usuario y contenido recuperado.
- Aplicacion de guardrails sobre flujos de agentes, incluyendo la evaluacion de llamadas a herramientas (tool calling).
- Soporte de control de acceso basado en capacidades (capability-based access control) para restringir acciones del agente.
- Comprobacion de invariantes relacionales, orientada a validar que las operaciones solicitadas respetan reglas predefinidas.
- Integracion conceptual con Model Context Protocol (MCP) como capa de defensa.
- Generacion de texto conversacional en ingles (pipeline text-generation).
- No se documentan capacidades de vision, audio, razonamiento matematico avanzado ni modo de pensamiento explicito.

## Casos de uso

- Proteccion de agentes con MCP: el modelo se situa como filtro entre el cliente y el servidor MCP para inspeccionar descripciones de herramientas y respuestas antes de que el agente las consuma, reduciendo el riesgo de prompt injection indirecta.
- Validacion de llamadas a herramientas en produccion: antes de ejecutar una funcion, el guard evalua si la llamada respeta las capacidades concedidas al agente, bloqueando acciones fuera de alcance.
- Defensa frente a contenido externo en pipelines RAG: el modelo analiza documentos recuperados en busca de instrucciones maliciosas incrustadas antes de incorporarlos al contexto del agente.
- Auditoria de conversaciones multi-turno: al ser un modelo de 1.5B, puede desplegarse en linea para etiquetar turnos sospechosos en logs de atencion al cliente o asistentes internos.
- Capa de seguridad en plataformas de agentes de terceros: permite aplicar invariantes relacionales (por ejemplo, que un agente no modifique registros de otro usuario) sin depender del modelo principal.
- Filtrado previo en entornos de bajo presupuesto: su tamano reducido y su disponibilidad en GGUF permiten ejecutarlo en CPU o en GPU consumer como pre-filtro barato antes de un modelo mayor.
- Evaluacion de robustez de agentes: puede usarse como baseline defensivo en pruebas de red teaming para medir la tasa de bloqueo de ataques conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de KV cache y activaciones (del orden de 4-5 GB en total segun longitud de contexto).
- En cuantizacion GGUF de 8 bits: alrededor de 1,6-2 GB; en 4 bits: aproximadamente 1-1,2 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas para FP16 (RTX 3060, RTX 4060, RTX 4090); A100 y H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4-6 GB de VRAM; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors si se requiere throughput alto; tambien es compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mastyf-guard-1.5b-v3 | 1.543.714.304 | no disponible | Guardrails para agentes, prompt injection, MCP | mastyf-developer-license | Gated en Hugging Face |
| Qwen/Qwen2-1.5B | 1.543.714.304 | no disponible | Modelo base generalista | Apache 2.0 (segun el modelo base) | Publico |
| Modelos guardrail genericos de 1-2B | no disponible | no disponible | Clasificacion de seguridad generica | no disponible | no disponible |

El modelo base Qwen/Qwen2-1.5B comparte arquitectura y numero de parametros, pero carece del ajuste especifico en seguridad y de la orientacion a MCP y control de acceso por capacidades. No se dispone de datos publicos de rendimiento comparado con otros modelos de guardrails de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen2-1.5B hereda las limitaciones del modelo base.
- Riesgo de alucinacion: al ser un modelo de 1.5B, puede producir clasificaciones erroneas o justificaciones inventadas; no debe usarse como unica capa de seguridad.
- Limitaciones de idioma: solo soporta ingles, lo que reduce su eficacia frente a ataques en otros idiomas.
- Longitud de contexto: no disponible; conviene verificar en la model card antes de desplegar con conversaciones largas.
- Restricciones de licencia: la licencia mastyf-developer-license es propia y el acceso es gated; es necesario revisar los terminos antes de cualquier uso comercial.
- Caveat para produccion: con solo 2 descargas y 1 like en el Hub, el modelo tiene una validacion externa muy limitada; se recomienda evaluarlo con un conjunto propio de ataques antes de adoptarlo.
- No se dispone de informacion sobre el procedimiento de entrenamiento ni sobre tasas de falsos positivos, lo que dificulta estimar su impacto en experiencia de usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Rudraneel93/mastyf-guard-1.5b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2-1.5B
