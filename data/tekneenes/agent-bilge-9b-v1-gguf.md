# tekneenes/Agent-Bilge-9B-v1-GGUF

## Resumen

Agent-Bilge-9B-v1-GGUF es la distribucion cuantizada en formato GGUF de `tekneenes/Agent-Bilge-9B-v1`, un modelo de lenguaje de 9.031.693.312 parametros orientado especificamente a agentes, function calling y tool calling, con soporte nativo de MCP (Model Context Protocol). Lo publica el usuario tekneenes bajo la licencia `bilge-community-1.0`, con enlaces a bilge.gov.tr, y esta etiquetado como derivado de Qwen3, lo que sugiere una arquitectura transformer densa heredada de esa familia.

El modelo cubre dos idiomas: turco (`tr`) e ingles (`en`), con enfasis claro en el turco como idioma principal. El repositorio GGUF ocupa 15,1 GB y ofrece dos builds de cuantizacion: `Q4_K_M` (~5,15 GiB) y `Q8_0` (~8,94 GiB), generados con `llama.cpp`. La integracion con Ollama es directa mediante `ollama run hf.co/tekneenes/Agent-Bilge-9B-v1-GGUF:Q4_K_M`.

Su relevancia actual radica en que combina un tamano de 9B (desplegable en GPU de consumo) con capacidades de agente y tool calling, algo poco comun en modelos centrados en turco. La model card advierte de un detalle operativo importante: mantener `repeat_penalty=1.0`, lo que indica que penalizaciones por repeticion distintas de 1.0 degradan la calidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3, segun tags) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~5,15 GiB), Q8_0 (~8,94 GiB) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other", enlace a bilge.gov.tr/license) |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors presumiblemente |
| Tamano del repositorio | 15,1 GB |
| Modelo base | tekneenes/Agent-Bilge-9B-v1 |
| Compatibilidad | endpoints_compatible, Ollama, llama.cpp |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3`, que apunta a una arquitectura transformer densa de la familia Qwen3. Con 9.031.693.312 parametros totales y sin parametros activos declarados, se trata de un modelo denso, no de mezcla de expertos (MoE).

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El enfasis declarado en las etiquetas (`function-calling`, `tool-calling`, `mcp`, `agent`) indica que el ajuste fino se ha orientado a tareas de agente y llamada a herramientas, pero no se aportan detalles del procedimiento.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Function calling y tool calling: el modelo esta explicitamente entrenado o ajustado para emitir llamadas a funciones/herramientas.
- Soporte de MCP (Model Context Protocol), lo que facilita la integracion con servidores de herramientas compatibles con este estandar.
- Comportamiento de agente: las etiquetas `agent` y el nombre del modelo indican capacidad para flujos multi-paso con uso de herramientas.
- Capacidades multilingues limitadas a turco e ingles (no se declaran otros idiomas).
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni decodificacion especulativa.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco e ingles, con soporte de tool calling para consultar sistemas de pedidos, estado de cuentas o bases de conocimiento. Su tamano de 9B permite despliegue en infraestructura modesta.
- Agentes de automatizacion con MCP: al estar etiquetado como compatible con MCP, puede conectarse a servidores de herramientas estandarizados para ejecutar acciones (consultas a APIs, operaciones sobre ficheros, busquedas) dentro de flujos de agente.
- Asistentes de codigo con llamada a herramientas: el soporte de function calling permite integrarlo en pipelines donde el modelo decide que funcion invocar (ejecutar tests, consultar documentacion, lanzar comandos) y procesa el resultado.
- Despliegue local via Ollama en entornos con GPU de consumo: la build `Q4_K_M` (~5,15 GiB) cabe en GPUs de 8 GB, lo que permite ejecutar un asistente de agente en portatiles o estaciones de trabajo sin infraestructura en la nube.
- Procesamiento de documentacion en turco: generacion de resumenes, extraccion de datos estructurados y clasificacion de textos en turco, aprovechando que es el idioma principal del modelo.
- Enrutamiento de herramientas en pipelines de automatizacion: usar el modelo como planificador que, dada una peticion en lenguaje natural, selecciona y parametriza la herramienta adecuada (function calling) antes de delegar en sistemas deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - `Q4_K_M` (~5,15 GiB de pesos): aproximadamente 6-7 GB de VRAM considerando overhead de contexto y KV cache.
  - `Q8_0` (~8,94 GiB de pesos): aproximadamente 10-11 GB de VRAM con overhead.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4, A100 y H100; la build `Q4_K_M` tambien en GPUs de 8 GB (RTX 3070, RTX 4060 Ti 8 GB) con contexto reducido.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con `Q4_K_M`.
- Opciones de despliegue: Ollama (`ollama run hf.co/tekneenes/Agent-Bilge-9B-v1-GGUF:Q4_K_M`), llama.cpp (formato GGUF nativo), y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, etc.). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Agent-Bilge-9B-v1-GGUF | 9,03B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| Qwen3 8B (familia base) | ~8B | no disponible en esta ficha | multilingue | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF |
| Llama 3.1 8B Instruct | 8,03B | 128K | multilingue | Llama 3.1 Community License | safetensors, GGUF |

Nota: los datos de Qwen3 y Llama 3.1 se incluyen como referencia de categoria; no se dispone de comparativas de rendimiento publicadas para Agent-Bilge-9B-v1 en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como cualquier LLM de 9B, existe riesgo en tareas factuales y en la generacion de argumentos de llamadas a herramientas.
- Limitaciones de idioma: solo turco e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia `bilge-community-1.0` es de tipo "other" con enlace a bilge.gov.tr/license; es imprescindible revisar sus terminos antes de uso comercial, ya que no es una licencia open source estandar (Apache/MIT).
- Caveat operativo critico: la model card indica explicitamente mantener `repeat_penalty=1.0`; otros valores pueden degradar la generacion.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con ventanas largas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- El repositorio GGUF ocupa 15,1 GB, lo que implica descargar ambas cuantizaciones si se clona el repo completo; conviene descargar solo el archivo de la cuantizacion deseada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tekneenes/Agent-Bilge-9B-v1-GGUF
- Modelo base: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Licencia: https://bilge.gov.tr/license
- Proyecto Bilge: https://bilge.gov.tr
- Ollama: https://ollama.com
