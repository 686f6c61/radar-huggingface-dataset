# onemira/Qwen3.5-4B-GGUF

## Resumen

Qwen3.5-4B-GGUF es un espejo (mirror) byte a byte del fichero `Qwen3.5-4B-Q4_K_M.gguf` publicado originalmente por Unsloth a partir del modelo base Qwen/Qwen3.5-4B, desarrollado por el equipo Qwen de Alibaba. El repositorio lo mantiene el proyecto OneMira para alimentar el runtime local de su aplicación de escritorio (OneMira Desktop), que lo utiliza para generar resúmenes de reuniones, decisiones, tareas y entradas de wiki en Markdown de forma totalmente offline. No se trata, por tanto, de un modelo nuevo ni de una destilación propia, sino de una copia fijada y verificada por hash de una cuantización Q4_K_M.

El modelo subyacente es un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) con licencia Apache-2.0, lo que lo sitúa en la franja de modelos pequeños aptos para ejecución en CPU y GPU de consumo. La cuantización Q4_K_M reduce el peso del fichero a 2.740.937.888 bytes (unos 2,7 GB), un tamaño manejable en portátiles y equipos de sobremesa sin acelerador dedicado.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache-2.0 permite uso comercial sin restricciones adicionales; por otro, el formato GGUF y la integración con llama.cpp lo convierten en una pieza lista para despliegues de inferencia local con requisitos de hardware modestos. La información pública disponible sobre el modelo base es escasa en esta ficha, por lo que varios datos técnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles del modelo base no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `Qwen3.5-4B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B mas alla de que se trata de un transformer con 4.205.751.296 parametros. No se especifican en la documentacion proporcionada el numero de capas, la dimension oculta, el mecanismo de atencion (si es atencion completa, atencion lineal o una variante hibrida), ni si incorpora componentes de tipo mezcla de expertos. Tampoco se documentan los datos de entrenamiento, el numero de tokens procesados, la composicion del corpus ni las tecnicas de alineacion empleadas (RLHF, DPO u otras).

El artefacto publicado en este repositorio es una cuantizacion Q4_K_M generada por Unsloth a partir del modelo original, con un fichero de 2.740.937.888 bytes y un SHA-256 verificado (`00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4`). La cuantizacion Q4_K_M es una variante de 4 bits con mezcla de bloques K-quant que mantiene determinadas capas en mayor precision, un equilibrio habitual entre tamano y calidad para despliegues en llama.cpp. El repositorio indica el uso de `imatrix` entre sus etiquetas, lo que sugiere que la cuantizacion se calibro con una matriz de importancia, si bien no se aportan mas detalles sobre el proceso.

## Capacidades

- Generacion de texto conversacional en formato de chat, segun la etiqueta `conversational` del repositorio.
- Generacion de resumenes estructurados: el caso de uso declarado por OneMira es la sintesis de resumenes de reuniones, decisiones clave, tareas y entradas de wiki en Markdown.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`, lo que indica que el artefacto puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Ejecucion local mediante llama.cpp, lo que permite inferencia offline sin dependencia de servicios en la nube.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base podria soportarlas, pero no se documentan en esta ficha.

## Casos de uso

- Resumen de reuniones offline: el modelo se integra en OneMira Desktop para procesar transcripciones y generar resumenes estructurados con decisiones y tareas. Su tamano de 2,7 GB en Q4_K_M permite ejecutarlo en el propio equipo sin enviar audio ni texto a la nube.
- Generacion de notas wiki en Markdown: el pipeline de OneMira lo emplea para producir entradas de wiki en formato Google OKF v0.2, lo que resulta adecuado por su capacidad de generar texto estructurado y su integracion con el runtime local.
- Asistente de escritorio sin conexion: cualquier aplicación de escritorio que necesite un LLM de proposito general con requisitos de hardware modestos puede servirlo con llama.cpp y este fichero GGUF.
- Prototipado rapido de pipelines conversacionales: al ser un GGUF compatible con llama.cpp y con endpoints, sirve para validar flujos de chat antes de migrar a modelos mayores.
- Extraccion de tareas y action items: el modelo se usa para identificar compromisos y responsables en transcripciones, una tarea de extraccion de informacion acotada que un modelo de 4B puede abordar con instrucciones adecuadas.
- Despliegue en entornos con requisitos de privacidad: organizaciones que no pueden enviar datos a APIs externas pueden ejecutar este modelo en local manteniendo la licencia Apache-2.0 para uso comercial.
- Generacion de borradores de documentacion tecnica: por su tamano contenido, encaja en flujos de redaccion asistida donde la latencia y el coste importan mas que la calidad maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 2,7 GB; con overhead de contexto y cache KV, se recomienda un minimo de 4 GB de VRAM o RAM disponible.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede cargar el modelo completo; tarjetas como RTX 3060, RTX 4060, RTX 4090 o A100/H100 lo ejecutan con holgura, aunque las de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 6 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (runtime declarado por el autor), Ollama, servidores compatibles con la API de Hugging Face (etiqueta `endpoints_compatible`), y cualquier frontend que acepte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GGUF (este) | 4.205.751.296 | no disponible | Apache-2.0 | GGUF Q4_K_M | Hugging Face (mirror de Unsloth) |
| Qwen3.5-4B (original) | 4.205.751.296 | no disponible | Apache-2.0 | safetensors | Hugging Face (Qwen) |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada. La unica comparacion posible es con el modelo base original, del que este repositorio es una cuantizacion: misma arquitectura y parametros, con perdida de precision por la cuantizacion a 4 bits y una reduccion de tamano de pesos sustancial.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo en safetensors; la degradacion en tareas de razonamiento o generacion larga no esta cuantificada en la informacion disponible.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en esta ficha; deben evaluarse empiricamente antes de un uso en produccion.
- La longitud de contexto no esta disponible, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- El repositorio es un mirror de terceros (OneMira) de una cuantizacion de Unsloth; la trazabilidad depende de la revision fijada (`e87f176479d0855a907a41277aca2f8ee7a09523`) y del hash SHA-256 publicado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.5-4B por si existieran condiciones adicionales no reflejadas en este repositorio.
- El modelo esta orientado por el autor a tareas de resumen y sintesis; su idoneidad para codigo, matematicas o agentes no esta documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemira/Qwen3.5-4B-GGUF
- Repositorio upstream de la cuantizacion: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas de grabadoras de voz con IA: https://onemira.com/compare
- Guia de grabadoras sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset de TCO de grabadoras de voz con IA: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- Servidor MCP OKF Wiki: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP oficial: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- Tarjeta del servidor MCP: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas de reunion: https://onemira.com/meeting-minutes-templates
