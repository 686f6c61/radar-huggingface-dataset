# ridloabelian/nusahukum-qwen3-8b-gguf

## Resumen

NusaHukum-8B v1.0 (GGUF) es una cuantización en formato GGUF de un ajuste fino del modelo Qwen3-8B de Alibaba, especializado en dominio legal indonesio. Lo desarrolla el usuario ridloabelian y se distribuye como un modelo derivado que combina los pesos base de Qwen/Qwen3-8B con un adaptador LoRA propio (ridloabelian/nusahukum-qwen3-8b-lora), convertido posteriormente con llama.cpp.

El modelo resuelve un problema concreto: adaptar un LLM generalista de 8B parámetros al razonamiento jurídico en bahasa indonesio, incluyendo la citación correcta de pasal (artículos legales), la abstención ante preguntas sobre normativa inexistente y la inclusión sistemática de avisos de exención de responsabilidad. Según la model card, el ajuste eleva la precisión en conclusiones legales exactas del 37,50% al 68,61% sobre un conjunto no visto de 360 casos.

Es relevante para desarrolladores que necesiten desplegar asistencia legal en indonesio sobre hardware de consumo: la versión Q4_K_M ocupa 4,68 GB y se ejecuta con una sola orden en Ollama. La arquitectura subyacente es la de Qwen3-8B (transformer denso), aunque la información proporcionada no detalla la longitud de contexto efectiva tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (modelo base Qwen3-8B); el dato real de safetensors del repo (87.293.952) corresponde al adaptador LoRA, no al modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (merged standalone), F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (especializado); resto de idiomas de Qwen3-8B no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de la familia Qwen3. Sobre esa base se aplicó un ajuste fino mediante LoRA (adaptador `ridloabelian/nusahukum-qwen3-8b-lora`), orientado al dominio legal indonesio. La información proporcionada no especifica el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; solo se documenta el resultado del ajuste sobre un conjunto de evaluación no visto.

La innovación principal es el pipeline de especialización: el adaptador LoRA se fusiona con los pesos base y se convierte a GGUF con llama.cpp (release b13097), generando un fichero standalone Q4_K_M de 4,68 GB y un adaptador LoRA en F16 de 166,5 MB. El ajuste se centró en tres comportamientos medibles: precisión en conclusiones legales, abstención ante pasal falsos y pureza del razonamiento en bahasa indonesio (evitar derivas a otros idiomas).

## Capacidades

- Generación de texto y razonamiento jurídico en bahasa indonesio.
- Citación de pasal (artículos) y conclusiones legales estructuradas.
- Abstención ante normativa inexistente o preguntas con pasal falsos (tasa de acierto del 88,33% en el conjunto de evaluación).
- Razonamiento íntegramente en indonesio (pureza del 99,72% según la model card).
- Inclusión automática de avisos de exención de responsabilidad legal (99,72% de tasa).
- Despliegue ligero vía Ollama y llama.cpp.
- Soporte de tool calling y capacidades de agente: no disponible en la informacion proporcionada (no confirmado tras el ajuste).
- Capacidades multimodales o de audio: no disponible.

## Casos de uso

- Asistencia legal de primera línea en indonesio: el modelo responde consultas sobre normativa y cita pasal, con abstención cuando la referencia no existe, lo que reduce respuestas inventadas en un contexto sensible.
- Triaje de consultas jurídicas: clasificación y respuesta inicial a preguntas de ciudadanos o clientes antes de derivar a un abogado, con aviso de exención de responsabilidad incluido de forma sistemática.
- Generación de borradores de documentos legales: redacción de resúmenes y explicaciones de artículos concretos en bahasa indonesio para revisión humana posterior.
- Despliegue en local u on-premise: al ocupar 4,68 GB en Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta, útil para despachos con requisitos de confidencialidad.
- Integración en chatbots de portales gubernamentales o de ONG: atención automatizada en indonesio con contexto de dominio legal y control de alucinaciones mediante abstención.
- Evaluación y formación: uso como base para comparar respuestas legales o como asistente de estudio de normativa indonesia, siempre con supervisión de un profesional.

## Benchmarks y rendimiento

Datos de la evaluación sobre conjunto no visto (n = 360) publicados en la model card:

| Metrica | Base (Qwen3-8B) | NusaHukum-8B v1.0 |
|---|---:|---:|
| Exact Legal Conclusion Acc | 37,50% | 68,61% |
| Fake-Pasal & Abstention Acc (n = 60) | 76,67% | 88,33% |
| Bahasa Indonesia Reasoning Purity | 0,00% | 99,72% |
| Legal Disclaimer Rate | 35,28% | 99,72% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para el fichero Q4_K_M (4,68 GB de pesos más overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; también viable en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM; en CPU funciona con llama.cpp.
- Opciones de despliegue: Ollama (recomendado, `ollama run hf.co/ridloabelian/nusahukum-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097 o posterior). vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 (GGUF) | 8B | no disponible | Legal indonesio | Apache 2.0 | GGUF |
| Qwen/Qwen3-8B | 8B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| ridloabelian/nusahukum-qwen3-8b-lora | 8B (base) | no disponible | Legal indonesio (adaptador) | Apache 2.0 | LoRA |

La comparación con alternativas de dominio legal indonesio de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un único dominio y idioma: su rendimiento fuera del legal indonesio no está evaluado y puede degradarse respecto a Qwen3-8B.
- Riesgo de alucinación jurídica: aunque la abstención ante pasal falsos alcanza el 88,33%, sigue existiendo un 11,67% de fallo en ese conjunto; no debe usarse como asesoramiento legal sin revisión profesional.
- La tasa de conclusión legal exacta es del 68,61%, lo que implica un margen de error significativo en respuestas complejas.
- Sesgos: no documentados en la información proporcionada; el dataset de ajuste y su composición no se detallan.
- Limitaciones de contexto: la longitud de contexto efectiva tras el ajuste no está confirmada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la exactitud legal del contenido generado.
- El aviso de exención de responsabilidad se incluye en el 99,72% de los casos, pero no en todos; conviene reforzarlo en producción.
- Formato GGUF orientado a inferencia local; para servir a escala con vLLM habría que reconvertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
