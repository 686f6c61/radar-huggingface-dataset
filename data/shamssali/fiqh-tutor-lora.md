# shamssali/fiqh-tutor-lora

## Resumen

`shamssali/fiqh-tutor-lora` es un ajuste fino (LoRA) del modelo Qwen2.5-3B-Instruct, publicado por el usuario shamssali en Hugging Face. El nombre del repositorio sugiere que está orientado a la enseñanza de fiqh (derecho islámico), aunque la model card no documenta el conjunto de datos ni el objetivo exacto del entrenamiento. Se trata de un modelo de generación de texto de 3.000 millones de parámetros, derivado de la arquitectura Qwen2 de Alibaba, con una ventana de contexto de 32.768 tokens heredada del modelo base.

El modelo se distribuye bajo licencia Apache 2.0 y se ha entrenado con la librería Unsloth, que acelera el ajuste fino de modelos grandes en GPUs de consumo. El repositorio ocupa solo 0,1 GB, lo que indica que se publican los adaptadores LoRA y no los pesos completos fusionados. El modelo base del que parte es la versión cuantizada a 4 bits de Qwen2.5-3B-Instruct, lo que limita el uso directo sin fusionar los adaptadores.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero «likes», no incluye documentación técnica detallada y su model card es una plantilla autogenerada por Unsloth. Cualquier evaluación en producción debería tratarse con cautela y validarse empíricamente antes de su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 3.000 millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantización | no disponible (el autor no documenta cuantizaciones publicadas; el base está en bnb-4bit) |
| Idiomas soportados | inglés (según la model card); el modelo base soporta más idiomas, pero el ajuste fino solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA; el base en bnb-4bit) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, que a su vez es una versión cuantizada a 4 bits del Qwen2.5-3B-Instruct original. La arquitectura subyacente es un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), características propias de la familia Qwen2. El modelo base emplea atención con GQA (grouped-query attention) para reducir el coste de memoria del KV cache.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni la configuración exacta de LoRA (rango, alpha, capas objetivo). La model card solo indica que el entrenamiento se realizó con Unsloth, que según el autor permitió entrenar «2x más rápido». No se documentan innovaciones técnicas adicionales ni procesos de alineación posteriores al ajuste.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento básico y respuesta a preguntas, presumiblemente orientado a fiqh por el nombre del repositorio, aunque no está verificado.
- Soporte de tool calling y function calling heredado del modelo base (no confirmado tras el ajuste fino).
- Capacidad multilingüe limitada: la model card solo declara inglés, aunque el base soporta más idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente educativo de fiqh: el modelo podría emplearse para responder preguntas sobre derecho islámico en inglés, aprovechando el ajuste fino temático. Requiere validación previa por expertos, dado que no se documenta el dataset.
- Prototipado rápido de chatbots temáticos: al ser un LoRA de 3B parámetros, se puede desplegar en GPUs de consumo para experimentar con respuestas especializadas.
- Generación de material didáctico introductorio: borradores de explicaciones o resúmenes sobre conceptos básicos, siempre con revisión humana.
- Filtrado y clasificación de consultas: uso como modelo auxiliar para clasificar preguntas de usuarios en un pipeline mayor.
- Investigación sobre ajuste fino con Unsloth: sirve como ejemplo reproducible de cómo adaptar Qwen2.5-3B con LoRA en 4 bits.
- Base para nuevos ajustes finos: al ser un LoRA ligero, puede fusionarse y reentrenarse para dominios relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits requiere aproximadamente 2-3 GB; los pesos completos en fp16 rondarían los 6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A10G o L4 para despliegue en cloud.
- Cabe en GPUs de consumo: sí, en cualquier GPU con al menos 6-8 GB de VRAM tras fusionar los adaptadores.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama y transformers con PEFT para cargar el LoRA directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shamssali/fiqh-tutor-lora | 3B (LoRA) | 32.768 | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3B | 128.000 | Llama 3.2 Community License | Hugging Face, requiere aceptar licencia |
| Phi-3.5-mini-instruct | 3,8B | 128.000 | MIT | Hugging Face |

El modelo aquí descrito no aporta mejoras documentadas frente a su base; su interés radica únicamente en la especialización temática no verificada.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que no se puede evaluar la calidad ni la fiabilidad de las respuestas.
- Riesgo elevado de alucinación en materia religiosa y legal: el modelo no está validado por expertos y podría generar afirmaciones incorrectas sobre fiqh.
- El ajuste fino solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio contiene solo adaptadores LoRA (0,1 GB); es necesario fusionarlos con el modelo base para un uso autónomo.
- Cero descargas y cero interacciones: no hay evidencia de uso en producción ni retroalimentación de la comunidad.
- El modelo base está cuantizado a 4 bits, lo que puede introducir pérdida de precisión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/shamssali/fiqh-tutor-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
