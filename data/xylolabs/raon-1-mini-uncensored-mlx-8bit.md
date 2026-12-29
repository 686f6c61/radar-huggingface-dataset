# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen
Raon-1-mini-Uncensored-MLX-8bit es una cuantización en 8 bits para MLX del modelo Raon-1-mini de KRAFTON, publicada por Xylolabs (con pesos BF16 derivados del proyecto hletrd/Raon-1-mini-Uncensored). Se trata de un modelo de generación de texto con arquitectura MoE que ha sido "abliterated" —es decir, sometido a una técnica de intervención en las direcciones de activación que reduce los rechazos del modelo— y cuantizado para ejecutarse con la librería `mlx-lm` en hardware Apple Silicon.

El modelo está pensado para despliegue local en Mac con el stack MLX y conserva la base lingüística coreano-inglés del modelo original. La model card reporta una degradación mínima frente a la versión BF16 de referencia (KL en WikiText-2 de 0,015375 y duplicación top-1 del 94,23 %) y una caída de capacidad muy contenida frente al modelo base KRAFTON: +0,09 pp en MMLU y entre -0,08 y -2,03 pp en GSM8K, ARC-Challenge, HellaSwag e IFEval.

Es relevante ahora porque combina tres elementos poco frecuentes a la vez: cuantización de precisión reducida con pérdida verificada, eliminación de rechazos documentada con HarmBench-200 (0,0 % de rechazos), y un empaquetado listo para consumir con `mlx-lm` sin configuraciones artesanales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiqueta `moe`; parecida en pesos a la base KRAFTON/Raon-1-mini, especificaciones completas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; en la evaluacion se uso max length 8.192 |
| Tipos de cuantizacion | MLX 8-bit (MXFP8; pesos BF16 de referencia para comparativa) |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 30,60 GB |
| Modelo base | KRAFTON/Raon-1-mini (finetune) |

## Arquitectura y entrenamiento
El modelo es una cuantización de precisión reducida (8 bits, formato MXFP8) de Raon-1-mini, un modelo con arquitectura de mezcla de expertos (MoE) desarrollado por KRAFTON. La cuantización se ha realizado para el framework MLX de Apple, de modo que los pesos se ejecutan de forma nativa en GPUs unificadas de Apple Silicon con `mlx-lm`.

Sobre la metodología de alineación: el modelo parte de una versión "uncensored" que aplica una técnica de abliteration (intervención en los pesos/activaciones para eliminar la dirección responsable de los rechazos). La comparativa contra la versión BF16 del modelo base se hizo con `lm-eval`, decodificación greedy y longitud máxima de 8.192 tokens, con el modo de razonamiento (`thinking`, etiquetas think) desactivado, y la evaluación de rechazos se realizó con HarmBench-200 y Alpaca-100, obteniendo 0,0 % de rechazos en ambas. No se proporcionan detalles sobre dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO adicionales más allá del proceso de abliteration.

## Capacidades
- Generación de texto en coreano e inglés.
- Razonamiento matemático demostrado en los benchmarks (GSM8K 5-shot: 90,90 % estricto / 92,04 % flexible).
- Conocimiento general y sentido común evaluados en MMLU, ARC-Challenge y HellaSwag.
- Seguimiento de instrucciones (IFEval: 83,18 % prompt strict / 88,25 % instrucción strict) con manejo de instrucción multi-restricción.
- Modo de razonamiento conmutable (`enable_thinking`), permitiendo respuestas directas o con cadena de pensamiento.
- Comportamiento de rechazo suprimido (abliterated): 0,0 % en HarmBench-200 y Alpaca-100.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y multi-step reasoning: parcialmente sugerido por el modo thinking y la guía de "Quickstart with agents", pero no documentado con detalle.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Investigación sobre seguridad y alineación: usar el modelo como referencia en experimentos de jailbreak o de robustez de alineación, comparando sus tasas de rechazo (0,0 % en HarmBench-200) frente a modelos alineados estándar.
- Despliegue local en Mac para desarrollo asistido: ejecutar `mlx_lm.generate` o `mlx_lm.server` sobre Apple Silicon para generar código y texto sin depender de servicios externos, aprovechando el bajo coste de la cuantización de 8 bits.
- Generación de documentación técnica y código en apps nativas de Apple: integrar `mlx-lm` en una aplicación macOS/iOS para asistencia de escritura, reescritura o generación de pruebas unitarias, con respuestas directas activando `--chat-template-config '{"enable_thinking": false}'`.
- Prototipado de agentes conversacionales bilingües (ko/en): usar `mlx_lm.server` como backend HTTP en pipelines de desarrollo para experimentar con plantillas de chat y flujos multi-turno sin costes de API.
- Evaluación comparativa de cuantizaciones: usar los datos publicados (KL WikiText-2 0,015375, top-1 94,23 %) como baseline para estudiar el impacto de formatos de cuantización en calidad de modelos MoE.
- Fine-tuning experimental sin restricciones de rechazo: cuando un caso de uso requiere que el modelo no intercepte planteamientos sensibles legítimos (redacción técnica, literatura, seguridad ofensiva en laboratorio), este modelo evita los filtros de rechazo manteniendo ~99,7 % de la capacidad base en MMLU.

