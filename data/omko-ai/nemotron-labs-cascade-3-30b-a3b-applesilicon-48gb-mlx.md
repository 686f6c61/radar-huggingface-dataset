# omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-AppleSilicon-48GB-MLX

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B AppleSilicon-48GB-MLX es una cuantizacion en formato MLX del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario omko-ai. El modelo original es un MoE hibrido Mamba-2 / atencion de aproximadamente 30.000 millones de parametros totales con unos 3.000 millones activos por token (denominacion 30B-A3B), disenado por NVIDIA para programacion agentica y uso de herramientas. Esta build concreta adapta los pesos para ejecutarse en Macs con Apple silicon y 48 GB de memoria unificada mediante el runtime oMLX.

La relevancia de esta publicacion es de despliegue: permite ejecutar localmente un modelo MoE de 30B en hardware de consumo Apple sin GPU dedicada, con un tamano en disco de 27,9 GB y una deriva medida frente al BF16 original de KLD medio 0,006 y 97,6 % de coincidencia en el token siguiente. El autor reporta 46 tokens por segundo en un Mac mini con Apple M5 Pro de 48 GB.

La ficha describe tanto el modelo base (arquitectura, capacidades y casos de uso) como las particularidades de esta cuantizacion MLX, sus requisitos de hardware y sus restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / MoE / atencion (tipo `nemotron_h`), transformer con capas de espacio de estado |
| Parametros totales | 30B (segun nomenclatura 30B-A3B; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura 30B-A3B; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien build GGUF de 9,7 a 19,2 GB |
| Idiomas soportados | No disponibles (la model card no los detalla) |
| Licencia | OOML (Omko Open Model License) v1.0 para esta build; modelo base bajo OpenMDW 1.1 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), 27,9 GB en disco |
| Entrada | Solo texto |
| Runtime | oMLX 0.8.7 o superior, macOS 15 o superior |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 (espacios de estado) con capas de atencion y mezcla de expertos (MoE). Esta combinacion busca reducir el coste de atencion en contextos largos manteniendo capacidad de razonamiento, algo habitual en modelos orientados a agentes y tool calling. El identificador de arquitectura en los tags es `nemotron_h`, propio de la familia Nemotron de NVIDIA. Con 30B totales y 3B activos por token, el coste de inferencia se aproxima al de un modelo denso de 3B en computo, aunque requiere cargar los 30B en memoria.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card de esta build se centra en el proceso de cuantizacion: los pesos se cuantizaron a 8 bits en MLX mediante la receta "Omko Fit v1", y la calidad se evaluo comparando la distribucion de probabilidad del siguiente token frente al BF16 original sobre 316.291 tokens generados a partir de 200 prompts de chat, codigo, uso de herramientas, matematicas y multilingue. El resultado reportado es KLD medio de 0,006 y 97,6 % de coincidencia en el token de mayor probabilidad.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Programacion y asistencia de codigo, orientado explicitamente a "agentic coding" segun la model card.
- Uso de herramientas (tool calling / function calling) y flujos de agente.
- Razonamiento de varios pasos, coherente con el enfoque agentico del modelo base.
- Capacidades matematicas (los prompts de evaluacion incluyen conjuntos de matematicas).
- Capacidades multilingues: los prompts de evaluacion cubren datos multilingues, aunque la lista de idiomas soportados no esta publicada.
- Entrada solo texto: no hay soporte de vision ni audio.
- Compatible con API compatible con OpenAI servida por oMLX en `http://localhost:8000/v1`.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede atender peticiones de generacion y refactorizacion de codigo desde un IDE o CLI conectado a la API OpenAI-compatible de oMLX, sin enviar codigo a la nube, aprovechando sus 3B parametros activos para mantener latencia baja en hardware Apple.
- Agentes autonomos con tool calling: al estar disenado para uso de herramientas, puede integrarse en bucles de agente que invocan funciones locales (lectura de ficheros, ejecucion de comandos, consultas a APIs) con un servidor oMLX en el propio Mac.
- Automatizacion de tareas de desarrollo en pipelines locales: generacion de tests, mensajes de commit, revisiones de diff o documentacion tecnica ejecutadas en un Mac de desarrollo o en un Mac mini como nodo de CI domestico.
- Prototipado de aplicaciones conversacionales: desarrolladores que quieran probar un chatbot o asistente antes de pasar a produccion pueden usar la API compatible con OpenAI para iterar sin coste de API externa.
- Evaluacion de modelos MoE hibridos en investigacion: el formato MLX y la disponibilidad de metricas de cuantizacion (KLD, coincidencia de token) permiten estudiar el impacto de la cuantizacion 8-bit en modelos Mamba-2/MoE.
- Procesamiento de texto sensible en local: al ejecutarse completamente en el dispositivo, es adecuado para tareas con datos que no deben salir del equipo, como resumenes de documentacion interna o analisis de codigo propietario.
- Razonamiento matematico y resolucion de problemas paso a paso en entornos educativos o de analisis tecnico, aprovechando el modo conversacional y la ventana de contexto (no publicada) para mantener el hilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la fidelidad de la cuantizacion frente al BF16 original:

