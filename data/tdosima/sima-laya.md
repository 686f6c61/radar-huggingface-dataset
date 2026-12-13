# TDoSiMa/sima-laya

## Resumen

Sima-laya es un conjunto de checkpoints del modelo de decisión Laya, desarrollado por Convai Innovations y compilado por TDoSiMa para el acelerador MLSoC Modalix de SiMa.ai. Laya es un modelo de "Sistema 1": un encoder basado en ModernBERT-large (o mmBERT-base en la variante multilingüe) con una cabeza de decisión que responde a una pregunta tipada sobre un texto en un único paso forward. En lugar de generar texto libre, elige una de varias opciones, puntúa en una escala o responde sí o no.

La relevancia de esta publicación es que traslada un modelo de decisión a hardware de borde (edge) con latencias muy bajas: unos 19,5 ms por decisión con 128 tokens en la variante general en BF16, y 8,1 ms en la multilingüe. Cada grafo compilado es una única etapa del MLA, sin capas en CPU, lo que permite desplegar decisiones tipadas directamente en la placa Modalix sin depender de PyTorch ni de ONNX Runtime.

El repositorio ocupa 20,7 GB e incluye cinco carpetas con distintas variantes: general (BF16 e INT8), typed-decisions, multilingual y dino (esta última con la cabeza de decisión ajustada para un juego de navegador). La licencia es Apache-2.0 y los pesos se distribuyen en formatos propietarios del runtime (`.elf`, `.bf16`, `.f32`), no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large; mmBERT-base en la variante multilingüe) con cabeza de decisión |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1024 tokens según la variante y el grafo compilado (128, 256, 512 o 1024) |
| Tipos de cuantizacion | BF16 (pesos y activaciones); A_BF16_W_INT8 (activaciones BF16, pesos INT8) en la variante general-int8 |
| Idiomas soportados | no disponible (la variante multilingual usa mmBERT-base, pero no se detallan los idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ELF compilado para MLA (`.elf`), tablas de embeddings en `.bf16`, cola de la cabeza de activación en `.f32`, tokenizer.json y JSON de configuración |

## Arquitectura y entrenamiento

Laya es un modelo de decisión de tipo "System-1": un encoder (ModernBERT-large en las variantes general y typed-decisions, mmBERT-base en la multilingüe) seguido de una cabeza de decisión que responde a una pregunta tipada en un solo paso forward. La pregunta se estructura como un objeto JSON con un tipo (por ejemplo `noul` para sí/no) e instrucciones, y el modelo devuelve una opción, una puntuación o un sí/no. No se trata de un modelo generativo autoregresivo, sino de un clasificador condicionado por la pregunta.

Los checkpoints han sido compilados sin reentrenamiento para el MLA del MLSoC Modalix: cada grafo es una única etapa del MLA, sin capas en CPU. La tabla de embeddings se consulta en CPU y la última capa de la cabeza de activación también se ejecuta en CPU. La excepción es la variante `dino`, cuya cabeza de decisión se ajustó sobre el checkpoint inglés para un juego de navegador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Decisión tipada sobre texto: selección entre opciones, puntuación en una escala y respuesta sí/no.
- Respuesta en un único paso forward, sin generación autoregresiva.
- Soporte de preguntas estructuradas en JSON con tipo e instrucciones.
- Variante multilingüe basada en mmBERT-base.
- Variante `typed-decisions` con grafos hasta 1024 tokens.
- Variante `dino` especializada en estados de un juego de navegador.
- No incluye tool calling, function calling, agentes, visión ni audio.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar un mensaje entrante como problema de facturación, incidencia técnica o consulta general mediante una pregunta tipada, con latencia de 19,5 ms a 128 tokens en la placa Modalix.
- Moderación de contenido en el borde: decidir sí/no sobre si un texto cumple una política concreta, ejecutando el modelo localmente sin enviar datos a la nube.
- Triaje de correos electrónicos: puntuar la urgencia o la categoría de un correo en una sola pasada, adecuado para bandejas de entrada con gran volumen.
- Control de calidad en pipelines de datos: validar si un fragmento de texto cumple un criterio definido (por ejemplo, si es una pregunta real o una afirmación) antes de incorporarlo a un dataset.
- Asistencia en juegos o interfaces interactivas: la variante `dino` evalúa estados de un juego de navegador en 18 ms a 64 tokens, útil para decisiones rápidas en cliente.
- Procesamiento multilingüe en dispositivos: la variante multilingual resuelve decisiones en 8,1 ms a 128 tokens, apta para interfaces de voz o texto en varios idiomas.
- Clasificación de documentos largos: la variante typed-decisions admite hasta 1024 tokens (282 ms), útil para decidir sobre contratos, informes o artículos completos.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y fidelidad respecto a PyTorch, no de benchmarks académicos como MMLU o HumanEval.

| Variante | Precisión | Latencia por tokens (128 / 256 / 512 / 1024) | Coincidencia con PyTorch | Tamaño |
|---|---|---|---|---|
| general | BF16 | 19,5 ms / 35,2 ms / 87,5 ms / — | 100 / 100 | 3,27 GB |
| general-int8 | A_BF16_W_INT8 | 14 ms / — / — / — | 98 / 100 | 0,67 GB |
| typed-decisions | BF16 | 19,4 ms / — / 87,5 ms / 282 ms | 99 / 100 | 4,35 GB |
| multilingual | BF16 | 8,1 ms / 15,3 ms / 33,9 ms / 116,5 ms | 100 / 100 | 2,61 GB |
| dino | BF16 | 18 ms (64 tokens) | 30 / 30 estados de juego | 0,95 GB |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- Hardware objetivo: placa Modalix DevKit con el acelerador MLSoC de SiMa.ai; los grafos son específicos del MLA.
- VRAM estimada: no aplica en el sentido convencional; el modelo se ejecuta en el MLA con memoria del sistema. Los tamaños de las carpetas van de 0,67 GB (general-int8) a 4,35 GB (typed-decisions).
- GPU recomendadas: no aplica; no es ejecutable en GPU con estos formatos.
- Compatibilidad con GPU de consumo: no; los archivos no son usables con PyTorch ni ONNX Runtime. Para ello deben usarse los checkpoints originales en `convaiinnovations/laya`.
- Opciones de despliegue: runtime y aplicación web de `neat-decision-studio` en la placa Modalix; descarga mediante `hf download`.
- Latencia: 19,5 ms por decisión a 128 tokens en la variante general BF16; 8,1 ms en la multilingüe; 282 ms a 1024 tokens en typed-decisions.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sima-laya (este) | ModernBERT-large / mmBERT-base | no disponible | hasta 1024 tokens | Apache-2.0 | Hugging Face, compilado para MLA |
| Laya original (`convaiinnovations/laya`) | ModernBERT-large / mmBERT-base | no disponible | no disponible | Apache-2.0 | Hugging Face, ejecutable en PyTorch/ONNX |
| Sima-CLM (`dotimothy/sima-clm`) | Qwen3-8B | 8B | no disponible | no disponible | Hugging Face, compilado para MLA |
| Sima-d1 (`dotimothy/sima-d1`) | LiquidAI d1 | no disponible | no disponible | LFM Open License v1.0 | Hugging Face, compilado para MLA |

## Limitaciones y advertencias

- Los archivos no son usables con PyTorch ni ONNX Runtime; requieren hardware Modalix y el runtime correspondiente.
- La calidad zero-shot es la de los checkpoints originales: el port reproduce las respuestas de PyTorch, incluidos sus errores.
- La variante general-int8 pierde fidelidad: 98 de 100 decisiones coinciden con PyTorch frente a 100 de 100 en BF16.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación (el modelo no genera texto libre, por lo que el riesgo de alucinación es distinto al de un modelo generativo).
- El modelo no soporta tool calling, agentes, visión ni audio.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la atribución a Convai Innovations y el cumplimiento de la licencia de los checkpoints originales.
- La fecha de creación del repositorio (2026-10-06) y el tamaño del repo (20,7 GB) deben tenerse en cuenta para la planificación de descargas y almacenamiento.

## Enlaces

- [Hugging Face: TDoSiMa/sima-laya](https://huggingface.co/TDoSiMa/sima-laya)
- [Checkpoints originales: convaiinnovations/laya](https://huggingface.co/convaiinnovations/laya)
- [Repositorio Laya en GitHub](https://github.com/NandhaKishorM/laya)
- [Runtime y aplicación web: neat-decision-studio](https://github.com/dotimothy/neat-decision-studio)
- [Sima-CLM en Hugging Face](https://huggingface.co/dotimothy/sima-clm)
- [Sima-d1 en Hugging Face](https://huggingface.co/dotimothy/sima-d1)
- [CLM v0.1 8B en Hugging Face](https://huggingface.co/Contrastive-LM/CLM-v0.1-8B)
