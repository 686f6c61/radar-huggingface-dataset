# yoganjaneyulu/minicpm5-1b-gguf-f16

## Resumen

MiniCPM5-1B GGUF F16 es una conversion al formato GGUF en precision F16 del checkpoint openbmb/MiniCPM5-1B, un modelo de lenguaje de aproximadamente 1.080 millones de parametros desarrollado por OpenBMB. El autor de esta conversion, yoganjaneyulu, la ha generado con el script `convert_hf_to_gguf.py` de llama.cpp y la ha empaquetado junto con un Modelfile para Ollama y una suma de comprobacion SHA-256, de modo que puede desplegarse en local sin depender de frameworks de inferencia mas pesados.

El checkpoint de origen ha sido ajustado con QLoRA para una tarea concreta: responder preguntas sobre una base de conocimiento interna (FAQ interno) mediante recuperacion aumentada (RAG). La model card describe un comportamiento estricto: las respuestas deben provenir unicamente de la evidencia recuperada, citar fuentes con marcadores `[1]`, `[2]` y devolver la cadena literal `not found in the knowledge base` cuando no haya evidencia suficiente, listando ademas cualquier evidencia contradictoria.

Su relevancia practica radica en el tamano: con 1.080 millones de parametros en F16 ocupa unos 2,2 GB en repositorio, lo que permite ejecutarlo en CPU o en GPUs de consumo modestas mediante llama.cpp u Ollama, manteniendo el template de chat oficial (`chat_template.jinja`) y el modo de razonamiento desactivado (`think=false`) que el autor indica para su aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura MiniCPM5 de OpenBMB; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unico formato publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16); el checkpoint base esta en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es openbmb/MiniCPM5-1B, un transformer de 1.080 millones de parametros. Sobre ese checkpoint, el autor aplico un ajuste fino con QLoRA orientado a RAG sobre documentacion interna; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones de arquitectura como atencion lineal o decodificacion especulativa.

La conversion a GGUF se realizo localmente con `convert_hf_to_gguf.py --outtype f16`, preservando el `chat_template.jinja` oficial y sin anadir instrucciones adicionales en los pesos ("No extra instructions are trained into the weights"). El comportamiento de citacion y de respuesta restringida a la evidencia se describe en la model card como parte del uso previsto de la aplicacion, no como un post-entrenamiento posterior a la conversion.

## Capacidades

- Generacion de texto conversacional en formato chat, usando el template oficial del checkpoint base.
- Respuesta basada en evidencia recuperada (RAG): el modelo esta ajustado para responder solo a partir del contexto proporcionado.
- Citacion de fuentes mediante marcadores numericos `[1]`, `[2]`.
- Gestion de evidencia ausente: devuelve `not found in the knowledge base` cuando no hay soporte documental.
- Deteccion y listado de evidencia contradictoria cuando el contexto recuperado es inconsistente.
- Modo de razonamiento desactivable: la aplicacion de referencia usa `think=false` (etiquetas think del template).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructura de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Vision o audio: no disponible.

## Casos de uso

- Atencion al cliente sobre FAQ interno: el ajuste QLoRA esta pensado para responder exclusivamente con la documentacion recuperada, citando `[1]`, `[2]` y evitando respuestas inventadas cuando la base no cubre la pregunta.
- Asistente de soporte tecnico en local: al ejecutarse con Ollama o llama.cpp, puede desplegarse en una maquina de oficina sin enviar datos sensibles a la nube, algo relevante para documentacion interna.
- Busqueda documental con trazabilidad: la obligacion de citar fuentes permite auditar cada respuesta contra los fragmentos recuperados, util en entornos con requisitos de compliance.
- Deteccion de contradicciones en bases de conocimiento: el modelo esta instruido para listar evidencia conflictiva, lo que sirve para tareas de curaduria y limpieza de documentacion.
- Prototipado rapido de pipelines RAG: con 1.080 millones de parametros y pesos F16 de unos 2,2 GB, permite iterar sobre recuperadores y prompts en hardware modesto antes de escalar a modelos mayores.
- Clasificacion y resumen de fragmentos recuperados: puede condensar pasajes de la base interna manteniendo las referencias, util para generar fichas o resumenes de articulos de ayuda.
- Despliegue en entornos aislados (air-gapped): el formato GGUF y la licencia Apache-2.0 facilitan su uso en redes sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, los pesos ocupan aproximadamente 2,2 GB; con overhead de contexto y cache KV, el consumo realista se situa en torno a 3-5 GB segun longitud de contexto y backend.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 8/16 GB o superiores; en GPUs con 4 GB puede requerir offloading parcial o cuantizacion adicional.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (incluye Modelfile en el repositorio), y cualquier runtime compatible con GGUF. vLLM y TGI no son el objetivo principal de este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B GGUF F16 (este) | 1.080 M | no disponible | Apache-2.0 | GGUF F16 | Ajuste QLoRA para RAG con citacion estricta |
| openbmb/MiniCPM5-1B | 1.080 M | no disponible | Apache-2.0 | safetensors | Checkpoint base sin ajuste RAG |
| Otros modelos de ~1B en GGUF | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste esta especializado en RAG sobre una base de conocimiento interna concreta; su comportamiento fuera de ese dominio puede degradarse respecto al checkpoint base.
- Riesgo de alucinacion: aunque se instruye a responder solo con evidencia, no hay garantia de que el modelo respete siempre la restriccion, especialmente con contextos largos o ambiguos.
- El formato de citacion `[1]`, `[2]` y la cadena `not found in the knowledge base` dependen de que el prompt y el pipeline RAG los refuercen; no estan garantizados por los pesos.
- Longitud de contexto e idiomas soportados no declarados: no se puede asumir cobertura multilingue ni ventanas largas sin validacion previa.
- Solo se publica cuantizacion F16; no hay versiones Q4, Q5 u Q8 en este repositorio, lo que limita el despliegue en hardware muy restringido.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint base openbmb/MiniCPM5-1B y del dataset de ajuste QLoRA, no documentado.
- El repositorio tiene muy poca traccion (145 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de validacion independiente.
- No se documentan sesgos conocidos; al derivar de un modelo base no evaluado publicamente en esta ficha, deben asumirse los sesgos habituales de los corpus web de entrenamiento.
- Para produccion, se recomienda evaluar la tasa de respuestas correctas, la fidelidad de las citas y el comportamiento ante evidencia contradictoria antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yoganjaneyulu/minicpm5-1b-gguf-f16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- llama.cpp (herramienta de conversion): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- OpenBMB: https://www.openbmb.org
