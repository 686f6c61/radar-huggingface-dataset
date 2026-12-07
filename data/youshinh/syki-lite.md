# youshinh/syki-lite

## Resumen

syki-lite (v5-qwen3) es un modelo de lenguaje de 4B parametros derivado de Qwen/Qwen3-4B-Instruct-2507, afinado por el desarrollador youshinh mediante SFT y DPO sobre flujos de trabajo de notas locales, dialogos sinteticos y corpus publicos. Su proposito es servir como asistente local-first bilingue (japones e ingles) para la aplicacion de escritorio syki, un bloc de notas Markdown nativo de Windows escrito en Rust. El modelo se distribuye principalmente como GGUF cuantizado en Q4_K_M (2,33 GiB), pensado para inferencia en CPU de PC y GPU de consumo sin conexion a la nube.

La relevancia del modelo radica en su enfoque: en lugar de competir en razonamiento frontier, optimiza tareas concretas de productividad local como reescritura inline, resumen, Q&A con RAG fundamentado y planificacion de acciones en JSON estructurado. Incluye una compuerta de calidad interna de 106 casos de prueba que reporta un 100% de rechazo fuera de contexto y un 93,75% de precision en Q&A fundamentado, metricas orientadas a reducir alucinaciones en escenarios de recuperacion documental.

El modelo conserva la licencia Apache 2.0 del modelo base, lo que facilita su integracion comercial, y se ofrece tanto en GGUF como en safetensors fusionados (stage3-merged) para quienes necesiten re-cuantizar o continuar el ajuste. Su tamano contenido y su compatibilidad con llama.cpp y endpoints OpenAI lo hacen adecuado para despliegues de escritorio y entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 3.758.231.552 (3,76B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en llama-server; contexto nativo del base no confirmado en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (recomendada, 2,33 GiB); safetensors fusionados para re-cuantizar |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), safetensors (stage3-merged) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 3,76B parametros. Sobre esa base, youshinh aplico un proceso de fine-tuning en dos etapas: SFT (supervised fine-tuning) seguido de DPO (direct preference optimization), segun indican las etiquetas qlora y dpo de la model card. Los datos de entrenamiento combinan flujos de trabajo de notas locales, dialogos sinteticos y corpus publicos, orientados a tareas de reescritura, resumen, Q&A fundamentado y planificacion de acciones. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

La innovacion principal no es arquitectonica sino de producto: el modelo se optimiza para rechazo fuera de contexto (out-of-context refusal), es decir, abstenerse de responder cuando la respuesta no esta en el contexto proporcionado, y para generar planes de accion en JSON con esquema valido. La model card reporta una tasa del 0% de tokens malformados o bucles de repeticion, lo que sugiere un ajuste orientado a la estabilidad de generacion. La cuantizacion Q4_K_M reduce el peso a 2,33 GiB para permitir inferencia en CPU con al menos 4 GB de RAM libre.

## Capacidades

