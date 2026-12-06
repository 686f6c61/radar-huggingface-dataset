# Yo-Purple/Meditor-3-4B-Universal

## Resumen

Meditor-3-4B-Universal es una compilación en formato GGUF del modelo Meditor-3-4B-MoE, desarrollado por el usuario independiente Yo-Purple. Se trata de una adaptación de tipo Mixture-of-Experts construida sobre el backbone denso Qwen3-4B de Alibaba, en la que cada capa del transformer conserva la FFN densa original de Qwen3-4B como experto compartido (d_ff=9728) y añade ocho expertos enrutados compactos (d_ff=64) con enrutamiento softmax top-2 por token. El objetivo es ofrecer un checkpoint autónomo y portable que funcione sin dependencias en llama.cpp, LM Studio, KoboldCpp y Ollama.

La relevancia de esta edición concreta reside en su portabilidad: empaqueta el sistema Meditor-3 en un formato GGUF con la variante de arquitectura denominada "k2-horizon", pensada para ejecutarse en hardware de consumo. El modelo base nativo (Meditor-3-4B-MoE) declara una puntuación media de 7,31 sobre 10 y una tasa de aprobado del 69,0 % en el benchmark propio UniBench-100, aunque esa medición corresponde al modelo nativo con enrutamiento dinámico de prompts, no a esta aproximación GGUF compilada.

