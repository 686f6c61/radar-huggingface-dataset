# Xylolabs/gemma-4-E2B-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E2B-MLX-8bit` es una conversión a MLX con cuantización de 8 bits de `google/gemma-4-E2B`, el modelo más pequeño de la familia Gemma 4 de Google DeepMind. El modelo base es un transformer multimodal (texto, imagen y audio) de 2,3B parámetros efectivos (5,1B incluyendo embeddings) con 35 capas, ventana deslizante de 512 tokens y una longitud de contexto de 128K tokens. Esta versión de Xylolabs conserva únicamente las torres de texto y omite las torres de visión y audio, por lo que se distribuye exclusivamente como modelo de generación de texto.

La ficha es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon: MLX es el framework de Apple para ejecución local en chips M-series, y una cuantización de 8 bits de un modelo de 2,3B efectivos permite desplegar razonamiento y generación de texto en un portátil sin GPU dedicada. La cuantización reporta una divergencia KL de 0,002446 frente a los pesos BF16 originales en WikiText-2, con un 97,441% de acuerdo top-1, lo que la sitúa como una alternativa de alta fidelidad frente a la versión de 4 bits del mismo autor.

El modelo se publica bajo licencia Apache 2.0, con 185 descargas y un tamaño de repositorio de 5,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global (última capa siempre global); RoPE proporcional (p-RoPE) y claves/valores unificados en capas globales |
| Parametros totales | 2,3B efectivos (5,1B con embeddings) según el modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 8 bits (esta versión); el autor publica también una versión de 4 bits |
| Idiomas soportados | No disponible en esta ficha; el modelo base declara soporte multilingüe en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea un transformer denso con un mecanismo de atención híbrido: intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global, garantizando que la última capa sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales unifican claves y valores y aplican RoPE proporcional. El vocabulario es de 262K tokens y el modelo tiene 35 capas.

La familia Gemma 4 se distribuye en variantes preentrenadas e instruidas, con modos de razonamiento configurables y soporte nativo del rol `system`. El modelo base E2B es multimodal (texto, imagen y audio), pero esta conversión de Xylolabs omite las torres de visión y audio, por lo que solo procesa texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización a 8 bits se realizó con el pipeline de Xylolabs (`tensix-bfp-gptq`) y se validó frente a los pesos MLX BF16 del modelo original.

## Capacidades

- Generación de texto en modo texto únicamente (las torres de visión y audio han sido eliminadas en esta conversión).
- Razonamiento con modos de pensamiento configurables heredados del modelo base.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la model card del modelo base.
- Soporte nativo de function calling / tool calling.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües del modelo base (más de 140 idiomas), aunque esta ficha no declara la lista concreta de idiomas soportados.
- Contexto largo de hasta 128K tokens, útil para tareas de recuperación y resumen sobre documentos extensos.
- No soporta entrada de imagen, vídeo ni audio en esta versión.

## Casos de uso

- Asistente local en portátil Apple Silicon: el modelo cabe en memoria unificada de un Mac con chip M-series y permite ejecutar generación de texto sin conexión mediante `mlx-lm`, ideal para prototipos y herramientas de productividad offline.
- Atención al cliente automatizada: con 128K tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos, usando el rol `system` para fijar el tono y las políticas.
- Generación de código en pipelines de desarrollo: el soporte de function calling y las mejoras en benchmarks de código del modelo base permiten integrarlo en asistentes de IDE o scripts de automatización que invocan herramientas externas.
- Agentes autónomos de múltiples pasos: el modo de razonamiento configurable y el soporte de tool calling facilitan la construcción de agentes que planifican, llaman a APIs y verifican resultados en entornos de escritorio.
- Resumen y extracción de información sobre documentos largos: la ventana de 128K tokens permite procesar contratos, informes o artículos completos en una sola pasada sin fragmentación agresiva.
- Clasificación y etiquetado de texto en lote: el tamaño reducido (2,3B efectivos) y la cuantización de 8 bits permiten ejecutar inferencias por lotes en CPU/GPU integrada con un coste energético bajo.
- Prototipado de aplicaciones multilingües: el soporte de más de 140 idiomas del modelo base permite validar flujos de traducción o atención multilingüe antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card del autor proporciona métricas de fidelidad de la cuantización frente a los pesos MLX BF16 del modelo base, evaluadas con `mlx-lm` sobre WikiText-2:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 GB | 0,002446 | 97,441% | 0,002459 | 97,902% | 6/7 |
| Xylolabs MLX 4-bit | 3,159935 GB | 0,027355 | 92,676% | 0,025299 | 93,069% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,0 GB (pesos en 8 bits, 4,918 GB según la tabla del autor). En MLX sobre Apple Silicon, la memoria unificada debe cubrir los pesos más el overhead de contexto; con 128K tokens de contexto el consumo adicional de KV cache puede ser significativo.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada; se recomienda 16 GB o más para contextos largos.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente. No está pensado para GPUs NVIDIA en este formato (MLX es específico de Apple); para CUDA habría que usar los pesos originales de `google/gemma-4-E2B` con otra herramienta.
- Opciones de despliegue: `mlx-lm==0.32.2` (comando `mlx_lm.generate`), y el ecosistema MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-MLX-8bit | 2,3B efectivos (5,1B con embeddings) | 128K | Apache 2.0 | MLX 8-bit | Solo texto; cuantización de alta fidelidad (KL 0,0024) |
| Xylolabs/gemma-4-E2B-MLX-4bit | 2,3B efectivos | 128K | Apache 2.0 | MLX 4-bit | Mismo modelo base, 3,16 GB, KL 0,0274 |
| google/gemma-4-E2B | 2,3B efectivos | 128K | Apache 2.0 | Pesos originales (BF16) | Multimodal completo (texto, imagen, audio) |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Apache 2.0 | Pesos originales | Mismo family, mayor tamaño y capacidad |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Esta conversión elimina las torres de visión y audio: no es posible usar el modelo para tareas de imagen, vídeo o audio aunque el modelo base sí las soporte.
- El formato MLX es específico de Apple Silicon; no es directamente ejecutable en GPUs NVIDIA, AMD ni en entornos CUDA sin reconversión.
- La cuantización a 8 bits introduce una divergencia mínima pero no nula frente a BF16 (KL 0,002446); para aplicaciones sensibles a la precisión numérica conviene validar con el modelo original.
- Riesgo de alucinación inherente a modelos de 2,3B parámetros efectivos; no se han publicado evaluaciones de seguridad o sesgo específicas para esta conversión.
- La lista concreta de idiomas soportados no está declarada en esta ficha; el modelo base afirma más de 140 idiomas, pero el rendimiento por idioma no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos del modelo base (`NOTICE`, `LICENSE`) y las condiciones de la licencia de Gemma 4 de Google.
- El recuento de parámetros de la ficha de Hugging Face está marcado como no verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de ese dato.
- No hay resultados de benchmarks de tareas publicados para esta conversión, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Versión 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
