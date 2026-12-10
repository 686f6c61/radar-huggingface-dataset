# smokeguap092/svobodnygpt-qwen27b-q4

## Resumen

svobodnygpt-qwen27b-q4 es un espejo de despliegue en fichero unico de un modelo derivado de la familia Qwen, publicado por el usuario smokeguap092 en Hugging Face. Se trata de una cuantizacion Q4_K_M en formato GGUF del modelo 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF, que a su vez es una variante "abliterated" (con los mecanismos de rechazo atenuados) de un modelo Qwen de aproximadamente 27.000 millones de parametros. El repositorio no aporta pesos nuevos: redistribuye los pesos originales sin modificar y mantiene la atribucion a los autores de origen.

El modelo base declarado tiene 26.895.998.464 parametros reales segun los safetensors del repositorio de referencia, lo que lo situa en la categoria de modelos densos de gran tamano, aptos para tareas conversacionales y de razonamiento general. La cuantizacion Q4_K_M reduce el peso a aproximadamente 16,5 GB, lo que permite ejecutarlo en configuraciones de GPU de consumo con suficiente VRAM o en CPU con llama.cpp.

Su relevancia practica es la de un artefacto listo para inferencia local: un solo fichero GGUF, con licencia Apache 2.0 y compatible con endpoints, pensado para quien quiera desplegar un modelo conversacional de ~27B sin depender de infraestructura en la nube. La informacion publicada sobre el modelo es muy escasa: no hay model card tecnica detallada, ni datos de entrenamiento, ni benchmarks, ni lista de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio base podria incluir otras, no confirmado |
| Idiomas soportados | no disponible (el fichero se denomina "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico RVN-Q4_K_M-multilingual.gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas. El nombre del modelo base indica que se trata de una variante "abliterated" (abliterated/uncensored), una tecnica de edicion de pesos que elimina o atenua las direcciones de activacion asociadas al rechazo de peticiones, aplicada sobre un modelo Qwen de ~27B. El sufijo "Heretic" y "Uncensored" refuerza esa orientacion.

El repositorio actual es unicamente un espejo: el autor declara explicitamente que los pesos no estan modificados y que la atribucion corresponde a los autores originales. La cuantizacion Q4_K_M se ha generado con imatrix (tag presente en el repositorio), lo que sugiere un proceso de cuantizacion guiado por matriz de importancia para preservar mejor la calidad en 4 bits.

## Capacidades

- Generacion de texto conversacional multi-turno (tag "conversational").
- Razonamiento general y respuesta a instrucciones, heredado del modelo Qwen base.
- Capacidad multilingue probable (el fichero se etiqueta como "multilingual"), aunque sin lista oficial de idiomas.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible"), lo que facilita su integracion en servidores compatibles con la API de OpenAI.
- Comportamiento menos restrictivo en cuanto a rechazos, por la naturaleza abliterated del modelo base.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue local de un asistente conversacional: con un unico fichero GGUF de ~16,5 GB, se puede servir mediante llama.cpp u Ollama en una estacion de trabajo con GPU de 24 GB, sin dependencia de servicios externos.
- Prototipado de aplicaciones de chat: la compatibilidad con endpoints permite apuntar un cliente compatible con la API de OpenAI al servidor local y sustituir el modelo en produccion sin reescribir el codigo.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como la edicion de pesos afecta a la tasa de rechazos y a la calidad de las respuestas en dominios sensibles.
- Generacion de texto creativo sin filtros editoriales: util para escritura de ficcion, guiones o contenido donde los rechazos del modelo base resultan un obstaculo, siempre con revision humana.
- Evaluacion comparativa de cuantizaciones: al existir en formato Q4_K_M con imatrix, permite medir la perdida de calidad frente a los pesos originales en tareas de razonamiento y generacion.
- Entornos con requisitos de privacidad: al ejecutarse en hardware propio, los datos de conversacion no salen de la infraestructura del usuario, lo que encaja en escenarios con datos sensibles.
- Fine-tuning posterior o experimentacion: aunque el formato GGUF no es el ideal para reentrenar, el modelo base en safetensors puede servir de punto de partida para ajustes con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,5 GB solo para los pesos en Q4_K_M; con cache KV y overhead, se recomienda un minimo de 20-24 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 3090, RTX 4090, RTX A6000, L40S, A100 o H100. En GPUs de 24 GB cabe con contexto limitado; en 48 GB o mas hay margen para contextos largos.
- GPU de consumo: si cabe en RTX 3090/4090 (24 GB) y en tarjetas de 32 GB como la RTX 5090; en GPUs de 12-16 GB requeriria offloading parcial a CPU y penalizaria la velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (por el tag endpoints_compatible) y vLLM si se dispone de los pesos en otro formato; TGI no soporta GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependeran del hardware, del backend y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| svobodnygpt-qwen27b-q4 | ~26,9B | no disponible | Apache 2.0 | GGUF Q4_K_M | Variante abliterated de Qwen, espejo sin modificaciones |
| Qwen2.5-32B-Instruct | ~32,5B | 32.768 tokens (ampliable) | Apache 2.0 | safetensors, GGUF | Modelo oficial de referencia con benchmarks publicados |
| Gemma 2 27B | ~27B | 8.192 tokens | Gemma license | safetensors, GGUF | Tamano comparable, licencia mas restrictiva |
| Mistral Small 24B | ~24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamano similar con soporte de tool calling |

La comparativa es orientativa: no hay datos de rendimiento publicados para svobodnygpt-qwen27b-q4 que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ausencia de model card tecnica: no hay informacion sobre datos de entrenamiento, contexto maximo ni idiomas, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje generativo, puede producir afirmaciones falsas con aparente seguridad; no se ha documentado ningun mecanismo de mitigacion especifico.
- Sesgos: al derivar de un modelo base sin documentacion de alineacion, los sesgos del modelo original pueden persistir o verse amplificados por la edicion abliterated.
- Comportamiento sin filtros: la naturaleza "uncensored" implica que puede generar contenido que otros modelos rechazan; requiere politicas de uso y moderacion externa en aplicaciones publicas.
- Licencia Apache 2.0: permite uso comercial, pero el autor del espejo no ofrece garantias sobre los pesos originales; conviene verificar la licencia del modelo base de Qwen subyacente.
- Formato GGUF: no es adecuado para fine-tuning directo; para reentrenar habria que recurrir a los pesos en safetensors del repositorio base.
- Sin garantias de mantenimiento: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y un unico commit de espejo; no hay soporte del autor original.
- Contexto desconocido: sin datos de ventana de contexto, no se debe asumir un tamano concreto en produccion sin probarlo empiricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/smokeguap092/svobodnygpt-qwen27b-q4
- Modelo base: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Arbol de ficheros del modelo base (commit referenciado): https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF/tree/ab8d7bd81d03117501e4da60cccdff4c80f0eea0
