# Xylolabs/Kolibri-1.1-MLX-8bit

## Resumen

Kolibri-1.1-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Aleph-Alpha/Kolibri-1.1, publicada por Xylolabs. Se trata de un modelo de generación de texto con arquitectura de mezcla de expertos (MoE) de aproximadamente 75.100 millones de parámetros totales, orientado a conversación y generación de texto en alemán e inglés. El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería `mlx-lm`, lo que lo convierte en una opción relevante para desarrolladores que trabajan en Mac con memoria unificada.

El interés principal de esta ficha radica en que permite ejecutar un modelo de gran tamaño en equipos de sobremesa de Apple sin necesidad de GPUs dedicadas, sacrificando algo de precisión frente a los pesos originales en BF16 pero manteniendo una fidelidad alta. La model card reporta métricas de divergencia KL y acuerdo top-1 frente al modelo original, lo que facilita evaluar el impacto de la cuantización.

La licencia es Apache 2.0, con los términos adicionales del modelo original, y el repositorio ocupa 79,9 GB. Es relevante ahora porque el ecosistema MLX está madurando y este tipo de conversiones permite desplegar modelos MoE grandes en entornos locales de desarrollo e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (según tags del modelo base) |
| Parametros totales | 75.112.646.912 (~75,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según tabla de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); existe también una variante 4-bit de Xylolabs |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 (con términos del modelo original) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Kolibri-1.1 es un modelo de mezcla de expertos (MoE) según las etiquetas del repositorio. Esta conversión mantiene la arquitectura del modelo original y aplica cuantización a 8 bits en formato MLX, sin reentrenamiento. El número de parámetros activos por token, el número total de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO no se detallan en la información proporcionada.

La innovación técnica destacable de esta publicación es la cuantización en MLX con métricas de fidelidad publicadas frente a los pesos originales en BF16: divergencia KL y acuerdo top-1 en cuatro conjuntos de evaluación (WikiText-2, chat, held-out y alemán). Esto permite comparar objetivamente la pérdida de calidad respecto a otras cuantizaciones de terceros incluidas en la misma tabla.

## Capacidades

- Generación de texto y conversación multi-turno en alemán e inglés.
- Razonamiento y generación de contenido general (capacidades específicas del modelo base no detalladas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a alemán e inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos sin truncar en aplicaciones de escritorio sobre Apple Silicon.
- Procesamiento de documentos largos en alemán e inglés: con 256K tokens de contexto, es adecuado para resumir o analizar contratos, informes o documentación técnica extensa en estos idiomas.
- Desarrollo y prototipado en entornos sin GPU dedicada: al ejecutarse con `mlx-lm` en memoria unificada de Mac Studio, permite iterar en investigación sin infraestructura de GPU.
- Generación de texto asistida en flujos de trabajo de oficina: redacción y reescritura de contenido en alemán e inglés con despliegue local que evita enviar datos a servicios externos.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten usar esta conversión como referencia para estudiar el impacto de la cuantización 8-bit frente a 4-bit y 3-bit en un modelo MoE grande.
- Investigación en eficiencia de inferencia: sirve como banco de pruebas para medir throughput y latencia de modelos MoE de ~75B en hardware Apple con MLX.
- Chatbot de soporte interno en empresas germanoparlantes: despliegue local con licencia Apache 2.0 que facilita el cumplimiento de requisitos de soberanía de datos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de la cuantización frente a los pesos originales en BF16:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Alemán KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 43,61 GB | 0,049350 | 91,22% | 0,041060 | 92,37% | 0,047258 | 90,35% | 0,036535 | 91,77% |
| MLX 8-bit | 79,85 GB | 0,037269 | 92,94% | 0,030178 | 94,04% | 0,034909 | 92,49% | 0,024459 | 93,47% |
| tobiasoberrauch 4-bit | 42,32 GB | 0,102405 | 87,35% | 0,082104 | 87,94% | 0,090343 | 86,84% | 0,077975 | 87,78% |
| here-be-dragons-ai 3-bit | 33,91 GB | 0,088033 | 87,83% | 0,067178 | 89,76% | 0,092919 | 87,06% | 0,071288 | 88,12% |

La cuantización MLX 8-bit presenta la menor divergencia KL y el mayor acuerdo top-1 de la tabla en todos los conjuntos evaluados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 79,9 GB para los pesos en 8-bit, más overhead de contexto y activaciones.
- Hardware recomendado según la model card: Mac Studio M5 Ultra con 96 GB o más de memoria unificada; también Mac Studio M5 Max con 128 GB.
- La variante 4-bit (43,6 GB) cabe en Mac Studio M5 Max con 64 GB de memoria unificada.
- No está pensado para GPUs NVIDIA ni consumer GPU convencionales: el formato MLX es específico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 indicada en la model card) mediante `mlx_lm.generate` y `mlx_lm.chat`, con `--trust-remote-code`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Plataforma |
|---|---|---|---|---|---|
| Kolibri-1.1-MLX-8bit (este) | ~75,1B | 256K | 79,85 GB | Apache 2.0 | Apple Silicon (MLX) |
| Kolibri-1.1-MLX-4bit (Xylolabs) | ~75,1B | 256K | 43,61 GB | Apache 2.0 | Apple Silicon (MLX) |
| tobiasoberrauch 4-bit | no disponible | no disponible | 42,32 GB | no disponible | no disponible |
| here-be-dragons-ai 3-bit | no disponible | no disponible | 33,91 GB | no disponible | no disponible |

Las alternativas comparables disponibles son otras cuantizaciones del mismo modelo base; no se dispone de información sobre modelos de otros autores con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta alemán e inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- La cuantización a 8 bits introduce una pérdida medible de fidelidad frente a BF16 (KL de 0,024 a 0,037 según el conjunto), mayor que cero aunque menor que en las alternativas 4-bit y 3-bit.
- Riesgo de alucinación: inherente a los modelos generativos; no se detallan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0, pero sujeta a los términos del modelo original Aleph-Alpha/Kolibri-1.1; conviene revisar dichos términos antes de uso comercial.
- Dependencia de hardware Apple Silicon: no es desplegable en GPUs NVIDIA ni en infraestructura x86 convencional sin reconversión.
- Requiere `--trust-remote-code` en `mlx-lm`, lo que implica ejecutar código del repositorio; conviene auditar el contenido antes de usarlo en producción.
- El contexto de 256K exige memoria adicional significativa más allá de los 79,9 GB de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Variante 4-bit de Xylolabs: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
