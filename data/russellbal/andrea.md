# russellbal/ANDREA

## Resumen

ANDREA (Autonomous Neural Data Recipe for Education and Agency) es una familia de modelos de lenguaje de pequeno tamano desarrollada por russellbal dentro de un proyecto de permacomputacion de codigo, datos y pesos abiertos. El repositorio `russellbal/ANDREA` actua como nucleo de entrenamiento de la familia: contiene checkpoints binarios en CUDA (`.bin`) con el estado completo del optimizador Adam (momentos `m` y `v`), JSON portable para un motor propio en Python puro, estado del bandit y el historial de perdida. No es un repositorio de despliegue: `transformers` no puede cargar estos ficheros.

La familia documentada incluye ANDREA-12M (12,8M de parametros, 384d/12h/6L, contexto de 1024 tokens), ANDREA-120M (98,7M, 768d/12h/12L, 1024 tokens) y ANDREA-460M (467,3M, 1280d/20Q:4KV/20L, contexto de 8K a 64K), este ultimo en un repositorio separado y marcado como buque insignia activo con estado de entrenamiento de 38B tokens. El interes tecnico esta en su metodo de entrenamiento: un curriculum controlado por un bandit multi-brazo UCB1 que ajusta dinamicamente los pesos de cada fuente de datos segun la trayectoria de perdida por fuente, todo entrenado en una unica RTX 4090.

El modelo esta orientado a generacion de texto en ingles, con licencia AGPL-3.0. Su relevancia radica en la reproducibilidad completa del pipeline (checkpoints reanudables, tokenizador morfologico propio Harris de 2048 segmentos y 2305 tokens de vocabulario, motor CUDA en FP32) y en ser un caso de estudio de entrenamiento de bajo coste con datos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (ANDREA-12M: 384d/12h/6L; ANDREA-120M: 768d/12h/12L; ANDREA-460M: 1280d/20Q:4KV/20L) |
| Parametros totales | 12,8M (ANDREA-12M); 98,7M (ANDREA-120M); 467,3M (ANDREA-460M) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (12M y 120M); 8K->64K (460M) |
| Tipos de cuantizacion | no disponible (entrenamiento en FP32; checkpoints en float32) |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.bin` binario little-endian (CUDA, con estado Adam m y v), JSON portable para motor Python propio; safetensors en repositorios de despliegue por modelo |

## Arquitectura y entrenamiento

ANDREA-12M es un transformer decoder de 6 capas, dimension de embedding 384, 12 cabezas de atencion y contexto de 1024 tokens. Usa un tokenizador morfologico Harris con 2048 segmentos y un vocabulario de 2305 tokens. El entrenamiento se ejecuto durante aproximadamente 72 horas en una unica RTX 4090 (24 GB de VRAM, 1,4 GB usados) con un motor CUDA propio en FP32 (`microgpt_cuda.cu`), completando 43.587 pasos con una perdida final SMMA de 2.0 y una mejor perdida de un solo paso de 0.21. El schedule de learning rate es coseno con reinicio caliente en el paso 25K (pico de 0.0004). Los checkpoints se guardan cada 100 pasos y son seguros ante SIGTERM.

El entrenamiento de los datos esta controlado por un bandit multi-brazo UCB1 con control de fases basado en dados: dos brazos de foco, dados 1d3 y suelos por fuente. El bandit ajusta dinamicamente los pesos de cada fuente segun la trayectoria de perdida por fuente, con atribucion de recompensa por fuente, penalizacion por epoca y seguimiento de cobertura. El dataset mezcla NousResearch/Hermes-3-Dataset (590K conversaciones), un diccionario de 88K definiciones destiladas de Hermes 3 8B, literatura de dominio publico de Project Gutenberg y datos adicionales de chat, smoltalk, oasst, dolly, IRC y documentacion de repositorios. La especificacion completa del curriculum esta en un white paper mencionado por el autor.

## Capacidades

- Generacion de texto en ingles con estructura de turnos de Q&A correcta (`> question / < answer`).
- Respuestas de estilo definicion y salidas multi-frase con gramatica plausible.
- Seguimiento de instrucciones basicas ("explain", "define", "describe").
- Plantilla de chat via `apply_chat_template` en los repositorios de despliegue.
- Aprendizaje de patrones, no de hechos: segun el autor, ANDREA-12M no produce contenido factualmente preciso; la coherencia factual requiere escalar a ANDREA-120M.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentacion educativa en entrenamiento de LLM: el repositorio permite reanudar el entrenamiento a mitad de ejecucion gracias a los checkpoints con estado Adam (`m` y `v`), util para investigar schedules, curricula y bandits en hardware de consumo.
- Investigacion sobre curricula adaptativos: el estado del bandit UCB1 y el historial de perdida permiten reproducir y analizar como cambian los pesos de las fuentes de datos durante el entrenamiento.
- Prototipado de motores de inferencia ligeros: el JSON portable y el motor Python propio (`microgpt`) sirven para validar implementaciones de atencion y generacion sin depender de `transformers`.
- Generacion de texto de bajo coste en entornos restringidos: con 12,8M de parametros y checkpoints de ~147 MB, el modelo cabe en cualquier GPU consumer y en CPU para pruebas de estructura de conversacion.
- Estudio de tokenizacion morfologica: el tokenizador Harris (2048 segmentos, 2305 tokens de vocabulario) es un caso practico para evaluar el impacto de vocabularios reducidos en modelos pequenos.
- Base para fine-tuning en dominios acotados: al conservar el estado del optimizador, los checkpoints permiten continuar el ajuste con datos propios sin reiniciar el entrenamiento.
- Evaluacion comparativa de escalado: la familia 12M/120M/460M permite estudiar la transicion de coherencia de patron a coherencia factual con el mismo recipe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de entrenamiento: 43.587 pasos, perdida final SMMA de 2.0, mejor perdida de un solo paso de 0.21 y ~72 horas de entrenamiento en una RTX 4090.

## Requisitos de hardware

- ANDREA-12M: ~49 MB de pesos en float32; cabe holgadamente en cualquier GPU consumer y en CPU. Durante el entrenamiento uso 1,4 GB de VRAM en una RTX 4090.
- ANDREA-120M: safetensors de 376,5 MB; inferencia en FP32 en torno a 1,5 GB de VRAM (estimacion a partir del tamano de pesos), apta para RTX 3060/4060 o superiores.
- ANDREA-460M: 467,3M de parametros; en FP32 requiere aproximadamente 1,9 GB solo de pesos, por lo que cabe en GPUs consumer de 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090).
- GPU recomendadas: RTX 4090 para entrenamiento (hardware original del proyecto); cualquier GPU con 4 GB o mas para inferencia de los modelos 12M y 120M.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` sobre los repositorios de despliegue (ANDREA-12M, ANDREA-120M, ANDREA-460M); motor Python propio `microgpt` con los JSON portables; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANDREA-12M | 12,8M | 1024 | AGPL-3.0 | HF (russellbal/ANDREA-12M) | Tokenizador Harris propio; solo ingles |
| ANDREA-120M | 98,7M | 1024 | AGPL-3.0 | HF (russellbal/ANDREA-120M) | Primer modelo de la familia con coherencia factual segun el autor |
| ANDREA-460M | 467,3M | 8K->64K | AGPL-3.0 | HF (russellbal/ANDREA-460M) | Buque insignia activo; 38B tokens de entrenamiento |
| SmolLM2-135M | 135M | 2048 | Apache-2.0 | HF | Alternativa de tamano similar con soporte multilingue y amplio ecosistema |
| Qwen2.5-0.5B | 494M | 32K | Apache-2.0 | HF | Alternativa comparable a ANDREA-460M con contexto mayor y soporte multilingue |

