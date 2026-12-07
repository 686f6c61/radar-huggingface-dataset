# Nurgeldy/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B-it es un modelo multimodal de Google DeepMind, publicado en pesos abiertos bajo licencia Apache 2.0, que forma parte de la cuarta generacion de la familia Gemma. Este repositorio concreto, `Nurgeldy/gemma-4-E2B-it-GGUF`, es una conversion a formato GGUF realizada por el usuario Nurgeldy a partir del modelo original `google/gemma-4-E2B-it`, empleando las herramientas y las cuantizaciones dinamicas de Unsloth. El modelo procesa texto, imagen y audio como entrada, y genera texto como salida.

El modelo pertenece a la gama pequena de la familia, disenada para ejecucion en dispositivo (telefonos de gama alta, portatiles y estaciones de trabajo modestas). Segun la documentacion de Google, la variante E2B cuenta con 2,3B de parametros efectivos (5,1B incluyendo embeddings), 35 capas, ventana de contexto de 128K tokens y un vocabulario de 262K entradas. El dato de safetensors del repositorio refleja 4.647.450.147 parametros almacenados, coherente con el computo que incluye embeddings y los codificadores de vision y audio.

Su relevancia actual radica en tres factores: la licencia Apache 2.0 permite uso comercial sin las restricciones de versiones anteriores de Gemma; la ventana de 128K tokens y el soporte nativo de system prompt lo hacen apto para agentes y conversaciones largas; y la disponibilidad en GGUF con cuantizaciones dinamicas permite desplegarlo en hardware de consumo mediante llama.cpp u Ollama. El repositorio, sin embargo, no incluye model card propia mas alla de la plantilla de Unsloth, y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local + atencion global), capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 2,3B efectivos (5,1B con embeddings); 4.647.450.147 parametros almacenados en safetensors |
| Parametros activos | No aplica (variante densa, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF con cuantizaciones dinamicas de Unsloth Dynamic 2.0 (niveles concretos no detallados en la informacion disponible) |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de la familia Gemma 4; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |
| Capas | 35 |
| Ventana de atencion local | 512 tokens |
| Vocabulario | 262K tokens |
| Modalidades de entrada | Texto, imagen y audio |
| Modalidad de salida | Texto |
| Codificador de vision | ~150M parametros |
| Codificador de audio | ~300M parametros |
| Tamano del repositorio | 80,7 GB |

## Arquitectura y entrenamiento

El modelo emplea un transformer denso con un mecanismo de atencion hibrido que intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la capa final sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales comparten Keys y Values y aplican Proportional RoPE (p-RoPE). Esta combinacion busca el coste computacional de un modelo ligero sin renunciar a la coherencia en tareas de contexto extendido.

La variante E2B integra ademas codificadores multimodales: uno de vision de aproximadamente 150M de parametros y uno de audio de aproximadamente 300M, lo que explica la diferencia entre los parametros efectivos y el total almacenado. El modelo base es la version instruction-tuned (`-it`), disenada como razonador con modos de pensamiento configurables, soporte nativo del rol `system` y function calling. La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; la model card de Unsloth unicamente referencia la guia de ejecucion y las actualizaciones de plantilla de chat y soporte MTP (multi-token prediction) de llama.cpp.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa, caracteristica exclusiva de las variantes E2B y E4B dentro de la familia.
- Procesamiento de video como entrada multimodal.
- Generacion de codigo y capacidades agente mejoradas respecto a generaciones anteriores.
- Function calling nativo, apto para agentes autonomos y flujos multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingue en mas de 140 idiomas.
- Contexto de 128K tokens para documentos largos y dialogos multi-turno extensos.

## Casos de uso

- Atencion al cliente automatizada: con 128K tokens de contexto puede mantener conversaciones multi-turno largas, recordar el historial completo de la sesion y consultar documentacion extensa sin truncar, con soporte de system prompt para fijar el tono y las politicas de la empresa.
- Asistente de accesibilidad en dispositivo: al procesar audio e imagen de forma nativa, puede transcribir y describir el entorno desde un telefono o portatil, con la ventaja de que los datos no salen del dispositivo.
- Extraccion de datos de documentos escaneados: la entrada de imagen con resolucion variable permite procesar facturas, formularios y capturas, y devolver campos estructurados mediante function calling.
- Agente de automatizacion de tareas: el soporte nativo de function calling y razonamiento multi-paso permite encadenar llamadas a APIs (calendario, correo, busqueda) dentro de un flujo agentico controlado por system prompt.
- Asistencia a la programacion en local: la mejora en benchmarks de codigo y la cuantizacion GGUF permiten integrarlo en editores o terminales sin conexion, con latencia baja en GPU de consumo.
- Analisis de reuniones y notas de voz: el codificador de audio integrado permite resumir grabaciones y extraer tareas pendientes en un solo paso, sin pipeline externo de speech-to-text.
- Moderacion y clasificacion de contenido multimodal: puede evaluar texto e imagenes conjuntamente para detectar contenido inapropiado en plataformas comunitarias, con despliegue en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas; solo referencia de forma generica mejoras en codigo y capacidades agenticas respecto a generaciones anteriores, sin cifras.

## Requisitos de hardware

- VRAM estimada: en cuantizacion de 4 bits, el modelo ronda los 3-4 GB de pesos, mas overhead de contexto KV; con 8 bits, aproximadamente 5-6 GB; en 16 bits, en torno a 10 GB. Estas cifras son estimaciones a partir del tamano de parametros, no datos publicados del repositorio.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 24 GB para inferencia comoda en cuantizaciones altas; A100 o H100 solo necesarias para servir muchas peticiones concurrentes o contexto completo de 128K.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits; en 6 GB con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Unsloth Studio para GGUF; vLLM y TGI requeririan los pesos en safetensors del modelo base, no el GGUF de este repositorio.
- Latencia y throughput: no disponibles. Al ser un modelo de 2,3B efectivos con atencion hibrida, se espera throughput alto en GPU de consumo, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (este repo) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF |
| Gemma 4 E4B-it | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF, safetensors |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | GGUF, safetensors |
| Gemma 4 26B A4B | MoE (parametros activos no disponibles) | 256K | Texto, imagen | Apache 2.0 | GGUF, safetensors |

La comparativa se limita a la propia familia Gemma 4 porque la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos de otros fabricantes. Frente a E4B, E2B sacrifica capacidad a cambio de menor huella de memoria y mayor idoneidad para movil; frente a las variantes de 26B y 31B, ofrece contexto reducido (128K frente a 256K) y renuncia a algunas capacidades, pero es el unico tramo, junto con E4B, con audio nativo.

## Limitaciones y advertencias

- El repositorio no incluye model card propia ni documentacion de la conversion; la trazabilidad de las cuantizaciones depende de la plantilla de Unsloth y del modelo base de Google.
- No hay descargas ni valoraciones registradas, por lo que la calidad de esta conversion concreta no esta validada por la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de contexto largo y en modos de razonamiento extendido.
- Los sesgos concretos no estan documentados en la informacion disponible; la familia Gemma hereda sesgos de sus datos de entrenamiento, no publicados en detalle.
- La lista exacta de idiomas soportados no esta disponible; el soporte de mas de 140 idiomas es una afirmacion de la documentacion de la familia, sin evaluacion por idioma en este repositorio.
- Aunque la licencia es Apache 2.0, la model card enlaza a la licencia especifica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar sus terminos antes de un despliegue comercial, ya que pueden existir condiciones adicionales de uso aceptable.
- El contexto de 128K en cuantizaciones bajas puede degradar la calidad y disparar el consumo de memoria KV; para contextos completos se recomienda cuantizacion alta y hardware con VRAM suficiente.
- El formato GGUF limita el uso con frameworks de servido de alto rendimiento como vLLM o TGI, que requieren safetensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nurgeldy/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- Coleccion Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- Guia de ejecucion de Gemma 4 en Unsloth: https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantizacion Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guia MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
