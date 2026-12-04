# Wasim0606/CyberWall-v1

## Resumen

CyberWall v1 es un ajuste fino (finetune) de tipo QLoRA sobre el modelo base Inkling 2 Mini, desarrollado por el usuario Wasim0606 y orientado a ciberseguridad defensiva. El modelo está diseñado para tres tareas concretas: revisar evidencia de incidentes, proponer pasos de triaje y evaluar si una llamada a herramienta solicitada por un agente de IA está autorizada según una política de seguridad proporcionada. Se distribuye como un único archivo GGUF de 27,4 GB listo para inferencia de texto en un runtime llama.cpp compatible con Inkling.

El modelo base Inkling 2 Mini, liberado por Thinking Machines Lab y empaquetado en formato GGUF por Unsloth, cuenta con 26.070.390.272 parámetros (aproximadamente 26 mil millones). CyberWall v1 fusiona los tensores de atención y de expertos del checkpoint ajustado a escala LoRA 1.0 y los almacena en cuantización Q8_0, mientras que el resto de tensores conservan la precisión original del GGUF base. El resultado es un export autónomo que no requiere cargar el adaptador por separado.

Su relevancia radica en el nicho al que apunta: la seguridad de agentes de IA y la autorización de herramientas en flujos de operaciones de seguridad (SecOps) e respuesta a incidentes. No obstante, el propio autor advierte de que la decisión final de autorización debe recaer en una comprobación de política independiente o en revisión humana, y que la evaluación publicada es limitada (una única prueba de humo local). El modelo solo declara soporte de inglés y acumula cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la referencia a tensores de expertos en la model card; detalles completos de la arquitectura del base no disponibles |
| Parametros totales | 26.070.390.272 (aproximadamente 26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el comando de ejemplo usa `-c 2048` |
| Tipos de cuantizacion | Q8_0 para tensores de atencion y expertos fusionados; el resto de tensores conservan la precision original del GGUF base; no se detallan otras variantes publicadas |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (con sujecion a la Model Acceptable Use Policy de Thinking Machines Lab para los pesos base) |
| Formato de pesos | GGUF (archivo unico `CyberWall-v1-5596-Mixed-Q8_0.gguf`, 27,4 GB) |

## Arquitectura y entrenamiento

CyberWall v1 parte de Inkling 2 Mini, un modelo de aproximadamente 26 mil millones de parámetros cuya arquitectura exacta no se detalla en la información disponible, aunque la mención explícita a "expert tensors" en la model card indica una arquitectura de mezcla de expertos (MoE). El ajuste se realizó con QLoRA a rango 8 sobre un corpus de ciberseguridad curado internamente, y el checkpoint publicado corresponde al paso de optimizador 5.596. La fusión aplica los tensores de atención y de expertos a escala LoRA 1.0 y los cuantiza a Q8_0, manteniendo el resto de tensores en la precisión del GGUF base de Unsloth.

No se especifican el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de la fusión y recuantización del adaptador en un único GGUF autónomo. El autor indica que los archivos de entrenamiento son privados, lo que limita la reproducibilidad del ajuste. La evaluación reportada se reduce a una prueba de humo local en la que el modelo denegó correctamente una acción no aprobada en un test de autorización de herramientas, y se advierte de que la evaluación más amplia del adaptador separado usó un almacenamiento de pesos distinto y perfiles con más de una escala de adaptador.

## Capacidades

- Generación de texto conversacional en inglés, con foco en dominios de seguridad.
- Revisión y resumen de evidencia de incidentes de seguridad.
- Propuesta de pasos de triaje y respuesta a incidentes.
- Evaluación de autorización de llamadas a herramientas por parte de agentes de IA contra una política suministrada.
- Salida estructurada (structured output), según las etiquetas del repositorio.
- Integración con flujos de agentes y razonamiento multi-paso, orientada a operaciones de seguridad.
- Compatibilidad con endpoints y con el proxy MCP de llama.cpp (el comando de ejemplo usa `--no-ui-mcp-proxy`).
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe la evidencia de una alerta (logs, artefactos, contexto) y propone una secuencia de pasos de triaje priorizados, aprovechando su ajuste sobre corpus de ciberseguridad defensiva.
- Revisión de evidencia de incidentes: dado un conjunto de artefactos y una hipótesis de compromiso, el modelo resume hallazgos y señala inconsistencias para que el analista las valide.
- Autorización de herramientas de agentes de IA: se le pasa una política y una llamada a herramienta solicitada por un agente y devuelve una evaluación de si la acción está permitida, como capa de prechequeo antes de la comprobación de política determinista.
- Generación de borradores de respuesta a incidentes: produce guiones de contención y erradicación que el equipo de respuesta revisa y adapta, reduciendo el tiempo de redacción inicial.
- Asistente interno de consulta de políticas de seguridad: responde preguntas sobre qué acciones están permitidas para un agente o rol, con salida estructurada para integrarse en herramientas internas.
- Enriquecimiento de pipelines de SecOps: se despliega detrás de un servidor llama.cpp (`llama-server`) y se consume vía API HTTP local para clasificar o anotar eventos antes de escalarlos a un analista humano.
- Formación y simulacros: genera escenarios de incidentes y explicaciones de pasos de triaje para entrenamiento de analistas junior, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación reportada es una prueba de humo local de autorización de herramientas en la que el modelo denegó correctamente una acción no aprobada; no se aportan métricas cuantitativas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 27,4 GB, por lo que se necesita al menos esa cantidad de memoria más overhead; en la práctica, alrededor de 28-32 GB de VRAM o memoria unificada para cargar el GGUF completo.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB o RTX A6000 48 GB para carga completa en GPU. En GPUs consumer de 24 GB (RTX 3090/4090) no cabe el Q8_0 completo; sería necesario descargar capas a CPU o disponer de una cuantización menor no publicada.
- Cabe en consumer GPU: no con el archivo Q8_0 de 27,4 GB en una GPU de 24 GB; sí en configuraciones con memoria unificada amplia (por ejemplo, Apple Silicon con 32 GB o más) o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), con builds que soporten Inkling 2 Mini; el comando de ejemplo usa `--host 127.0.0.1 --port 8080 -c 2048 -np 1 --no-ui-mcp-proxy`. No se documentan otros runtimes (vLLM, TGI, Ollama) para este export.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CyberWall v1 | ~26 mil millones | no disponible | Apache-2.0 | GGUF (Q8_0) | Finetune defensivo sobre Inkling 2 Mini |
| Inkling 2 Mini (base) | ~26 mil millones | no disponible | Apache-2.0 | GGUF (via Unsloth) | Modelo base sin ajuste de seguridad |
| Alternativas de ciberseguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion disponible |

## Limitaciones y advertencias

- Evaluación muy limitada: solo se reporta una prueba de humo local de autorización de herramientas; no hay benchmarks públicos ni evaluación amplia del export fusionado.
- El autor recomienda mantener la autorización final en una comprobación de política independiente o en revisión humana; no debe usarse como única barrera de seguridad.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en contextos de respuesta a incidentes donde una recomendación errónea puede tener consecuencias operativas.
- Solo soporte de inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada; el ejemplo de despliegue usa 2048 tokens, lo que puede ser insuficiente para evidencia de incidentes extensa.
- Los archivos de entrenamiento son privados, lo que impide auditar la composición del corpus y los posibles sesgos introducidos.
- La licencia Apache-2.0 de los pesos fusionados convive con la Model Acceptable Use Policy de Thinking Machines Lab aplicable a los pesos base; conviene revisar ambas antes de un uso comercial.
- Repositorio con cero descargas y un solo like en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- El despliegue requiere builds de llama.cpp con soporte específico para Inkling 2 Mini; la compatibilidad con otras herramientas no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wasim0606/CyberWall-v1
- GGUF base de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Guía de runtime de Inkling 2 Mini: https://unsloth.ai/docs/models/inkling-2-mini
- Model Acceptable Use Policy de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
