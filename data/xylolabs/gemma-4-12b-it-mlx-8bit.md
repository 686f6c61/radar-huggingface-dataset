# Xylolabs/gemma-4-12B-it-MLX-8bit

## Resumen

Gemma 4 12B it MLX 8-bit es una conversión cuantizada a 8 bits para MLX del modelo google/gemma-4-12B-it, desarrollada por Xylolabs. Se distribuye como pesos de solo texto para `mlx-lm`, con las torres de visión y audio omitidas, de modo que el resultado es un modelo de generación de texto conversacional optimizado para ejecución local en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, presentada como una familia multimodal con soporte nativo de texto, imagen, vídeo y audio (este último en las variantes E2B, E4B y 12B) y una ventana de contexto de hasta 256K tokens.

La relevancia de esta ficha concreta es práctica: permite ejecutar un modelo de 12B parámetros en 8 bits sobre Macs con memoria unificada, con un tamaño de repositorio de 12,7 GB y un contexto operativo documentado de 32K tokens en las configuraciones de hardware recomendadas por el autor. Frente a la variante de 4 bits del mismo autor, la versión de 8 bits reduce drásticamente la divergencia respecto a los pesos BF16 originales (KL de 0,261 frente a 1,004 en WikiText-2), lo que la hace preferible cuando la fidelidad de la distribución de salida importa.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es limitada en la documentación proporcionada; los datos concretos de rendimiento que sí se aportan son los de fidelidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; variante densa de 12B, según nomenclatura del modelo base) |
| Parametros totales | 12B (según denominación del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es una variante MoE según la información disponible) |
| Longitud de contexto | 256K tokens en el modelo base; 32K documentados en las configuraciones de hardware de esta conversión |
| Tipos de cuantizacion | 8 bits (esta variante); 4 bits disponible en Xylolabs/gemma-4-12B-it-MLX-4bit; GGUF en Xylolabs/gemma-4-12B-it-GGUF |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4, diseñado por Google DeepMind con capacidades multimodales nativas (texto, imagen, vídeo y audio en las variantes E2B, E4B y 12B) y modos de razonamiento configurables. La familia combina arquitecturas densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). Esta conversión concreta elimina las torres de visión y audio, conservando únicamente los pesos de texto, y aplica cuantización a 8 bits sobre los pesos BF16 originales para su uso con `mlx-lm` 0.32.2.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo base. La innovación técnica documentada por el autor de la conversión es el proceso de cuantización y su evaluación de fidelidad: se comparan los pesos MLX 8-bit con los BF16 en WikiText-2 y en un conjunto held-out, midiendo divergencia KL y acuerdo top-1. El autor advierte que, al evaluar sobre texto sin plantilla de chat, un modelo ajustado por instrucciones presenta una KL alta, y que las puntuaciones con plantilla de chat seguirán esa misma tendencia.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredado del ajuste `-it` del modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think), según las capacidades declaradas para la familia Gemma 4.
- Generación de código y resolución de tareas de matemáticas, según la orientación de la familia a generación de texto, código y razonamiento.
- Capacidades multilingües del modelo base: más de 140 idiomas declarados (no verificadas en esta conversión de solo texto).
- En esta conversión no hay soporte de visión ni de audio: las torres correspondientes se han omitido deliberadamente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar `mlx_lm.chat` con los pesos de 8 bits permite mantener conversaciones multi-turno en un Mac mini M4 de 24 GB o superior, con un contexto documentado de 32K tokens y sin depender de servicios en la nube.
- Generación de texto en aplicaciones de escritorio para macOS: integrar `mlx-lm` como backend en herramientas nativas aprovecha la memoria unificada y evita la copia de pesos entre CPU y GPU.
- Prototipado de pipelines de instrucciones: la fidelidad de la cuantización de 8 bits (KL de 0,261 y acuerdo top-1 del 83,9 % en WikiText-2) la hace adecuada para validar prompts y flujos antes de pasar a los pesos BF16.
- Procesamiento por lotes de documentos en local: con 32K tokens de contexto se pueden resumir o extraer información de documentos de extensión media en un equipo de sobremesa Apple, manteniendo los datos en el dispositivo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con métricas de KL y top-1 frente a BF16, útil para decidir entre 4 y 8 bits según el presupuesto de memoria.
- Desarrollo y depuración de aplicaciones MLX: al requerir una versión concreta de `mlx-lm` (0.32.2), sirve como referencia reproducible para probar la compatibilidad de la librería con modelos de 12B.
- Uso educativo y de investigación en entornos con hardware Apple: permite experimentar con un modelo de 12B ajustado por instrucciones en estaciones de trabajo Mac Studio sin GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de cuantización del autor frente a los pesos MLX BF16:

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 12,652 GB | 0,261352 | 83,902 % | 0,211011 | 88,284 % | 7/7 |
| Xylolabs MLX 4-bit | 6,895771 GB | 1,004519 | 64,735 % | 0,677568 | 73,902 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 12,7 GB de pesos en 8 bits; el autor documenta 24 GB de memoria unificada como mínimo para esta variante con contexto de 32K.
- Hardware recomendado por el autor: Mac mini M4 de 24 GB, Mac Studio M5 Max (36, 48, 64 o 128 GB), Mac Studio M5 Ultra (96, 256 o 512 GB).
- Para 16 GB de memoria unificada, el autor recomienda la variante de 4 bits (6,9 GB) con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable a esta conversión, que depende de MLX y de Apple Silicon; no hay datos de despliegue en CUDA para estos pesos.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`); para otros entornos existen los pesos GGUF de Xylolabs, utilizables con llama.cpp u Ollama, aunque no se detallan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-8bit | 12B | 32K documentados (256K en el base) | MLX safetensors 8-bit | Apache 2.0 | Solo texto; fidelidad alta frente a BF16 |
| Xylolabs/gemma-4-12B-it-MLX-4bit | 12B | 32K documentados | MLX safetensors 4-bit | Apache 2.0 | Menor huella (6,9 GB), mayor divergencia (KL 1,004) |
| google/gemma-4-12B-it | 12B | 256K | safetensors BF16 | Apache 2.0 | Modelo base multimodal completo (texto, imagen, audio) |
| Xylolabs/gemma-4-12B-it-GGUF | 12B | no disponible | GGUF | Apache 2.0 | Alternativa para llama.cpp/Ollama |

## Limitaciones y advertencias

- Esta conversión omite las torres de visión y audio: no puede procesar imágenes, vídeo ni audio aunque el modelo base sí pueda.
- El contexto documentado para el despliegue en MLX es de 32K tokens, muy inferior a los 256K del modelo base; no se especifica si es un límite de la conversión o una recomendación de memoria.
- El autor advierte de una divergencia KL alta al evaluar sobre texto sin plantilla de chat, propia de un modelo ajustado por instrucciones; las métricas con plantilla de chat seguirán esa tendencia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan datos específicos de evaluación en esta ficha.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas: el modelo base declara más de 140 idiomas, pero no se han verificado en esta conversión de solo texto.
- Licencia Apache 2.0, apta para uso comercial; deben conservarse los archivos LICENSE y NOTICE incluidos en el repositorio.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Requiere la versión concreta `mlx-lm==0.32.2`; otras versiones pueden presentar incompatibilidades.
- El número de descargas (154) y la ausencia de likes sugieren una adopción limitada; conviene validar el comportamiento en el caso de uso propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
