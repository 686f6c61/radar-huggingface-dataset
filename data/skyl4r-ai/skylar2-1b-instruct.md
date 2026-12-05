# Skyl4r-Ai/Skylar2-1B-Instruct

## Resumen

Skylar2-1B-Instruct es un modelo de lenguaje de 1.026.782.232 parametros (aproximadamente 1,03B) desarrollado por Skyl4r-Ai, entrenado desde cero y orientado a generacion de texto conversacional con enfasis en italiano, ingles y codigo. Se distribuye bajo licencia Apache 2.0 y esta disenado explicitamente para tareas de generacion aumentada por recuperacion (RAG), generacion fundamentada en documentos, tool calling, function calling y flujos de agente con contexto largo. No es un modelo de proposito general ni pretende competir en el estado del arte; el propio autor lo describe como un modelo pequeno y en desarrollo.

La arquitectura es de tipo transformer decoder-only con 1,03B parametros, ventana de contexto de 128K tokens ampliable a 256K mediante YaRN con factor x2, y un entrenamiento de preentrenamiento de aproximadamente 176.000 millones de tokens. Incorpora soporte nativo de etiquetas think para razonamiento explicito, un modo de generacion restringida por gramatica (JSON schema) y compatibilidad con las APIs de OpenAI y Anthropic Messages a traves del servidor propio `skylar serve`. El modelo se publica con pesos en safetensors y una libreria de inferencia propia (`skylar`).

