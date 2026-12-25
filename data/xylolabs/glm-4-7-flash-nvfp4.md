# Xylolabs/GLM-4.7-Flash-NVFP4

## Resumen

GLM-4.7-Flash-NVFP4 es una cuantización en formato NVFP4 (4 bits con punto flotante en escala microscópica) del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs el 22 de diciembre de 2026. El modelo original es un MoE de 30B de parámetros totales con 3B activos (30B-A3B), diseñado por Z.ai como la opción de despliegue ligero dentro de la familia GLM-4.7. La cuantización reduce el peso de 62,44 GB a 21,79 GB, lo que permite servirlo en una única GPU de consumo alto o en equipos tipo NVIDIA DGX Spark.

La ficha corresponde a la variante cuantizada, no al modelo base: las capas MLP densas y las de expertos están en NVFP4 (W4A16, solo pesos cuantizados), mientras que la atención, los routers, los embeddings, `lm_head` y la capa de predicción extra (MTP) permanecen en BF16. El paquete está pensado para vLLM con cuantización `modelopt_fp4` y mantiene la licencia MIT del original.

Su relevancia radica en que permite ejecutar localmente un modelo con capacidad de agente y contexto largo (hasta 32.768 tokens en la configuración de arranque recomendada) con una pérdida de calidad medida (KL medio de 0,05498 y 91,13 % de acuerdo top-1 frente a BF16), a un coste de memoria asumible en hardware de una sola máquina. A cambio, sigue siendo un artefacto experimental con muy poco tráfico en Hugging Face (90 descargas, 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `glm4_moe_lite`, con capa de predicción extra MTP) |
| Parametros totales | 30B (modelo base 30B-A3B; tamaño sin verificar en el repositorio) |
| Parametros activos | 3B (configuración A3B del modelo base) |
| Longitud de contexto | Establecida a 32.768 tokens en el comando de arranque recomendado; el tensor de contexto del modelo base no se indica explícitamente en la información disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits con escalas FP4) para MLPs densas y de expertos; BF16 para atención, routers, embeddings, `lm_head` y capa MTP. Existe una variante del exportador con activaciones de 4 bits, pero este fichero no la usa |
| Idiomas soportados | Inglés (en) y chino (zh) declarados en la model card y en los tags |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio 21,8 GB; fichero cuantizado 21,79 GB) |

## Arquitectura y entrenamiento

El modelo base, GLM-4.7-Flash, es un transformer de mezcla de expertos con 30B de parámetros totales y 3B activos por token, perteneciente a la familia GLM-4.7 de Z.ai y documentado en el informe técnico enlazado (arXiv:2508.06471, que corresponde a GLM-4.5). Incluye una capa de predicción extra (*multi-token prediction*, MTP) que no se cuantiza en este artefacto. La model card del autor de la cuantización detalla que las capas cuantizadas son las MLP densas y las MLP de los expertos, mientras que la atención, los routers, los embeddings, `lm_head` y la capa MTP se mantienen en BF16 para preservar la estabilidad numérica y la calidad de enrutado.

