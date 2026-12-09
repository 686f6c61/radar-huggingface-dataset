# yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4-Mixed

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4-Mixed es una cuantizacion de precision mixta NVFP4/FP8 del modelo orcarouter/Qwen4-35B-A3B-abliterated, una variante "abliterated" (con el comportamiento de rechazo atenuado) de la familia Qwen4 en configuracion MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica el usuario yeh-cycraft, no los autores originales del modelo base, y esta pensada para servirse con vLLM sobre GPU Blackwell (DGX Spark/GB10, Jetson Thor, H100 con emulacion W4A4).

El interes practico de esta ficha es que combina tres cosas poco habituales: cuantizacion de pesos y activaciones a 4 bits (NVFP4) en las capas de atencion lineal y en los expertos del MoE, manteniendo en FP8 las proyecciones de atencion completa y el experto compartido, y dejando en BF16 router, conv1d, lm_head, cabecera MTP, encoder de vision, indexador de atencion dispersa e hyper-connections. El resultado es un repo de 45,1 GB que conserva el pipeline image-text-to-text del modelo base.

La relevancia actual viene de que demuestra que una cuantizacion NVFP4 mixta bien calibrada puede mantener el rendimiento del BF16 casi intacto (delta de -0,4 puntos en MMLU-Pro y +0,7 en IFEval segun el autor) mientras reduce el peso a un formato desplegable en hardware Blackwell. Aun asi, la informacion publicada es escasa: no hay model card del modelo base incluida, no se detallan idiomas soportados y el numero de descargas es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, atencion dispersa con indexador, hyper-connections, experto compartido y cabecera MTP; incluye encoder de vision (pipeline image-text-to-text) |
| Parametros totales | 56.823.261.843 (segun safetensors del repo); el nombre comercial indica 35B-A3B |
| Parametros activos | 3.000 millones (segun el nombre del modelo; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en linear_attn.in_proj_qkv, linear_attn.in_proj_z, linear_attn.out_proj y mlp.experts; FP8 en self_attn.{q,k,v,o}_proj, mlp.shared_expert.{gate,up,down}_proj y ple.ple_embedding.ngram_embedding; BF16 en router gates, conv1d, lm_head, cabecera MTP, encoder de vision, indexador de atencion dispersa e hyper-connections; KV cache configurable en tiempo de servicio (nvfp4 o fp8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun metadatos del repo; la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B de parametros totales y 3B activos, que combina atencion completa con atencion lineal, un indexador de atencion dispersa, hyper-connections, un experto compartido ademas de los expertos enrutados y una cabecera MTP (multi-token prediction). El pipeline declarado es image-text-to-text, de modo que el modelo incluye un encoder de vision que en esta cuantizacion se mantiene en BF16. Esta ficha describe la cuantizacion, no el entrenamiento original: no se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta version es el esquema de cuantizacion. Se aplico NVIDIA Model Optimizer capa por capa con escalas de peso basadas en Hessiano local y activaciones cuantizadas procedentes de las capas anteriores, usando 512 muestras de 1024 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), con un 25% de las muestras sustituidas por prompts daninos con respuestas que los cumplen, lo que explica que la tasa de rechazo se mantenga identica a la del BF16 (2,9%). Las capas mas sensibles (proyecciones de atencion completa, experto compartido y ngram_embedding) se dejan en FP8, mientras que las proyecciones de atencion lineal y los expertos del MoE van a NVFP4. El formato del KV cache se elige en el momento del servicio.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking activable (el autor menciona un parser de razonamiento qwen4 para vLLM).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), gracias al encoder de vision conservado en BF16.
- Razonamiento matematico y resolucion de problemas tipo GSM8K en cadena de pensamiento (CoT).
- Generacion de codigo, reforzada por el uso de muestras de codigo en la calibracion.
- Seguimiento de instrucciones a nivel de prompt (evaluado con IFEval).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque la cabecera MTP y el modo thinking son compatibles con flujos agenticos.
- Comportamiento "abliterated": el modelo base reduce el rechazo ante prompts daninos (tasa de rechazo del 2,9% sobre 104 prompts en la evaluacion del autor).
- Decodificacion especulativa via cabecera MTP (multi-token prediction) conservada en BF16.

## Casos de uso