Su relevancia actual radica en la combinacion poco habitual de tamano reducido (apto para GPU de consumo e incluso CPU), contexto muy largo (128K-256K), licencia permisiva Apache 2.0 y capacidades especificas para RAG y agentes, lo que lo hace atractivo para despliegues locales de bajo coste en entornos italohablantes y para procesamiento de documentos legales o tecnicos. El interes adicional esta en el soporte declarado de COBOL, un nicho practicamente ausente en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (from-scratch) |
| Parametros totales | 1.026.782.232 (~1,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (256K con YaRN x2) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), italiano (it), codigo (incluye COBOL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Skylar2-1B-Instruct es un transformer decoder-only entrenado desde cero (from-scratch), no un fine-tuning de un modelo base existente. Cuenta con 1.026.782.232 parametros y fue preentrenado con aproximadamente 176.000 millones de tokens, una cifra notablemente alta para su tamano (ratio de unos 170 tokens por parametro), lo que sugiere un esfuerzo por compensar la capacidad limitada con un volumen de datos elevado. La ventana de contexto nativa es de 128K tokens, extensible a 256K mediante YaRN con factor de escala x2.

El modelo incorpora varias innovaciones tecnicas destacables para su escala: un modo de razonamiento con etiquetas think, generacion restringida por gramatica para garantizar salidas JSON conformes a un esquema (`response_format` con `json_schema`), y un servidor de inferencia propio (`skylar serve`) que expone simultaneamente la API de OpenAI y la API de Anthropic Messages, tanto en GPU como en CPU. La model card no detalla la composicion exacta del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional multi-turno en italiano e ingles.
- Generacion fundamentada en documentos (grounded generation): responde usando solo el contenido delimitado en etiquetas `document` y declara explicitamente cuando la respuesta no esta presente.
- Tool calling y function calling: emite llamadas estructuradas con nombre de funcion y argumentos en JSON, integrables en bucles de agente.
- Generacion de JSON con esquema fijo garantizado mediante gramatica restringida.
- Razonamiento explicito mediante etiquetas think.
- Contexto largo de 128K tokens (256K con YaRN), adecuado para documentos extensos y conversaciones largas.
- Generacion de codigo, con soporte especifico declarado para COBOL.
- Capacidades multilingues limitadas a ingles, italiano y codigo.
- Despliegue via servidor compatible con OpenAI API y Anthropic Messages API, en GPU o CPU.

## Casos de uso

- Atencion al cliente automatizada en italiano: el modelo gestiona conversaciones multi-turno con contexto largo (128K tokens) y puede consultar el estado de pedidos mediante tool calling, como demuestra el ejemplo de `get_order_status` en la model card.
- Analisis de contratos y documentos legales: con generacion fundamentada, responde preguntas sobre clausulas concretas (por ejemplo, plazos de preaviso en un contrato de adhesion) citando solo el documento y admitiendo cuando la respuesta no figura en el, lo que reduce alucinaciones en entornos juridicos.
- Extraccion estructurada de datos: convierte correos o formularios en JSON conforme a un esquema predefinido (cliente, producto, cantidad, fecha, direccion), util para pipelines de digitalizacion de pedidos y facturas.
- Agentes de automatizacion con function calling: el modelo solicita llamadas a herramientas, el codigo del cliente las ejecuta y el resultado se devuelve al modelo, permitiendo flujos multi-paso de reservas, consultas o gestion de incidencias.
- Modernizacion de sistemas legacy en COBOL: genera programas COBOL (por ejemplo, calculo de sumas o rutinas de impresion), lo que resulta util para equipos de mantenimiento de sistemas bancarios y de seguros que necesitan asistencia de codigo en ese lenguaje.
- Despliegue local de bajo coste: al ser un modelo de 1,03B con licencia Apache 2.0, puede ejecutarse en GPU de consumo o en CPU mediante el servidor `skylar serve`, sirviendo como asistente privado on-premise sin dependencia de APIs externas.
- Reescribir y pulir textos administrativos: el modelo reformula frases en un tono mas cortes, como muestra el ejemplo de la model card con una comunicacion interna.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (`assets/benchmarks.png`) que compara Skylar2-1B-Instruct con Qwen3-0.6B, Gemma 3 1B IT, LFM2.5-1.2B-Instruct, Llama 3.2 1B Instruct, Emma-6 y Minerva-7B-instruct-v1.0, pero no se proporcionan los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 1,03B parametros, en fp16 se situaria en torno a 2 GB de pesos mas overhead, y en cuantizaciones de 8 o 4 bits por debajo de 1,5 GB, aunque el modelo no documenta tipos de cuantizacion soportados.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder alojarlo en precision reducida.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4060, RTX 4090, entre otras), aunque no hay confirmacion oficial.
- Despliegue: servidor propio `skylar serve` (compatible con OpenAI API y Anthropic Messages API) en GPU o CPU. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Skylar2-1B-Instruct | ~1,03B | 128K (256K YaRN) | en, it, code | Apache 2.0 | From-scratch, RAG y tool calling, soporte COBOL |
| Qwen3-0.6B | ~0,6B | no disponible en la informacion | multilingue | no disponible en la informacion | Referencia de la comparativa del autor |
| Gemma 3 1B IT | ~1B | no disponible en la informacion | multilingue | no disponible en la informacion | Referencia de la comparativa del autor |
| Llama 3.2 1B Instruct | ~1B | no disponible en la informacion | multilingue | no disponible en la informacion | Referencia de la comparativa del autor |

Los datos de parametros, contexto y licencia de los modelos comparables no se detallan en la informacion proporcionada; solo se confirma que aparecen en la grafica de benchmarks del autor. No se dispone de resultados numericos comparativos.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no es un modelo de proposito general ni estado del arte, y de que sigue en desarrollo: no debe esperarse que acierte en todo.
- Riesgo de alucinacion inherente a un modelo de 1,03B; el modo de generacion fundamentada mitiga pero no elimina el problema.
- Cobertura linguistica limitada a ingles, italiano y codigo; el rendimiento en otros idiomas no esta garantizado.
- No se documentan sesgos conocidos, pero al ser un modelo from-scratch con datos no detallados, la evaluacion de sesgos queda pendiente.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia de calidad ni de idoneidad para produccion.
- No se documentan tipos de cuantizacion ni soporte para frameworks de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que puede limitar su integracion en infraestructuras existentes.
- El ecosistema depende de la libreria propietaria `skylar` (version >=0.7.12), lo que anade una dependencia no estandar.
- El numero de descargas (227) y likes (1) es bajo, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Skyl4r-Ai/Skylar2-1B-Instruct
- Repositorio del modelo en Hugging Face (mismo enlace, seccion de archivos): https://huggingface.co/Skyl4r-Ai/Skylar2-1B-Instruct/tree/main
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos distintos de la model card de Hugging Face.
