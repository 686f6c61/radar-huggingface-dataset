# Xylolabs/Qwen2.5-1.5B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen2.5-1.5B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo instructivo Qwen2.5-1.5B-Instruct de Alibaba Cloud, empaquetada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo conserva la arquitectura transformer del original (RoPE, SwiGLU, RMSNorm, GQA con 12 cabezas de consulta y 2 de clave-valor, 28 capas) con 1.540 millones de parametros totales, de los cuales 1.310 millones son no-embebidos.

La relevancia de esta publicacion reside en el formato: en lugar de pesos estandar en safetensors, distribuye tiles Tensix empaquetados con precision block-floating-point (bfloat8_b y bfloat4_b). Se ofrecen dos variantes: BFP4 (atencion en bfloat8_b y MLP en bfloat4_b, 1,653 GB) y BFP8 (atencion y MLP en bfloat8_b, 2,138 GB), manteniendo embeddings, normas y cabeza en bf16. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, GQA (12 Q / 2 KV) y embeddings ligados |
| Parametros totales | 1,54B (1,31B no-embebidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (generacion de hasta 8.192 tokens) |
| Tipos de cuantizacion | Block-floating-point: bfloat8_b (atencion/MLP) y bfloat4_b (MLP en variante BFP4); embeddings, normas y cabeza en bf16 |
| Idiomas soportados | Mas de 29 idiomas segun el modelo base (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (carpetas `bfp4-packed/` y `bfp8-packed/`), no safetensors estandar |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-1.5B-Instruct es un transformer causal denso de 28 capas con atencion por consultas agrupadas (GQA), normalizacion RMSNorm, activacion SwiGLU, embeddings ligados y bias en QKV. Fue entrenado en dos fases (pretraining y post-training con ajuste instructivo) por el equipo Qwen de Alibaba Cloud; la model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La contribucion de Xylolabs es la cuantizacion y el empaquetado para hardware Tensix. La cuantizacion block-floating-point reduce el coste de memoria y energia manteniendo precision relativa por bloque; la ficha reporta divergencia KL frente a BF16 de 0,07436 (Top-1 86,31%) para BFP4 y 0,00188 (Top-1 97,79%) para BFP8, medida sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat. La coincidencia greedy-32 con `transformers` es de 31/32 para BFP4 y 30/32 para BFP8, con PCC por capa >= 0,999797. El paper referenciado en los tags (arXiv:2407.10671) corresponde a la serie Qwen2.5.

## Capacidades

- Generacion de texto en mas de 29 idiomas, incluido espanol.
- Razonamiento, matematicas y generacion de codigo mejorados respecto a Qwen2.
- Seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens).
- Comprension y generacion de datos estructurados (tablas, JSON).
- Mayor robustez frente a diversidad de system prompts, util para chatbots y role-play.
- Contexto largo de hasta 32.768 tokens con generacion de hasta 8.192 tokens.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue en Blackhole (TT-QuietBox 2) o Wormhole usando `tensix-runner` y `tensix-kernels`, apropiado cuando el objetivo es evaluar o producir con hardware NPU de bajo consumo (52,4 W en BFP4 con 0,373 J/token).
- Asistentes conversacionales ligeros: el modelo gestiona conversaciones multi-turno con contexto de 32.768 tokens y plantilla de chat, adecuado para chatbots de soporte en entornos con recursos limitados.
- Generacion de codigo asistida en local: con 1,5B parametros y mejoras en codigo respecto a Qwen2, sirve para autocompletado y explicacion de fragmentos en IDE o pipelines internos.
- Extraccion y generacion de JSON y tablas: su enfasis en salidas estructuradas lo hace util para tareas de parsing de documentos y transformacion de datos.
- Clasificacion y resumen multilingue: al cubrir mas de 29 idiomas, puede emplearse en resumen de tickets, moderacion o etiquetado en varios idiomas.
- Prototipado de investigacion en cuantizacion: las dos variantes (BFP4 y BFP8) permiten comparar el compromiso precision/energia en cargas reales con metricas KL y throughput publicadas.
- Evaluacion de energia por token en edge: con 0,373-0,441 J/token, es candidato para despliegues donde el consumo es criterio principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se reportan metricas de fidelidad de cuantizacion y rendimiento en Blackhole:

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 1,653 | 2,138 |
| KL medio a BF16 | 0,07436 | 0,00188 |
| Top-1 | 86,31% | 97,79% |
| Prefill pp512 (tok/s, 1 chip) | 12.622,50 | 13.140,03 |
| Decode tg128 (tok/s, 1 chip) | 135,85 | 126,52 |
| Decode d4096 (tok/s, 1 chip) | 119,33 | 105,22 |
| Decode sostenido tg (tok/s) | 140,21 | 125,80 |
| Potencia (W) | 52,4 | 55,5 |
| Energia (J/token) | 0,373 | 0,441 |

Mediciones en Blackhole p300c (limite de placa 180 W), batch 1, decode trazado sin MTP, con `tensix-runner` `b4c11bd`, `tensix-kernels` `02d7470` y TT-NN 0.83.0.

## Requisitos de hardware

- VRAM/memoria: no aplica VRAM de GPU; el modelo esta empaquetado para memoria Tensix. Tamano empaquetado de 1,653 GB (BFP4) y 2,138 GB (BFP8); el repositorio completo ocupa 3,1 GB.
- GPU recomendadas: no aplica; el formato Tensix no es directamente ejecutable en GPU. Para GPU habria que usar los pesos originales de Qwen2.5-1.5B-Instruct.
- Hardware objetivo: Tenstorrent Blackhole (medido en TT-QuietBox 2, p300c) y Wormhole, segun la model card.
- Consumer GPU: no disponible para este formato; el modelo base de 1,5B si cabe en GPUs de consumo, pero esta publicacion no lo soporta.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: prefill pp512 de 12.622,50 tok/s (BFP4) y 13.140,03 tok/s (BFP8); decode tg128 de 135,85 y 126,52 tok/s respectivamente, con 1 chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-1.5B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 1,54B | 32.768 | Apache 2.0 | Tenstorrent Tensix (Blackhole, Wormhole) | Hugging Face, 0 descargas, 0 likes en la fecha de consulta |
| Qwen/Qwen2.5-1.5B-Instruct (original) | 1,54B | 32.768 | Apache 2.0 | GPU/CPU via transformers | Ampliamente disponible |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | GPU/CPU | Disponible en Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Llama 3.2 Community License | GPU/CPU | Disponible en Hugging Face |

La comparativa de rendimiento frente a estas alternativas no esta disponible para la variante Tensix, ya que no se han publicado benchmarks de tareas.

## Limitaciones y advertencias

- Formato propietario de tiles Tensix: no es ejecutable con transformers, vLLM, llama.cpp ni Ollama; requiere el ecosistema `tensix-runner`/`tensix-kernels` y hardware Tenstorrent.
- La variante BFP4 pierde precision de forma apreciable: KL de 0,07436 y Top-1 del 86,31% frente a BF16, con 31/32 coincidencias greedy; no es adecuada para tareas sensibles a exactitud.
- Riesgo de alucinacion propio de un modelo de 1,5B parametros; no se han publicado evaluaciones de seguridad o sesgo en la informacion disponible.
- Idiomas: aunque el modelo base cubre mas de 29 idiomas, la calibracion de la cuantizacion se midio solo en WikiText-2 (ingles) y Wikipedia en coreano; el impacto en otros idiomas, incluido el espanol, no esta documentado.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se documentan en `NOTICE` (Copyright 2026 Jiyong Youn / Xylolabs Inc.). Uso comercial permitido bajo los terminos de Apache 2.0.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- Repositorio sin descargas ni likes en la fecha de consulta; madurez y soporte comunitario no verificables.
- Las mediciones de rendimiento corresponden a una configuracion concreta (Blackhole p300c, batch 1, MTP desactivado, versiones fijadas de software); no deben extrapolarse a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-1.5B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen2.5 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
