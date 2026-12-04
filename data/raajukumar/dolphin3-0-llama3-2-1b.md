# Raajukumar/Dolphin3.0-Llama3.2-1B

## Resumen

Dolphin3.0-Llama3.2-1B es un ajuste fino por instrucciones del modelo base meta-llama/Llama-3.2-1B, publicado por el usuario Raajukumar en Hugging Face como adaptacion de la familia Dolphin 3.0 de Cognitive Computations (Eric Hartford, Ben Gitter, BlouseJury). El modelo se presenta como un asistente generalista de proposito local, entrenado sobre una mezcla de datasets orientados a codigo, matematicas, function calling y conversacion, y pensado para ser "steerable" mediante el system prompt.

Se trata de un transformer decoder-only denso de aproximadamente 1.235 millones de parametros (1,2B), con licencia Llama 3.2 y pesos en formato safetensors. La model card declara exclusivamente el idioma ingles y una plantilla de chat ChatML. El repositorio ocupa unos 2,5 GB, coherente con pesos en precision completa (bf16/fp16) para un modelo de este tamano.

Su relevancia actual reside en su tamano reducido: es un candidato para despliegue en hardware de consumo y entornos con recursos limitados, con capacidades declaradas de codigo, matematicas y llamada a funciones. No obstante, la model card no publica resultados de evaluacion ("Evals: TBD") ni salidas de ejemplo ("Sample Outputs: TBD"), por lo que su rendimiento real no esta verificado de forma publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivado de Llama 3.2 1B) |
| Parametros totales | 1.235.818.496 (1,2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 1B, 128k tokens, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors); cuantizaciones GGUF no publicadas por el autor |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-1B |
| Plantilla de chat | ChatML (`<|im_start|>` / `<|im_end|>`) |
| Tamano del repo | 2,5 GB |
| Descargas / likes | 18 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint meta-llama/Llama-3.2-1B, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm y embeddings rotatorios (RoPE). No se introducen cambios arquitectonicos respecto al modelo base segun la informacion disponible; el trabajo del autor consiste en el ajuste por instrucciones.

