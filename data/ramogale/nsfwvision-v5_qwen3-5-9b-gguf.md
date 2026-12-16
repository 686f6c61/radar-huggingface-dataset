# Ramogale/nsfwvision-v5_qwen3.5-9b-gguf

## Resumen

nsfwvision-v5_qwen3.5-9b-gguf es una conversión a formato GGUF de un ajuste fino (SFT) del modelo Qwen 3.5 de 9B de parámetros, realizado por el usuario Ramogale (con el modelo base procedente de GitMylo). El modelo parte de `nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE` y se entrenó con llama-factory durante 1000 pasos con un batch efectivo de 16, aunque el entrenamiento se detuvo a dos tercios del total por problemas de infraestructura en el proveedor de GPU.

El propósito declarado del modelo es el ajuste hacia contenido NSFW (no apto para todo público) en un modelo de visión-lenguaje de 9B. Es relevante para desarrolladores que necesiten evaluar modelos pequeños con capacidades conversacionales y posible soporte multimodal, aunque la documentación disponible es muy limitada y el entrenamiento quedó incompleto.

Los pesos completos suman 8.953.803.264 parámetros (aproximadamente 8,95 mil millones), lo que lo sitúa en la categoría de modelos de 9B. El repositorio ocupa 40,5 GB, coherente con múltiples cuantizaciones GGUF del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, detalles no disponibles) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con versión safetensors enlazada) |

## Arquitectura y entrenamiento

El modelo se inicializa a partir de `GitMylo/nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE`, que a su vez deriva de Qwen 3.5 de 9B. No se dispone de detalles sobre la arquitectura interna más allá de lo que implica el nombre del modelo base (una familia Qwen 3.5). El ajuste fino se realizó con llama-factory durante 1000 pasos con batch efectivo de 16.

El entrenamiento se interrumpió a dos tercios del total porque los servidores "secure cloud" de RunPod tardaban tres horas en preprocesar y ralentizaban progresivamente el throughput (de 500 tokens/s iniciales a 200 tokens/s al detenerse). El autor indica que en "community cloud" el mismo proceso habría preprocesado en menos de 15 minutos y terminado en un tercio del tiempo. No se especifica el dataset de entrenamiento, la composición ni si hubo RLHF o DPO. Existe una versión en safetensors del mismo ajuste (`GitMylo/nsfwvision-v5_qwen3.5-9b-sft`).

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en Hugging Face).
- Capacidades de visión por el nombre del modelo (`nsfwvision`) y su linaje Qwen 3.5, aunque no se documentan explícitamente.
- Ajuste orientado a contenido NSFW según el nombre y el linaje de versiones previas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de modelos de visión-lenguaje ajustados: investigadores que analicen cómo el ajuste fino sobre Qwen 3.5 de 9B afecta al comportamiento del modelo en tareas de visión y conversación.
- Experimentación con contenido NSFW en entornos controlados: el modelo está orientado explícitamente a este dominio, por lo que resulta adecuado para estudiar sesgos y comportamientos en este tipo de contenido.
- Despliegue local con llama.cpp u Ollama: al estar en formato GGUF, puede ejecutarse en hardware de consumo para pruebas de inferencia.
- Investigación sobre entrenamiento interrumpido: sirve como caso de estudio de cómo la interrupción a dos tercios del entrenamiento afecta al rendimiento final.
- Base para ajustes posteriores: el modelo puede servir como punto de partida para nuevos SFT con llama-factory, aprovechando la licencia Apache 2.0.
- Integración en pipelines conversacionales: al ser compatible con endpoints y estar en formato GGUF, puede desplegarse en servidores de inferencia estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~9B en GGUF, se estima entre 6 y 18 GB según la cuantización (Q4 ~6-7 GB, Q8 ~10 GB, FP16 ~18 GB). No se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la documentación.
- Compatibilidad con GPU de consumo: previsiblemente sí en cuantizaciones bajas (Q4/Q5) sobre RTX 3060 12GB, RTX 4070, RTX 4090; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; también transformers para la versión safetensors.
- Latencia y throughput: no disponible. El autor menciona 500 tokens/s durante el entrenamiento en RunPod, pero no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nsfwvision-v5_qwen3.5-9b-gguf | ~8,95B | no disponible | Apache 2.0 | GGUF | Ajuste NSFW de Qwen 3.5 9B, entrenamiento incompleto |
| Qwen 3.5 9B (base) | ~9B | no disponible | no disponible | safetensors | Modelo base del que deriva |
| nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE | ~9B | no disponible | no disponible | safetensors | Versión previa del linaje |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (modelos de visión-lenguaje NSFW de 9B).

## Limitaciones y advertencias

- Entrenamiento incompleto: se detuvo a dos tercios del total, por lo que el rendimiento puede ser inferior al esperado.
- Documentación muy escasa: no hay datos de contexto, idiomas, benchmarks ni composición del dataset.
- Contenido NSFW: el modelo está orientado a contenido no apto para todo público, lo que implica riesgos legales y de cumplimiento en producción.
- Riesgo de alucinación: no evaluado; al ser un ajuste fino sobre un modelo base, hereda los riesgos del mismo.
- Sesgos: no documentados; el ajuste NSFW puede introducir sesgos adicionales no medidos.
- Licencia Apache 2.0: permite uso comercial, pero el contenido NSFW puede estar restringido por legislación local.
- Sin datos de contexto: no se puede garantizar el rendimiento en conversaciones largas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Ramogale/nsfwvision-v5_qwen3.5-9b-gguf
- Versión safetensors (SFT): https://huggingface.co/GitMylo/nsfwvision-v5_qwen3.5-9b-sft
- Modelo base del linaje: https://huggingface.co/GitMylo/nsfwvision-v4_qwen3.5-9b-PRE-RESET-MERGE
