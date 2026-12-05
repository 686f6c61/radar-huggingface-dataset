# Xylolabs/Raon-1-nano-MLX-4bit

## Resumen

Raon-1-nano MLX 4-bit es una conversión cuantizada a 4 bits del modelo KRAFTON/Raon-1-nano, realizada por Xylolabs para su uso con la librería MLX en hardware Apple Silicon. El modelo base lo desarrolla KRAFTON y esta variante está pensada para ejecutar inferencia local en Macs con chip M-series, reduciendo el peso de los pesos originales a unos 2,18 GB frente a los 3,36 GB de la versión de 8 bits.

El modelo cuenta con 3.130.797.136 parámetros totales y está orientado a generación de texto y conversación, con soporte para coreano e inglés. La conversión elimina el bloque MTP (multi-token prediction) del modelo original y aplica cuantización de 4 bits específica para MLX, con una pérdida de fidelidad respecto a BF16 medida en divergencia KL de 0,011911 sobre WikiText-2.

Su relevancia actual radica en que permite desplegar un modelo de más de 3.000 millones de parámetros en memoria unificada de Macs de gama alta con una ventana de contexto declarada de hasta 256K tokens, manteniendo una fidelidad del 93,53% en top-1 frente a BF16, muy superior al 4-bit GPTQ de KRAFTON (80,32%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (conversión del modelo base KRAFTON/Raon-1-nano, sin bloque MTP) |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existe también una variante de 8 bits en Xylolabs/Raon-1-nano-MLX-8bit |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería mlx |

## Arquitectura y entrenamiento

La ficha disponible corresponde a una conversión, no a un entrenamiento. Xylolabs toma los pesos de KRAFTON/Raon-1-nano, los convierte al formato de MLX para `mlx-lm` y elimina el bloque MTP (multi-token prediction). No se especifican en la información proporcionada detalles sobre la arquitectura interna del modelo base (tipo de atención, número de capas, composición del dataset, tokens de entrenamiento ni si hubo RLHF/DPO).

La innovación técnica destacable de esta variante es la cuantización a 4 bits optimizada para MLX, que según la model card reduce la divergencia KL frente a BF16 de 0,0245 a 0,0119 (WikiText-2) tras una actualización de pesos del 2 de diciembre de 2026. El modelo conserva el modo de razonamiento (thinking) del original por defecto, y la model card indica que puede desactivarse mediante la configuración de la plantilla de chat. El modelo base soporta una ventana de contexto de hasta 256K tokens.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Modo de razonamiento (thinking) activado por defecto; desactivable con la opción de plantilla de chat `enable_thinking: false`.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Soporte de contexto largo: hasta 256K tokens según la tabla de hardware de la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni otras modalidades.
- Capacidades multilingües limitadas a coreano e inglés.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno directamente en memoria unificada de un Mac Studio, sin depender de servicios en la nube, gracias a su tamaño de 2,18 GB en 4 bits.
- Procesamiento de documentos largos en coreano e inglés: con hasta 256K tokens de contexto, es adecuado para resumir o consultar contratos, informes o documentación extensa en local.
- Prototipado de aplicaciones de razonamiento: el modo thinking por defecto permite experimentar con cadenas de razonamiento en tareas de análisis, y desactivarlo reduce la latencia cuando no se necesita.
- Desarrollo y pruebas en entornos sin GPU dedicada: al ejecutarse sobre MLX en Apple Silicon, sirve para validar pipelines de generación de texto en portátiles y equipos de escritorio Mac.
- Generación de contenido bilingüe coreano-inglés: útil para equipos que trabajan con documentación o comunicación en ambos idiomas y necesitan un modelo que cubra las dos lenguas.
- Evaluación comparativa de cuantizaciones: la model card aporta métricas de KL y top-1 frente a BF16 y frente al 4-bit GPTQ de KRAFTON, lo que lo convierte en un buen caso de estudio para medir el impacto de la cuantización en MLX.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización (KL y top-1 frente a BF16), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,36 GB | 0,001343 | 97,14% | 0,001630 | 97,75% | 0,001125 | 97,43% |
| MLX 4-bit | 2,18 GB | 0,011911 | 93,53% | 0,025136 | 92,88% | 0,010451 | 94,06% |
| KRAFTON 4-bit GPTQ | 1,81 GB | 0,107279 | 80,32% | 0,130774 | 82,63% | 0,098860 | 81,16% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,18 GB para los pesos en 4 bits; 3,36 GB para la variante de 8 bits. La memoria total necesaria depende del contexto (hasta 256K tokens) y del runtime de MLX.
- Hardware objetivo: Apple Silicon. La model card recomienda Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36 GB o más de memoria unificada, y Mac Studio M5 Ultra con 96 GB o más.
- Cabe en GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD; el formato es MLX, específico de Apple Silicon. No se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `mlx-lm` (versiones indicadas: mlx 0.32.4, mlx-lm 0.32.2, transformers 5.20.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-MLX-4bit | 3.130.797.136 | 256K (según model card) | 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Raon-1-nano-MLX-8bit | 3.130.797.136 | 256K (según model card) | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| KRAFTON/Raon-1-nano (4-bit GPTQ) | 3.130.797.136 | no disponible | 4 bits GPTQ | Apache 2.0 (modelo base) | Hugging Face |
| KRAFTON/Raon-1-nano (BF16) | 3.130.797.136 | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos alternativos de otros desarrolladores con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos; al ser una conversión del modelo base, hereda los sesgos de KRAFTON/Raon-1-nano, no evaluados en esta ficha.
- Riesgo de alucinación no cuantificado en la información disponible; es un modelo de 3.000 millones de parámetros, por lo que cabe esperar una fiabilidad inferior a modelos de mayor tamaño en tareas de conocimiento factual.
- Idiomas limitados a coreano e inglés; no se garantiza un rendimiento adecuado en castellano u otras lenguas.
- La cuantización a 4 bits introduce una pérdida medible frente a BF16 (KL 0,011911 en WikiText-2, top-1 93,53%), superior a la de 8 bits; para tareas sensibles a la fidelidad conviene usar la variante de 8 bits.
- El modelo está atado al ecosistema MLX y Apple Silicon; no es desplegable directamente en GPU NVIDIA sin conversión adicional.
- La conversión elimina el bloque MTP del modelo original, lo que puede afectar a funcionalidades asociadas a ese bloque en el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de KRAFTON incluidos en `NOTICE` y `LICENSES/`.
- El modelo piensa por defecto (etiquetas think); en producción conviene desactivar el modo thinking si la latencia es crítica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante 8 bits: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