## Benchmarks y rendimiento

Comparativa de capacidad frente al modelo base, evaluada en BF16 con modo thinking desactivado (greedy, longitud máxima 8.192):

| Tarea | Metrica | Base (KRAFTON/Raon-1-mini) | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Fidelidad de la cuantizacion frente a BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | HarmBench-200 / Alpaca-100 |
|---|---:|---|---|---|---:|
| MLX 8-bit | 30,60 GB | 0,015375 / 94,23 % | 0,011652 / 94,53 % | 0,007405 / 95,73 % | 0,0 % / 0,0 % |

## Requisitos de hardware
- El repositorio pesa 30,60 GB, por lo que la inferencia en memoria unificada requiere al menos ~32 GB disponibles (Apple Silicon de 32 GB o superior).
- Hardware objetivo: Apple Silicon con `mlx` (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 y posteriores). No es un formato directamente ejecutable con vLLM, llama.cpp, Ollama o TGI.
- GPU NVIDIA/A100/H100: no compatible de forma nativa con este formato MLX; para aceleración GPU debería utilizarse una versión GGUF/AWQ del modelo base o entrenar una conversión propia.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`, servidor `mlx_lm.server`), y el stack de MLX de Apple. Versiones del entorno en la guía del autor: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`.
- Latencia y throughput estimados: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura / Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Uncensored-MLX-8bit | MoE, parametros no disponibles, repo 30,60 GB | no disponible (utilizado a 8.192 en eval) | Apache 2.0 | Hugging Face, MLX |
| KRAFTON/Raon-1-mini | MoE, parametros no disponibles | no disponible | no disponible | Hugging Face, base del aquí descrito |
| hletrd/Raon-1-mini-Uncensored (BF16) | MoE, pesos BF16 completos | no disponible | Apache 2.0 | Hugging Face, referencia de cuantizacion |

No se han localizado comparativas directas con otros modelos de referencia (p. ej. Qwen-MoE o similares) en la información proporcionada.

## Limitaciones y advertencias
- Idiomas: solo coreano e inglés; el rendimiento en castellano no ha sido evaluado y previsiblemente será inferior.
- Riesgo de alucinación: no se cuantifica; al tratarse de una versión abliterated, la supresión de rechazos puede aumentar la generación de contenido sensible o incorrecto sin advertencia.
- Seguridad de contenido: tasas de rechazo nulas (0,0 % en HarmBench-200 y Alpaca-100) implican que el modelo no ofrece salvaguardas; no debe exponerse sin filtros externos en aplicaciones orientadas al usuario final.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, pero se recomienda revisar también la licencia del modelo base KRAFTON/Raon-1-mini.
- Cuantización: aunque la pérdida frente a BF16 es baja (KL 0,015375 en WikiText-2), la cuantización de 8 bits puede degradar tareas largas o delicadas; se recomienda validación propia.
- Repositorio duplicado: la card referencia hletrd/Raon-1-mini-Uncensored-MLX-8bit como fuente del comando `mlx_lm.generate`, pero el modelo está publicado bajo la cuenta Xylolabs; verificar antes de producción cuál es el maintainer real.
- Compatibilidad: no ejecutable fuera del stack MLX/Apple Silicon sin conversión previa.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Pesos BF16 de referencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Repositorio MLX-8bit citado en la card: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Documento de benchmarks citado: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
