# Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF

## Resumen

`Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF` es una versión cuantizada y podada del modelo MoE `Qwen/Qwen4-35B-A3B` (arquitectura `qwen4exp`, 35B parámetros totales con ~3B activos), publicada por el usuario Privoid-ai bajo licencia Apache 2.0. El objetivo declarado es permitir la ejecución local del modelo base en GPUs de 12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 3080 12GB, RX 6700 XT), un hardware que normalmente no puede alojar el modelo original (24-36 GB+ de VRAM).

La técnica empleada combina poda de expertos REAP (se eliminan 192 de los 256 expertos del MoE) con cuantización IQ2_S guiada por matriz de importancia (`imatrix`), produciendo un único archivo GGUF (`Qwen4-35B-A3B-REAP25-IQ2_S.gguf`) que ocupa unos 20 GB en disco pero se ejecuta con 9,2 GiB de VRAM pico a 32K de contexto. El autor reporta que retiene el 81 % de la puntuación en coding y tool calling del modelo Q8_0 completo, y lo orienta a coding agéntico y function calling nativo.

Es relevante ahora porque demuestra una estrategia práctica para llevar modelos MoE grandes a GPUs de consumo mediante poda selectiva de expertos y descarga de la tabla de embeddings por capa a RAM del sistema, un patrón aplicable a otros modelos con arquitecturas similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp), transformer con tabla de embeddings por capa (`per_layer_token_embd.weight`) |
| Parametros totales | 47.459.759.232 (metadatos Hub); ~35B en el modelo base; ~20,5B en la tabla de embeddings por capa |
| Parametros activos | ~3B (según nombre A3B del modelo base; no detallado en la model card) |
| Longitud de contexto | 32K (verificado con 9,2 GiB de VRAM pico) |
| Tipos de cuantizacion | IQ2_S (archivo principal); la tabla de embeddings en IQ4_NL |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un Mixture of Experts con 256 expertos y ~3B parámetros activos por token. Esta versión aplica poda REAP (expert pruning) que reduce el número de expertos de 256 a 64 (se eliminan 192, es decir, un 75 %), seguida de cuantización IQ2_S con matriz de importancia (`imatrix`) calibrada específicamente para coding y tool calling. La model card referencia el paper arXiv:2510.13999 como base de la técnica REAP.

Un detalle arquitectónico clave del modelo base es la tabla `per_layer_token_embd.weight`, un lookup n-gram de ~11,5 GB (~20,5B parámetros en IQ4_NL) que se consulta en O(1) en lugar de mediante multiplicación de matrices. El autor recomienda mantenerla en RAM del sistema (`-ot "per_layer_token_embd\.weight=CPU"`), lo que permite reducir los pesos en GPU a 8,23 GB y alcanzar 9,2 GiB de VRAM pico a 32K de contexto. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO).

## Capacidades

