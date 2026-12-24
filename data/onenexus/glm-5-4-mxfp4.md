# OneNexus/GLM-5.4-MXFP4

## Resumen

GLM-5.4-MXFP4 es una cuantizacion en formato MXFP4 (4 bits de peso con escalas E8M0 compartidas cada 32 valores) del modelo GLM-5.4 en BF16 de Z.AI (`zai-org/GLM-5.4-BF16`), publicada por OneNexus. El checkpoint resultante ocupa 443,5 GB (413 GiB) repartidos en 282 shards y mantiene 391.597.995.010 parametros en los metadatos del Hub. Su objetivo es servir GLM-5.4 en hardware AMD Instinct MI350X/MI355X con ROCm y SGLang, reduciendo el peso por GPU de 182 GB a 103 GB en una configuracion de 4 GPUs con tensor parallelism 4.

La relevancia de esta ficha es fundamentalmente practica: es una de las primeras cuantizaciones a 4 bits del GLM-5.4 completo orientada a aceleradores AMD, con una receta de cuantizacion reproducible mediante AMD Quark 0.14 y resultados medidos de precision (GSM8K) y velocidad de servicio. El modelo conserva en BF16 la atencion (MLA y el indexador DSA), los routers, los expertos compartidos, la torre de vision, `lm_head` y la capa MTP, y cuantiza unicamente los expertos enrutados de las capas 3 a 77.

El modelo es relevante para equipos que despliegan un LLM de gran escala tipo MoE con razonamiento, tool calling y contexto muy largo en infraestructura AMD, donde la alternativa oficial (MXFP8) deja menos margen para cache KV: la cuantizacion MXFP4 permite pasar de 1,25M a 2,97M tokens de cache KV en el mismo nodo de 4 GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.4 (`glm_loop`): transformer con capas de bucle repetidas, atencion MLA con indexador DSA, MoE con expertos enrutados y compartidos, torre de vision y capa MTP |
| Parametros totales | 391.597.995.010 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en la configuracion de servicio documentada (la model card menciona ademas capacidad de cache KV para ~2,97M tokens en 4 GPUs) |
| Tipos de cuantizacion | MXFP4 (E2M1 con una escala E8M0 por cada 32 valores) para pesos de expertos enrutados y activaciones dinamicas (W4A4); resto de componentes en BF16 |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | other / `glm-5.4` (GLM-5.4 License, copiada sin cambios de Z.AI) |
| Formato de pesos | safetensors (282 shards, 443,5 GB / 413 GiB) |

Detalle de precision por componente:

| Componente | Precision |
|---|---|
| Expertos enrutados, capas 3-77 | MXFP4 (W4A4) |
| Expertos compartidos | BF16 |
| Atencion (MLA e indexador DSA) | BF16 |
| Routers (gates) | BF16 |
| MLP denso, capas 0-2 | BF16 |
| Capa MTP (78) | BF16 |
| Embeddings, `lm_head`, torre de vision, gates de `loop_region` | BF16 |

## Arquitectura y entrenamiento

Sobre la arquitectura base, la model card describe un modelo `glm_loop` con atencion MLA (Multi-head Latent Attention) y un indexador DSA, expertos de tipo MoE (routers y expertos compartidos) y una torre de vision. Las capas de bucle ejecutan dos pasadas segun el propio README del checkpoint, lo que obliga a declarar las exclusiones de cuantizacion con patrones regex en lugar de nombres exactos de capa. Existe una capa MTP (multi-token prediction) numerada como 78. La composicion exacta de la arquitectura original (numero de capas, dimensiones, numero de expertos) no esta disponible en la informacion proporcionada.

El entrenamiento del modelo base no se documenta en la model card. En cuanto a la cuantizacion de este checkpoint: se realizo con AMD Quark 0.14 en modo file-to-file, partiendo directamente de `zai-org/GLM-5.4-BF16`, con metodo round-to-nearest y sin datos de calibracion. Se adapto la receta de `amd/GLM-5.2-MXFP4` a GLM-5.4, tomando la plantilla `glm5_next` (GLM-5.3-Flash) dado que `glm_loop` aun no tiene plantilla propia en Quark. Los expertos compartidos se mantienen en BF16 porque cuantizarlos a MXFP4 costaba 1,6 puntos en GSM8K (91,4% frente a 93,0%) y ahorraba menos de 1 GB por GPU.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, flags `conversational`).
- Razonamiento y modo de razonamiento: el servidor SGLang se arranca con `--reasoning-parser glm45`, lo que indica soporte de parser de razonamiento asociado a etiquetas think en la plantilla o en las salidas del modelo.
- Llamada a herramientas (`tool calling` / function calling): el despliegue documentado usa `--tool-call-parser glm47`.
- Capacidades de vision heredadas del modelo base: se conserva una torre de vision en BF16, aunque la model card no detalla tareas de vision especificas.
- MoE con expertos compartidos y capa MTP (multi-token prediction) presente en el checkpoint, si bien la decodificacion especulativa con MTP no ha sido probada en esta cuantizacion.
- Idiomas: ingles y chino declarados.
- Capacidad de procesar prompts y generaciones largas: la configuracion de servicio documentada fija 131.072 tokens de contexto con cache KV en fp8_e4m3 y capacidad total de ~2,97M tokens de cache.
- Atencion DSA con backends prefill y decode en Triton en la configuracion ROCm/SGLang.

