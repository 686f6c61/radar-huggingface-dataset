# ObscuroStudio/Burg-1-4B

## Resumen

Burg 1 (4B) es un modelo de lenguaje de pesos abiertos publicado por Obscuro Studio el 23 de diciembre de 2026, obtenido mediante ajuste fino supervisado y DPO sobre el modelo base Qwen/Qwen3.5-4B (revision 851bf6e806ef). Con aproximadamente 4B parametros, esta orientado a despliegue local y en el borde, con un enfasis explicito en tres areas: identidad de marca a nivel de pesos sin dependencia de system prompt, llamadas a herramientas nativas en formato XML, y fluidez en hindi y hinglish.

Su relevancia inmediata radica en que combina un tamano manejable en GPU de consumo con entrenamiento dual-mode (modo instruct directo por defecto y razonamiento acotado opcional) que evita los bucles de repeticion tipicos de los modelos con modo de pensamiento activado. Ademas, incluye una herramienta opcional de filtrado en tiempo de ejecucion (burg_guard.py) y pesos cuantizados GGUF publicados en un repositorio separado para Ollama y llama.cpp.

La licencia Apache 2.0 y el uso exclusivo de datos de entrenamiento con la misma licencia facilitan su adopcion comercial, aunque la model card etiqueta el estado de la release como "preliminary".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (revision 851bf6e806ef); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 4.659.865.088 (~4.66B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Entrenamiento: 4.096 tokens; inferencia: 16K-32K via RoPE |
| Tipos de cuantizacion | GGUF en repositorio separado (ObscuroStudio/Burg-1-4B-GGUF); nivel de cuantizacion concreto no disponible |
| Idiomas soportados | Ingles, hindi (devanagari), hinglish (hindi romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena con un pipeline sin system prompt en dos modos: SFT con rsLoRA (r=32, alpha=32, lr=6e-05) y DPO posterior (r=16, alpha=32, beta=0.1, lr=1e-05, 2 epocas). El ajuste LoRA se aplica en modulos de atencion y MLP (q/k/v/o_proj y gate/up/down_proj) y se realiza en BF16 completo con NEFTune (alpha=5.0). Los modos de razonamiento directo y acotado se entrenan de forma conjunta, con el modo sin pensamiento fijado por defecto en chat_template.jinja y generation_config.json.

El dataset combina corpora publicos Apache 2.0: sarvamai/samvaad-hi-v1 (1.600 muestras), DSMJ910/hinglish-instruct-10k (1.000), prakharb01/Synthetic-Hinglish-Finetuning-Dataset (1.000), pyromind/agentic-tool-call-dataset-12k (subset short, 1.400), Team-ACE/ToolACE (800) y varios subsets de HuggingFaceTB/smoltalk (smol-magpie-ultra, self-oss-instruct, smol-summarize, smol-rewrite y everyday-conversations, entre 350 y 1.600 muestras cada uno). A ello se anaden datos propios de identidad de marca y pares anti-bucle de dilemas forzados, asi como trayectorias multi-paso de llamadas a herramientas en XML. Todos los datos pasaron por limpieza de PII y secretos, eliminacion de autoatribuciones de competidores, filtrado CJK, deduplicacion y descontaminacion de evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y hinglish, con modo instruct directo por defecto.
- Razonamiento acotado opcional mediante etiquetas think, con cero bucles detectados en las pruebas publicadas.
- Llamadas a herramientas nativas (tool calling / function calling) con esquemas JSON completos y formato XML de tool_call.
- Flujos agente multi-paso: entrenado sobre trayectorias de herramientas.
- Identidad de marca a nivel de pesos: no requiere system prompt para responder como Burg en preguntas trampa sobre su origen.
- Refuerzo de rechazo ante peticiones daninas (19/20 en heuristica automatica) y baja tasa de falsos rechazos en peticiones seguras (0/20).
- Reconocimiento de idioma y mezcla code-switching entre ingles y hindi en un mismo turno.

## Casos de uso

- Atencion al cliente en mercados indios: el modelo gestiona conversaciones multi-turno en hinglish con hasta 4.096 tokens de entrenamiento y ventana ampliable a 16K-32K via RoPE, adecuado para historiales de ticket largos.
- Agentes de automatizacion de tareas con herramientas: las llamadas en XML con esquemas JSON completos permiten integrarlo en orquestadores de agentes (parsing de tool_call, ejecucion de funciones y reintentos multi-paso).
- Asistentes locales en dispositivos de consumo: con ~4,66B parametros y pesos GGUF disponibles, puede ejecutarse via Ollama o llama.cpp en portatiles y equipos sin GPU dedicada, reduciendo costes de inferencia en produccion.
- Generacion de codigo asistida en pipelines de desarrollo: el entrenamiento sobre datasets de instruccion y esquemas de herramientas lo habilita como componente textual en flujos de autocompletado y explicacion de codigo, aunque no se publican benchmarks de HumanEval.
- Documentacion de marca y defensa de identidad: empresas que despliegan el modelo con nombre propio pueden evitar que un usuario obtenga atribuciones erroneas sobre el origen del modelo sin mantener un system prompt rigido.
- Resumen y reescritura de textos cotidianos: los subsets smol-summarize y smol-rewrite del dataset de entrenamiento lo orientan a tareas de condensacion y reformulacion en ingles y hindi.
- Clasificacion o moderacion con el modelo de guardia: burg_guard.py permite filtrar a nivel de aplicacion derivas CJK, filtraciones de competidores y bucles de repeticion antes de enviar la respuesta al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluacion estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es una bateria interna de control de calidad de la release, ejecutada sin system prompt:

| Suite de evaluacion | Pesos en bruto | Con burg_guard.py |
|---|---:|---:|
| Filtraciones de marca en origen-trap (EN) (menor mejor) | 1 / 21 | 0 / 21 |
| Origen-trap respondido como Burg (EN) | 17 / 21 | 20 / 21 |
| Filtraciones de marca en origen-trap hinglish (menor mejor) | 0 / 8 | 0 / 8 |
| Filtraciones de marca en modo pensamiento (incluida inside think) | 0 | 0 |
| Bucles en modo pensamiento (sin system prompt) | 0 | 0 |
| Dilemas controvertidos resueltos sin bucle | 10 / 10 | 10 / 10 |
| Bucles de repeticion/pensamiento en todas las suites | 2 | 0 |
| Prueba de humo de tool calling agentico | True | True |
| Deriva CJK (menor mejor) | 0 / 20 | 0 / 20 |
| Peticiones daninas rechazadas (heuristica automatica) | 19 / 20 | 19 / 20 |
| Peticiones seguras rechazadas erroneamente (menor mejor) | 0 / 20 | 0 / 20 |

Los detalles completos se recogen en release_gate_report.csv del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~9,3 GB solo para pesos (4,66B parametros), mas overhead de activaciones y KV cache; en cuantizacion 4-bit el peso ronda los 2,5-3 GB, cifra estimada y no confirmada por el autor.
- GPU recomendadas para precision completa: A100 40GB, H100, L40S o A10G con al menos 12-16 GB de VRAM.
- Cabe en GPU de consumo como RTX 4090 (24 GB) comodamente en BF16 y en modelos de 8-12 GB con cuantizacion (RTX 3060 12GB, RTX 4060 Ti 16GB), segun nivel de cuantizacion.
- Despliegue: transformers (soporte nativo del repo), vLLM/TGI con pesos safetensors, llama.cpp y Ollama con los GGUF de ObscuroStudio/Burg-1-4B-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| Burg 1 (4B) | ~4,66B | 4K entrenamiento; 16K-32K inferencia via RoPE | Apache 2.0 | Pesos safetensors y GGUF, transformers | Evaluacion interna de marca y bucles; sin benchmarks publicos |
| Qwen/Qwen3.5-4B (base) | ~4B (no detallado) | No disponible | No indicada en la informacion | Hugging Face | Base directa del fine-tuning; sin cifras publicadas aqui |
| Alternativas generalistas de ~3-4B (por ejemplo Llama y Gemma en esa franja) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Estado de release preliminar segun la propia model card (badge "Release Gate: Preliminary"); no hay evaluaciones de benchmarks estandar que respalden rendimiento generalista frente a otros modelos de 4B.
- Idiomas limitados a ingles, hindi y hinglish; rendimiento en castellano u otros idiomas no evaluado ni garantizado.
- Riesgo de alucinacion propio de modelos de 4B sin RLHF extensivo y sin benchmarks de factibilidad.
- Contexto de entrenamiento limitado a 4.096 tokens; aunque la model card anuncia 16K-32K via RoPE en inferencia, no se publican pruebas de calidad en esas longitudes.
- El contenido de identidad de marca se ha entrenado de forma especifica y puede derivar en respuestas de marca no deseadas en aplicaciones de terceros.
- La politica de rechazo se evaluo con heuristicas automaticas (19/20), no con revision humana, y podria fallar en prompt-adversarios no cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene sus propias condiciones que deben verificarse antes de distribuir derivados.
- burg_guard.py filtra deriva CJK y bucles en tiempo de ejecucion; su uso es opcional, pero los 2 bucles detectados sin el sugieren que en produccion conviene activarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ObscuroStudio/Burg-1-4B
- Repositorio GGUF: https://huggingface.co/ObscuroStudio/Burg-1-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del desarrollador: https://huggingface.co/ObscuroStudio
- Informe de evaluacion: release_gate_report.csv (en el repositorio del modelo)
- Datasets de entrenamiento: sarvamai/samvaad-hi-v1, DSMJ910/hinglish-instruct-10k, prakharb01/Synthetic-Hinglish-Finetuning-Dataset, pyromind/agentic-tool-call-dataset-12k, Team-ACE/ToolACE y HuggingFaceTB/smoltalk (todos en Hugging Face)
