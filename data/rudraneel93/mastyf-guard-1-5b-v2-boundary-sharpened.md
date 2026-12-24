# Rudraneel93/mastyf-guard-1.5b-v2-boundary-sharpened

## Resumen

mastyf-guard-1.5b-v2-boundary-sharpened es un modelo de guardrails y seguridad para agentes LLM, desarrollado por el usuario Rudraneel93. Se trata de un ajuste fino sobre Qwen/Qwen2.5-1.5B-Instruct, orientado a defensa de agentes, seguridad de tool calling y gestión de permisos basada en capacidades e invariantes relacionales. Su propósito es actuar como filtro o supervisor en despliegues de agentes que interactúan con herramientas externas, detectando inyecciones de prompt directas e indirectas y validando llamadas a funciones antes de ejecutarlas.

El interés actual del modelo reside en que cubre una necesidad creciente: la seguridad específica de agentes que operan sobre el Model Context Protocol (MCP) y herramientas expuestas a contenido no confiable. Al estar construido sobre un modelo base de 1.5B parámetros, su objetivo es ofrecer un coste de inferencia bajo, apto para desplegarse como capa intermedia de validación entre el agente principal y sus herramientas.

La ficha se apoya únicamente en los metadatos públicos disponibles en Hugging Face. El acceso al repositorio está restringido y requiere aceptar condiciones en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ajuste fino de Qwen2.5-1.5B-Instruct (transformer denso, family Qwen2.5) |
| Parametros totales | 1.5B (según el modelo base; el ID indica 1.5b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; se publican pesos en safetensors y GGUF |
| Idiomas soportados | en |
| Licencia | mastyf-guard-research-license |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de la ficha de Hugging Face: pipeline text-generation, tags relacionados con security, agent-security, agent-defense, mcp, model-context-protocol, prompt-injection, indirect-prompt-injection, tool-calling, capability-based-access-control, relational-invariants, boundary-sharpening y guardrails. Tamano del repo: 1.1 GB. Acceso restringido (gated). Última actualización del repositorio: 2026-12-16.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso. El nombre del repositorio y las etiquetas indican dos componentes técnicos específicos: "boundary-sharpening" y "relational-invariants" dentro del dominio de "capability-based-access-control". Esto sugiere un entrenamiento centrado en afinar las fronteras de decisión entre llamadas a herramientas seguras e inseguras, así como en mantener invariantes relacionales entre el contexto del agente y las operaciones permitidas.

No se han publicado en la información proporcionada detalles sobre el conjunto de datos de entrenamiento, número de tokens, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco hay información sobre innovaciones de decodificación o atención. Todo lo anterior debe considerarse "no disponible" hasta que el autor publique la model card completa.

## Capacidades

- Clasificación y filtrado de seguridad para agentes LLM, orientado a guardrails.
- Detección de prompt injection directa e indirecta, incluyendo contenido no confiable en herramientas.
- Validación de llamadas a herramientas (tool calling) y control de acceso basado en capacidades.
- Mantenimiento de invariantes relacionales entre contexto, permisos y operaciones.
- Supervisión de flujos MCP (Model Context Protocol).
- Generación de texto y modo conversacional (según pipeline text-generation).
- Soporte de inglés únicamente.
- No se documentan capacidades de visión, audio, matemáticas avanzadas, razonamiento multi-paso general ni base de conocimiento enciclopédico; el foco declarado es la seguridad en entornos de agentes.

## Casos de uso

- Filtro de entrada en agentes MCP: colocar el modelo entre el usuario o fuentes externas y el agente principal para marcar inyecciones de prompt indirectas antes de que lleguen al modelo de razonamiento.
- Validación de tool calls antes de la ejecución: el modelo puede evaluar si la llamada propuesta respeta las capacidades concedidas al agente y bloquear operaciones fuera de política.
- Guardrail en pipelines de automatización empresarial: como capa de seguridad ante respuestas de APIs o documentos externos que el agente consume.
- Supervisión de agentes de atención al cliente: detectar intentos de manipulación del flujo conversacional en despliegues multi-turno de bajo coste.
- Auditoría y logging de seguridad: clasificar interacciones y decisiones de tool calling para alimentar sistemas de detección y respuesta.
- Defensa en entornos de pruebas red-team: evaluar prompt injections y comparar comportamiento frente a variantes de ataque.
- Despliegue de bajo coste en local: al ser un modelo de 1.5B y publicar GGUF, puede ejecutarse en CPU o GPU consumer como guardrail auxiliar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: orientativa, unas 3 a 4 GB en fp16/bf16 para un modelo de 1.5B; menos de 2 GB en cuantizaciones de 4 bits (esta estimación es aproximada, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090); también apto para A100/H100 si se despliega a mayor escala.
- Cabe en GPU consumer, incluidas GPUs modestas, gracias a su tamaño reducido y a la disponibilidad de GGUF.
- Opciones de despliegue: llama.cpp/Ollama para GGUF en local; vLLM o TGI para safetensors en servidor; además, los tags "endpoints_compatible" indican compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mastyf-guard-1.5b-v2-boundary-sharpened | 1.5B | no disponible | Guardrails agentes, MCP, tool calling | mastyf-guard-research-license | Hugging Face, gated |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32K (según su model card oficial) | Instrucciones generales | Apache-2.0 (según su model card) | Hugging Face, abierto |
| Llama Guard (series) | 7B o 8B | según versión | moderación de contenido | licencia propia de Meta | Hugging Face, gated |
| Granite Guardian | 2B / 8B | según versión | riesgos y guardrails | Apache-2.0 | Hugging Face, abierto |

Nota: los datos de Qwen2.5 y de los modelos comparadores se listan por referencia general de categoría; para esta comparativa concreta no se ha aportado un paquete de evaluación específico para mastyf-guard en la información proporcionada.

## Limitaciones y advertencias

- El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- La licencia es "mastyf-guard-research-license", de tipo "other". No es una licencia permisiva tipo Apache o MIT; antes de uso comercial debe revisarse el texto licencial, del cual no se dispone en la información proporcionada.
- Modelo solo en inglés; no hay soporte multilingüe declarado.
- Optimizado como guardrail especializado; no debe sustituir a un modelo generalista de razonamiento.
- Puede producir falsos positivos o falsos negativos en la detección de ataques; su uso en producción exige monitorización y tolerancia a fallos controlada.
- Al ser un modelo de 1.5B, su capacidad de razonamiento complejo y comprensión de casos límite puede ser inferior a la de guardianes de mayor tamaño.
- La documentación pública sobre entrenamiento, datos y evaluación es escasa; no se han publicado benchmarks.
- No se dispone de información sobre sesgos conocidos ni sobre longitud de contexto efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/Rudraneel93/mastyf-guard-1.5b-v2-boundary-sharpened
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