El proceso de cuantización es post-entrenamiento, con la herramienta ModelOpt de NVIDIA y el formato NVFP4 (W4A16). No se indica en la información disponible ni el número de tokens de entrenamiento del modelo base ni la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación publicada por Xylolabs se centra en la fidelidad respecto a BF16 (divergencia KL y acuerdo top-1 sobre ventanas de 512 tokens de WikiText-2, datos de chat y un conjunto reservado), no en capacidades nuevas.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de varios pasos y modo de pensamiento (*thinking mode*), mencionado en la model card del modelo base con la variante "Preserved Thinking" para tareas agénticas multiturno.
- Razonamiento matemático y de competición (evaluado en AIME 25 y HLE).
- Capacidad de resolución de problemas de software (SWE-bench Verified, Terminal Bench 2, LCB v6).
- Uso de herramientas y agentes (evaluado en τ²-Bench y BrowseComp).
- Cuantización NVFP4 compatible con vLLM mediante `--quantization modelopt_fp4`; el repositorio no declara soporte específico de otras herramientas (llama.cpp, Ollama, TGI).
- Contexto de trabajo amplio en la configuración recomendada: `--max-model-len 32768`.
- Evaluación de fidelidad de la cuantización: KL medio de 0,05498 y 91,13 % de acuerdo top-1 con BF16 sobre 159 ventanas (80 de WikiText-2, 39 de chat, 40 reservadas).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multiturno con hasta 32.768 tokens de contexto en la configuración de arranque recomendada, lo que permite incluir historial e información de producto sin reentrenamiento. El chino nativo y el inglés cubren los dos idiomas de usuario principales.
- Generación y revisión de código en pipelines de CI/CD: las evaluaciones publicadas en SWE-bench Verified (59,2) y LCB v6 (64,0) indican capacidad para tareas de reparación y generación sobre repositorios, aunque un solo equipo con DGX Spark limita la concurrencia a 43,4 tokens/s por petición.
- Agentes de automatización de tareas con herramientas: la combinación de τ²-Bench (79,5) y BrowseComp (42,8) sugiere viabilidad para agentes que llaman a APIs o navegan, siempre activando el modo de pensamiento preservado en flujos multiturno.
- Despliegue local en estación de trabajo con GPU única: el formato NVFP4 reduce el peso a 21,79 GB frente a 62,44 GB en BF16, lo que permite cargar el modelo en una GPU de 32 o 48 GB junto con la caché KV del contexto.
- Asistente de código para desarrolladores con requisitos de soberanía de datos: al ser un artefacto MIT servido localmente con vLLM, no requiere salida a servicios en la nube, algo relevante en entornos con restricciones de datos.
- Evaluación e investigación sobre cuantización: la ficha publica KL, acuerdo top-1 y perplejidad (13,8 en WikiText-2 y 8,1 en el conjunto reservado, frente a 13,3 y 8,0 en BF16) y compara con otros tres ficheros NVFP4 públicos, lo que lo convierte en una referencia útil para estudiar el compromiso calidad-tamaño en modelos MoE.
- Prototipado de asistentes bilingües inglés-chino con moderados requisitos de latencia: 272 tokens/s agregados con 16 peticiones simultáneas en DGX Spark.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash publicados en la model card del autor de la cuantización:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Fidelidad de esta cuantización NVFP4 respecto a BF16 (80 ventanas de WikiText-2, 39 de chat, 40 reservadas, 512 tokens):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---:|
| Tamaño | 21,79 GB |
| KL WikiText-2 | 0,04279 |
| KL chat | 0,07851 |
| KL held-out | 0,04364 |
| KL medio | 0,05498 |
| Acuerdo top-1 | 91,13 % |
| Respuestas correctas | 6/7 |

Perplejidad servido en vLLM con DGX Spark:

| Configuracion | WikiText-2 | Held-out |
|---|---:|---:|
| Xylolabs NVFP4 (solo pesos) | 13,8 | 8,1 |
| BF16 | 13,3 | 8,0 |

Advertencia de interpretación: las filas de benchmark de GLM-4.7-Flash corresponden al modelo base en BF16, no a este artefacto NVFP4. La ficha no publica resultados de benchmarks de capacidades ejecutados sobre la versión cuantizada.

## Requisitos de hardware

