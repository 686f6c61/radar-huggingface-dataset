# NTRanch/Qwen3-4B-Instruct-2507-Heretic-GGUF

## Resumen

Qwen3-4B-Instruct-2507-Heretic-GGUF es un espejo (mirror) de un archivo GGUF cuantizado en Q4_K_M de una variante "heretic" (abliterated, es decir, con los mecanismos de rechazo suprimidos) del modelo Qwen/Qwen3-4B-Instruct-2507 de Alibaba Qwen. El repositorio lo publica el usuario NTRanch, que declara explicitamente no ser el autor del modelo ni del archivo: se trata de una copia byte a byte subida para uso interno de su "estate" (entorno de evaluacion propio), no de un modelo entrenado o modificado por el publicador.

El modelo subyacente es un transformer denso de 4.022.468.096 parametros (aproximadamente 4B) de la familia Qwen3, en su revision de instrucciones de julio de 2025 (sufijo 2507). La unica modificacion respecto al original es la ablacion de rechazos, una tecnica que altera los pesos para reducir la probabilidad de respuestas negativas ante peticiones que el modelo base rechazaria. El archivo GGUF concreto pesa 2.497.279.584 bytes (unos 2,5 GB) y tiene hash sha256 5d38e532cf33a5b56760bc7803aaabffb240d0604f1e389e4db148830c2bb747.

La relevancia de esta ficha es limitada y fundamentalmente practica: sirve para identificar que el repositorio es un espejo no oficial, que la licencia aplicable es la del modelo base (Apache-2.0) y que el archivo no ha sido validado por el equipo de Qwen. Para produccion conviene acudir al modelo base oficial o a builds GGUF de terceros con trazabilidad clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo en el repo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Formato de pesos | GGUF (archivo qwen3-4b-instruct-2507-heretic-q4km.gguf, 2.497.279.584 bytes) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en los datos proporcionados. Por la denominacion del modelo base (Qwen3-4B-Instruct-2507) se trata de un transformer denso de aproximadamente 4B parametros afinado para instrucciones por el equipo de Qwen; los detalles de composicion del dataset, numero de tokens, fases de RLHF/DPO y posibles innovaciones (por ejemplo, modos de razonamiento o decodificacion especulativa) no estan documentados en este repositorio.

La unica intervencion documentada es la ablacion de rechazos ("heretic" / abliterated) aplicada sobre el modelo base para generar el archivo cuantizado. El publicador no describe la metodologia de ablacion, el conjunto de datos usado para calcular las direcciones de rechazo ni las metricas de evaluacion posteriores. Tampoco se documenta el proceso de cuantizacion a Q4_K_M mas alla del tamano y el hash del archivo resultante.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a preguntas en formato chat (el repositorio esta etiquetado como "conversational").
- Reduccion de rechazos: la variante heretic esta disenada para responder a peticiones que el modelo base rechazaria, lo que puede ser util en evaluaciones de robustez o en investigacion sobre alineamiento.
- Capacidades multilingues: no documentadas en este repositorio; deben consultarse en la model card del modelo base.
- Soporte de tool calling o function calling: no documentado en este repositorio.
- Capacidades de agente o razonamiento multi-paso: no documentadas en este repositorio.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en este repositorio.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como varia la tasa de rechazo tras la ablacion respecto al Qwen3-4B-Instruct-2507 original, comparando respuestas ante el mismo conjunto de prompts.
- Evaluacion de seguridad de modelos abliterated: util para medir la facilidad con la que una variante heretic genera contenido que el modelo base rechazaria, como parte de auditorias internas de despliegue.
- Pruebas de robustez en pipelines de moderacion: sirve como generador adversario controlado para validar clasificadores de contenido y filtros de salida en un entorno aislado.
- Prototipado rapido en local: al ser un GGUF Q4_K_M de 2,5 GB, puede ejecutarse en equipos de sobremesa con llama.cpp u Ollama para experimentos de conversacion sin depender de APIs externas.
- Generacion de texto en entornos con recursos limitados: su tamano reducido permite desplegarlo en portatiles con GPU consumer de gama media para tareas de redaccion o resumen no criticas.
- Reproducibilidad de experimentos: el hash sha256 publicado permite verificar que el archivo usado en un estudio coincide exactamente con el espejo, algo util en trabajos academicos que requieran trazabilidad del artefacto.
- Comparacion de cuantizaciones: sirve para contrastar el comportamiento de Q4_K_M frente a otras cuantizaciones del mismo modelo base en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para el archivo Q4_K_M, mas overhead de contexto (KV cache) que crece con la longitud de la ventana; con contextos largos puede superar los 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para contextos moderados; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100 funcionan sin problema. El modelo es pequeno para GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp a velocidades moderadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; el formato GGUF no es compatible directamente con vLLM o TGI sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Heretic-GGUF (este repo) | 4,02B | no disponible | Q4_K_M | Apache-2.0 | GGUF, espejo no oficial |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base oficial) | 4,02B | no disponible | safetensors y otras | Apache-2.0 | Repositorio oficial en Hugging Face |
| Variantes GGUF de Qwen3-4B-Instruct-2507 de terceros | 4,02B | no disponible | Q4_K_M y otras | Apache-2.0 | Multiples repos comunitarios |

La comparacion con alternativas de otros fabricantes (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) no se incluye porque no hay datos de rendimiento en la informacion proporcionada que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un espejo no oficial: el publicador declara que no es su modelo y que solo replica un archivo para uso interno. No hay garantia de mantenimiento, actualizacion ni soporte.
- Variante abliterated: la supresion de rechazos elimina parte de las salvaguardas del modelo base, por lo que puede generar contenido danino, ofensivo o inseguro que el Qwen3-4B-Instruct-2507 original bloquearia. No es apto para aplicaciones orientadas al usuario final sin moderacion adicional.
- Licencia Apache-2.0: permite uso comercial, pero el publicador no ofrece garantias sobre el archivo ni sobre la legalidad de la modificacion en jurisdicciones concretas; conviene revisar los terminos del modelo base.
- Riesgo de alucinacion: inherente a los modelos de 4B parametros; la cuantizacion Q4_K_M puede degradar ligeramente la fidelidad respecto a los pesos originales en precision completa.
- Idiomas y contexto no documentados: no se puede confirmar el soporte multilingue ni la ventana de contexto efectiva a partir de este repositorio; hay que remitirse a la model card oficial de Qwen.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de que la ablacion preserve las capacidades del modelo base en razonamiento, codigo o matematicas.
- Trazabilidad limitada: aunque se publica el hash sha256, no se documenta la metodologia de ablacion ni el proceso de cuantizacion, lo que dificulta reproducir el artefacto.
- Sin soporte de tool calling documentado: no se debe asumir compatibilidad con pipelines de agentes sin verificacion previa.
- Fecha de creacion inusual en los metadatos (2026): conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/Qwen3-4B-Instruct-2507-Heretic-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