Con 4.164.938.240 parámetros totales y licencia Apache 2.0, el modelo se posiciona como una alternativa de pequeño tamaño para generación de texto en inglés, con un enfoque declarado en síntesis abierta y razonamiento multi-dominio. La información pública disponible es limitada y procede casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de Qwen3-4B (variante "k2-horizon"): FFN densa compartida (d_ff=9728) + 8 expertos enrutados (d_ff=64), top-2 softmax |
| Parametros totales | 4.164.938.240 (4,16B) |
| Parametros activos | 4,04B–4,07B (según model card del modelo nativo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-4B y sustituye parcialmente su FFN por un esquema MoE: cada capa mantiene la FFN densa original como experto compartido y añade ocho expertos especializados de dimensión reducida (d_ff=64), con enrutamiento softmax top-2 normalizado por token. Según la model card, los pesos de los expertos se destilaron a partir de pesos LoRA nativos y de un componente denominado PromptRouter del modelo Meditor-3-4B-MoE. La edición Universal constituye una compilación estática de ese sistema en GGUF, de modo que la aproximación top-2 por token sustituye al enrutamiento dinámico de prompts del modelo nativo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales como decodificación especulativa o atención lineal. El modelo base nativo declara un pico de memoria de 5,43 GiB en configuración bf16_low_vram.

## Capacidades

- Generación de texto conversacional y de síntesis abierta, orientada a tareas multi-dominio según el benchmark propio UniBench-100.
- Razonamiento y respuesta a preguntas de tipo abierto, evaluado en diez dominios cognitivos por el autor.
- Ejecución local sin dependencias en llama.cpp, LM Studio, KoboldCpp y Ollama.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede desplegarse en LM Studio u Ollama para mantener conversaciones multi-turno en estaciones de trabajo sin GPU dedicada, gracias a sus cuantizaciones Q4_K_M y Q8_0.
- Prototipado rápido de aplicaciones de texto: al ser un GGUF autónomo con licencia Apache 2.0, permite integrar generación de texto en prototipos sin gestionar dependencias de frameworks de inferencia complejos.
- Síntesis abierta de contenido: el benchmark declarado por el autor mide respuestas de síntesis en diez dominios, por lo que encaja en tareas de redacción exploratoria y generación de borradores.
- Evaluación comparativa de técnicas MoE: investigadores pueden usar esta compilación para estudiar el impacto de aproximar un enrutamiento dinámico de prompts mediante expertos top-2 estáticos.
- Inferencia en CPU y hardware modesto: el rango de 4,37–5,95 GiB en cuantización permite ejecutarlo en equipos con 8 GB de RAM/VRAM.
- Educación y experimentación: sirve como ejemplo práctico de destilación de LoRA a expertos MoE y de compilación a GGUF para quienes estudian arquitecturas dispersas.

## Benchmarks y rendimiento

Los datos disponibles proceden del model-index del autor y miden el modelo nativo Meditor-3-4B-MoE, no esta compilación GGUF.

| Benchmark | Modelo evaluado | Metrica | Valor |
|---|---|---|---|
| UniBench-100 | Meditor-3-4B-MoE (nativo) | Puntuación media (/10) | 7,31 |
| UniBench-100 | Meditor-3-4B-MoE (nativo) | Tasa de aprobado (>=6,0) | 69,0 % |

Según la model card, esta puntuación sitúa al modelo nativo en el puesto 1 de 36 ejecuciones del suite UniBench-100, con una tasa de resolución única del 7,0 % y una velocidad de evaluación de 35,7 tok/s. Para comparar, el autor reporta 4,12 para Meditor 2 Universal (BF16) y 2,42 para Meditor 1 Universal (BF16). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y la propia model card advierte que la puntuación corresponde al modelo nativo, no a la aproximación GGUF.

## Requisitos de hardware

- VRAM estimada: 4,37–5,95 GiB según cuantización (Q4_K_M en el extremo inferior, Q8_0/BF16 en el superior).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M o Q8_0 en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp, Ollama.
- Latencia y throughput: no disponibles para esta compilación; el modelo nativo declara 35,7 tok/s en el entorno de evaluación del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Meditor-3-4B-Universal (este) | 4,16B | No disponible | Apache 2.0 | GGUF | Compilación MoE sobre Qwen3-4B |
| Qwen3-4B (base) | 4,0B (aprox.) | No disponible | Apache 2.0 | Safetensors, GGUF | Modelo denso original de Alibaba |
| Meditor-2-3.4B-Universal | 3,41B / 1,83B activos | No disponible | Apache 2.0 | BF16, GGUF | Generación anterior, 4,12 en UniBench-100 |
| Meditor-3-4B-MoE (nativo) | 4,16B / 4,04–4,07B activos | No disponible | Apache 2.0 | Safetensors | Modelo de referencia, 7,31 en UniBench-100 |

No se dispone de comparaciones con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La puntuación de 7,31 en UniBench-100 corresponde al modelo nativo con enrutamiento dinámico de prompts; esta compilación GGUF es una aproximación top-2 estática y su rendimiento real puede diferir.
- El benchmark UniBench-100 es propio del autor, con corrección automática mediante un modelo externo (gemini-3.8-flash), y no está verificado de forma independiente (verified: false).
- Modelo entrenado y evaluado únicamente en inglés; no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- Riesgo de alucinación inherente a modelos de 4B parámetros; no se han publicado evaluaciones de fiabilidad factual.
- No hay información sobre sesgos conocidos ni sobre procesos de alineación (RLHF/DPO).
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks estándar y de verificación independiente desaconseja su uso en producción crítica sin evaluación propia.
- La model card incluye peticiones informales de likes y descargas que no afectan a la validez técnica pero indican un proyecto de autor individual sin gobernanza formal.

## Enlaces

- Hugging Face: https://huggingface.co/Yo-Purple/Meditor-3-4B-Universal
- Modelo base nativo: https://huggingface.co/Yo-Purple/Meditor-3-4B-MoE
- Modelo backbone: https://huggingface.co/Qwen/Qwen3-4B
- Meditor 2 Universal: https://huggingface.co/Yo-Purple/Meditor-2-3.4B-Universal
- Meditor 2 Native HMoE: https://huggingface.co/Yo-Purple/Meditor-2-3.4B-A1.8B-HMoE
- Meditor 1 Universal: https://huggingface.co/Yo-Purple/Meditor-1-500M-Universal
- Meditor 1 Native MoE: https://huggingface.co/Yo-Purple/Meditor-1-2.2B-A500M-MoE
