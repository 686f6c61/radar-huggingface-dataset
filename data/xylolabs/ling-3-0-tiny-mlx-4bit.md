# Xylolabs/Ling-3.0-tiny-MLX-4bit

## Resumen

Ling-3.0-tiny-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecución en Apple Silicon (macOS). El modelo base pertenece a la familia Ling 3.0 de inclusionAI y utiliza una arquitectura híbrida identificada como `bailing_hybrid`, orientada a generación de texto conversacional. La versión cuantizada ocupa 5,521 GB en disco y está pensada para setups con memoria limitada, manteniendo una ventana de contexto de 32K según la model card.

La relevancia de esta ficha radica en que permite ejecutar un modelo del ecosistema Ling 3.0 localmente en equipos Apple con 16 GB de memoria unificada o más, sin depender de GPUs NVIDIA ni de servicios en la nube. La model card publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat y prosa de validación), lo que facilita evaluar el impacto de la cuantización a 4 bits. La licencia MIT y el tamaño reducido lo hacen adecuado para prototipado y despliegues en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `bailing_hybrid` (tag de arquitectura); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros en Hugging Face figura sin verificar; no se infiere de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4,5 bpw); existen también variantes 8-bit, 6-bit y 3-bit de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `mlx`, `custom_code`) |
| Tamano del repositorio | 5,5 GB (fichero cuantizado de 5,521 GB) |
| Modelo base | inclusionAI/Ling-3.0-tiny (revisión `9a98e35f`) |
| Libreria / runtime | mlx / ml-explore/mlx-lm |

## Arquitectura y entrenamiento

La model card identifica el modelo base con la arquitectura `bailing_hybrid` y lo etiqueta como generación de texto conversacional. No se proporcionan en la información disponible detalles sobre el número de capas, la composición exacta de la hibridación, el número de tokens de entrenamiento ni el uso de RLHF o DPO. El proceso de cuantización lo realiza Xylolabs en formato MLX a 4 bits (por debajo de 4,5 bits por peso), con una variante de referencia en BF16 para medir la degradación.

La innovación destacable de esta publicación es el conjunto de métricas de fidelidad frente a la referencia BF16: divergencia KL media y acuerdo top-1 por token en WikiText-2, chat y prosa de validación, además de una comprobación de respuestas (6/7). Estos datos permiten cuantificar el coste de calidad de la cuantización a 4 bits: KL de 0,061203 en WikiText-2 y acuerdo top-1 del 89,65%, frente a KL de 0,011073 y 95,44% en la variante de 8 bits.

## Capacidades

- Generación de texto conversacional y multi-turno (pipeline `text-generation`).
- Ventana de contexto de 32K tokens para conversaciones o documentos moderadamente largos.
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- Cuantización de 4 bits optimizada para memoria limitada (por debajo de 4,5 bpw).
- No hay evidencia en la información disponible de soporte de tool calling, modo thinking, visión, audio ni capacidades de agente.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en macOS: con 32K de contexto y 5,5 GB de pesos, puede gestionar conversaciones multi-turno o resumir documentos en un MacBook Air de 16 GB sin salida a la nube.
- Prototipado de chatbots sin GPU NVIDIA: el runtime MLX permite desarrollar y probar flujos conversacionales en Apple Silicon antes de pasar a un despliegue en servidor.
- Privacidad de datos en cliente: al ejecutarse íntegramente local, es adecuado para aplicaciones que no pueden enviar texto a APIs externas.
- Generación de texto offline en herramientas de escritorio: integración en editores, notas o utilidades de Mac mediante `mlx_lm.generate` o la API de mlx-lm.
- Evaluación comparativa de cuantizaciones: la model card publica KL y acuerdo top-1 frente a BF16, lo que permite decidir entre 3, 4, 6 u 8 bits según la memoria disponible y la tolerancia a pérdida de calidad.
- Servicio de inferencia de bajo coste en Mac mini o Mac Studio: el modelo cabe con 32K de contexto en configuraciones desde 16 GB hasta 256 GB de memoria unificada, habilitando despliegues pequeños sin hardware dedicado de IA.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16 (divergencia KL media y acuerdo top-1), no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta ficha) | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% | 6/7 |
| MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% | 6/7 |
| MLX 6-bit | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% | 6/7 |
| MLX 3-bit | 4,062 | 0,189333 | 81,98% | 0,090432 | 87,89% | 0,130691 | 83,74% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 5,521 GB en formato 4-bit; la tabla de la model card indica que la variante de 4 bits cabe con contexto de 32K en MacBook Air o Mac mini con 16 GB de memoria unificada, y en configuraciones de 24, 36, 48, 64, 128 y 256 GB.
- GPU: el formato está orientado a Apple Silicon (MLX). No hay soporte documentado para GPUs NVIDIA, AMD ni aceleradores x86 en esta publicación.
- GPU de consumo: sí, cabe en equipos Apple de consumo con 16 GB o más de memoria unificada; no aplica a GPUs dedicadas al no ser un formato para ellas.
- Despliegue: `ml-explore/mlx-lm` (`mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-4bit --prompt "Hello"`). No se documenta vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación con las otras cuantizaciones de la misma familia publicadas por Xylolabs:

| Modelo | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Licencia | Runtime |
|---|---:|---:|---:|---|---|
| Ling-3.0-tiny-MLX-4bit | 5,521 | 0,061203 | 89,65% | MIT | mlx |
| Ling-3.0-tiny-MLX-6bit | 6,607 | 0,016817 | 94,14% | MIT | mlx |
| Ling-3.0-tiny-MLX-8bit | 8,868 | 0,011073 | 95,44% | MIT | mlx |
| Ling-3.0-tiny-MLX-3bit | 4,062 | 0,189333 | 81,98% | MIT | mlx |

La variante de 4 bits representa un compromiso entre la 3-bit (más pequeña pero con pérdida de calidad notable: KL 0,189333 frente a 0,061203) y las de 6 y 8 bits (mayor fidelidad pero 1,1 GB y 3,3 GB más de memoria, respectivamente). No hay información disponible sobre modelos comparables ajenos a esta familia.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la salida frente al BF16 de referencia: KL de 0,061203 en WikiText-2 y acuerdo top-1 del 89,65%. Para tareas sensibles a fidelidad conviene considerar 6 u 8 bits.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir VRAM ni tamaño real del modelo base.
- La model card no documenta idiomas soportados; no se puede asumir cobertura multilingüe.
- No hay evidencia de soporte de tool calling, function calling, visión o agentes.
- Requiere código personalizado (`custom_code`) del modelo base; la compatibilidad depende de la versión de `mlx-lm` instalada.
- Al ser un modelo de generación de texto, existe riesgo de alucinación; no se documentan técnicas específicas de mitigación.
- Licencia MIT en la publicación cuantizada, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny antes de uso comercial.
- No se dispone de sesgos documentados ni de evaluación de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
