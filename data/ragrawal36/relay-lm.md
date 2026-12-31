# ragrawal36/relay-lm

## Resumen

ReLay-LM es un checkpoint de inferencia conjunto para el sistema Retrieval Layers, desarrollado por el usuario ragrawal36 y publicado el 28 de diciembre de 2026. Se trata de un modelo de recuperacion-aumentada integrada (retrieval-augmented generation) que combina un lector derivado de Qwen/Qwen3-4B con un codificador de documentos derivado de Qwen/Qwen3-Embedding-0.6B, ambos con adaptadores de RL fusionados. El modelo incorpora una capa de recuperacion en el indice de capa 34 del lector, lo que le permite consultar documentos de forma integrada durante la generacion.

El entrenamiento comprende 100.000 pasos de SFT seguidos de 300 pasos de RL, usando datasets propios de ScienceQA, QA diverso, QA miscelaneo y multihop sintetico. Es relevante porque propone una alternativa a los pipelines RAG clasicos: en lugar de separar el recuperador del generador, integra la recuperacion dentro de la propia red, reduciendo la latencia y permitiendo un razonamiento multi-paso sobre documentos.

El checkpoint se distribuye en formato safetensors con un tamano de repositorio de 9,3 GB y requiere el plugin de vLLM del proyecto Retrieval Layers para funcionar. No se han publicado resultados de benchmarks ni detalles sobre licencia o idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de recuperacion integrada (índice de capa 34 en el lector) |
| Parametros totales | Básado en Qwen3-4B (lector) + Qwen3-Embedding-0.6B (codificador); total exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (model/ con lector y tokenizer; encoder.safetensors y meta.json en la raíz) |
| Base del modelo | Qwen/Qwen3-4B y Qwen/Qwen3-Embedding-0.6B |
| Entrenamiento | 100.000 pasos SFT + 300 pasos RL |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

ReLay-LM integra dos componentes entrenados conjuntamente: un lector basado en Qwen3-4B, que incorpora una capa de recuperacion en el índice de capa 34, y un codificador de documentos basado en Qwen3-Embedding-0.6B. Ambos componentes incluyen adaptadores de RL fusionados en el checkpoint final. La recuperacion ocurre dentro del propio lector en una capa intermedia, lo que permite que el modelo consulte los documentos codificados sin necesidad de un pipeline externo de recuperacion.

El entrenamiento se realizo en dos fases: 100.000 pasos de SFT sobre cuatro datasets propios (ScienceQA, QA diverso, QA miscelaneo y multihop sintetico) y posteriormente 300 pasos de RL. El autor indica que para entrenamiento RL se debe usar el checkpoint SFT nativo (ragrawal36/relay-lm-sft). No se han publicado detalles sobre la composicion exacta de los datasets, el numero de tokens de entrenamiento ni la metodologia de RL empleada.

## Capacidades

- Generacion de texto con recuperacion integrada de documentos.
- Razonamiento multi-paso sobre documentos (el dataset de entrenamiento incluye multihop sintetico).
- Respuesta a preguntas sobre dominios especificos (ciencia, QA diverso).
- Conversacion continua mediante `relay_harness`.
- Inferencia con documentos externos en formato JSONL.
- Soporte de tensor parallel para inferencia en dos GPUs (`--tp 2`).
- No se ha informado de soporte de tool calling, function calling, agentes, vision, audio ni thinking mode.

## Casos de uso

- **QA sobre bases documentales internas**: el modelo permite cargar un fichero JSONL de documentos y responder preguntas ("Where is the River Archive located?" en el ejemplo oficial), usando la capa de recuperacion integrada para localizar la informacion relevante sin un pipeline RAG separado.
- **Razonamiento multihop sobre documentacion tecnica**: gracias al entrenamiento con multihop sintetico, el modelo puede encadenar consultas sobre multiples documentos para resolver preguntas que requieren sintetizar informacion de varias fuentes.
- **Asistente conversacional con contexto documental**: `relay_harness` permite mantener una conversacion continua donde el modelo consulta documentos a lo largo de la sesion.
- **Investigacion academica en recuperacion integrada**: el checkpoint sirve como punto de partida para reproducir o extender el trabajo de Retrieval Layers, dado que el codigo y los datasets estan publicos.
- **Evaluacion de arquitecturas RAG**: al integrar recuperador y generador en un solo modelo, facilita comparar frente a pipelines RAG clasicos en terminos de latencia y precision.
- **Despliegue con vLLM**: al proporcionar un plugin de vLLM, el modelo puede servirse en entornos de produccion compatibles con vLLM usando una o dos GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Como referencia, el repo pesa 9,3 GB y combina un modelo de 4B y otro de 0,6B; en FP16 serian aproximadamente 9-10 GB de pesos, mas KV cache y overhead de documentos.
- **GPUs recomendadas**: el autor indica que por defecto se usa una GPU CUDA; con `--tp 2` se usan dos GPUs. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- **Consumer GPU**: no confirmado. Por tamano de pesos, una GPU consumer de 16-24 GB podria albergar los pesos, pero no hay datos oficiales de VRAM ni de cuantizacion disponible.
- **Opciones de despliegue**: plugin de vLLM del proyecto Retrieval Layers; comandos `uv run python -m inference` y `uv run python -m relay_harness`. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.
- **Requisitos adicionales**: `encoder.safetensors` y `meta.json` en la raiz del repo, y el plugin de vLLM del proyecto.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni resultados de rendimiento que permitan una comparacion rigurosa. El modelo base Qwen/Qwen3-4B podria servir como referencia arquitectonica, pero no se dispone de sus resultados de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia**: no se ha especificado la licencia del checkpoint, lo que impide confirmar si se permite uso comercial. Es necesario consultar el repositorio o contactar al autor antes de usarlo en produccion.
- **Idiomas**: no se han declarado los idiomas soportados; no consta que funcione correctamente fuera de los dominios de entrenamiento (ciencia, QA diverso).
- **Riesgo de alucinacion**: no se han publicado评测 de fidelidad factual ni tasas de alucinacion con documentos externos.
- **Dependencias especificas**: requiere el plugin de vLLM del proyecto Retrieval Layers y ficheros auxiliares (`encoder.safetensors`, `meta.json`); no es un checkpoint portable a otros servidores sin adaptacion.
- **Ausencia de benchmarks**: no hay datos publicos de MMLU, HumanEval, GSM8K ni evaluaciones de recuperacion, lo que dificulta validar su rendimiento antes de adoptarlo.
- **Contexto**: la longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones con documentos extensos.
- **Sesgos**: no se ha informado de analisis de sesgos del checkpoint.
- **Reproduccion del RL**: el checkpoint nativo de SFT para RL esta en otro repo (`ragrawal36/relay-lm-sft`); mezclar checkpoints puede provocar errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragrawal36/relay-lm
- Repositorio Retrieval Layers: https://github.com/rohunagrawal/retrieval-layers
- Coleccion Retrieval Layers: https://huggingface.co/collections/ragrawal36/retrieval-layers-6b31f5552edbba71149e3e41
- Checkpoint SFT nativo: https://huggingface.co/ragrawal36/relay-lm-sft
- Dataset ScienceQA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-scienceqa
- Dataset diverse QA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-diverseqa
- Dataset misc QA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-misc-qa
- Dataset synthetic multihop: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-synthetic-multihop
- Dataset RL: https://huggingface.co/datasets/ragrawal36/relay-lm-rl
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
