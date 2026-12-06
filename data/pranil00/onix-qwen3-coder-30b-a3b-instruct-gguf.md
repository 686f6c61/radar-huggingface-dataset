# pranil00/ONIX-Qwen3-Coder-30B-A3B-Instruct-GGUF

## Resumen

ONIX-Qwen3-Coder-30B-A3B-Instruct-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo Qwen3-Coder-30B-A3B-Instruct desarrollado originalmente por el equipo Qwen de Alibaba. La publica el autor pranil00 bajo la etiqueta "ONIX Community", con el objetivo de ofrecer una version lista para inferencia local en hardware de consumo, reduciendo el peso de los pesos originales a 17,28 GB. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 30.532.122.624 parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado especificamente para tareas de generacion de codigo y razonamiento agentico.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de codigo de 30B con activacion dispersa en equipos que no disponen de GPUs de datacenter, ya que la cuantizacion Q4_K_M reduce el footprint de memoria de forma significativa manteniendo una calidad de generacion razonable. Al estar basado en Qwen3-Coder, hereda las capacidades del modelo original en generacion de codigo, tool calling y razonamiento multi-paso.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 6 de diciembre de 2026 y actualizado minutos despues. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), modelo base Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-Coder) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3-Coder-30B-A3B-Instruct-Q4_K_M.gguf, 17,28 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-Coder-30B-A3B-Instruct, que emplea una arquitectura transformer con capas de mezcla de expertos (MoE). Con 30.532 millones de parametros totales y unos 3.000 millones activos por token, el modelo activa solo una fraccion de sus parametros en cada paso de inferencia, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano. La cuantizacion Q4_K_M se realizo con llama.cpp sobre Apple Silicon Metal, segun indica la model card, y el autor afirma haber verificado la conversion autentica de tensores.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en esta publicacion; esos datos corresponden al modelo base Qwen3-Coder-30B-A3B-Instruct y no se reproducen en la model card de la cuantizacion. La innovacion tecnica destacable de esta ficha es la propia cuantizacion Q4_K_M, que permite ejecutar un MoE de 30B en entornos con memoria limitada manteniendo los pesos en un unico archivo GGUF compatible con llama.cpp y Ollama.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, heredada del modelo base Qwen3-Coder.
- Razonamiento multi-paso y resolucion de problemas de programacion.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidades agenticas para tareas de codigo con multiples pasos e interaccion con herramientas.
- Conversacion multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistencia de codigo en local: el modelo puede ejecutarse en un equipo con GPU de consumo gracias a la cuantizacion Q4_K_M de 17,28 GB, ofreciendo autocompletado y generacion de funciones sin depender de la nube.
- Revision de codigo en pipelines de CI/CD: se puede integrar via llama.cpp u Ollama para analizar diffs y sugerir correcciones en cada pull request, con la ventaja de mantener el codigo dentro de la infraestructura propia.
- Agentes de programacion autonomos: gracias al soporte de tool calling del modelo base, se puede conectar a herramientas de ejecucion de codigo, busqueda en repositorios y edicion de archivos para tareas de refactorizacion multi-paso.
- Generacion de tests unitarios: el modelo puede producir casos de prueba a partir de firmas de funciones y documentacion, reduciendo el trabajo manual en proyectos con cobertura baja.
- Chat de soporte tecnico para desarrolladores: con capacidad conversacional multi-turno, puede responder dudas sobre APIs y frameworks manteniendo contexto entre mensajes.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: al caber en memoria unificada de Apple Silicon o en GPUs con 24 GB de VRAM, permite experimentar con un modelo de codigo de 30B sin infraestructura de datacenter.
- Traduccion y explicacion de codigo entre lenguajes: util para migraciones parciales o para documentar bases de codigo legacy, siempre que el modelo base soporte los idiomas implicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,28 GB solo para los pesos en Q4_K_M, mas overhead de contexto y cache KV; se recomienda al menos 20-24 GB de memoria total para contexto moderado.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB), A100 40/80 GB, H100; tambien viable en Apple Silicon con memoria unificada de 32 GB o superior.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB y en equipos Apple Silicon de 32 GB o mas, siempre que se ajuste el contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-Qwen3-Coder-30B-A3B-Instruct-GGUF`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Qwen3-Coder-30B-A3B-Instruct-GGUF (esta ficha) | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face (pranil00) |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (modelo base) | 30,5B totales / ~3B activos | No disponible en esta ficha | Apache 2.0 | Safetensors | Hugging Face (Qwen) |
| Otras cuantizaciones GGUF del mismo modelo base | 30,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF (varios niveles) | Hugging Face (varios autores) |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors; puede degradar ligeramente tareas de razonamiento complejo o generacion de codigo muy especializado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado muy recientemente; no hay evidencia de uso en produccion ni validacion independiente de la calidad de la cuantizacion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base en esta publicacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs poco documentadas o codigo propietario.
- No se especifican los idiomas soportados; se desconoce el rendimiento en castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Coder por si hubiera terminos adicionales.
- El contexto maximo no se documenta en esta ficha; configurar ventanas de contexto grandes incrementa el uso de memoria KV y puede exceder la VRAM disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen3-Coder-30B-A3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
