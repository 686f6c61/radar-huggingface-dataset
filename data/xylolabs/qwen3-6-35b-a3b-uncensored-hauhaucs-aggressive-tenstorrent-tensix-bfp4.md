# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 es una cuantización en bloque de coma flotante (`bfloat4_b`) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, a su vez derivado de Qwen/Qwen3.6-35B-A3B. El repositorio lo publica Xylolabs (la model card atribuye la cuantización a `hletrd`) y está orientado a la ejecución en NPUs Tenstorrent Tensix mediante el stack `tt-metal`/`ttnn`, con soporte también para `transformers`.

Se trata de un modelo de texto con arquitectura MoE (etiqueta `qwen3_5_moe`), sin torre de visión ni capa MTP: la cuantización elimina esas partes del checkpoint original. La atención, Gated DeltaNet, los expertos enrutados y los expertos compartidos se almacenan en `bfloat4_b`, mientras que las compuertas de expertos compartidos, `lm_head`, embeddings y normas permanecen en `bf16`. El resultado es un checkpoint de 20,991 GB (el repo completo ocupa 69,3 GB) con una divergencia KL media de 0,04970 y un 89,90 % de acuerdo top-1 frente a la referencia des-cuantizada `Q8_K_P` sobre 8.188 tokens de inglés y coreano.

