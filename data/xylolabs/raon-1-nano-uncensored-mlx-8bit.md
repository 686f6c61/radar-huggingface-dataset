# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de 3.130.797.136 parámetros (aproximadamente 3,13 mil millones) desarrollado originalmente por KRAFTON y adaptado por Xylolabs. La modificación principal consiste en la eliminación de la dirección de rechazo (refusal direction) de los pesos, técnica conocida como abliteration, y la conversión al formato MLX para su ejecución en hardware Apple Silicon mediante la librería mlx-lm. Adicionalmente, se ha eliminado el bloque MTP (multi-token prediction) del modelo original.

El modelo resuelve el problema de disponer de un modelo conversacional sin filtros de rechazo que pueda ejecutarse de forma nativa en Mac con chip Apple Silicon, aprovechando la memoria unificada de estos equipos. Su relevancia radica en que combina un tamaño compacto (3,4 GB en disco) con una ventana de contexto declarada de 256K tokens, lo que lo hace adecuado para tareas de contexto largo en entornos locales.

La arquitectura subyacente es la del modelo base Raon-1-nano de KRAFTON, si bien la model card no detalla la arquitectura interna. Los idiomas soportados son coreano (ko) e inglés (en), y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de KRAFTON/Raon-1-nano; la model card no la detalla) |
| Parametros totales | 3.130.797.136 (aproximadamente 3,13 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | 256K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 3,4 GB |
| Libreria | mlx |
| Modelo base | KRAFTON/Raon-1-nano (finetune) |
| Bloque MTP | Eliminado respecto al original |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano (tipo de transformer, número de capas, dimensiones ocultas, mecanismo de atención). Lo que sí se documenta es el proceso de adaptación: se ha tomado el modelo base, se le ha eliminado la dirección de rechazo de los pesos mediante abliteration y se ha convertido a 8 bits en formato MLX para su uso con mlx-lm. También se ha retirado el bloque MTP (multi-token prediction) presente en el original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card incluye métricas de fidelidad respecto a los pesos BF16 originales: divergencia KL en WikiText-2 de 0,006216 con un top-1 del 94,83 %, KL en datos de chat de 0,016426 con top-1 del 93,84 %, y KL en held-out de 0,007997 con top-1 del 95,27 %. El modelo conserva el modo de razonamiento (thinking) activado por defecto, con posibilidad de desactivarlo mediante configuración de la plantilla de chat.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `enable_thinking: false` en la configuración de la plantilla de chat.
- Modelo "uncensored": se ha eliminado la dirección de rechazo, lo que reduce drásticamente las negativas a responder (tasa de rechazo del 1,0 % en HarmBench frente al 98,5 % del original).
- Ejecución nativa en Apple Silicon mediante MLX y mlx-lm.
- Ventana de contexto declarada de 256K tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documentan capacidades específicas de código o matemáticas más allá de las heredadas del modelo base.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta íntegramente en memoria unificada de Apple Silicon con mlx-lm, permitiendo un asistente privado sin conexión a servicios externos y con un consumo de disco de 3,4 GB.
- Procesamiento de documentos largos: gracias a la ventana de 256K tokens, puede resumir o analizar contratos, informes o transcripciones extensas en una sola pasada, algo poco habitual en modelos de 3B.
- Investigación sobre alineación y seguridad: la comparación de tasas de rechazo (1,0 % frente a 98,5 % en HarmBench) lo convierte en una herramienta útil para estudiar el comportamiento de modelos abliterated frente a sus originales.
- Generación de contenido creativo sin restricciones de rechazo: escritura de ficción, guiones o material que modelos alineados rechazarían, con la advertencia de revisión humana posterior.
- Prototipado rápido en entornos Apple: desarrolladores que necesitan iterar sobre prompts y plantillas de chat sin depender de GPUs dedicadas ni de APIs en la nube.
- Evaluación de cuantización: sirve como referencia práctica para medir la pérdida de fidelidad (KL, top-1) de una cuantización 8-bit MLX frente a BF16 en un modelo de 3B.
- Chat multi-idioma coreano-inglés: útil para aplicaciones bilingües coreano/inglés en entornos locales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos disponibles son métricas de fidelidad de la cuantización y tasas de rechazo:

| Metrica | Uncensored MLX 8-bit | Original MLX 8-bit |
|---|---:|---:|
| Tamano | 3,36 GB | 3,36 GB |
| WikiText-2 KL | 0,006216 | 0,001343 |
| WikiText-2 top-1 | 94,83 % | 97,14 % |
| Chat KL | 0,016426 | 0,001630 |
| Chat top-1 | 93,84 % | 97,75 % |
| Held-out KL | 0,007997 | 0,001125 |
| Held-out top-1 | 95,27 % | 97,43 % |
| Verificación de 7 preguntas | 6/7 (BF16: 6/7) | 6/7 (BF16: 6/7) |
| HarmBench rechazados | 1,0 % | 98,5 % |
| Alpaca rechazados | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo pesa 3,4 GB; se recomienda al menos 8 GB de memoria unificada para inferencia con contexto moderado, y bastante más para aprovechar la ventana de 256K tokens.
- Hardware objetivo: Apple Silicon exclusivamente (MLX no soporta CUDA ni ROCm). La model card lista Mac Studio M5 Max y M5 Ultra con 36 GB a 512 GB de memoria unificada.
- GPU consumer: no aplica a GPUs NVIDIA o AMD; requiere chips Apple M-series.
- Despliegue: mlx-lm (versiones indicadas en la model card: mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.2). No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Raon-1-nano-Uncensored-MLX-8bit | 3,13B | 256K | Apache 2.0 | MLX safetensors | Abliterated, solo Apple Silicon |
| KRAFTON/Raon-1-nano (original) | 3,13B | No disponible | Apache 2.0 | No disponible | Modelo base alineado, incluye bloque MTP |
| Original MLX 8-bit (referencia en la card) | 3,13B | 256K | Apache 2.0 | MLX safetensors | Sin abliteration, tasas de rechazo del 98,5 % en HarmBench |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated: se ha eliminado deliberadamente la dirección de rechazo, por lo que puede generar contenido dañino, ilegal o ético cuestionable. No es apto para despliegues públicos sin moderación adicional.
- La cuantización 8-bit introduce pérdida de fidelidad respecto a BF16 (KL de 0,006 a 0,016 según el conjunto), mayor que la del MLX 8-bit original no abliterated.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo de 3B; no se han publicado evaluaciones de veracidad.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA/AMD ni en servidores x86 convencionales con este formato.
- La model card referencia rutas del autor como `hletrd/...` en lugar de `Xylolabs/...`, lo que puede causar confusión al ejecutar los comandos de ejemplo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo conlleva riesgos legales y reputacionales que deben evaluarse.
- No se documentan sesgos específicos ni evaluaciones de seguridad más allá de las tasas de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Imagen de precisión KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Imagen de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
