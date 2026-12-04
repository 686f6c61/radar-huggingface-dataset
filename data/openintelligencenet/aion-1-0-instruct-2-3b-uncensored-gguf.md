# OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Uncensored-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-Uncensored-GGUF es la distribucion en formato GGUF del modelo instructivo Aion-1.0-Instruct-2.3B-Uncensored, publicado por OpenIntelligenceNet. Se trata de un modelo de 2.288.831.488 parametros (aproximadamente 2,3 mil millones) afinado para instrucciones y con el comportamiento de rechazo eliminado mediante la tecnica de "abliteration", que modifica los pesos para suprimir la tendencia a declinar peticiones. El repositorio incluye seis cuantizaciones GGUF, desde Q3_K_M hasta F16, pensadas para ejecucion local con llama.cpp.

El modelo resuelve el caso de uso de inferencia local ligera en hardware modesto: con cuantizaciones de 1,25 a 2,44 GB puede ejecutarse en CPU o en GPUs de consumo con poca VRAM. La publicacion se orienta a desarrolladores que necesitan un modelo conversacional pequeno, sin filtros de contenido y desplegable mediante la API compatible con OpenAI que ofrece llama-server.

La relevancia actual es doble: por un lado, la tendencia a modelos pequenos de 2-3B parametros que caben en cualquier equipo; por otro, el uso de abliteration para eliminar restricciones de seguridad, lo que tiene implicaciones legales y eticas importantes. La model card no documenta la arquitectura interna, los datos de entrenamiento, la longitud de contexto nativa ni los idiomas soportados, por lo que buena parte de las especificaciones tecnicas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer instructivo; detalles no publicados) |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa n_ctx=4096) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo base mas alla de que es un modelo instructivo de 2,3B parametros. La model card no especifica si emplea atencion multi-cabeza clasica, GQA, RoPE, ni el numero de capas o dimensiones ocultas. Tampoco se documentan los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica destacable es la aplicacion de abliteration, un procedimiento que identifica la direccion del espacio de activaciones asociada al comportamiento de rechazo y la proyecta fuera de los pesos, de modo que el modelo deja de declinar peticiones. La model card advierte explicitamente de que el modelo "puede producir salida sin filtrar" y que la responsabilidad de uso recae en el usuario. El repositorio contiene unicamente los pesos cuantizados; no se incluyen scripts de conversion ni detalles del proceso de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instructivo (chat completions).
- Respuesta a instrucciones generales, sin las restricciones de rechazo habituales en modelos alineados.
- Ejecucion local mediante llama.cpp, llama-server (API compatible con OpenAI) y llama-cpp-python.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizacion Q4_K_M (1,47 GB) el modelo cabe en cualquier portatil moderno y permite iterar sobre prompts y flujos de chat sin coste de API, usando llama-server como backend compatible con OpenAI.
- Generacion de texto creativo sin filtros: para escritura de ficcion, guiones o contenido donde los modelos alineados suelen declinar peticiones, el modelo ofrece respuestas sin las restricciones habituales, siempre bajo responsabilidad del usuario.
- Experimentacion en investigacion sobre alineacion y abliteration: util para estudiar como cambia el comportamiento de un modelo al eliminar la direccion de rechazo, comparando salidas antes y despues del proceso.
- Despliegue en dispositivos de borde con recursos limitados: la cuantizacion Q3_K_M (1,25 GB) permite ejecucion en CPU en Raspberry Pi 5 o mini-PC, con latencias de decodificacion del orden de pocos tokens por segundo.
- Generacion de texto por lotes en pipelines de datos: para tareas de etiquetado, parafraseo o generacion de variaciones sobre corpus, el modelo puede procesar volumenes altos en una sola GPU de consumo.
- Base para fine-tuning ligero: al ser un modelo de 2,3B parametros, es viable ajustarlo con LoRA en una unica GPU de 24 GB, sirviendo como punto de partida para dominios especificos.
- Chatbot de demostracion en entornos controlados: para pruebas internas donde se requiere un asistente sin filtros de contenido y con despliegue sencillo via llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB (Q3_K_M), 1,5 GB (Q4_K_M), 1,7 GB (Q5_K_M), 1,9 GB (Q6_K), 2,5 GB (Q8_0) y 4,6 GB (F16), sin contar el espacio para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano y permitirian contextos muy largos o alto throughput por lote.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles (no publicados). En CPU se espera decodificacion de un solo digito de tokens por segundo; en GPU de consumo, decenas de tokens por segundo para un modelo de este tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-Uncensored-GGUF | 2,3B | no disponible | no disponible | GGUF | Abliterated, sin filtros |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community | GGUF, safetensors | Alineado, multilingue, ampliamente soportado |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | GGUF, safetensors | Alineado, multilingue, tool calling |
| Phi-3.5-mini Instruct | 3,8B | 128K | MIT | GGUF, safetensors | Alineado, buen rendimiento en razonamiento |

La comparativa es orientativa: los datos de Aion-1.0 son incompletos (sin contexto, licencia ni idiomas documentados), lo que dificulta una evaluacion rigurosa frente a alternativas con documentacion completa. Los modelos citados como alternativas no forman parte de la informacion proporcionada por el autor y sus especificaciones se basan en conocimiento general, no en la busqueda realizada.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre sesgos: al no detallarse los datos de entrenamiento ni los idiomas, no es posible evaluar sesgos de genero, raza, religion o cultura.
- Riesgo elevado de alucinacion: un modelo de 2,3B parametros tiene capacidad limitada de razonamiento y factualidad; no debe usarse como fuente de verdad sin verificacion.
- Comportamiento de rechazo eliminado: la abliteration suprime las negativas del modelo, lo que puede producir contenido danino, ilegal o sensible. La model card responsabiliza al usuario del uso y de la salida.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Antes de cualquier despliegue en produccion es imprescindible contactar con el autor o consultar el modelo base.
- Contexto no documentado: el ejemplo de la model card usa 4096 tokens, pero la longitud nativa no se especifica; usar ventanas mayores puede degradar la calidad.
- Idiomas no documentados: no se puede garantizar un rendimiento aceptable en castellano u otros idiomas distintos del ingles.
- Repositorio con 0 likes y 962 descargas: senal de adopcion baja y escasa validacion por parte de la comunidad; no hay evidencia de pruebas independientes.
- Formato solo GGUF: no se distribuyen pesos en safetensors en este repositorio, lo que limita el fine-tuning directo (habria que recurrir al modelo base).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Uncensored
- Archivo F16: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Uncensored-GGUF/resolve/main/Aion-1.0-Instruct-2.3B-Abliterated-F16.gguf
- Archivo Q4_K_M: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Uncensored-GGUF/resolve/main/Aion-1.0-Instruct-2.3B-Abliterated-Q4_K_M.gguf
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