Su relevancia actual radica en dos factores: permite desplegar un MoE de la familia Qwen 3.6 en hardware Tenstorrent con un formato de cuantización específico para Tensix, y ofrece una variante "uncensored" con pérdidas de rendimiento medidas y acotadas (entre 0,12 y 1,59 puntos porcentuales según la tarea) frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen3_5_moe` (atención + Gated DeltaNet + expertos enrutados y compartidos) |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) para atención, Gated DeltaNet, expertos enrutados y compartidos; `bf16` para compuertas de expertos compartidos, `lm_head`, embeddings y normas |
| Idiomas soportados | No disponible (la evaluación de fidelidad de cuantización usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, compatible con `tt-metal`/`ttnn`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer con mezcla de expertos (MoE) que combina mecanismos de atención con capas Gated DeltaNet, además de expertos enrutados y expertos compartidos. La cuantización `bfloat4_b` (block floating point de 4 bits) se aplica de forma selectiva por proyección, según el mapa definido en `quant4.json`: atención, Gated DeltaNet y ambos tipos de expertos se cuantizan, mientras que los elementos sensibles a la precisión (compuertas de expertos compartidos, `lm_head`, embeddings y normas) se mantienen en `bf16`.

El checkpoint se obtuvo des-cuantizando el upstream `Q8_K_P` (commit `f12a584f`) como referencia y volviendo a cuantizar a `bfloat4_b`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La variante "Uncensored HauhauCS Aggressive" es un ajuste comunitario del Qwen3.6-35B-A3B original; la model card no describe la metodología de ese ajuste. Tampoco se indica si se emplearon técnicas como decodificación especulativa o atención lineal más allá de la propia Gated DeltaNet.

## Capacidades

- Generación de texto conversacional en formato chat (la model card incluye ejemplo con `apply_chat_template`).
- Razonamiento y matemáticas: el modelo base obtiene 86,88 % en GSM8K (5-shot) y 82,36 % en MMLU (5-shot); la variante uncensored mantiene 85,90 % y 80,90 % respectivamente.
- Seguimiento de instrucciones: 84,10 % en IFEval prompt strict y 88,97 % en inst strict para el base; 83,18 % y 88,85 % para la variante uncensored.
- Modo "thinking": la evaluación de capacidades se realizó con thinking desactivado, lo que implica que el modelo soporta etiquetas think, aunque no se detallan sus parámetros.
- Capacidades multilingües: no disponibles de forma explícita; la evaluación de cuantización cubre inglés y coreano.
- Sin capacidades de visión: la cuantización elimina la torre de visión del checkpoint original, por lo que es un modelo solo de texto pese a la etiqueta `image-text-to-text` del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el formato `bfloat4_b` y el stack `tt-metal`/`ttnn` están diseñados específicamente para ejecutar este MoE en aceleradores Tensix (Wormhole, Blackhole), reduciendo el peso del checkpoint a 20,991 GB frente a los 69,3 GB del repositorio completo.
- Asistente conversacional sin filtros editoriales: para aplicaciones donde se requiere una variante uncensored del Qwen3.6-35B-A3B, con pérdidas de rendimiento medidas y acotadas (hasta 1,59 pp en GSM8K flex) respecto al base.
- Razonamiento matemático en producción: con un 85,90 % en GSM8K (5-shot) y 3B parámetros activos, es adecuado para pipelines de resolución de problemas aritméticos con coste de inferencia moderado.
- Seguimiento de instrucciones estructurado: el 88,85 % en IFEval inst strict permite usarlo en generación de respuestas con formato controlado, plantillas o extracción de campos.
- Evaluación comparativa de cuantización: el checkpoint sirve como referencia para medir el impacto de `bfloat4_b` frente a `Q8_K_P` (KL media 0,04970, top-1 89,90 %) en tareas de inglés y coreano.
- Investigación sobre modelos uncensored: útil para estudiar el efecto del ajuste "aggressive" sobre benchmarks estándar (MMLU, ARC-Challenge, HellaSwag) con deltas documentados de entre 0,14 y 1,46 pp.
- Integración vía `transformers`: la model card proporciona un ejemplo funcional con `AutoModelForCausalLM` y `device_map="auto"`, lo que facilita su uso en entornos Python estándar además de Tenstorrent.

## Benchmarks y rendimiento

Fidelidad de cuantización frente a la referencia des-cuantizada `Q8_K_P` (8.188 tokens de inglés y coreano):

| Cuantización | Tamaño | KL media | Top-1 |
|---|---:|---:|---:|
| BFP4 | 20,991 GB | 0,04970 | 89,90 % |

Capacidad frente al modelo base Qwen/Qwen3.6-35B-A3B (evaluado en BF16 con vLLM, decodificación greedy, `temperature=0`, thinking desactivado, `max_length=8192`):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,36 % | 80,90 % | -1,46 pp |
| GSM8K (5-shot) | Strict / Flex | 86,88 % / 88,78 % | 85,90 % / 87,19 % | -0,99 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,27 % | 72,10 % | -0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,78 % | 82,64 % | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,10 % / 88,97 % | 83,18 % / 88,85 % | -0,92 / -0,12 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa 20,991 GB en disco; en memoria se requiere al menos esa cifra más el overhead de activaciones y KV cache (no cuantificada en la información disponible).
- GPU recomendadas: no disponibles de forma específica; el destino principal son NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tt-metal`/`ttnn`.
- Cabe en GPU de consumo: no disponible; 20,991 GB de pesos superan la VRAM de la mayoría de tarjetas consumer (RTX 4090 con 24 GB queda al límite y sin margen para activaciones), por lo que se requiere hardware de mayor capacidad o descarga en CPU.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo en la model card), vLLM (usado en la evaluación de capacidades), y el stack Tenstorrent `tt-metal`/`ttnn` para NPUs Tensix. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4, Tenstorrent) | 35B totales / 3B activos (sin verificar) | No disponible | MMLU 80,90 %; GSM8K 85,90 %; KL 0,04970 vs Q8_K_P | Apache 2.0 | Hugging Face, 1.186 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B / 3B | No disponible | Referencia uncensored en BF16; mismas métricas de capacidad | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B | No disponible | MMLU 82,36 %; GSM8K 86,88 % | Apache 2.0 | Hugging Face |
| Checkpoint de referencia Q8_K_P (`f12a584f`) | 35B / 3B | No disponible | Referencia de fidelidad de cuantización | Apache 2.0 | No disponible como repo independiente en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una variante "uncensored" con ajuste "aggressive", es esperable una reducción de los filtros de seguridad, aunque no se documentan sesgos concretos.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados (MMLU, GSM8K, ARC, HellaSwag, IFEval) no miden tasas de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; la evaluación de cuantización solo cubre inglés y coreano, y no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye un aviso de marcas: el proyecto es comunitario e independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Sin torre de visión ni capa MTP: pese a la etiqueta `image-text-to-text` del repositorio, el checkpoint es solo de texto; no debe esperarse procesamiento de imágenes.
- Cuantización de 4 bits: la KL media de 0,04970 y el 89,90 % de top-1 implican una pérdida de fidelidad no nula frente a la referencia `Q8_K_P`; en aplicaciones sensibles a precisión numérica conviene validar con la referencia.
- Recuento de parámetros sin verificar: los 35B/3B provienen de la nomenclatura del modelo base y no de un recuento verificado; no deben usarse para inferir VRAM.
- Dependencia de hardware específico: el formato `bfloat4_b` está pensado para Tensix; su ejecución en GPU o CPU requiere el flujo de `transformers` con `dtype="bfloat16"` y `device_map="auto"`, sin garantías de rendimiento documentadas.
- Repositorio con 0 likes y 1.186 descargas: proyecto comunitario de reciente creación (13/11/2026) y actualización posterior (19/12/2026), sin validación externa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (ajuste uncensored): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Referencia de cuantización en la model card: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- BENCHMARKS.md (citado en la model card, ruta relativa del repo): ./BENCHMARKS.md
- quant4.json (mapa de cuantización por proyección, ruta relativa del repo): ./quant4.json
