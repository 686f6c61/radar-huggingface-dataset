# vultr/MiMo-V2.5-GGUF

## Resumen

MiMo V2.5 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Xiaomi, disenado para razonamiento multimodal unificado sobre texto, imagen, video y audio. Integra un codificador de vision de 729M de parametros y un codificador de audio dedicado, lo que lo convierte en un modelo omnimodal nativo orientado a tareas de percepcion rica y flujos de trabajo agenticos de largo horizonte. Con 310B parametros totales y solo 15B activos por token, sigue una filosofia de eficiencia computacional propia de los MoE modernos.

La version aqui descrita es la cuantizacion GGUF publicada por Vultr, que emplea una estrategia de cuantizacion hibrida: en lugar de aplicar una precision uniforme a toda la red, cada capa recibe una precision elegida a partir de una puntuacion de importancia medida, de modo que los bits se asignan donde mas afectan a la salida. El repositorio ocupa 747,6 GB e incluye pesos listos para llama.cpp.

El modelo es relevante para desarrolladores que necesitan un LLM multimodal de gran escala con contexto de hasta 1M tokens, licencia MIT y compatibilidad con el ecosistema llama.cpp, lo que facilita su despliegue en infraestructura propia sin dependencias de API propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mimo2, Mixture-of-Experts (MoE) |
| Parametros totales | 308.778.780.864 (~310B) |
| Parametros activos | 15B |
| Longitud de contexto | hasta 1M tokens |
| Tipos de cuantizacion | GGUF con cuantizacion hibrida por capa segun puntuacion de importancia |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 48 |
| Hidden size | 4.096 |
| Cabezas de atencion | 64 (4 a 8 cabezas key-value) |
| Expertos | 256 (8 activos por token) |
| Vocabulario | 152.576 |
| Parametros del codificador de vision | 729M |
| Codificador de audio | dedicado (parametros no disponibles) |
| Tamano del repositorio | 747,6 GB |

## Arquitectura y entrenamiento

MiMo V2.5 es un transformer MoE con 48 capas, hidden size de 4.096 y 256 expertos, de los cuales 8 se activan por token. Emplea atencion con 64 cabezas y entre 4 y 8 cabezas key-value, lo que sugiere una variante de atencion con comparticion de KV para reducir el coste de memoria en contextos largos. La ventana de contexto alcanza hasta 1M tokens, un dato especialmente relevante para tareas de razonamiento de largo horizonte y procesamiento de documentos extensos o video.

El modelo es omnimodal nativo: incorpora un codificador de vision de 729M de parametros y un codificador de audio dedicado, lo que permite percepcion conjunta de texto, imagen, video y audio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF de Vultr es hibrida: asigna precision por capa segun una puntuacion de importancia medida, priorizando los bits en las capas con mayor impacto en la salida.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte gracias a su contexto de hasta 1M tokens.
- Procesamiento de imagen y video mediante el codificador de vision integrado.
- Procesamiento de audio mediante el codificador de audio dedicado.
- Razonamiento multimodal unificado sobre texto, imagen, video y audio.
- Flujos de trabajo agenticos avanzados y razonamiento multi-paso.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas a ingles y chino.
- No se especifica soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con hasta 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion.
- Revision de video: el codificador de vision permite procesar fotogramas o secuencias de video para tareas de descripcion, deteccion de eventos o resumen automatico.
- Transcripcion y analisis de audio: el codificador de audio dedicado habilita tareas de comprension de reuniones, llamadas o contenido multimedia.
- Agentes autonomos multi-paso: su capacidad de razonamiento de largo horizonte y el soporte agentico lo hacen adecuado para pipelines que encadenan herramientas y decisiones.
- Asistencia en chino e ingles: util para mercados o equipos que operan en ambos idiomas, con atencion a documentacion tecnica y conversacion.
- Despliegue en infraestructura propia: al estar en formato GGUF y bajo licencia MIT, puede integrarse en llama.cpp para entornos con requisitos de soberania de datos.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con contexto largo, incluyendo imagenes o audio adjuntos por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 747,6 GB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada, distribuida entre GPU y RAM o en configuraciones multi-GPU.
- GPU recomendadas: no es viable en GPU de consumo individual; se requiere un nodo multi-GPU (por ejemplo, varias A100 o H100) o una configuracion con offloading a RAM del sistema.
- GPU de consumo: no cabe en una RTX 4090 ni en ninguna GPU consumer de 24 GB, dado el tamano del modelo cuantizado.
- Opciones de despliegue: llama.cpp (formato nativo del repo), con posible uso de servidores compatibles con endpoints; vLLM y TGI no se mencionan para esta cuantizacion GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiMo V2.5 (esta ficha) | ~310B | 15B | 1M | MIT | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los LLM, agravado en tareas multimodales donde la percepcion puede ser imperfecta.
- El contexto de 1M tokens implica un coste de memoria elevado; no se especifica si la ventana completa es practica en todas las configuraciones.
- El repositorio GGUF de 747,6 GB exige infraestructura significativa; no es apto para entornos con recursos limitados.
- No se documenta soporte de tool calling, lo que puede limitar su uso en pipelines agenticos que dependan de function calling estandar.
- Aunque la licencia es MIT, conviene verificar las condiciones de la model card original de Xiaomi para usos comerciales especificos.
- No hay datos publicados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vultr/MiMo-V2.5-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.5
