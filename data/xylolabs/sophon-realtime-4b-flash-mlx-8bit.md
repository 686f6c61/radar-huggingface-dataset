# Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit

## Resumen

Sophon-Realtime-4B-Flash-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo base adventists-ai/Sophon-Realtime-4B-Flash, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. Se trata de un modelo de generación de texto de tipo conversacional, orientado a casos de uso en tiempo real, con un tamaño nominal de 4B parámetros indicado en su nombre y una ventana de contexto de 32K tokens según la tabla de hardware de su model card.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de alta fidelidad (8-bit affine con grupos de 64 y normas/escalas/sesgos en BF16) que reduce el peso del repositorio a 4,27 GB, permitiendo ejecutar el modelo en equipos Mac con 16 GB de memoria unificada o superior. Xylolabs publica además una variante de 4 bits (OBS) de 2,32 GB como alternativa de menor huella.

La información disponible se limita a la model card del repositorio cuantizado y a los metadatos de Hugging Face; no se han publicado detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks de capacidades del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3 en metadatos; detalles no confirmados) |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine (g=64, normas/escalas/sesgos en BF16); existe variante MLX 4-bit (OBS) de 2,32 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los metadatos de Hugging Face incluyen la etiqueta `qwen3`, lo que sugiere que el modelo base podría derivar de la familia Qwen3, pero este dato no está confirmado en la model card. El nombre indica un tamaño nominal de 4B parámetros y un enfoque orientado a inferencia en tiempo real ("Realtime"), aunque no se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal.

En cuanto al proceso de cuantización, la model card documenta que la variante 8-bit utiliza cuantización affine de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16. Se reportan métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,001425 y 97,81 % de acuerdo top-1 en WikiText-2, y 0,001437 de KL y 98,25 % top-1 en prosa reservada (held-out). No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Orientación a casos de uso en tiempo real, según el nombre del modelo.
- Ventana de contexto de 32K tokens según la model card.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistentes conversacionales en local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con 16 GB o más de memoria unificada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto sin depender de la nube.
- Prototipado de aplicaciones de chat en tiempo real: su nombre y orientación "Realtime" lo hacen adecuado para experimentar con respuestas de baja latencia en entornos de desarrollo sobre macOS.
- Evaluación de cuantizaciones en pipelines de investigación: al publicarse junto a la variante 4-bit y con métricas de KL y acuerdo top-1 documentadas, permite comparar el compromiso entre tamaño (4,27 GB frente a 2,32 GB) y fidelidad frente a BF16.
- Despliegue en estaciones de trabajo con memoria limitada: la variante 8-bit cabe en MacBook Air o Mac mini de 16 GB, lo que facilita ejecutar un modelo de 4B en hardware de consumo sin GPU dedicada.
- Integración en flujos de generación de texto offline: mediante la librería mlx-lm se puede incorporar el modelo en scripts y herramientas locales de procesamiento de texto sin conexión.
- Base para ajuste fino o experimentación: al estar bajo licencia Apache 2.0 y en formato safetensors, el modelo puede servir como punto de partida para experimentos de cuantización o evaluación en Apple Silicon.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64, BF16 norms/scales/biases) | 4,27 GB | 0,001425 | 97,81 % | 0,001437 | 98,25 % |
| Xylolabs MLX 4-bit (OBS) | 2,32 GB | 0,050297 | 88,89 % | 0,055977 | 89,49 % |

No se han publicado resultados de benchmarks de capacidades (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 4,3 GB en disco; la model card indica que la variante 8-bit cabe en equipos con 16 GB de memoria unificada con contexto de 32K.
- GPU recomendadas: hardware Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio) con memoria unificada de 16 GB, 24 GB, 36 GB, 48 GB, 64 GB, 128 GB o 256 GB, según la tabla de la model card.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-4B-Flash-MLX-8bit (este) | 4B (nominal, sin verificar) | 32K | MLX safetensors 8-bit | Apache 2.0 | Variante 8-bit de alta fidelidad (KL 0,0014) |
| Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit | 4B (nominal, sin verificar) | 32K | MLX safetensors 4-bit | Apache 2.0 | Variante 4-bit OBS, 2,32 GB, KL 0,050 |
| adventists-ai/Sophon-Realtime-4B-Flash | 4B (nominal, sin verificar) | no disponible | no disponible | no disponible | Modelo base en BF16 referenciado en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; al ser un modelo de 4B parámetros, es esperable un mayor riesgo que en modelos de mayor tamaño, pero no hay datos publicados en la información disponible.
- Limitaciones de contexto o idioma: la ventana de contexto es de 32K tokens según la model card; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base adventists-ai/Sophon-Realtime-4B-Flash, no documentada en la información disponible.
- El formato MLX limita su ejecución a hardware Apple Silicon; no es directamente compatible con GPUs NVIDIA ni con ecosistemas como vLLM o llama.cpp.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se han publicado benchmarks de capacidades (razonamiento, código, matemáticas), por lo que la evaluación de calidad se limita a métricas de fidelidad de cuantización.
- El modelo tiene 0 likes y 249 descargas en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-8bit
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Sophon-Realtime-4B-Flash-MLX-4bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/sophon-realtime-4b-flash-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
