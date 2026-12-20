# Sh4dowt/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF en formato de múltiples shards del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario Sh4dowt sobre los pesos GSQ-RCO de AtomicChat. Se trata de una variante "uncensored" obtenida mediante la fusión de un adaptador LoRA de tipo rank-one (técnica de abliteration o eliminación de dirección de rechazo) en los pesos cuantizados, de modo que el modelo resultante reduce las respuestas de negativa aprendidas durante el alineamiento.

El modelo está orientado a ejecución local con llama.cpp y el ecosistema Atomic Chat/Atomic Engine. El repositorio ocupa 902,1 GB e incluye seis builds GGUF de entre 222,88 GB y 303,70 GB cada uno, además del adaptador LoRA, un proyector de visión opcional y un modelo borrador DSpark para decodificación especulativa. Los tamaños de los builds sugieren un modelo de muy gran escala, aunque el número exacto de parámetros no está verificado en la información disponible.

Su relevancia radica en que permite desplegar una versión sin filtros de seguridad del modelo DeepSeek V4.1 Flash en hardware de alta gama (un A100 80 GB con offload de CPU fue suficiente para el build IQ2_XXS en las pruebas del autor), bajo licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de DeepSeek V4.1 Flash 1214; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XS-Engram-Q2_K, IQ2_XXS, IQ2_XS, Q2_K-Fast (todos GGUF, en 7 shards) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Según la model card, los pesos proceden de los GGUF GSQ-RCO de AtomicChat y se les fusionó un adaptador LoRA rank-one de "uncensored" a escala 2.0. La fusión aplicó 82 de los 122 pares de tensores del adaptador sobre los 40 bloques del modelo, cubriendo 40 tensores `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La aritmética de la fusión se realizó en FP32 y las filas editadas se reconvirtieron a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son idénticos al base y los shards 4 a 7 contienen las ediciones.

La model card menciona componentes adicionales: un proyector de visión opcional, un modelo borrador DSpark (para decodificación especulativa) y tablas "Engram" con cuantización propia (Q2_K, Q3_K o IQ4_NL según el build). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`).
- Capacidad multimodal de texto e imágenes, según la model card ("Run DeepSeek V4.1 Flash 1214 locally with text and images"), mediante un proyector de visión opcional.
- Modo "uncensored": el adaptador fusionado reduce la dirección de rechazo, por lo que el modelo es menos propenso a negarse a responder.
- Decodificación especulativa mediante el modelo borrador DSpark opcional.
- Soporte de plantilla de chat Jinja (`--jinja` en llama.cpp).
- Tool calling, razonamiento multi-paso, capacidades de agente, matemáticas o código: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; en la única prueba de generación registrada, el modelo respondió en inglés a un prompt inicial en ruso.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration (eliminación de la dirección de rechazo) comparando sus respuestas con las del base DeepSeek V4.1 Flash 1214 en el mismo conjunto de prompts.
- Evaluación de cuantizaciones extremas: los seis builds (desde IQ1_M de 231,47 GB hasta Q2_K-Fast de 303,70 GB) permiten medir la degradación de calidad entre niveles de cuantización sobre un mismo modelo.
- Despliegue local en un servidor con A100 80 GB: el autor verificó la generación con el build IQ2_XXS usando una A100 80 GB con offload de CPU y `llama-server -ngl 99`, un escenario realista para laboratorios con hardware de gama alta.
- Análisis de documentos e imágenes en local: el proyector de visión opcional permite procesar entradas multimodales sin enviar datos a una API externa.
- Generación de texto sin restricciones de contenido para casos de uso creativos o de investigación que requieran respuestas no filtradas, asumiendo los riesgos legales y éticos asociados.
- Integración en pipelines de inferencia con llama.cpp: el formato GGUF en shards y la plantilla Jinja permiten servir el modelo con `llama-server` y consumirlo mediante una API compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única prueba de generación registrada por el autor es cualitativa: con el build IQ2_XXS en Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16, una A100 80 GB con offload de CPU), el modelo identificó correctamente París pero respondió en inglés a un prompt inicial en ruso y se repitió. Los otros cinco builds no tienen prueba de generación en esta revisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; los builds pesan entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast), por lo que la inferencia completa requiere memoria agregada de GPU más CPU o múltiples GPUs.
- GPU recomendadas: el autor probó con una A100 80 GB con offload de CPU para el build IQ2_XXS. No hay datos para H100, RTX 4090 ni otras GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; requeriría offload masivo a CPU o disco.
- Opciones de despliegue: llama.cpp (`llama-server`), Atomic Chat/Atomic Engine (atomic-v0.1.66-r7 o superior). Maya DS4 en esa versión solo soporta tablas Engram IQ4_NL; para los builds con tablas Q2_K o Q3_K hay que usar llama.cpp.
- Latencia y throughput: no disponibles.
- Nota: los tamaños de los builds excluyen el proyector de visión opcional y el modelo borrador DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | No disponible | No disponible | MIT | GGUF en Hugging Face (6 builds) |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | No disponible | No disponible | MIT | GGUF en Hugging Face (versión con filtros, sin adaptador) |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | No disponible | No disponible | MIT | GGUF en Hugging Face (versión anterior) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | Modelo base original |

## Limitaciones y advertencias

- El modelo es una variante "uncensored" obtenida por abliteration: elimina parcialmente las respuestas de rechazo, lo que puede producir contenido dañino, ilegal o inexacto sin advertencia. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no hay benchmarks publicados; la única prueba cualitativa registrada mostró repetición y cambio de idioma inesperado.
- Calidad degradada por cuantización extrema: los builds IQ1_M e IQ2_XXS implican pérdida de precisión significativa.
- Idiomas: no se especifican; la prueba registrada sugiere problemas con prompts en ruso.
- La fusión del adaptador solo aplica 82 de 122 pares de tensores; cargar el adaptador completo sobre el modelo base modificaría también los expertos enrutados, por lo que no se debe cargar el LoRA standalone de nuevo.
- Restricciones de licencia: MIT, igual que el modelo base, permite uso comercial, pero el contenido generado por una variante sin filtros puede incurrir en responsabilidades legales según la jurisdicción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 20 de diciembre de 2026; el ecosistema de soporte (Atomic Engine) es reciente y solo una parte de los builds está probada.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Sh4dowt/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API (AIML API): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
