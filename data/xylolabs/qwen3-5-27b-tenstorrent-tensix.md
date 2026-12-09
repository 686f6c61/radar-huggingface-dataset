# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix es una cuantización del modelo multimodal Qwen/Qwen3.5-27B, desarrollada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base, de 27.000 millones de parámetros, lo desarrolla el equipo Qwen de Alibaba y está orientado a tareas de agente multimodal nativo, con pipeline image-text-to-text. La contribución de Xylolabs consiste en aplicar su herramienta tensix-bfp-gptq (v0.1.0) para convertir los pesos a formato block-floating-point bfloat4_b, reduciendo el peso empaquetado a 18,788 GB frente a los 55,6 GB del repositorio completo.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo multimodal de 27B en hardware NPU no convencional (Tensix) con una pérdida de calidad medida: la divergencia KL media frente a BF16 es de 0,0254. Es un artefacto de nicho, pensado para desarrolladores que trabajan con el stack tt-metal/ttnn de Tenstorrent y necesitan un modelo de razonamiento y visión con licencia Apache 2.0.

El modelo conserva la arquitectura del Qwen3.5-27B original, que combina atención y capas DeltaNet, y mantiene las capacidades multimodales y de razonamiento del modelo base. El idioma declarado en la model card es inglés y coreano, y la licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet y atención (derivada de Qwen3.5-27B); cuantización block-floating-point bfloat4_b sobre Tensix |
| Parametros totales | 27.000 millones (modelo base Qwen3.5-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atención y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado adicional para Tensix |
| Tamano empaquetado | 18,788 GB (frente a 55,6 GB del repo completo) |
| KL media frente a BF16 | 0,0254 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura híbrida que combina capas de atención con capas DeltaNet (un mecanismo de estado recurrente lineal), según se deduce de la descripción de la cuantización, que trata por separado "DeltaNet, attention and MLP". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original dentro de la información proporcionada.

La innovación técnica de esta variante es el esquema de cuantización block-floating-point bfloat4_b aplicado con la herramienta tensix-bfp-gptq: los pesos de DeltaNet, atención y MLP se almacenan en BFP4, mientras que el resto de tensores se mantienen en bf16 o float32. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la rejilla de cuantización sobre el dispositivo Tensix, con opción `--device` para round-trip de los valores empaquetados. La pérdida de fidelidad se cuantifica con una KL media de 0,0254 respecto a BF16.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto de entrada.
- Modo de razonamiento con etiquetas think (el ejemplo de la model card usa `enable_thinking=False` para desactivarlo).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: el paper del modelo base se titula "Towards Native Multimodal Agents", lo que sugiere orientación agéntica, aunque no se detalla en esta ficha.
- Idiomas: inglés y coreano declarados.

## Casos de uso

- Inferencia sobre aceleradores Tenstorrent: despliegue del modelo en NPUs Wormhole o Blackhole usando el stack tt-metal/ttnn, aprovechando el empaquetado BFP4 para reducir la huella de memoria a 18,788 GB.
- Investigación en cuantización de bajo bit: uso del artefacto como referencia para estudiar el impacto de BFP4 en modelos híbridos con DeltaNet, con una KL media de 0,0254 como métrica de fidelidad.
- Asistentes multimodales en inglés y coreano: atención al cliente o asistencia documental con entrada de imagen y texto, limitado a esos dos idiomas.
- Prototipado de agentes multimodales: el modelo base está orientado a agentes nativos, por lo que sirve para experimentar con flujos de razonamiento multi-paso sobre hardware Tensix.
- Validación de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la integridad de la rejilla de cuantización antes de desplegar en producción.
- Evaluación comparativa de hardware: comparar latencia y throughput de un 27B multimodal en Tensix frente a GPU, usando el mismo checkpoint cuantizado.
- Docencia y laboratorio: entorno de bajo coste energético para prácticas de inferencia de modelos multimodales en NPU.

## Benchmarks y rendimiento

La información disponible solo incluye la métrica de fidelidad de cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,0254 |
| Tamano empaquetado (BFP4) | 18,788 GB |
| Tamano del repo completo | 55,6 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- VRAM/Memoria: el pack BFP4 ocupa 18,788 GB empaquetado; se requiere memoria del dispositivo Tensix suficiente para alojar esos pesos más activaciones y caché.
- GPU consumer: no es el objetivo del artefacto; el ejemplo de la model card usa `device_map="auto"` con transformers en bf16, lo que exigiría del orden de 54 GB en bf16 y no cabe en GPUs consumer de 24 GB sin cuantización adicional.
- Despliegue: transformers (`AutoModelForImageTextToText`), stack tt-metal/ttnn para Tensix, scripts de empaquetado del repositorio.
- vLLM, llama.cpp, Ollama o TGI: no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix | 27B | no disponible | Apache 2.0 | Tensix (Wormhole, Blackhole) | Cuantización BFP4, KL 0,0254 |
| Qwen/Qwen3.5-27B | 27B | no disponible | Apache 2.0 | GPU/CPU | Modelo base en bf16 |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 27B | no disponible | Apache 2.0 (heredada) | GPU/CPU | No se dispone de datos concretos en la información proporcionada |

La comparativa con alternativas de cuantización para GPU no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto específico para hardware Tensix: no está pensado para ejecutarse de forma óptima en GPU o CPU; el empaquetado BFP4 requiere el stack tt-metal/ttnn.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está garantizado.
- La cuantización BFP4 introduce degradación medible (KL media 0,0254 frente a BF16); tareas sensibles a precisión pueden verse afectadas.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta variante.
- Sesgos del modelo base no documentados en la información disponible.
- Solo 104 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados.
- No se documentan límites de contexto ni comportamiento en conversaciones largas para esta variante cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