## Casos de uso

- Servicio de chat sobre 4x AMD Instinct MI350X/MI355X: el checkpoint esta disenado y probado para SGLang ROCm con TP4 y 103 GB de pesos por GPU, con lo que se puede atender un LLM de razonamiento y tool calling de gran escala dentro de un nodo de 4 aceleradores AMD.
- Atencion al cliente multi-turno de contexto muy largo: la cache KV disponible (2,97M tokens en 4 GPUs) permite mantener conversaciones largas o agrupar many-turnos concurrentes en memoria sin recortar el historial.
- Pipelines de agentes con cadenas de razonamiento y llamada a herramientas: el soporte de parser `glm47` de tool calling y de `glm45` de razonamiento encaja con frameworks de agentes que orquestan multiples pasos con APIs estilo OpenAI servidas por SGLang.
- Analisis y resumen de documentos extensos en ingles y chino: con 131k tokens de contexto configurado se pueden procesar informes, normativa o codigo de repositorios completos en una sola pasada.
- Codigo y ejecucion asistida en entornos de desarrollo: el modelo base es de proposito general con capacidad de tool calling; puede integrarse como backend de autocompletado o revision en entornos con infraestructura AMD.
- Evaluacion comparativa de cuantizaciones y despliegue ROCm: util para equipos que quieren medir el compromiso precision/rendimiento de MXFP4 W4A4 frente a MXFP8 oficial en su propio trafico, usando la receta Quark publicada.
- Despliegue en proveedores de modelo como servicio siempre respetando los terminos de Z.AI: la licencia derivada impone condiciones de revision de seguridad a operadores grandes de Model-as-a-Service.
- Generacion de codigo y razonamiento matematico con prompts largos: el benchmark disponible (GSM8K 5-shot) indica que la precision matematica se mantiene en 93,0% con la cuantizacion.

## Benchmarks y rendimiento

Medido en 4x MI350X (TP4) con las mismas flags de servidor para ambos checkpoints. Precision con GSM8K 5-shot, 1.319 preguntas de test, mediante `sglang.test.few_shot_gsm8k`. Velocidad con `sglang.benchmark.serving`, prompts aleatorios de 2.048 tokens de entrada y 1.024 de salida.

| Metrica | GLM-5.4 (MXFP8 oficial) | GLM-5.4-MXFP4 (este checkpoint) |
|---|---|---|
| Precision GSM8K | 94,8% | 93,0% |
| Tokens/s de salida, 1 usuario | 35 | 65 |
| Tokens/s de salida, 16 usuarios | 343 | 588 |
| Tiempo por token de salida, 1 usuario | 28,2 ms | 15,0 ms |
| Peso por GPU | 182 GB | 103 GB |
| Capacidad de cache KV | 1,25M tokens | 2,97M tokens |

