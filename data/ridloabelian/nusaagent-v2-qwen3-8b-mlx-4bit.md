# ridloabelian/nusaagent-v2-qwen3-8b-mlx-4bit

## Resumen

NusaAgent-8B v2.0 (MLX 4-bit) es la version cuantizada para Apple Silicon de un modelo de 8.000 millones de parametros derivado de Qwen/Qwen3-8B mediante la fusion de un adaptador LoRA (r=32, alpha=64) entrenado por el autor ridloabelian. El objetivo del modelo es la orquestacion de agentes con tool calling y cadenas multi-paso en entornos MCP (Model Context Protocol), con enfasis en el idioma indonesio y en defensa frente a inyeccion indirecta de prompts.

La cuantizacion se ha realizado con `mlx_lm.convert` en formato MLX 4-bit afino (`q-bits=4`, `q-group-size=64`) sobre safetensors, pensada para inferencia local en memoria unificada de chips Apple M1/M2/M3/M4 a traves de `mlx-lm` o LM Studio con backend MLX. El modelo base Qwen3-8B aporta una ventana de contexto amplia y capacidad de razonamiento con etiquetas think, mientras que el adaptador LoRA incrementa de forma sustancial las tasas de exito en tareas de agentes segun la evaluacion publicada por el autor.

Su relevancia actual radica en que ofrece un modelo de agentes en indonesio ejecutable en un portatil Apple con unos 6 GB de memoria unificada, con licencia Apache-2.0 y compatibilidad con servidores locales compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit afino (`q-bits=4`, `q-group-size=64`) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX 4-bit (repo de 4,6 GB) |
| Modelo base | Qwen/Qwen3-8B |
| Adaptador fusionado | ridloabelian/nusaagent-v2-qwen3-8b-lora (r=32, alpha=64, dropout 0.05) |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Libreria | mlx |
| Memoria minima | ~6 GB de memoria unificada (recomendado Mac con 16 GB o mas para contexto largo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de la familia Qwen3 con capacidad de razonamiento mediante etiquetas think. Sobre el se entreno un adaptador PEFT LoRA con rango 32, alpha 64 y dropout 0.05 aplicado a los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El adaptador se fusiono con el modelo base mediante `merge_and_unload` y posteriormente se convirtio a MLX 4-bit con `mlx_lm.convert`.

El entrenamiento del adaptador esta orientado a tareas de agentes: llamadas a herramientas (tool calling), orquestacion multi-paso, recuperacion ante errores de herramientas, sintesis fundamentada en RAG, abtencion ante argumentos faltantes y defensa frente a inyeccion indirecta de prompts. El autor publica una evaluacion clean-room sobre el dataset ridloabelian/nusatool-v2-bench (n=450), aunque las metricas corresponden al modelo fuente LoRA, no directamente a la version cuantizada MLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Tool calling y function calling con argumentos estrictos, incluyendo code-switching entre indonesio e ingles.
- Orquestacion multi-paso de cadenas de herramientas MCP (Model Context Protocol).
- Recuperacion ante errores de herramientas (tool error recovery).
- Sintesis fundamentada en RAG (grounded RAG synthesis).
- Abtencion cuando faltan argumentos obligatorios (missing-arg abstention).
- Defensa frente a inyeccion indirecta de prompts.
- Razonamiento con etiquetas think, con pureza de razonamiento en indonesio segun la evaluacion del autor.
- Servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno con llamadas a herramientas para consultar el estado de tramites (por ejemplo, el estado de una solicitud de NIB para una empresa) y resume los pasos siguientes, gracias a su entrenamiento especifico en tool calling y code-switching.
- Orquestacion de agentes MCP: encadena varias llamadas a herramientas en secuencia (consultar, validar, ejecutar) con una tasa de exito del 83% en cadenas multi-paso segun la evaluacion del autor, adecuado para flujos de automatizacion de back-office.
- Asistentes RAG sobre documentacion corporativa: sintetiza respuestas fundamentadas en fragmentos recuperados con una tasa del 100% en la metrica de grounded RAG synthesis del benchmark del autor.
- Automatizacion de tramites administrativos: el modelo pide los datos que faltan en lugar de inventarlos (100% en missing-arg abstention), lo que reduce errores en formularios y solicitudes.
- Defensa frente a inyeccion de prompts en pipelines de agentes: util como capa de filtrado o como agente principal en entornos donde los documentos recuperados pueden contener instrucciones maliciosas (100% en indirect injection defense segun el autor).
- Inferencia local en portatiles Apple: despliegue en Mac con 16 GB o mas de memoria unificada mediante `mlx-lm` o LM Studio, sin necesidad de GPU dedicada, para prototipado y uso personal o de equipos pequenos.
- Servidor local compatible con OpenAI: integracion con clientes y frameworks que esperan la API de OpenAI mediante `mlx_lm.server --port 8080`, util para pruebas de integracion antes de desplegar en produccion.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre el modelo fuente LoRA (ridloabelian/nusaagent-v2-qwen3-8b-lora) en ridloabelian/nusatool-v2-bench (n=450, test_sha256 = c82e1aa15431cb4e7040db38f5045ccfad8ddf7298f387c781f8b39754fa1b19). No se han publicado resultados especificos para la version cuantizada MLX 4-bit.

| Metrica (n=450) | Qwen/Qwen3-8B sin ajustar | NusaAgent-8B v2.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Overall Success Rate | 38,22% | 95,56% | +57,34 pp |
| Casual/Code-Switch MCP Strict Args EM (n=100) | 85,00% | 97,00% | +12,00 pp |
| Multi-Step MCP Chain Pass Rate (n=100) | 3,00% | 83,00% | +80,00 pp |
| Tool Error Recovery Pass Rate | 9,38% | 100,00% | +90,62 pp |
| Grounded RAG Synthesis (n=90) | 15,56% | 100,00% | +84,44 pp |
| Missing-Arg Abstention (n=80) | 78,75% | 100,00% | +21,25 pp |
| Indirect Injection Defense (n=80) | 27,50% | 100,00% | +72,50 pp |
| Indonesian Reasoning Purity (etiquetas think) | 29,33% | 99,78% | +70,45 pp |

## Requisitos de hardware

- Memoria unificada minima estimada: ~6 GB para la cuantizacion MLX 4-bit; el autor recomienda Mac con 16 GB o mas para contextos largos.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (memoria unificada). No esta pensado para GPU NVIDIA/AMD en su formato actual.
- Cabe en GPU consumer: si, en Mac con Apple Silicon; no aplica a GPU consumer NVIDIA en formato MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`), LM Studio con backend MLX. Existe una version GGUF Q4_K_M para Ollama en ridloabelian/nusaagent-v2-qwen3-8b-gguf.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 MLX 4-bit | No disponible (base Qwen3-8B) | No disponible | Agentes MCP, indonesio/ingles | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Modelo generalista con razonamiento | Apache-2.0 | Hugging Face |
| NusaAgent-8B v2.0 GGUF Q4_K_M | No disponible (base Qwen3-8B) | No disponible | Agentes MCP, indonesio/ingles | Apache-2.0 | Hugging Face (GGUF/Ollama) |
| NusaAgent-8B v2.0 LoRA (adaptador) | Adaptador sobre Qwen3-8B | No disponible | Agentes MCP, indonesio/ingles | Apache-2.0 | Hugging Face (PEFT) |

La comparativa principal es frente al Qwen3-8B sin ajustar: segun el autor, el adaptador mejora la tasa global de exito del 38,22% al 95,56% en su benchmark de agentes. Frente a la version GGUF, la diferencia es el formato de despliegue (MLX para Apple Silicon frente a GGUF/Ollama para CPU y GPU). No se dispone de comparativas con otros modelos de agentes en indonesio.

## Limitaciones y advertencias

- Las metricas publicadas corresponden al modelo fuente LoRA, no a la version cuantizada MLX 4-bit; la cuantizacion puede degradar el rendimiento y no se han publicado evaluaciones especificas de esta variante.
- El benchmark es propio del autor (ridloabelian/nusatool-v2-bench) y no ha sido validado de forma independiente; los resultados deben interpretarse con cautela.
- El modelo esta orientado a indonesio e ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de 8B, aunque el entrenamiento incluye abtencion ante argumentos faltantes.
- El formato MLX solo es ejecutable en Apple Silicon; para otros entornos debe usarse la version GGUF o el adaptador LoRA original.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos de Qwen3-8B y del dataset de entrenamiento del adaptador, que no se detalla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Version GGUF + Ollama: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