El entrenamiento se realizo sobre una mezcla de 13 datasets declarados en la model card: OpenCoder-LLM/opc-sft-stage1 y opc-sft-stage2 (codigo), microsoft/orca-agentinstruct-1M-v1 (instrucciones agenticas), microsoft/orca-math-word-problems-200k, AI-MO/NuminaMath-CoT y NuminaMath-TIR (matematicas con cadena de pensamiento y tool-integrated reasoning), NousResearch/hermes-function-calling-v1 (function calling), allenai/tulu-3-sft-mixture, HuggingFaceTB/smoltalk, cognitivecomputations/samantha-data, cognitivecomputations/dolphin-coder, y m-a-p/CodeFeedback-Filtered-Instruction junto con Code-Feedback. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta de la mezcla ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan hiperparametros, hardware concreto para este ajuste (los patrocinadores citados corresponden a la coleccion Dolphin 3.0 general) ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Generacion y explicacion de codigo, con entrenamiento explicito sobre datasets de codigo (OpenCoder, dolphin-coder, CodeFeedback).
- Razonamiento matematico, incluyendo cadenas de pensamiento (NuminaMath-CoT) y razonamiento con herramientas (NuminaMath-TIR).
- Soporte de function calling / tool calling, derivado del dataset hermes-function-calling-v1.
- Capacidades agenticas y de instrucciones multi-paso, por el dataset orca-agentinstruct-1M-v1.
- Control de comportamiento mediante system prompt ("steerable"): el autor enfatiza que el tono y las reglas se fijan en el system prompt.
- Capacidad multilingue limitada al ingles declarado; no se documentan otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) mas alla de las cadenas de pensamiento incluidas en los datos de matematicas.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y explicar fragmentos de codigo en un equipo de sobremesa, gracias a su tamano de 1,2B y a su entrenamiento sobre datasets de codigo como OpenCoder y CodeFeedback, sin necesidad de GPU de datacenter.
- Prototipado de agentes con tool calling: permite experimentar con flujos de llamada a funciones en local usando la plantilla ChatML y el formato de Hermes, util para validar disenos de agentes antes de escalar a modelos mayores.
- Tutoria de matematicas basica: su entrenamiento sobre NuminaMath-CoT le permite producir explicaciones paso a paso de problemas aritmeticos y algebraicos de nivel escolar, adecuado para herramientas educativas offline.
- Clasificacion y extraccion de informacion en pipelines: con un system prompt que fije el formato de salida, puede etiquetar texto o extraer campos estructurados en lotes, con coste de inferencia muy bajo.
- Chatbot de atencion al cliente para dominios acotados: desplegado con Ollama o llama.cpp en una maquina modesta, puede gestionar conversaciones multi-turno con un system prompt que defina el rol y las reglas del negocio.
- Generacion de pruebas unitarias y documentacion tecnica: integrado en un pipeline de CI, puede redactar tests o docstrings a partir de firmas de funciones, aprovechando su entrenamiento en instrucciones de codigo.
- Base para experimentacion de ajuste fino: por su tamano y licencia Llama 3.2, sirve como punto de partida para LoRA/QLoRA en tareas especificas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Evals: TBD" y no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV, del orden de 3-4 GB en total para contextos moderados.
- En cuantizacion de 8 bits, alrededor de 1,3-1,5 GB de pesos; en 4 bits, alrededor de 0,7-1 GB, aunque el autor no publica versiones GGUF y habria que generarlas.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente toda la gama actual e incluso en iGPU con memoria compartida.
- Opciones de despliegue: la model card menciona Ollama, LM Studio, Hugging Face Transformers, vLLM, SGLang y TGI.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dolphin3.0-Llama3.2-1B (este) | 1,2B | no disponible | llama3.2 | Ajuste comunitario, sin evals publicadas |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k tokens | llama3.2 | Modelo base oficial de Meta, con evals publicadas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k tokens | Apache 2.0 | Alternativa de tamano similar con licencia permisiva |
| SmolLM2-1.7B-Instruct | 1,7B | 8k tokens | Apache 2.0 | Modelo pequeno de Hugging Face con evals publicadas |

La comparacion de rendimiento no es posible con los datos disponibles, ya que este modelo no publica resultados. La principal diferencia frente a las alternativas es la licencia Llama 3.2 (con restricciones de uso comercial) frente a licencias Apache 2.0 en Qwen y SmolLM.

## Limitaciones y advertencias

- No se han publicado evaluaciones; el rendimiento real en codigo, matematicas y function calling no esta verificado y puede diferir del de la coleccion Dolphin 3.0 completa.
- Modelo ajustado solo en ingles; el uso en castellano u otros idiomas producira resultados degradados.
- Riesgo de alucinacion elevado por su tamano reducido (1,2B) y por el entrenamiento sobre mezclas diversas de datasets; no debe usarse como fuente de verdad sin verificacion.
- La model card enfatiza que el modelo no impone directrices eticas propias: el propietario del sistema es responsable del contenido generado, lo que exige moderacion externa en produccion.
- Licencia llama3.2: impone restricciones y obligaciones (incluida la politica de uso aceptable de Meta) que deben revisarse antes de un uso comercial.
- No se publican cuantizaciones GGUF ni versiones optimizadas; el despliegue en llama.cpp u Ollama requerira conversion manual.
- El repositorio tiene muy poca traccion (18 descargas, 0 likes) y una unica version sin actualizaciones, lo que reduce la garantia de mantenimiento.
- El contexto maximo no se documenta en la model card; no debe asumirse la ventana de 128k del modelo base sin verificacion empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raajukumar/Dolphin3.0-Llama3.2-1B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Coleccion Dolphin 3.0: https://huggingface.co/collections/cognitivecomputations/dolphin-30-677ab47f73d7ff66743979a3
- Organizacion Cognitive Computations: https://huggingface.co/cognitivecomputations
- Discord de Cognitive Computations: https://discord.gg/tCMkMDDHwm
- Ensayo sobre modelos sin censura de Eric Hartford: https://erichartford.com/uncensored-models
