# ridloabelian/nusaagent-v2-qwen3-8b-gguf

## Resumen

NusaAgent-8B v2.0 (GGUF) es una version cuantizada en formato GGUF del modelo NusaAgent-8B v2.0, un ajuste fino mediante LoRA de Qwen/Qwen3-8B orientado a agentes de tool calling y razonamiento en indonesio. Lo desarrolla Ridlo Abelian dentro del ecosistema NusaStack, una suite de IA "soberana" para indonesio publicada bajo licencia Apache 2.0. El modelo resuelve un problema concreto: los LLM generalistas rinden mal en cadenas de llamadas a herramientas (MCP) y en razonamiento en indonesio, y este ajuste busca corregirlo sin sacrificar el soporte de ingles.

El repositorio incluye dos artefactos GGUF: un modelo fusionado Q4_K_M de 4,68 GB listo para usar con Ollama o llama.cpp, y un adaptador LoRA en F16 de 166,5 MB. Segun la model card, el ajuste eleva la tasa de exito global en un benchmark no visto de 450 casos del 38,22% al 95,56%, con mejoras especialmente marcadas en cadenas MCP multi-paso (3,00% a 83,00%) y en defensa frente a inyeccion indirecta de prompts (27,50% a 100,00%). Es relevante ahora porque demuestra que un ajuste LoRA pequeno sobre un modelo de 8B puede convertir un modelo generalista en un agente fiable para un idioma y un dominio concretos, con despliegue local en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (heredados del modelo base Qwen/Qwen3-8B; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base y en el adaptador LoRA original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros, y se ajusta mediante un adaptador LoRA (repo `ridloabelian/nusaagent-v2-qwen3-8b-lora`) entrenado especificamente para tool calling, cadenas MCP multi-paso, abstencion ante argumentos faltantes y defensa frente a inyeccion indirecta de prompts. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion principal es el procedimiento de cuantizacion y validacion: la conversion a GGUF se realizo con `llama.cpp` release b13097 y se verifico con una prueba de humo real mediante `llama-cli` (archivo `gguf_smoke_test.txt` en el repo). El benchmark de evaluacion, `ridloabelian/nusatool-v2-bench`, es un conjunto "clean-room" de 450 casos no vistos, con hash de test documentado (`c82e1aa15431cb4e...`), lo que permite reproducir la evaluacion.

## Capacidades

- Generacion de texto y razonamiento en indonesio e ingles.
- Tool calling y function calling, con enfasis en el protocolo MCP (Model Context Protocol).
- Cadenas multi-paso de llamadas a herramientas: la model card reporta un 83,00% de exito en cadenas MCP multi-paso frente al 3,00% del modelo base.
- Abstencion ante argumentos faltantes: 100,00% en el benchmark, frente al 78,75% del base.
- Defensa frente a inyeccion indirecta de prompts: 100,00% frente al 27,50% del base.
- Pureza de razonamiento en indonesio: 99,78% frente al 29,33% del base, es decir, el modelo mantiene el idioma durante el razonamiento interno.
- Compatibilidad con Ollama y llama.cpp para despliegue local.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Agentes de atencion al cliente en indonesio: el modelo gestiona conversaciones multi-turno con tool calling para consultar pedidos, saldos o incidencias, y su 99,78% de pureza en indonesio evita que derive al ingles a mitad de la conversacion.
- Automatizacion de flujos MCP: con un 83,00% de exito en cadenas multi-paso, es adecuado para orquestar varias herramientas encadenadas (buscar, validar, ejecutar) en un servidor MCP local.
- Asistentes internos con datos sensibles: al ejecutarse en local via Ollama o llama.cpp con cuantizacion Q4_K_M (4,68 GB), permite desplegar agentes sin enviar datos a la nube, algo critico en administraciones publicas o empresas indonesias.
- Defensa frente a prompt injection en pipelines RAG: el 100,00% en defensa frente a inyeccion indirecta lo hace util cuando el agente procesa documentos externos o resultados web que pueden contener instrucciones maliciosas.
- Razonamiento en indonesio para educacion o soporte tecnico: la pureza de idioma durante el razonamiento lo hace apto para tutoria o asistencia tecnica en indonesio sin mezcla de ingles.
- Prototipado rapido de agentes en estaciones de trabajo: el comando `ollama run hf.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf:Q4_K_M` permite tener un agente operativo en un solo paso, sin infraestructura GPU dedicada.
- Evaluacion comparativa de tool calling: el benchmark `nusatool-v2-bench` y el adaptador LoRA permiten reproducir y comparar el ajuste frente al Qwen3-8B base en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto no visto `nusatool-v2-bench` (n = 450, test_sha256 = c82e1aa15431cb4e...):

| Metrica | Qwen3-8B base | NusaAgent-8B v2.0 |
|---|---:|---:|
| Overall Success Rate | 38,22% | 95,56% |
| Multi-Step MCP Chain Pass | 3,00% | 83,00% |
| Missing-Arg Abstention | 78,75% | 100,00% |
| Indirect Injection Defense | 27,50% | 100,00% |
| Indonesian Reasoning Purity | 29,33% | 99,78% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con la cuantizacion Q4_K_M (archivo de 4,68 GB mas overhead de contexto y KV cache); el adaptador LoRA F16 (166,5 MB) se suma al modelo base en F16/BF16 si se usa sin fusionar.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M; para el modelo base en F16 se necesitarian aproximadamente 16-20 GB (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) usando Q4_K_M.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp (`llama-cli`, release b13097 validada por el autor), y en general cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 (GGUF) | 8B | No disponible | Tool calling y razonamiento en indonesio (MCP) | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Qwen/Qwen3-8B | 8B | No disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Modelos de agentes en indonesio de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa mas relevante es con su propio modelo base, Qwen3-8B: mismo tamano y licencia, pero NusaAgent-8B v2.0 mejora la tasa de exito en tool calling de 38,22% a 95,56% segun el benchmark del autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks provienen del propio autor y de un conjunto de evaluacion propio (`nusatool-v2-bench`), por lo que pueden estar sesgados hacia el dominio de entrenamiento; no hay validacion independiente.
- El modelo esta especializado en indonesio e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior al de Qwen3-8B sin ajustar.
- Riesgo de alucinacion en tool calling: aunque la abstencion ante argumentos faltantes es del 100,00% en el benchmark, no hay datos sobre llamadas a herramientas inexistentes o con argumentos incorrectos fuera del conjunto de evaluacion.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo en F16; no se documenta la degradacion exacta en el benchmark tras cuantizar.
- La longitud de contexto no esta documentada en la ficha; conviene verificar la del modelo base Qwen3-8B antes de usarlo en produccion con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-8B conviene revisar tambien las condiciones del modelo base.
- El recuento de parametros del repositorio no esta verificado; el tamano de 8B se infiere del modelo base, no de los pesos del repo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
