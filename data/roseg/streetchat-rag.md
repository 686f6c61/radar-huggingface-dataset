# RoseG/StreetChat-RAG

## Resumen

StreetChat-RAG es un ajuste fino (fine-tune) del modelo Llama 3.1 8B de Meta, publicado por el usuario RoseG en Hugging Face. Se presenta como un modelo de generacion de texto orientado a conversacion, con la particularidad de estar disenado para escenarios de RAG (Retrieval-Augmented Generation), segun indica su propio nombre. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente o de baja difusion.

El modelo hereda la arquitectura transformer densa de Llama 3.1 8B, con 8.030.261.248 parametros totales y pesos en formato safetensors. La model card es extremadamente escueta: solo incluye metadatos YAML con la licencia, el modelo base y los idiomas declarados (ingles y espanol), sin descripcion tecnica, datos de entrenamiento ni resultados de evaluacion.

Su relevancia actual es limitada pero potencialmente util para quien busque un fine-tune ligero de Llama 3.1 8B especializado en conversacion con recuperacion de contexto, siempre que se valide su calidad de forma independiente, dado que no hay benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Llama 3.1 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.1 8B soporta 128K tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles y espanol (declarados en la model card) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.1-8B, que emplea una arquitectura transformer decoder-only densa con 8.030 millones de parametros. Llama 3.1 8B utiliza atencion con RoPE, normalizacion RMSNorm y activacion SwiGLU, y en su version original fue entrenado con mas de 15 billones de tokens y ajustado con RLHF y DPO.

No se dispone de informacion sobre el procedimiento de ajuste aplicado por RoseG: no se especifican el dataset utilizado, el numero de tokens de entrenamiento, la tecnica (SFT, LoRA, QLoRA, DPO, etc.) ni si hubo etapas de alineacion adicionales. Tampoco se documentan innovaciones tecnicas propias. El nombre "StreetChat-RAG" sugiere un enfoque hacia conversacion con contexto recuperado, pero no hay evidencia tecnica en la model card que lo respalde.

## Capacidades

- Generacion de texto conversacional en ingles y espanol (idiomas declarados).
- Hereda las capacidades del modelo base Llama 3.1 8B: razonamiento, generacion de codigo, matematicas basicas y comprension lectora.
- Soporte de tool calling y function calling: no documentado en la model card, aunque el modelo base Llama 3.1 lo soporta de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este fine-tune.
- Capacidades multilingues: limitadas a ingles y espanol segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Integracion con RAG: sugerida por el nombre del modelo, sin documentacion tecnica que la avale.

## Casos de uso

- Asistentes conversacionales en espanol e ingles: el modelo puede gestionar dialogos multi-turno gracias a la ventana de contexto heredada de Llama 3.1 8B (hasta 128K tokens en el modelo base), aunque la calidad del fine-tune no esta validada.
- Sistemas de preguntas y respuestas sobre documentos (RAG): el nombre del modelo sugiere que fue ajustado para responder con contexto recuperado; se usaria pasando fragmentos recuperados en el prompt y generando respuestas ancladas a esas fuentes.
- Prototipado rapido de chatbots: al ser un modelo de 8B parametros, puede desplegarse en una unica GPU consumer de gama alta (por ejemplo, RTX 4090) en cuantizacion de 4 bits, lo que facilita iteracion en entornos de desarrollo.
- Generacion de codigo asistida en entornos de desarrollo: hereda la capacidad de Llama 3.1 8B para completar y explicar codigo, aunque sin garantias especificas de este fine-tune.
- Clasificacion y resumen de conversaciones: util como componente en pipelines de analisis de texto en ingles y espanol.
- Fine-tuning adicional como base: al estar bajo licencia llama3.1 y en formato safetensors, puede servir como punto de partida para ajustes posteriores con herramientas como PEFT o TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB para los pesos mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4090 o GPUs con 8-12 GB para cuantizacion 4-8 bits.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090 y modelos con al menos 8 GB de VRAM en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag en el Hub), vLLM, llama.cpp, Ollama y LM Studio (previa conversion a GGUF, no publicada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| StreetChat-RAG (este modelo) | 8,03B | No disponible (base: 128K) | llama3.1 | Hugging Face, 0 descargas | Fine-tune sin benchmarks |
| meta-llama/Llama-3.1-8B | 8,03B | 128K | llama3.1 | Hugging Face, ampliamente usado | Modelo base oficial de Meta |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Qwen2.5-7B-Instruct | 7,6B | 128K | Apache 2.0 | Hugging Face | Buen rendimiento multilingue |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay datos sobre dataset, metodo de entrenamiento ni evaluacion, lo que impide estimar su calidad frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de 8B parametros; sin benchmarks no se puede verificar si el fine-tune lo mitiga.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama 3.1 8B.
- Limitaciones de idioma: solo ingles y espanol declarados; el rendimiento en espanol no esta evaluado.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones para uso comercial (incluida una clausula de 700 millones de usuarios mensuales y requisitos de atribucion); debe revisarse antes de uso en produccion.
- Baja difusion: 0 descargas y 0 likes; no hay evidencia de validacion por la comunidad.
- Repositorio de 32,1 GB: sugiere que puede contener multiples checkpoints o artefactos adicionales; conviene inspeccionar el contenido antes de descargar.
- No se han publicado cuantizaciones GGUF ni versiones optimizadas para despliegue local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoseG/StreetChat-RAG
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
