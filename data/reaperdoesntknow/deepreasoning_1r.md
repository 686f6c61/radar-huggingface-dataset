# reaperdoesntknow/DeepReasoning_1R

## Resumen

DeepReasoning_1R es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se trata de un modelo de generacion de texto de tipo decoder-only transformer, con 494.032.768 parametros totales (aproximadamente 0,5B), orientado a tareas de razonamiento y conversacion. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference.

El modelo parte de la base Qwen/Qwen2.5-0.5B-Instruct y se ha entrenado o ajustado utilizando el dataset HumanLLMs/Human-Like-DPO-Dataset, lo que sugiere un enfoque de alineacion mediante DPO (Direct Preference Optimization) para hacer las respuestas mas naturales y conversacionales. Forma parte de un portafolio mas amplio de modelos del mismo autor (41 modelos, segun la model card) que comparten la metodologia denominada Discrepancy Calculus (DISC), un marco teorico propio del autor.

Su relevancia radica en ser un modelo extremadamente ligero (menos de 500M de parametros) que puede ejecutarse en hardware muy modesto, incluso en CPU, lo que lo hace adecuado para experimentacion, prototipado rapido y despliegues en entornos con recursos limitados. Sin embargo, la informacion publicada sobre el modelo es escasa y no incluye datos de benchmarks ni detalles completos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF no publicada para este modelo) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tamano del repo | 1.0 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y las optimizaciones propias de la familia Qwen2.5. Al tener 494M de parametros, se trata de un modelo denso de muy pequeno tamano, disenado para inferencia eficiente en hardware limitado.

El ajuste fino se realizo sobre el dataset HumanLLMs/Human-Like-DPO-Dataset, un conjunto de datos orientado a preferencias humanas para alineacion conversacional. La model card menciona que el modelo forma parte del marco Discrepancy Calculus (DISC), una aproximacion medida-teorica del autor para controlar la brecha entre el comportamiento esperado y el observado durante el entrenamiento, con conceptos como el operador de discrepancia, conjuntos de salto y "ghost imprinting". No se proporcionan detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como RLHF, SFT o decodificacion especulativa. La informacion sobre hiperparametros y proceso de entrenamiento es, por tanto, no disponible.

## Capacidades

- Generacion de texto en formato conversacional, heredada del ajuste sobre Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuestas a preguntas, orientado por el nombre del modelo ("DeepReasoning") y la etiqueta "reasoning".
- Capacidad conversacional multi-turno, segun la etiqueta "conversational".
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (aunque el modelo base Qwen2.5-0.5B-Instruct lo soporta, no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en los metadatos).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots: el modelo puede gestionar conversaciones basicas multi-turno en entornos de desarrollo con recursos muy limitados, gracias a su tamano de ~0,5B parametros que permite ejecucion en CPU o en GPUs de gama baja.
- Experimentacion academica con tecnicas de alineacion: al estar ajustado sobre un dataset DPO, sirve como caso de estudio para investigar el efecto de la alineacion por preferencias en modelos pequenos.
- Despliegue en dispositivos edge: su baja huella de memoria (aproximadamente 1 GB en fp16) permite ejecutarlo en dispositivos con poca VRAM o incluso en CPU, ideal para aplicaciones embebidas o demos locales.
- Generacion de texto en pipelines de bajo coste: puede integrarse en flujos donde el coste computacional es critico y no se requiere alta precision, como generacion de borradores o resumenes simples.
- Evaluacion comparativa de modelos pequenos: util como baseline en estudios que comparen modelos de ~0,5B parametros con y sin ajuste por preferencias.
- Educacion y formacion: permite a desarrolladores e investigadores experimentar con fine-tuning y despliegue de LLMs sin necesidad de infraestructura costosa.
- Investigacion sobre el marco Discrepancy Calculus: el modelo forma parte de un portafolio que documenta la metodologia DISC, por lo que puede usarse para reproducir o estudiar dicha aproximacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (494M parametros x 2 bytes); alrededor de 0,5 GB en cuantizacion de 8 bits y ~0,25-0,3 GB en 4 bits, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, etc. Tambien es viable en GPUs de gama baja como GTX 1650 o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp/Ollama si se convierte a GGUF (no se ofrece GGUF oficial para este modelo). vLLM es compatible con arquitecturas Qwen2, aunque no se confirma soporte especifico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepReasoning_1R | ~0,5B | No disponible | No disponible | Hugging Face (1.963 descargas) | Ajuste DPO sobre Qwen2.5-0.5B-Instruct |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 (segun Qwen) | Hugging Face | Modelo base oficial, ampliamente soportado |
| SmolLM2-360M-Instruct | ~360M | 8.192 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face | Alternativa oficial de Hugging Face para modelos muy pequenos |
| Llama-3.2-1B-Instruct | ~1,2B | 131.072 tokens (segun documentacion publica) | Llama 3.2 Community License | Hugging Face | Mayor tamano y contexto, requiere mas recursos |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa. Para DeepReasoning_1R, la licencia y el contexto no estan disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos potenciales del modelo base y del dataset Human-Like-DPO.
- Riesgo de alucinacion: elevado, como en cualquier modelo de ~0,5B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada; los idiomas soportados no estan declarados. No se garantiza un buen rendimiento multilingue.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. Se recomienda contactar con el autor antes de cualquier despliegue en produccion.
- Caveats para produccion: la model card no documenta el proceso de entrenamiento con detalle (tokens, hiperparametros, evaluacion), no hay benchmarks publicados y el modelo tiene muy pocas descargas y likes (1.963 descargas, 1 like), lo que sugiere una validacion limitada por parte de la comunidad. El marco Discrepancy Calculus es una propuesta teorica del propio autor sin validacion externa conocida. No se ofrecen versiones cuantizadas GGUF oficiales para este modelo concreto.
- Al ser un modelo de ~0,5B, su capacidad de razonamiento profundo y de seguir instrucciones complejas es limitada en comparacion con modelos de mayor tamano; el nombre "DeepReasoning" no debe interpretarse como una garantia de rendimiento en tareas de razonamiento avanzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DeepReasoning_1R
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HumanLLMs/Human-Like-DPO-Dataset
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo relacionado SMOLM2Prover: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo relacionado SMOLM2Prover-GGUF: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo relacionado SAGI: https://huggingface.co/reaperdoesntknow/SAGI
- Modelo relacionado S-AGI: https://huggingface.co/reaperdoesntknow/S-AGI
- Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- LFM2.5-1.2B-Distilled-SFT: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Qwen3-1.7B-Coder-Distilled-SFT-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Documento Structure Over Scale (DOI): https://doi.org/10.57967/hf/8165
- Documento Structure-Over-Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Documento Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- DOI Discrepancy Calculus: https://doi.org/10.57967/hf/8194