- Generacion de texto bilingue japones-ingles con foco en tareas de productividad.
- Reescritura inline y resumen de notas y documentos.
- Q&A fundamentado en contexto recuperado (grounded RAG Q&A) con rechazo explicito cuando no hay evidencia.
- Rechazo fuera de contexto: 100% (22/22) en la compuerta interna de calidad.
- Planificacion de acciones en JSON estructurado con esquema valido (96,88%) y planes semanticamente correctos (93,75%).
- Seguimiento de restricciones invertidas o contrafactuales: 65,0% (13/20), con margen de mejora.
- Generacion estable sin bucles de repeticion ni tokens malformados (0% reportado).
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) via llama-server.
- No se menciona soporte de tool calling nativo, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Reescritura inline en editores de notas: el modelo reescribe parrafos seleccionados en japones o ingles dentro de la aplicacion syki, con latencia baja gracias a la cuantizacion Q4_K_M y la inferencia local en CPU.
- Resumen de documentos locales: sintetiza notas Markdown largas en resumenes concisos sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Q&A sobre documentacion propia (RAG local): responde preguntas basandose exclusivamente en extractos recuperados, con un 93,75% de precision reportada y rechazo cuando no hay evidencia, lo que reduce alucinaciones en atencion interna o bases de conocimiento.
- Asistente de escritorio offline: integrado en syki como modelo por defecto, permite funciones de IA sin conexion en equipos Windows con 4 GB de RAM libre, con suspension automatica en reposo para liberar memoria.
- Planificacion de acciones estructuradas: genera JSON valido para encadenar acciones o herramientas en flujos de automatizacion local, con un 96,88% de conformidad de esquema.
- Filtrado y clasificacion de texto local: su capacidad de rechazo fuera de contexto y generacion estable lo hacen util para tareas de validacion o enrutamiento de contenido en pipelines locales.
- Prototipado de asistentes bilingues ja/en en hardware de consumo: sirve como modelo de referencia para desarrolladores que quieran desplegar un asistente ligero con llama.cpp u Ollama en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

La model card reporta una compuerta de calidad interna de 106 casos de prueba (japones/ingles), no benchmarks estandar de la industria:

| Capacidad | Resultado | Que se prueba |
|---|---|---|
| Rechazo fuera de contexto | 100,0% (22/22) | No alucinar cuando la respuesta no esta en las notas |
| Q&A fundamentado (RAG) | 93,75% (30/32) | Responder con precision en japones usando extractos recuperados |
| Planificacion JSON estructurada | 93,75% (30/32) | Esquema valido (96,88%) y planes semanticamente correctos (93,75%) |
| Prompts contrafactuales | 65,0% (13/20) | Seguir restricciones invertidas sin caer en habitos |
| Tokens malformados / bucles | 0,0% | Terminacion limpia sin bucles infinitos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 4 GB de RAM libre para el GGUF Q4_K_M (2,33 GiB de pesos mas overhead de contexto).
- GPU recomendadas: cualquier GPU de consumo con Vulkan o CUDA y 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090); con `-ngl 99` se descargan todas las capas a GPU.
- CPU: funciona en CPU con `-ngl 0 -t 4`; adecuado para portatiles sin GPU dedicada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (llama-server), integracion nativa en syki; compatible con endpoints OpenAI. No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| syki-lite (v5-qwen3) | 3,76B | 4096 (recomendado) | Apache 2.0 | GGUF, safetensors | Afinado para tareas locales ja/en, rechazo fuera de contexto |
| Qwen3-4B-Instruct-2507 (base) | 3,76B | no disponible | Apache 2.0 | safetensors | Modelo base generalista, sin ajuste para tareas locales |
| no disponible | - | - | - | - | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (por ejemplo, otros modelos de 4B afinados para japones) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en prompts contrafactuales o con restricciones invertidas es del 65,0%, inferior al resto de capacidades; puede incumplir instrucciones poco habituales.
- Fuera de alcance: recall factual de mundo abierto sin contexto proporcionado y razonamiento multi-paso de escala frontier.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en safetensors; para tareas sensibles conviene evaluar la version fusionada.
- Idiomas limitados a japones e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en dominios no cubiertos por el contexto, aunque el modelo esta entrenado para rechazar cuando no hay evidencia.
- No se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3, puede heredar sesgos del corpus del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-4B-Instruct-2507.
- El contexto recomendado de 4096 tokens es limitado para documentos muy largos; para RAG conviene trocear el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/youshinh/syki-lite
- GGUF Q4_K_M: https://huggingface.co/youshinh/syki-lite/resolve/main/syki-lite-v5-qwen3-Q4_K_M.gguf
- Safetensors fusionados: https://huggingface.co/youshinh/syki-lite/tree/main/stage3-merged
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Releases de syki: https://github.com/youshinh/syki/releases/latest
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps
- README en japones: https://huggingface.co/youshinh/syki-lite/blob/main/README.ja.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