No se dispone de datos de benchmarks para ANDREA que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El repositorio principal contiene checkpoints de entrenamiento (`.bin` con estado Adam) y JSON para un motor propio; `transformers` no puede cargarlos. Para inferencia hay que usar los repositorios de despliegue con safetensors.
- ANDREA-12M aprende patrones, no hechos: produce estructura de Q&A y gramatica plausible, pero no contenido factualmente preciso segun el propio autor.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 1024 tokens en los modelos 12M y 120M, lo que restringe conversaciones multi-turno largas y documentos extensos.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar a integraciones en productos propietarios; revisar compatibilidad antes de uso comercial.
- Riesgo de alucinacion alto en modelos de este tamano, especialmente en 12M.
- No se documentan tecnicas de alineacion como RLHF o DPO; el modelo se entrena con datos conversacionales abiertos y curriculum por bandit.
- No hay benchmarks publicados que permitan validar el rendimiento en tareas estandar.
- El ecosistema de despliegue es minimo (sin soporte documentado de vLLM, llama.cpp, Ollama o TGI), lo que limita su uso en produccion.
- El proyecto se describe como permacomputer experimental; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Repositorio principal (entrenamiento): https://huggingface.co/russellbal/ANDREA
- ANDREA-12M (despliegue): https://huggingface.co/russellbal/ANDREA-12M
- ANDREA-120M (despliegue): https://huggingface.co/russellbal/ANDREA-120M
- ANDREA-460M (despliegue): https://huggingface.co/russellbal/ANDREA-460M
- NousResearch/Hermes-3-Dataset (fuente de datos): https://huggingface.co/datasets/NousResearch/Hermes-3-Dataset
- Project Gutenberg (fuente de datos): https://www.gutenberg.org
