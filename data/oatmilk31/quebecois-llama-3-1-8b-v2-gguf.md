# oatmilk31/quebecois-llama-3.1-8b-v2-gguf

## Resumen

`quebecois-llama-3.1-8b-v2-gguf` es un ajuste fino (fine-tuning) del modelo Llama 3.1 8B Instruct de Meta, publicado por el usuario `oatmilk31` en formato GGUF para su uso con llama.cpp y Ollama. El nombre sugiere una especialización en francés de Quebec, aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste. El modelo fue entrenado y convertido a GGUF mediante Unsloth, una herramienta que acelera el fine-tuning y la cuantización de modelos Llama.

Con 8.030.261.312 parámetros (aproximadamente 8.000 millones), el modelo hereda la arquitectura transformer decoder-only de Llama 3.1 y su ventana de contexto de 128.000 tokens, aunque estos datos no se confirman explícitamente en la información proporcionada. El repositorio ocupa 4,9 GB y distribuye una única cuantización Q4_K_M, lo que lo hace desplegable en GPUs de consumo. Es relevante para desarrolladores que necesiten un modelo conversacional en francés quebequés ejecutable localmente, aunque la ausencia de benchmarks, licencia declarada y documentación limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere frances de Quebec) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Meta-Llama-3.1-8B-Instruct`, un transformer decoder-only con 8.000 millones de parámetros, atención con RoPE y ventana de contexto de 128.000 tokens según la documentación pública de Llama 3.1. Sobre esa base se aplicó un fine-tuning y posterior conversión a GGUF usando Unsloth, que según la model card permitió entrenar "2x más rápido". No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT.

La única innovación técnica documentada es el ajuste del comportamiento del token BOS para compatibilidad con GGUF. El autor incluye un Modelfile de Ollama y ejemplos de invocación con `llama-cli` y `llama-mtmd-cli` (este último para modelos multimodales, aunque no hay evidencia de que este modelo lo sea). No se documentan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto conversacional en el estilo de Llama 3.1 Instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base.
- Generación de código y matemáticas (capacidades típicas de Llama 3.1 8B Instruct, no verificadas en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (Llama 3.1 base lo soporta, pero no se confirma en este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el nombre sugiere especialización en francés de Quebec.
- Capacidad especial: ajuste del token BOS para compatibilidad GGUF; no se documentan modos de razonamiento ni visión.

## Casos de uso

- Asistente conversacional en francés de Quebec: el modelo puede gestionar diálogos multi-turno en variantes regionales del francés, aprovechando el ajuste fino sobre Llama 3.1 Instruct y su ventana de contexto heredada de 128.000 tokens (no confirmada en la información disponible).
- Despliegue local en estaciones de trabajo: al estar en GGUF Q4_K_M con 4,9 GB, puede ejecutarse en GPUs de consumo mediante llama.cpp u Ollama, útil para prototipos sin conexión a la nube.
- Integración en pipelines de CI/CD para generación de texto: la compatibilidad con `llama-cli` y el Modelfile de Ollama permiten automatizar tareas de redacción o resumen en entornos controlados.
- Chatbots de atención al cliente en mercados quebequenses: el ajuste regional podría mejorar la naturalidad de las respuestas, aunque no hay benchmarks que lo respalden.
- Generación de contenido editorial en francés canadiense: útil para borradores, resúmenes o reescritura con terminología local.
- Evaluación comparativa de fine-tunes comunitarios: sirve como caso de estudio de ajustes ligeros con Unsloth y conversión a GGUF para investigadores que analicen el ecosistema de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M publicada (4,9 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; GPUs de datacenter como A100 o H100 no son necesarias para esta cuantización.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf oatmilk31/quebecois-llama-3.1-8b-v2-gguf --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| quebecois-llama-3.1-8b-v2-gguf | 8.030 M | no disponible (heredado 128k) | no disponible | GGUF Q4_K_M | Hugging Face, 0 descargas |
| Meta-Llama-3.1-8B-Instruct | 8.030 M | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7.240 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-7B-Instruct | 7.610 M | 131.072 tokens | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Hugging Face |

El modelo se posiciona como un fine-tune comunitario de Llama 3.1 8B; frente al base, carece de documentación sobre mejoras medibles y de licencia declarada, mientras que Mistral y Qwen ofrecen licencias permisivas y benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.1, hereda los sesgos del modelo base, no evaluados en este ajuste.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluación, el riesgo es desconocido y potencialmente similar al de Llama 3.1 8B Instruct.
- Limitaciones de contexto o idioma: no se documenta el alcance lingüístico real; el ajuste podría degradar el rendimiento en idiomas distintos del francés de Quebec.
- Restricciones de licencia: la licencia no está declarada en el repositorio, lo que impide determinar si el uso comercial es legal; además, al derivar de Llama 3.1, podría estar sujeta a la Llama 3.1 Community License, no confirmada.
- Caveats para producción: 0 descargas y 0 likes indican ausencia de validación comunitaria; no hay benchmarks, ni pipeline declarado, ni idiomas confirmados; el repositorio tiene un único archivo Q4_K_M, sin otras cuantizaciones; la fecha de creación (2026-12-15) es posterior a la fecha actual típica de evaluación, lo que puede indicar metadatos anómalos.
- El ajuste del token BOS para GGUF puede alterar el comportamiento respecto al modelo original en algunas plantillas de chat.

## Enlaces

- Hugging Face: https://huggingface.co/oatmilk31/quebecois-llama-3.1-8b-v2-gguf
- Unsloth (herramienta de entrenamiento y conversión): https://github.com/unslothai/unsloth
- Llama 3.1 (modelo base, referencia): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (despliegue con Modelfile): https://ollama.com
