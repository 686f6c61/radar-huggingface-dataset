# yudisakbar/qwen2.5-1.5b-slang-baku-GGUF

## Resumen

El modelo `yudisakbar/qwen2.5-1.5b-slang-baku-GGUF` es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B, distribuido en formato GGUF por el usuario yudisakbar en Hugging Face. Por el nombre se deduce que se trata de una especializacion orientada al habla coloquial o "slang" de Yakarta (Baku, en referencia a la variante informal del indonesio hablado en la capital), aunque la model card no aporta documentacion explicita sobre el dataset de entrenamiento ni sobre el proceso de ajuste.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para inferencia en hardware de consumo. La distribucion en GGUF sugiere que esta pensado para su uso con llama.cpp y herramientas compatibles como Ollama o LM Studio, y el tag `endpoints_compatible` indica que puede desplegarse en la infraestructura de Inference Endpoints de Hugging Face.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho linguistico (indonesio coloquial de Yakarta) con muy poca traccion (194 descargas, 0 likes) y sin documentacion tecnica publicada. Resulta util como ejemplo de fine-tune comunitario de bajo coste sobre una base solida como Qwen2.5, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B; no confirmado en la model card) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponibles (por el nombre, orientado a indonesio coloquial de Yakarta) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. Por herencia del modelo base Qwen2.5-1.5B, cabe esperar un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tipo rotary (RoPE). No obstante, esta informacion no esta confirmada en la documentacion del repositorio y debe tratarse como inferencia a partir del nombre del modelo.

Tampoco se dispone de datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF/DPO o de tecnicas de ajuste supervisado (SFT/LoRA). El nombre sugiere un fine-tune sobre un corpus de habla coloquial de Yakarta, pero no hay evidencia publicada que lo respalde. El tag `conversational` indica que el modelo esta orientado a dialogos, presumiblemente con una plantilla de chat heredada de Qwen2.5.

## Capacidades

- Generacion de texto conversacional en indonesio coloquial de Yakarta (presunto, segun el nombre del modelo).
- Dialogo multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia de Hugging Face (tag `endpoints_compatible`).
- Capacidades heredadas de Qwen2.5-1.5B: generacion de texto, razonamiento basico, codigo y matematicas elementales (no verificadas tras el fine-tune).
- Soporte de tool calling y function calling: no confirmado en este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no documentadas; el fine-tune puede haber degradado el rendimiento en otros idiomas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado de chatbots en indonesio coloquial: el modelo puede emplearse para generar respuestas en registro informal de Yakarta en entornos de prueba, gracias a su tamano reducido que permite iteracion rapida en local.
- Investigacion linguistica sobre variantes del indonesio: util para estudiar como un LLM pequeno reproduce lexico y estructuras del habla coloquial de la capital, siempre con validacion humana.
- Generacion de datos sinteticos de dialogo informal: puede emplearse para aumentar corpus de conversacion en registro coloquial, con revision posterior por hablantes nativos.
- Despliegue en hardware de consumo: al estar en GGUF y tener 1,5B parametros, cabe en GPUs consumer y en CPU, lo que facilita demos y entornos educativos.
- Pruebas de integracion con llama.cpp/Ollama: sirve como banco de pruebas para pipelines de inferencia local con modelos GGUF de bajo coste.
- Fine-tune adicional sobre dominio especifico: al ser un modelo pequeno y presumiblemente abierto, puede servir de base para nuevos ajustes en tareas de nicho, aunque la licencia no esta clara y conviene verificarla antes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en cuantizacion Q4_K_M para 1,5B parametros; en torno a 2-3 GB en Q8_0; y alrededor de 3-4 GB en FP16 (estimaciones orientativas, no confirmadas para este modelo concreto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y endpoints compatibles de Hugging Face (tag `endpoints_compatible`). vLLM y TGI requeririan conversion a safetensors y no estan confirmados.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera alta velocidad en GPU consumer (decenas de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yudisakbar/qwen2.5-1.5b-slang-baku-GGUF | 1,5B | no disponible | no disponible | Hugging Face (GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face, Ollama, vLLM |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (segun model card oficial) | Llama 3.2 Community License | Hugging Face, Ollama |

El fine-tune de yudisakbar difiere de sus alternativas en el enfoque linguistico (indonesio coloquial) y en el formato de distribucion (GGUF), pero carece de la documentacion, licencia clara y benchmarks que si acompanan a los modelos oficiales. Para uso general en indonesio o multilingue, Qwen2.5-1.5B-Instruct o Llama 3.2 1B son opciones mas seguras y auditables.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre dataset, proceso de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Licencia no especificada: no puede confirmarse si el uso comercial esta permitido; debe contactarse con el autor o asumirse riesgo legal.
- Riesgo elevado de alucinacion: al ser un fine-tune de 1,5B sin evaluacion publicada, la fiabilidad factua es baja.
- Posible degradacion de capacidades generales: el ajuste a un registro coloquial concreto puede haber reducido el rendimiento en tareas de codigo, matematicas o razonamiento.
- Sesgos desconocidos: al no documentarse el corpus, no pueden evaluarse sesgos de genero, etnia o religion presentes en el habla coloquial de Yakarta.
- Cobertura idiomatica limitada: probablemente optimizado para indonesio informal; el rendimiento en castellano, ingles u otros idiomas no esta garantizado.
- Contexto no documentado: se desconoce si conserva los 32.768 tokens de Qwen2.5 o si el fine-tune los ha reducido.
- Baja traccion y mantenimiento: 194 descargas y 0 likes sugieren poca validacion por la comunidad; no hay garantia de actualizaciones o soporte.
- Fecha de creacion futura (2026-12-02): dato anomalo que sugiere metadatos inconsistentes en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/yudisakbar/qwen2.5-1.5b-slang-baku-GGUF
- Modelo base Qwen2.5-1.5B (referencia): https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo base Qwen2.5-1.5B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio llama.cpp (para inferencia GGUF): https://github.com/ggerganov/llama.cpp