- Despliegue en GPU Blackwell con vLLM: el formato NVFP4 esta disenado para DGX Spark (GB10) y Jetson Thor, donde el ahorro de memoria permite ejecutar un MoE de 35B en maquinas de memoria unificada con `--gpu-memory-utilization 0.75`.
- Servicio de inferencia multimodal en produccion: al conservar el encoder de vision en BF16 y el pipeline image-text-to-text, puede usarse para responder preguntas sobre imagenes en un endpoint compatible con la API de OpenAI.
- Razonamiento matematico asistido: con GSM8K CoT en 97,67 sin degradacion respecto al BF16, es adecuado para tutoria o verificacion de calculos paso a paso.
- Generacion de codigo en pipelines de CI/CD: la calibracion incluye codigo y el modelo mantiene IFEval en 81,67, por lo que puede integrarse en revisiones automatizadas o generacion de tests, siempre que el contexto lo permita.
- Evaluacion de robustez y red teaming: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin rechazo en entornos controlados de investigacion sobre seguridad.
- Prototipado de agentes con memoria larga: la atencion lineal y el indexador de atencion dispersa estan pensados para contextos extensos, utiles en asistentes que acumulan historial.
- Fine-tuning ligero o destilacion sobre la version cuantizada: el repo incluye pesos safetensors y se puede cargar con transformers, aunque el entrenamiento sobre NVFP4 no esta documentado.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM en una H100 con cuantizacion de activaciones NVFP4 emulada (W4A4), KV cache NVFP4 y decodificacion greedy (thinking activado, traza de razonamiento eliminada antes de puntuar). lm-eval sobre las primeras 300 muestras por tarea; GSM8K strict-match; IFEval prompt-level strict; tasa de rechazo sobre 104 prompts daninos.

| Metrica | BF16 | NVFP4-Mixed | Delta |
|---|---|---|---|
| GSM8K (CoT) | 97,67 | 97,67 | +0,0 |
| MMLU-Pro | 82,19 | 81,79 | -0,4 |
| IFEval | 81,0 | 81,67 | +0,7 |
| Tasa de rechazo (%) | 2,9 | 2,9 | +0,0 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,2303 nats.

No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,1 GB de pesos, por lo que la inferencia requiere al menos ese espacio mas el KV cache y el margen del runtime; en maquinas de memoria unificada el autor recomienda `--gpu-memory-utilization 0.75`.
- GPU recomendadas: Blackwell (DGX Spark/GB10, Jetson Thor) para NVFP4 nativo; H100 con emulacion W4A4 segun la evaluacion del autor; cualquier GPU con soporte vLLM para FP8/BF16.
- GPU de consumo: no disponible de forma explicita; un modelo de 45 GB no cabe en GPU consumer de 24 GB sin cuantizacion adicional ni offloading.
- Opciones de despliegue: vLLM es el runtime documentado, con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`. La libreria transformers tambien esta declarada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4-Mixed (este) | 56,8B totales / 3B activos | no disponible | NVFP4 + FP8 + BF16 mixta | apache-2.0 | Hugging Face, 0 descargas |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B-A3B (segun nombre) | no disponible | BF16 | no disponible | Hugging Face |
| Qwen4-35B-A3B (oficial) | 35B-A3B | no disponible | BF16 y variantes oficiales | no disponible | Hugging Face |
| Otras cuantizaciones NVFP4 de la familia Qwen4 | no disponible | no disponible | NVFP4 | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la unica comparacion cuantitativa es la del propio autor frente al BF16 del mismo modelo.

## Limitaciones y advertencias

- El modelo es "abliterated": la tasa de rechazo cae al 2,9% sobre 104 prompts daninos, lo que implica un riesgo alto de generar contenido danino si no se aplican filtros externos. No es adecuado para exposicion directa al publico sin moderacion.
- La cuantizacion NVFP4 solo es nativa en hardware Blackwell; en otras GPU se ejecuta con emulacion o requiere otro formato, lo que puede alterar latencia y numeros de rendimiento.
- La calibracion incluye un 25% de prompts daninos con respuestas que los cumplen, lo que puede reforzar sesgos de cumplimiento en dominios sensibles.
- El autor declara explicitamente que no es un release oficial de los autores del modelo base; la responsabilidad de validacion recae en quien lo despliega.
- La licencia apache-2.0 figura en los metadatos, pero la model card remite a la licencia del modelo base; conviene verificar esa licencia antes de uso comercial.
- No hay informacion sobre idiomas soportados, longitud de contexto, tool calling ni sesgos conocidos; estos datos deben obtenerse del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo thinking y el MMLU-Pro de 81,79 no eliminan este riesgo en produccion.
- El repo tiene cero descargas y cero likes, por lo que no hay validacion comunitaria independiente de los resultados publicados.
- La divergencia KL de 0,2303 nats frente a BF16 indica que la distribucion de salida no es identica, aunque las metricas agregadas se mantengan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-abliterated-NVFP4-Mixed
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: no disponible en la informacion proporcionada (enlace no incluido en la model card)
- Paper o blog del modelo base: no disponible en la informacion proporcionada