El propio autor advierte que las cifras de velocidad son indicativas: se midieron en nodos compartidos con otros trabajos ejecutandose en las GPUs restantes. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) para esta cuantizacion. El autor indica ademas que la diferencia de precision frente a MXFP8 es de unos 1,8 puntos en GSM8K y que no ha probado la decodificacion especulativa con MTP con este checkpoint.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 443,5 GB (413 GiB) en disco. En la configuracion documentada de 4 GPUs en TP4 son aproximadamente 103 GB de pesos por GPU; la cuenta de la model card indica espacio para ~3M tokens de cache KV.
- GPUs recomendadas: AMD Instinct MI350X y MI355X, en cantidad de 4 (TP4) para el despliegue documentado. El modelo esta orientado a ROCm y no se documenta despliegue alternativo.
- GPU de consumo: no es viable. Con 413 GiB de pesos en safetensors y requisitos de TP4 en GPUs de datacenter, no cabe en tarjetas de consumo ni en configuraciones de una sola GPU.
- Opciones de despliegue: SGLang sobre ROCm, concretamente la imagen `lmsysorg/sglang-rocm:glm-5.4` (sglang 1.0.1.dev20261223). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, y el formato MXFP4 no es compatible directamente con GGUF/llama.cpp.
- Flags de servicio documentadas: `--tp-size 4`, `--dsa-prefill-backend triton`, `--dsa-decode-backend triton`, `--reasoning-parser glm45`, `--tool-call-parser glm47`, `--kv-cache-dtype fp8_e4m3`, `--mem-fraction-static 0.85`, `--context-length 131072`, con `SGLANG_USE_AITER=1`.
- Latencia y throughput: 15,0 ms por token de salida con 1 usuario (frente a 28,2 ms con MXFP8 oficial) y 65 tokens/s por usuario; 588 tokens/s agregados con 16 usuarios. Cifras indicativas medidas en nodos compartidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-5.4-MXFP4 (este) | 391.597.995.010 (MXFP4 en expertos) | 131.072 configurados; ~2,97M tokens de cache KV en 4 GPUs | 93,0% GSM8K 5-shot | GLM-5.4 License | 4x AMD MI350X/MI355X (ROCm) |
| GLM-5.4 MXFP8 oficial | no disponible en la informacion proporcionada (mismo base que BF16) | ~1,25M tokens de cache KV en 4 GPUs | 94,8% GSM8K 5-shot | GLM-5.4 License (Z.AI) | MI350X/MI355X; 182 GB por GPU |
| GLM-5.4-BF16 (`zai-org/GLM-5.4-BF16`) | no disponible (origen en BF16) | no disponible | no disponible | GLM-5.4 License | no disponible |
| `amd/GLM-5.2-MXFP4` | no disponible | no disponible | no disponible | no disponible | AMD Instinct (receta base reutilizada) |

La comparativa se limita a variantes de GLM-5.4 y a la receta de cuantizacion de GLM-5.2/MXFP4 citadas en la model card; no hay datos suficientes en la informacion proporcionada para comparar con modelos de otro fabricante.

## Limitaciones y advertencias

- Precision: perdida de aproximadamente 1,8 puntos en GSM8K frente a MXFP8 oficial (93,0% frente a 94,8%). No se han ejecutado otros benchmarks, por lo que el impacto en razonamiento, codigo, matematicas avanzadas, tool calling o tareas de vision no esta medido.
- Metodo de cuantizacion: round-to-nearest sin datos de calibracion. Metodos calibrados (GPTQ) o mayor precision en las capas de bucle podrian reducir la brecha, pero no se han publicado resultados.
- Decodificacion especulativa: la capa MTP esta en el checkpoint en BF16, pero no se ha probado la decodificacion especulativa con esta cuantizacion.
- Riesgo de alucinacion: al ser una cuantizacion del modelo base, los riesgos de alucinacion propios del LLM se mantienen; la ausencia de benchmarks no-GSM8K impide cuantificarlo en esta variante.
- Idiomas: solo se declaran ingles y chino. El soporte y el rendimiento en castellano no estan documentados ni evaluados.
- Compatibilidad de cargadores: las exclusiones en `quantization_config.exclude` de `config.json` estan escritas como patrones `re:` en lugar de nombres exactos de capa, porque las capas de bucle de GLM-5.4 se ejecutan dos veces y SGLang renumera la segunda pasada. Cargadores que no interpreten patrones pueden fallar con "alias layers have different parameter trees".
- Herramienta de cuantizacion: Quark 0.14 no tiene plantilla `glm_loop`; se uso la plantilla `glm5_next` como aproximacion.
- Licencia: es una licencia derivada (`glm-5.4`, tipo `other`) que copia sin cambios los terminos de Z.AI, incluida la condicion de revision de seguridad para operadores grandes de Model-as-a-Service. Revisar antes de uso comercial.
- Cifras de rendimiento medidas en nodos compartidos con otros trabajos en ejecucion; no deben tomarse como garantia en produccion.
- Solo se documenta despliegue en SGLang sobre ROCm con 4x MI350X/MI355X; no hay ruta soportada para CUDA, llama.cpp ni GPU de consumo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 24 de diciembre de 2026: es un experimento reciente de la comunidad, no un release oficial de Z.AI.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/OneNexus/GLM-5.4-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia (archivo LICENSE del repo): https://huggingface.co/OneNexus/GLM-5.4-MXFP4/blob/main/LICENSE
- Receta AMD de referencia citada: `amd/GLM-5.2-MXFP4` (repositorio no enlazado en la model card; buscar en Hugging Face bajo la organizacion `amd`)
- Herramienta de cuantizacion: AMD Quark 0.14 (`quark.torch`, `LLMTemplate`, `ModelQuantizer`)
- Runtime de servicio: SGLang con imagen `lmsysorg/sglang-rocm:glm-5.4` (sglang 1.0.1.dev20261223)
- Scripts de evaluacion y benchmark citados: `sglang.test.few_shot_gsm8k` y `sglang.benchmark.serving`
