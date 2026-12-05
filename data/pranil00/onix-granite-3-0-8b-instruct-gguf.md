# pranil00/ONIX-granite-3.0-8b-instruct-GGUF

## Resumen

ONIX-granite-3.0-8b-instruct-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo IBM granite-3.0-8b-instruct, publicada por el usuario pranil00 bajo la etiqueta comunitaria "ONIX". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo original de IBM a un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y Ollama.

El modelo base, granite-3.0-8b-instruct, es un transformer decoder-only de aproximadamente 8.170 millones de parámetros desarrollado por IBM Research dentro de la familia Granite 3.0, orientada a casos de uso empresariales. Esta versión cuantizada reduce el peso de los pesos a unos 4,60 GB, lo que permite ejecutarlo en hardware modesto con pérdida mínima de calidad respecto al modelo en precisión completa.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 8B con licencia Apache 2.0 en entornos locales, sin dependencia de infraestructura en la nube. No obstante, conviene señalar que se trata de una publicación de terceros con muy poca tracción (170 descargas, 0 likes) y sin documentación técnica propia más allá de la model card mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM granite-3.0-8b-instruct) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta cuantizacion (el modelo base IBM granite-3.0-8b-instruct soporta 4.096 tokens segun su model card original, aunque este dato no se confirma en la ficha de la cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 4,9 GB |
| Tamano de pesos Q4_K_M | 4,60 GB |
| Modelo base | ibm-granite/granite-3.0-8b-instruct |
| Fecha de publicacion | 2026-11-27 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo IBM granite-3.0-8b-instruct, un transformer decoder-only denso de 8.170 millones de parámetros. No se dispone en la informacion proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card de esta cuantización no aporta información sobre el proceso de entrenamiento original, solo sobre el proceso de conversión.

La innovación técnica de esta publicación concreta es la cuantización a Q4_K_M realizada con llama.cpp sobre Apple Silicon (Metal), según declara el autor. El autor afirma haber verificado la conversión de tensores como "auténtica". No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido en esta ficha.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento general y respuesta a instrucciones en formato chat.
- Generación de código y tareas de programación básica (capacidad del modelo base IBM, no verificada específicamente en esta cuantización).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantización; el modelo base IBM granite-3.0-8b-instruct sí lo soporta según su documentación oficial, pero no se verifica aquí.
- Capacidades multilingües: no disponibles en la informacion proporcionada.
- No se documentan capacidades de visión, audio ni modo thinking en esta publicación.

## Casos de uso

- Despliegue local en estación de trabajo: ejecutar el modelo con Ollama mediante `ollama run pranil00/ONIX-granite-3.0-8b-instruct-GGUF` para prototipado rápido de asistentes conversacionales sin conexión a internet, aprovechando el tamaño de 4,60 GB que cabe en memoria unificada de equipos Apple Silicon.
- Asistente de documentación técnica offline: usar llama.cpp con el binario `llama-cli` para generar resúmenes y respuestas sobre manuales internos en entornos air-gapped, donde no se permite enviar datos a APIs externas.
- Chatbot de atención al cliente en prototipo: el modelo base está orientado a instrucciones y conversación, por lo que sirve para validar flujos multi-turno antes de invertir en infraestructura mayor; la ventana de contexto del modelo base (4.096 tokens) limita conversaciones muy largas.
- Generación de borradores de código en IDE local: integrar el GGUF en extensiones compatibles con llama.cpp para autocompletado y explicación de fragmentos, adecuado por la licencia Apache 2.0 que permite uso comercial sin restricciones.
- Educación y experimentación: entorno de bajo coste para que estudiantes e investigadores prueben técnicas de prompting, cuantización y evaluación sin GPU dedicada.
- Filtrado y clasificación de texto por lotes: procesar grandes volúmenes de documentos en CPU con llama.cpp, donde el throughput es menor pero el coste por token es prácticamente nulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de perplejidad tras la cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5-6 GB para el archivo Q4_K_M de 4,60 GB más overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU pura.
- Cabe en GPU de consumo: sí, en modelos con 6-8 GB de VRAM o más; también en Apple Silicon con memoria unificada de 8 GB o superior.
- Opciones de despliegue: Ollama (comando documentado por el autor), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, KoboldCpp). No se documenta compatibilidad con vLLM ni TGI en esta publicación.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-granite-3.0-8b-instruct-GGUF (esta ficha) | 8,17B | no disponible (base: 4.096) | Apache 2.0 | GGUF Q4_K_M | Hugging Face, 170 descargas |
| ibm-granite/granite-3.0-8b-instruct (original) | 8,17B | 4.096 | Apache 2.0 | safetensors | Hugging Face, modelo oficial IBM |
| Meta Llama 3.1 8B Instruct | 8,03B | 128.000 | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, amplia comunidad |
| Mistral 7B Instruct v0.3 | 7,24B | 32.000 | Apache 2.0 | safetensors, GGUF | Hugging Face, amplia comunidad |

La comparativa se basa en datos públicos de los modelos alternativos; los datos de contexto y licencia del modelo base IBM se toman de su model card oficial. No se dispone de comparativas de rendimiento (benchmarks) para esta cuantización concreta.

## Limitaciones y advertencias

- Publicación de terceros: no es una cuantización oficial de IBM; la verificación de integridad de los tensores la declara el propio autor sin auditoría externa.
- Tracción mínima: 170 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.
- Sin benchmarks: no hay evidencia publicada sobre la degradación de calidad tras la cuantización Q4_K_M en este modelo concreto.
- Idiomas no documentados: la model card no especifica la cobertura lingüística; el modelo base IBM está orientado principalmente al inglés, por lo que el rendimiento en castellano puede ser limitado.
- Contexto limitado: el modelo base granite-3.0-8b-instruct tiene una ventana de 4.096 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinación: inherente a los modelos de 8B; no se han publicado evaluaciones de factualidad para esta cuantización.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base IBM.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de los pesos originales antes de desplegar en producción.
- Sin soporte de tool calling verificado en esta cuantización: aunque el modelo base lo soporta, la conversión GGUF puede no preservar el formato de plantilla de herramientas; requiere prueba empírica.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/pranil00/ONIX-granite-3.0-8b-instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio llama.cpp (runtime compatible): https://github.com/ggerganov/llama.cpp
- Ollama (runtime compatible): https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
