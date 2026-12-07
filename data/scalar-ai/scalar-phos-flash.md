# scalar-ai/scalar-phos-flash

## Resumen

Scalar Phos Flash es un ajuste fino mediante QLoRA del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario scalar-ai en Hugging Face. Se distribuye como adaptadores LoRA (formato PEFT) y como pesos cuantizados GGUF Q4_K_M, y su objetivo declarado es mejorar el seguimiento de instrucciones y el razonamiento multidominio del modelo base manteniendo una inferencia muy rapida y un despliegue eficiente en dispositivos de borde y aceleradores de nivel gratuito.

El modelo conserva la arquitectura del Llama 3.2 3B Instruct: un transformer denso autorregresivo de 3.212.749.824 parametros con Grouped-Query Attention (GQA) y RoPE, y una ventana de contexto declarada de 128.000 tokens. El entrenamiento se realizo con QLoRA de 4 bits utilizando Unsloth, segun la model card, aunque no se detalla la composicion del dataset de ajuste fino ni el numero de tokens empleados.

Su relevancia practica es limitada pero concreta: es un experimento de ajuste fino de bajo coste sobre un modelo pequeno, con licencia Llama 3.2 y un rendimiento en MMLU-Pro (26,8 %) que mejora ligeramente al modelo base (24,5 %) pero queda por debajo de Phi-3.5-mini-instruct (27,1 %). No hay publicaciones, paper asociado ni documentacion tecnica adicional mas alla de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso autorregresivo (Llama 3.2), GQA + RoPE |
| Parametros totales | 3.212.749.824 (~3,2 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (segun model card) |
| Tipos de cuantizacion | FP16, BF16, 4-bit (QLoRA), GGUF Q4_K_M |
| Idiomas soportados | Ingles declarado en la model card; el resto no disponible |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | safetensors (adaptadores LoRA/PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base sin modificaciones estructurales: un transformer denso autorregresivo con 3,2 mil millones de parametros, Grouped-Query Attention y embeddings rotatorios (RoPE). El ajuste se realizo con QLoRA de 4 bits mediante Unsloth, lo que implica que los pesos base se congelaron en cuantizacion de 4 bits y se entrenaron adaptadores de bajo rango. El repositorio contiene dos artefactos: los adaptadores LoRA completos (adapter_config.json, adapter_model.safetensors y ficheros de tokenizer) para fusionarlos con el modelo base o continuar el ajuste, y los pesos GGUF Q4_K_M para ejecucion local.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de SFT, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del uso de Unsloth para acelerar el entrenamiento QLoRA. La evaluacion se realizo con EleutherAI lm-evaluation-harness en modo 5-shot usando el backend de vLLM.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento multidominio basico: la model card reporta mejoras en biologia, negocios, informatica, ingenieria, historia, derecho, matematicas, fisica y psicologia sobre el modelo base en MMLU-Pro.
- Generacion de codigo y matematicas a nivel de modelo de 3B, sin datos especificos de HumanEval o GSM8K en la informacion disponible.
- Soporte de tool calling y function calling: no documentado explicitamente en la model card; el modelo base Llama 3.2 Instruct lo soporta, pero no se confirma que el ajuste lo preserve.
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: la model card declara unicamente ingles; el resto de idiomas no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo se puede cargar en Ollama o LM Studio con el GGUF Q4_K_M y ejecutar en un portatil con GPU consumer, lo que permite validar flujos de chat multi-turno sin infraestructura dedicada.
- Clasificacion y extraccion de informacion en textos largos: la ventana declarada de 128.000 tokens permite procesar documentos extensos en una sola pasada, util para resumen de contratos o informes tecnicos en ingles.
- Generacion de codigo en entornos con recursos limitados: al ser un modelo de 3,2 B, cabe en GPUs de 8-12 GB en cuantizacion de 4 bits y puede integrarse en editores o pipelines de CI/CD para autocompletado y generacion de tests, aunque con calidad inferior a modelos de mayor tamano.
- Educacion y tutoria automatizada: el ajuste mejora el rendimiento en categorias academicas de MMLU-Pro (biologia, historia, derecho), lo que lo hace adecuado para generar explicaciones y preguntas de practica en ingles.
- Investigacion sobre ajuste fino eficiente: al publicarse los adaptadores LoRA, sirve como caso de estudio reproducible para comparar QLoRA con Unsloth frente al modelo base en tareas de instruccion.
- Despliegue en dispositivos de borde o aceleradores gratuitos: el formato GGUF Q4_K_M y el tamano reducido permiten ejecutarlo en CPUs modernas o GPUs integradas para tareas de baja latencia y bajo coste, como clasificacion de texto o respuestas cortas.
- Base para ajustes posteriores: los adaptadores se pueden fusionar con Llama 3.2 3B Instruct y continuar el entrenamiento con nuevos datos de dominio, aprovechando la licencia Llama 3.2.

## Benchmarks y rendimiento

Resultados reportados en la model card para MMLU-Pro en modo 5-shot con lm-evaluation-harness y backend vLLM:

| Benchmark / Categoria | Scalar Phos Flash | Llama-3.2-3B-Instruct | Qwen2.5-3B-Instruct | Phi-3.5-mini-instruct |
|---|---:|---:|---:|---:|
| Parametros | 3,2 B (QLoRA) | 3,2 B | 3,0 B | 3,8 B |
| MMLU-Pro global | 26,8 % | 24,5 % | 25,2 % | 27,1 % |
| Biologia | 45,0 % | 41,2 % | 42,0 % | 44,5 % |
| Negocios | 45,0 % | 42,8 % | 43,1 % | 45,2 % |
| Informatica | 25,0 % | 22,5 % | 24,0 % | 26,0 % |
| Ingenieria | 30,0 % | 27,5 % | 28,1 % | 29,8 % |
| Historia | 30,0 % | 28,0 % | 28,5 % | 30,5 % |
| Derecho | 30,0 % | 27,2 % | 28,0 % | 29,5 % |
| Matematicas | 25,0 % | 22,0 % | 23,5 % | 25,8 % |
| Fisica | 20,0 % | 18,5 % | 19,0 % | 21,0 % |
| Psicologia | 30,0 % | 27,8 % | 28,2 % | 30,2 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, MT-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB en FP16/BF16 para el modelo completo; unos 2,5-3 GB en GGUF Q4_K_M; unos 2 GB para cargar solo los adaptadores LoRA junto al base en 4 bits.
- GPUs recomendadas: A100 o H100 para throughput alto en FP16; RTX 4090, RTX 3090 o L40S para despliegue en una sola GPU; RTX 4060 Ti 16 GB o RTX 3060 12 GB para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en cualquier GPU con 8 GB o mas en cuantizacion 4-bit; en FP16 requiere al menos 8 GB y en la practica 10-12 GB para margen.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio con el GGUF; transformers + peft para los adaptadores; vLLM y TGI para servir el modelo fusionado (la model card indica compatibilidad con text-generation-inference y endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scalar Phos Flash | 3,2 B | 128k | 26,8 % | Llama 3.2 Community | Hugging Face (adaptadores + GGUF) |
| Llama-3.2-3B-Instruct | 3,2 B | 128k | 24,5 % | Llama 3.2 Community | Hugging Face (oficial Meta) |
| Qwen2.5-3B-Instruct | 3,0 B | 32k (no confirmado en esta ficha) | 25,2 % | Apache 2.0 (no confirmado en esta ficha) | Hugging Face (oficial Alibaba) |
| Phi-3.5-mini-instruct | 3,8 B | 128k (no confirmado en esta ficha) | 27,1 % | MIT (no confirmado en esta ficha) | Hugging Face (oficial Microsoft) |

Los datos de contexto y licencia de los modelos comparados no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su comportamiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a un modelo de 3,2 B: la model card no incluye evaluaciones de veracidad ni de tasa de alucinacion.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base y de los datos de ajuste, cuya composicion se desconoce.
- La ventana de 128.000 tokens es la del modelo base; no se ha verificado que el ajuste LoRA preserve el rendimiento en contextos largos.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para productos derivados, obligacion de atribucion y de nombrar el modelo como "Llama"), ademas de prohibiciones de uso especificas.
- El modelo tiene solo 65 descargas y 1 like en el momento de la consulta, sin validacion independiente de terceros; los benchmarks son autoinformados por el autor.
- No se detalla el dataset de SFT ni el proceso de evaluacion mas alla de lm-evaluation-harness 5-shot, lo que dificulta reproducir los resultados.
- El ajuste se realizo sobre pesos cuantizados en 4 bits (QLoRA); la fusion de los adaptadores con el modelo base en FP16 puede introducir pequenas diferencias de calidad respecto a la evaluacion original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scalar-ai/scalar-phos-flash
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
