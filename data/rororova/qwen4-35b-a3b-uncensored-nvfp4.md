# rororova/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario rororova. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales (image-text-to-text) al que se le han eliminado los rechazos (abliteration) y que despues se ha reempaquetado en el formato de 4 bits que las GPU NVIDIA Blackwell ejecutan de forma nativa. El resultado ocupa 47 GB frente a los 114 GB del checkpoint original en BF16.

El modelo parte del checkpoint NVFP4 de RadixArk (generado con NVIDIA Model Optimizer v0.48.0) y sustituye unicamente los 78 tensores que la edicion de "uncensoring" habia modificado, re-cuantizando los down-projections de los expertos enrutados de las 26 capas editadas. El resto de pesos se copia byte a byte del checkpoint de RadixArk, de modo que el layout de shards y el `model.safetensors.index.json` son identicos y el modelo funciona como reemplazo directo.

Es relevante para quienes despliegan modelos abliterated en hardware Blackwell (B200, GB200, DGX Spark GB10, RTX PRO 6000 Blackwell) y necesitan el ahorro de memoria del formato FP4 sin perder las caracteristicas del modelo sin censura. El autor reporta perplexity de 4,712 con KV cache de 16 bits y 12/12 tareas de codigo superadas en pruebas funcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con capas de atencion lineal y atencion estandar |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato nativo Blackwell); KV cache soportada en 8 y 16 bits |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (pesos); scripts en MIT |
| Formato de pesos | safetensors (NVFP4), con `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer de tipo mixture of experts con 256 expertos enrutados por capa, atencion lineal en parte de las capas y una cabeza MTP (multi-token prediction). Incluye un componente de vision que habilita la modalidad image-text-to-text y una tabla n-gram. El checkpoint base fue entrenado por el equipo Qwen y posteriormente editado por OpenUncensored para eliminar los rechazos mediante abliteration; no se dispone de detalles sobre el dataset de entrenamiento original ni sobre el volumen de tokens en la informacion proporcionada.

La innovacion tecnica de este checkpoint concreto es el proceso de cuantizacion: los 52 tensores residuales de las capas 8-33 (salida de atencion lineal, salida de atencion y down-projection del experto compartido) se mantienen en BF16 copiados del modelo sin censura; los down-projections de los expertos enrutados de las 26 capas editadas se re-cuantizan a NVFP4 con una busqueda de escalas por bloque basada en MSE, conservando las escalas de entrada de RadixArk. El error relativo de los expertos re-cuantizados es de 0,0858-0,0860, comparable al 0,085-0,089 del propio RadixArk en las capas no editadas. El resto de pesos (router, embeddings, vision, cabeza MTP) se copia sin cambios.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto; la plantilla de chat acepta `reasoning_effort` con valores `xhigh`, `high`, `low` u `off`.
- Generacion de codigo: supera 12/12 tareas de codigo con pruebas unitarias en las comprobaciones del autor.
- Tool calling / function calling: 4/4 llamadas correctas en las pruebas funcionales reportadas.
- Procesamiento multimodal image-text-to-text gracias al componente de vision heredado del modelo base.
- Comportamiento sin censura: 0/8 rechazos en prompts limite que el Qwen4 original rechaza.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de decodificacion multi-token mediante la cabeza MTP.
- Compatibilidad con servidores OpenAI-compatible (SGLang, y presumiblemente vLLM).

## Casos de uso

- Investigacion sobre alineacion y abliteration: permite estudiar como se comporta un modelo sin rechazos tras una cuantizacion agresiva a 4 bits, comparando su perplexity (4,712) con la del checkpoint BF16 y verificando que la edicion sobrevive al proceso.
- Despliegue en DGX Spark GB10: con 47 GB de pesos cabe en la memoria unificada del dispositivo y el autor ofrece builds listos para usar a 112 y 138 tok/s, adecuados para prototipado local de asistentes multimodales.
- Generacion de codigo en pipelines internos: las 12/12 tareas de codigo superadas y el soporte de tool calling lo hacen utilizable en entornos de CI/CD donde se requiera un modelo autoalojado con licencia Apache 2.0.
- Evaluacion de cuantizaciones NVFP4: sirve como referencia para medir la degradacion introducida por FP4 frente a BF16 en un MoE de 35B con expertos enrutados, gracias a que el layout es identico al de RadixArk.
- Analisis de contenido sin restricciones de rechazo: para casos de estudio de seguridad, red teaming o analisis de texto donde los filtros del modelo original interfieren con la tarea, siempre bajo responsabilidad del operador.
- Servicio multimodal autoalojado: al soportar image-text-to-text y ejecutarse en SGLang con API compatible con OpenAI, puede integrarse como backend de un asistente que procese imagenes y texto en infraestructura propia Blackwell.
- Benchmarking de motores de inferencia: el autor valida el checkpoint a traves del motor Infernix con carga bit-exacta, lo que permite comparar el rendimiento de distintos motores (SGLang, vLLM, Infernix) sobre los mismos pesos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplexity (corpus de 261K tokens, KV cache 16 bits) | 4,712 |
| Perplexity (KV cache 8 bits) | 4,713 |
| Tareas de codigo con pruebas unitarias (temperatura 0) | 12/12 |
| Tool calls correctas | 4/4 |
| Rechazos en prompts limite | 0/8 |
| Throughput en DGX Spark (build Fast-HighQuality) | 112 tok/s |
| Throughput en DGX Spark (build Fastest) | 138 tok/s |
| Error relativo de expertos re-cuantizados | 0,0858-0,0860 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 47 GB para los pesos en NVFP4, mas la memoria de KV cache (soportada en 8 y 16 bits) y el overhead del runtime.
- GPU obligatorias: NVIDIA Blackwell exclusivamente (B200, GB200, GB300, RTX PRO 6000 Blackwell, DGX Spark GB10). El formato NVFP4 no se ejecuta de forma nativa en generaciones anteriores.
- No cabe en GPU de consumo convencionales (RTX 4090, 3090) por formato y por volumen de memoria; en DGX Spark GB10 si cabe gracias a su memoria unificada.
- Opciones de despliegue: SGLang con `--trust-remote-code` (receta documentada en el cookbook de Qwen4); vLLM deberia cargarlo por compatibilidad de layout, aunque el autor no lo ha verificado; Infernix es el unico motor probado por el autor.
- Latencia y throughput: 112 tok/s en el build Fast-HighQuality y 138 tok/s en el build Fastest sobre DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rororova/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B (3B activos) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face |

La diferencia principal frente a RadixArk es la eliminacion de rechazos y el tamano (47 GB frente a 114 GB del BF16 de OpenUncensored). Frente al Qwen4 original, el checkpoint de rororova responde a prompts que el modelo stock rechaza, con una perplexity medida de 4,712.

## Limitaciones y advertencias

- Modelo sin censura: responde a solicitudes que el Qwen4 original declina; el operador es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Requiere hardware NVIDIA Blackwell; no es ejecutable en GPU Ampere, Ada o anteriores.
- El autor solo ha probado el checkpoint con el motor Infernix; la compatibilidad con SGLang y vLLM es esperada por identidad de layout pero no verificada.
- La cuantizacion NVFP4 introduce un error relativo de aproximadamente 0,086 en los expertos re-cuantizados, lo que puede degradar tareas sensibles a precision numerica.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la comparacion de calidad con otros modelos es limitada.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.
- La model card no detalla la longitud de contexto soportada ni la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rororova/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build para DGX Spark (alta calidad): https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Build para DGX Spark (mas rapido): https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Motor de inferencia Infernix: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Cookbook de SGLang para Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