| Metrica | Valor |
|---|---|
| Tamano en disco | 27,92 GB |
| KLD medio frente a BF16 | 0,006 (menor es mejor) |
| Coincidencia en token siguiente | 97,6 % |
| Throughput en Mac mini M5 Pro 48 GB | 46 tokens/s en oMLX |
| Conjunto de evaluacion | 316.291 tokens, 200 prompts (chat, codigo, tool use, matematicas, multilingue) |

## Requisitos de hardware

- Memoria: 48 GB de memoria unificada en Apple silicon como minimo para esta build de 27,9 GB, ya que los pesos permanecen en memoria segun la model card.
- Equipos objetivo: Macs con Apple silicon (M-series) y 48 GB o mas; probado en Mac mini con M5 Pro de 48 GB y macOS 27.0.
- No cabe en GPUs de consumo discretas en este formato: el formato MLX esta orientado a Apple silicon. Para GPU NVIDIA o CPU existe la build GGUF de omko-ai (9,7 a 19,2 GB), que si puede ejecutarse en GPUs de consumo con llama.cpp.
- Despliegue: runtime oMLX 0.8.7 o superior (requiere macOS 15 o superior). Expone API compatible con OpenAI en `http://localhost:8000/v1`; tambien disponible via CLI `omlx-cli serve --port 8000`.
- Alternativa de despliegue: la build GGUF del mismo autor para llama.cpp en GPU o CPU.
- Latencia y throughput: 46 tokens/s reportados en Mac mini M5 Pro 48 GB con oMLX. No se han publicado datos de latencia de primer token ni de throughput en otros equipos.
- Parametros de muestreo recomendados: temperature 1.0, top-p 0.95, sin top-k.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales. Como alternativas de la misma categoria (MoE de ~30B totales con pocos parametros activos, orientados a agentes/codigo) pueden considerarse:

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (esta build MLX) | 30B / 3B (no verificado) | No disponible | OOML v1.0 (build); OpenMDW 1.1 (base) | Hugging Face, oMLX en Apple silicon |
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF, mismo autor) | 30B / 3B | No disponible | OOML v1.0 | Hugging Face, llama.cpp (9,7-19,2 GB) |
| Nemotron-Labs-Cascade-3-30B-A3B (original NVIDIA) | 30B / 3B | No disponible | OpenMDW 1.1 | Hugging Face, pesos BF16 |
| Otros MoE de ~30B con ~3B activos (p. ej. familia Qwen3-MoE o Mixtral) | No disponible en esta busqueda | No disponible | No disponible | No disponible |

No se han proporcionado datos de rendimiento comparativos entre estos modelos, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo texto: no hay soporte de vision, audio ni multimodalidad.
- La lista de idiomas soportados no esta publicada; aunque se evaluo con prompts multilingues, no se garantiza calidad uniforme en castellano u otros idiomas.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que dificulta planificar casos de uso con documentos largos.
- La cuantizacion 8-bit introduce una deriva medible frente al BF16 original (KLD medio 0,006, 97,6 % de coincidencia en token siguiente); en tareas sensibles a la precision (matematicas complejas, codigo de produccion) conviene validar frente al modelo original.
- Licencia OOML v1.0 para esta build y OpenMDW 1.1 para el modelo base: es necesario revisar los terminos de ambas antes de uso comercial; no se detallan restricciones concretas en la informacion disponible.
- Requiere 48 GB de memoria unificada en Apple silicon; no es desplegable en Macs con menos memoria en esta build.
- Depende del runtime oMLX 0.8.7 o superior y macOS 15 o superior; no es compatible con llama.cpp ni con GPUs NVIDIA en este formato.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El recuento de parametros (30B totales, 3B activos) proviene de la nomenclatura del modelo y no ha sido verificado.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-AppleSilicon-48GB-MLX
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build GGUF del mismo autor: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF
- Runtime oMLX (GitHub): https://github.com/jundot/omlx
- Descarga oMLX 0.8.7 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos26-27.dmg
- Descarga oMLX 0.8.7 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.7/oMLX-0.8.7-macos15-sequoia.dmg
- Receta de cuantizacion Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Perfil del autor en Hugging Face: https://huggingface.co/omko-ai
- Sitio del autor: https://omko.ai