- Peso en disco y memoria de pesos: 21,79 GB en NVFP4.
- GPU recomendadas: una NVIDIA DGX Spark es el entorno validado por el autor; en GPU con memoria propia se requiere al menos 24-32 GB de VRAM para cargar los pesos y dejar espacio a la caché KV, aunque la model card no da cifras cerradas de VRAM total.
- Cabe en GPU de consumo: la información disponible no confirma ejecución en GPU de consumo estándar (por ejemplo RTX 4090 con 24 GB) y solo documenta DGX Spark con `--gpu-memory-utilization 0.8`, dejando memoria del sistema compartida con la GPU.
- Despliegue: vLLM (validado en 0.35.0rc1.dev1031 con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`). No se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: en DGX Spark, 43,4 tokens/s con una petición y 272 tokens/s con 16 peticiones simultáneas (1.024 tokens de entrada y 256 de salida por petición). Con activaciones de 4 bits: 43,5 y 276 tokens/s.
- La model card indica que el modelo base se puede servir también con SGLang, pero la cuantización NVFP4 está documentada solo para vLLM.
- Parámetros de generación por defecto del modelo base: temperatura 1,0, top-p 0,95, máximo de tokens nuevos 131.072; para agénticas como τ²-Bench, temperatura 0 y 16.384 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| GLM-4.7-Flash (NVFP4, este) | 30B totales / 3B activos | 32.768 en arranque recomendado | SWE-bench 59,2; τ²-Bench 79,5; AIME 25 91,6 | MIT | Hugging Face, 90 descargas, 1 like |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales / 3B activos | No disponible | AIME 25 85,0; GPQA 73,4; SWE-bench 22,0 | No disponible en la información suministrada | No disponible |
| GPT-OSS-20B | 20B (no se detalla activos) | No disponible | AIME 25 91,7; GPQA 71,5; SWE-bench 34,0 | No disponible en la información suministrada | No disponible |
| Otros ficheros NVFP4 públicos de GLM-4.7-Flash | 30B / 3B | No disponible | Tamaños de 18,94 a 21,26 GB; KL medio superior a 0,05498 según la ficha | MIT (heredada) | Hugging Face, citados en BENCHMARKS.md |

Los tres comparadores de la tabla de benchmarks proceden de la model card del modelo base; no se han confirmado sus licencias ni su disponibilidad en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados (AIME, GPQA, LCB, SWE-bench, τ²-Bench, BrowseComp) corresponden al modelo base en BF16; no se ha publicado una re-evaluación completa de capacidades sobre el fichero NVFP4.
- La cuantización introduce una pérdida medible: KL medio 0,05498 y 91,13 % de acuerdo top-1 frente a BF16; la perplejidad en WikiText-2 pasa de 13,3 a 13,8. En tareas sensibles a errores muy sutiles conviene validar con evaluaciones propias.
- No se incluye cuantización de activaciones en este fichero; el propio autor indica que con activaciones de 4 bits la perplejidad empeora (14,1 y 8,3).
- Idiomas declarados solo inglés y chino; no hay evidencia publicada de rendimiento en castellano.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos de tasas de alucinación en la ficha.
- La cuantización NVFP4 depende de vLLM y de `modelopt_fp4`; no se documenta compatibilidad con llama.cpp, Ollama, TGI u otros runtimes, lo que limita la portabilidad en plataformas no NVIDIA.
- La comprobación de conformidad de respuestas (6/7 correctas) procede de un conjunto muy pequeño; no es indicativa de fiabilidad general.
- El número de parámetros y los datos de entrenamiento del modelo base no se detallan en la model card de la cuantización; el informe técnico enlazado cubre GLM-4.5, no GLM-4.7 en detalle.
- El artefacto es muy reciente (publicado el 22 de diciembre de 2026, actualizado el 24 de diciembre de 2026) y cuenta con 90 descargas y 1 like: la validación comunitaria es mínima.
- La licencia MIT se hereda del original; hay que conservar el fichero NOTICE y revisar el aviso legal antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog técnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe técnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Documentación de la API Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat GLM-4.7: https://chat.z.ai
- Modo de pensamiento (thinking mode): https://docs.z.ai/guides/capabilities/thinking-mode
- Repositorio GLM-4.5 / GLM: https://github.com/zai-org/GLM-4.5
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de la comunidad GLM: https://discord.gg/QR7SARHRxK
- Ficheros de referencia del repositorio: BENCHMARKS.md, accuracy-by-size.csv, LICENSE y NOTICE (dentro de la misma URL de Hugging Face)