- Generación de texto en inglés.
- Coding: generación de código en un solo disparo (one-shot), incluyendo aplicaciones HTML/JS completas (se muestran cuatro ejemplos: web de agencia, simulador de agujero negro, enjambre de boids, juego Snake).
- Coding agéntico: orientado a herramientas como Claude Code, Cline, Roo Code, OpenCode y Aider.
- Tool calling / function calling nativo (evaluado según BFCL).
- Razonamiento multi-paso en flujos agénticos.
- Conversacional (pipeline `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se mencionan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Coding agéntico local en GPU de consumo: el modelo puede actuar como backend de Claude Code, Cline, Roo Code, OpenCode o Aider en una RTX 3060 12GB, gestionando tareas de edición de código multi-paso con tool calling nativo y 32K de contexto.
- Generación de aplicaciones web one-shot: el autor demuestra la creación de aplicaciones HTML/JS completas (hasta 402 líneas) sin ediciones humanas, útil para prototipado rápido en local sin depender de APIs en la nube.
- Asistentes de programación en entornos con restricciones de privacidad: al ejecutarse 100 % en local con 9,2 GiB de VRAM, es adecuado para equipos que no pueden enviar código a servicios externos.
- Automatización de pipelines de CI/CD con function calling: el soporte de tool calling permite invocar herramientas y scripts desde el modelo en flujos de integración continua, siempre que se ejecute en un runner con GPU de 12 GB.
- Evaluación e investigación de técnicas de poda de expertos: el repositorio sirve como caso reproducible de REAP + imatrix para estudiar el impacto de la poda en modelos MoE.
- Despliegue en estaciones de trabajo con GPU modesta: para desarrolladores individuales con RTX 4070, 3080 12GB o RX 6700 XT que quieren probar un MoE de 35B sin adquirir hardware de 24-36 GB de VRAM.
- Generación de código en un solo disparo para scripts y utilidades: los ejemplos del autor (156-402 líneas, 39-113 s, 69-70 tok/s) indican viabilidad para tareas de generación acotada.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks con puntuaciones numéricas por tarea. Los únicos datos de rendimiento disponibles son:

| Metrica | Valor |
|---|---|
| Retención vs. Q8_0 completo (coding + tool calling) | 81 % |
| Mejora vs. cuantización ingenua sin poda para 12 GB | 4,6x |
| VRAM pico a 32K de contexto | 9,2 GiB |
| Pesos en GPU | 8,23 GB |
| Throughput observado (RTX 3060 12GB) | ~69-70 tok/s |
| Tiempo de generación one-shot (156-402 líneas) | 39,4-112,6 s |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BFCL) con cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,2 GiB pico a 32K de contexto con el archivo `Qwen4-35B-A3B-REAP25-IQ2_S.gguf`; pesos en GPU 8,23 GB.
- RAM del sistema: ~16 GB recomendados (la tabla `per_layer_token_embd.weight` de ~11,5 GB se mantiene en RAM).
- GPU objetivo: RTX 3060 12GB, RTX 4070 / 4070 Super, RTX 3080 12GB, RTX 5070, RX 6700 XT, RX 7700 XT.
- Cabe en GPU de consumo de 12 GB; no cabe en GPUs de 8 GB sin reducir contexto o aplicar cuantizaciones más agresivas (no documentadas).
- Despliegue: llama.cpp (formato GGUF nativo). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: ~69-70 tok/s en RTX 3060 12GB; 39,4 s para 156 líneas de HTML, 112,6 s para 402 líneas (5.832 tokens).
- Tamaño del repositorio: 39,9 GB (incluye showcases y vídeos además del GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF | 47,5B totales (~3B activos, 64/256 expertos tras poda) | 32K | 12 GB | Apache 2.0 | Poda REAP + IQ2_S; 81 % retención vs. Q8_0 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales (~3B activos, 256 expertos) | no disponible | 24-36 GB+ | Apache 2.0 | Modelo original sin poda ni cuantización agresiva |
| Cuantización ingenua de 12 GB (sin poda) | 47,5B totales | no disponible | 12 GB | Apache 2.0 | Referencia del autor: 4,6x peor puntuación que la versión REAP |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes de Qwen3 MoE o Llama MoE) en la información proporcionada.

## Limitaciones y advertencias

- La poda elimina el 75 % de los expertos (192 de 256), lo que implica una pérdida de capacidad del 19 % en coding y tool calling respecto al Q8_0 completo según el autor; el impacto en otras tareas no se ha medido.
- La cuantización IQ2_S es muy agresiva y puede degradar la coherencia en tareas de razonamiento largo o generación extensa.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Requiere configuración manual en llama.cpp para descargar `per_layer_token_embd.weight` a CPU; sin ese ajuste no cabe en 12 GB.
- Riesgo de alucinación no evaluado en la model card; al ser un modelo podado y cuantizado, la probabilidad puede ser mayor que en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor la describe como "community compression release" sin garantías de soporte ni mantenimiento.
- Los showcases y métricas de rendimiento provienen del propio autor y no han sido verificados de forma independiente.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper REAP (referenciado en tags): https://arxiv.org/abs/2510.13999
- Showcases (HTML y prompts): https://huggingface.co/Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF/tree/main/showcases
- Perfil del autor: https://huggingface.co/Privoid-ai
