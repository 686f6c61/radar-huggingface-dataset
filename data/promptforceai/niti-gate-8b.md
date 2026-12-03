# PromptforceAI/niti-gate-8b

## Resumen

niti-gate-8b es un modelo derivado de mistralai/Ministral-3-8B-Instruct-2512-BF16, publicado por PromptforceAI bajo una licencia propia denominada niti-gate-8b-evaluation. No es un modelo generativo de propósito general: la model card lo clasifica en la pipeline text-classification y lo etiqueta como feature-extraction, agent-safety y tool-call-judge. Es decir, su función declarada es actuar como evaluador o filtro de seguridad en flujos de agentes y de llamadas a herramientas, no como generador de texto libre.

El modelo parte de una base de 8.000 millones de parámetros de la familia Ministral, lo que sitúa su coste de inferencia en el rango de las GPU de consumo de gama alta o de una GPU profesional única. El repositorio ocupa 0,2 GB, un tamaño incompatible con los pesos completos en BF16 de un modelo de 8B (que rondarían los 16 GB), lo que sugiere que el artefacto publicado contiene únicamente componentes parciales (cabezas de clasificación, adaptadores o código personalizado) o pesos en un formato muy comprimido. Este dato no está confirmado en la información disponible.

La relevancia del modelo es acotada y experimental: cuenta con 4 descargas y 1 like, el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. Está pensado para equipos que necesiten un juez automático de llamadas a herramientas dentro de pipelines de agentes, no para aplicaciones de chat o generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Ministral-3-8B-Instruct; arquitectura transformer, detalles no publicados) |
| Parametros totales | 8B (según nombre del modelo y modelo base) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | niti-gate-8b-evaluation (licencia propia, acceso restringido) |
| Formato de pesos | safetensors (repo de 0,2 GB; contenido exacto no confirmado) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo deriva de mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer de 8B parámetros de Mistral AI. La model card declara el tag custom_code, lo que indica que la implementación requiere código propio para cargar el modelo (habitual en cabezas de clasificación o módulos de evaluación no estándar). El pipeline declarado es text-classification, coherente con un uso como juez o clasificador de seguridad de llamadas a herramientas.

No se han publicado datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o ajuste supervisado específico. Tampoco hay información sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (0,2 GB) sugiere que no se distribuyen los pesos completos del modelo base en BF16, sino posiblemente adaptadores, cabezas de clasificación o pesos cuantizados; este extremo no está confirmado.

## Capacidades

- Clasificación de texto orientada a seguridad de agentes (agent-safety).
- Evaluación de llamadas a herramientas (tool-call-judge): presumiblemente clasifica si una llamada a función propuesta por un agente es válida o segura, aunque la model card no detalla el esquema de salida.
- Extracción de características (feature-extraction) según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte multilingüe ni tool calling como emisor (solo como evaluador).
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Filtro de seguridad en pipelines de agentes: colocado como paso previo a la ejecución de una llamada a herramienta, el modelo clasificaría la propuesta del agente para bloquear acciones peligrosas (borrado de ficheros, envío de correos masivos, ejecución de comandos destructivos).
- Validación de argumentos en function calling: antes de invocar una API externa, el modelo actuaría como juez de que los parámetros cumplen el esquema y el contexto esperado.
- Auditoría de trazas de agentes: procesar logs de conversaciones y clasificar cada llamada a herramienta como segura, dudosa o insegura para revisión humana posterior.
- Guardarraíl en entornos de CI/CD con agentes de código: interceptar las llamadas que un agente propone sobre el repositorio (merge, push, borrado de ramas) y clasificarlas antes de permitir su ejecución.
- Evaluación offline de modelos de agentes: usar el modelo como juez automático en un banco de pruebas para medir la tasa de llamadas inseguras de otro agente antes de desplegarlo.
- Moderación en asistentes con acceso a herramientas internas: clasificar en tiempo de inferencia si la combinación de intención del usuario y herramienta disponible es aceptable según la política de la organización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Si se ejecutase el modelo base de 8B en BF16 harían falta aproximadamente 16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones genéricas para un transformer de 8B y no están confirmadas para este artefacto concreto.
- GPU recomendadas: no disponibles. Por tamaño del modelo base, serían razonables una RTX 4090 (24 GB), una A100 40 GB o una H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: probablemente sí, en una RTX 4090 o RTX 3090 si se ejecutan pesos de 8B cuantizados; no confirmado para el artefacto publicado (0,2 GB).
- Opciones de despliegue: transformers con custom_code (según los tags); vLLM, llama.cpp, Ollama o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| niti-gate-8b | 8B (base) | no disponible | Clasificacion / juez de seguridad de agentes | niti-gate-8b-evaluation (gated) | Hugging Face, acceso restringido |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible en esta ficha | Generacion de texto e instrucciones | licencia de Mistral (consultar model card) | Hugging Face |
| Modelos juez de agentes de proposito general | no disponible | no disponible | Evaluacion de llamadas a herramientas | variable | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es un modelo de descarga libre.
- Licencia propia (niti-gate-8b-evaluation): es imprescindible revisar los términos antes de cualquier uso comercial; la información disponible no aclara si se permite.
- El repositorio de 0,2 GB no parece contener los pesos completos de un modelo de 8B en BF16; verificar el contenido real antes de planificar el despliegue.
- Uso previsto muy específico (clasificación y juicio de seguridad de agentes); no debe emplearse como generador de texto ni como asistente conversacional.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática.
- No hay benchmarks publicados: no se puede estimar su fiabilidad como juez sin una evaluación propia.
- Modelo con 4 descargas y 1 like: madurez y soporte comunitario muy limitados.
- Al ser un juez de seguridad, un falso negativo (clasificar como segura una llamada peligrosa) tiene consecuencias directas en producción; se recomienda combinarlo con reglas deterministas y revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/PromptforceAI/niti-gate-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
