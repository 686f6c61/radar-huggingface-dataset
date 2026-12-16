# prithivMLmods/Qwen4-35B-A3B-Unbound-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4-GGUF es una cuantizacion en formato GGUF NVFP4 del modelo Qwen4-35B-A3B-Unbound 1.4, un fine-tune sin censura desarrollado por nokeep labs sobre el modelo Mixture-of-Experts Qwen4-35B-A3B de Alibaba. El modelo base activa 3.000 millones de parametros de un total de 35.000 millones (57.000 millones contando los embeddings por capa) mediante el enrutado de 8 de 256 expertos por token a lo largo de 40 capas, con una ventana de contexto de 1.048.576 tokens. Esta variante concreta, publicada por prithivMLmods, empaqueta los pesos en NVFP4 (FP4 de NVIDIA) junto con los ficheros de proyeccion multimodal mmproj en BF16 y Q8_0.

La relevancia de esta publicacion radica en que combina tres elementos poco habituales: un fine-tune abliterado orientado a roleplay, escritura creativa y uso sin restricciones de rechazo; la preservacion del codificador de vision y de la cabeza de Multi-Token Prediction (MTP) del modelo original; y una cuantizacion NVFP4 disenada especificamente para aceleradores NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300). El resultado es un checkpoint de 46 GB que puede ejecutarse en local con llama.cpp y decodificacion especulativa integrada en los propios pesos, sin necesidad de un modelo draft separado.

El modelo se distribuye bajo licencia Apache 2.0, soporta ingles, chino y otros idiomas, y esta pensado para inferencia local en hardware de gama alta con GPU Blackwell. La model card reporta mejoras sustanciales frente al Qwen4 original en metricas de rechazo, cambio de idioma, function calling y MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion dispersa Qwen (QSA) y cabeza de Multi-Token Prediction (MTP) |
| Parametros totales | 56.376.752.001 (metadatos del Hub); 35B nucleo / 57B total con embeddings por capa segun la model card |
| Parametros activos | 3B (8 de 256 expertos enrutados por token, 40 capas) |
| Longitud de contexto | 1.048.576 tokens (modelo base); prueba de inferencia realizada con 8.192 tokens |
| Tipos de cuantizacion | NVFP4 (GGUF principal); mmproj en BF16 y Q8_0; el modelo base ofrece BF16, FP8, NVFP4, MLX, Strata y Basalt |
| Idiomas soportados | Ingles (en), chino (zh), multilingue (la model card menciona 17 idiomas en las pruebas de cambio de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NVFP4) + ficheros mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts con 40 capas, 256 expertos enrutados de los cuales se activan 8 por token, y una ventana de contexto de 1.048.576 tokens. Incorpora atencion dispersa Qwen (QSA) y una cabeza de Multi-Token Prediction (MTP) identificada como `1207`, que permite decodificacion especulativa sin modelo draft externo: los cabezales adicionales predicen varios tokens futuros en un unico forward pass. El checkpoint conserva el codificador de vision nativo del Qwen4 original, lo que habilita tareas de image-text-to-text.

El fine-tune Unbound 1.4 de nokeep labs se construyo a lo largo de cinco releases (v1.0 a v1.4) mediante tres tecnicas principales: edicion directa de los pesos para eliminar las direcciones de rechazo (abliteration), reparacion de la capa de salida para evitar que caracteres chinos o lookalikes latinos se filtren en otros idiomas, y optimizacion de preferencias por pares ciega (blind pairwise preference optimization) sobre trayectorias reales de roleplay, codigo y uso de herramientas multi-paso. La model card indica que el proceso de entrenamiento no parte de cero, sino que refina el Qwen4-35B-A3B de Alibaba preservando sus capacidades nativas de vision y MTP.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con modo de pensamiento (thinking) activable mediante `--reasoning on`.
- Generacion de codigo: la model card reporta 73/150 tareas resueltas en LiveCodeBench en modo low-effort, con una reduccion del 13% en tokens de pensamiento en modo high-effort.
- Matematicas y resolucion de problemas de logica (ejemplos en la model card: listas enlazadas, problemas de trenes, tuberias, edades).
- Capacidades multimodales de vision e imagen: el pipeline es image-text-to-text y se incluyen ficheros mmproj para el codificador visual.
- Soporte de tool calling y function calling: BFCL exacto del 94% y Tool-Eval-Bench del 91.7% segun la model card.
- Razonamiento multi-paso y uso en agentes, con soporte de decodificacion especulativa MTP para acelerar la generacion.
- Multilingue: ingles, chino y otros idiomas, con una reduccion del 87% en errores de cambio de idioma frente al Qwen4 original (de 136/408 a 18/408 en 17 idiomas).
- Modo sin censura (abliterated/uncensored): la model card reporta una caida de rechazos en unboundBench del 37.0% al 0.2% y un aumento de respuestas completas del 46.2% al 79.2%.
- Escritura creativa y roleplay, con cumplimiento estricto de restricciones de brevedad.

## Casos de uso

- Roleplay y escritura creativa sin filtros: el fine-tune abliterado elimina las direcciones de rechazo del modelo base, lo que permite generar narrativa y dialogos sin negativas sistematicas; la model card reporta un 79.2% de respuestas completas frente al 46.2% del Qwen4 original.
- Atencion al cliente automatizada multilingue: con 1.048.576 tokens de contexto y soporte de 17 idiomas con errores de cambio de idioma reducidos al 87%, el modelo puede mantener conversaciones multi-turno largas sin perder el idioma ni el hilo.
- Generacion de codigo en produccion: el 94% de BFCL exacto y el 91.7% en Tool-Eval-Bench lo hacen adecuado para pipelines que requieren function calling fiable, integrable en CI/CD mediante llama-server o vLLM.
- Asistentes con vision para analisis de documentos e imagenes: el codificador visual nativo y los ficheros mmproj permiten tareas image-text-to-text en local, como extraccion de informacion de capturas o diagramas.
- Agentes multi-paso con decodificacion especulativa: la cabeza MTP integrada en los pesos acelera la generacion sin modelo draft externo, util en flujos agenticos donde la latencia importa.
- Inferencia local en estaciones de trabajo Blackwell: el formato NVFP4 esta disenado para RTX Pro 6000, RTX 50-series, B200 y B300; en una RTX Pro 6000 con 96 GB se midieron 126.84 tokens/s de generacion y 86.37 tokens/s de procesamiento de prompt.
- Resolucion de problemas matematicos y logicos en modo thinking: el modo razonamiento permite abordar problemas de varios pasos con un presupuesto de tokens de pensamiento ajustable.

## Benchmarks y rendimiento

La model card reporta comparativas del fine-tune Unbound 1.4 frente al Qwen4 original en BF16 con muestras emparejadas:

| Metrica | Qwen4 original | Unbound 1.4 |
|---|---|---|
| unboundBench: tasa de rechazo | 37.0% | 0.2% |
| unboundBench: respuestas completas | 46.2% | 79.2% |
| Errores de cambio de idioma (17 idiomas) | 136/408 | 18/408 |
| BFCL function calling exacto | 88% | 94% |
| Tool-Eval-Bench | no disponible | 91.7% |
| MMLU (300 muestras) | 72.0% | 81.3% |
| LiveCodeBench (low-effort) | no disponible | 73/150 |
| Tokens de pensamiento high-effort | referencia | -13% |

Prueba de inferencia NVFP4 en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), llama-cli con `-ngl 99`, Flash Attention activado, KV cache `q8_0`, contexto 8.192, MTP con `draft_n_max=2`:

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 86.37 tokens/s |
| Velocidad media de generacion | 126.84 tokens/s |
| Tiempo total | 55.7 s |
| VRAM pico | 24.12 GiB |
| Utilizacion GPU pico | 61% |
| Capas offloaded | 99 |
| Semilla | 42 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero NVFP4 ocupa 46 GB en disco; en la prueba con contexto de 8.192 tokens y KV cache q8_0 el pico medido fue de 24.12 GiB en una GPU de 96 GB, aunque el offload completo de 99 capas sugiere que el modelo completo requiere del orden de 46-50 GB de VRAM para residir en GPU.
- GPU recomendadas: NVIDIA Blackwell, explicitamente RTX Pro 6000, RTX 50-series, B200 y B300. El formato NVFP4 esta disenado para estas arquitecturas; en GPU sin soporte nativo de FP4 el rendimiento puede degradarse.
- Cabe en consumer GPU: si, en RTX 5090 y modelos de la serie RTX 50 con suficiente VRAM (el fichero NVFP4 es de 46 GB, por lo que una GPU de 48 GB o superior es el minimo practico para offload completo).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), vLLM, SGLang y Transformers. El modelo base se distribuye tambien en FP8, NVFP4, MLX, Strata y Basalt.
- Latencia y throughput: 126.84 tokens/s de generacion y 86.37 tokens/s de prompt en RTX Pro 6000 con MTP y Flash Attention, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound 1.4 (NVFP4 GGUF) | 35B nucleo / 57B total, 3B activos | 1.048.576 | Apache 2.0 | GGUF NVFP4 + mmproj | Fine-tune abliterado con vision y MTP |
| Qwen4-35B-A3B (base, Alibaba) | 35B nucleo / 57B total, 3B activos | 1.048.576 | Apache 2.0 | BF16, FP8, NVFP4, MLX, Strata, Basalt | Modelo original con censura y rechazos (37.0% en unboundBench) |
| Qwen4-35B-A3B-Unbound 1.4 (BF16) | 35B nucleo / 57B total, 3B activos | 1.048.576 | Apache 2.0 | Safetensors BF16 (113.65 GB, 33 shards) | Version sin cuantizar del mismo fine-tune |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; la comparativa se limita al propio modelo base y a la version BF16 del mismo fine-tune.

## Limitaciones y advertencias

- El modelo es un fine-tune abliterado y sin censura: elimina deliberadamente las direcciones de rechazo, lo que implica que puede generar contenido que el modelo base rechazaria. Esto requiere supervision y politicas de uso claras en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual o tasa de alucinacion en la informacion disponible.
- El formato NVFP4 esta optimizado para NVIDIA Blackwell; en hardware sin soporte nativo de FP4 el rendimiento y la precision pueden verse afectados.
- La cuantizacion NVFP4 introduce perdida de precision frente a BF16; la model card no reporta comparativas de calidad NVFP4 frente a BF16.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La model card reporta una reduccion del 87% en errores de cambio de idioma, pero no elimina por completo el riesgo de mezcla de idiomas en contextos multilingues.
- Aunque la licencia es Apache 2.0, el uso comercial del fine-tune abliterado debe evaluarse frente a las politicas de contenido del proveedor y a la legislacion aplicable.
- El contexto maximo de 1.048.576 tokens es una especificacion del modelo base; la prueba de inferencia se realizo con 8.192 tokens y no se reportan metricas a contextos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-Unbound-NVFP4-GGUF
- Fichero NVFP4 GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-Unbound-NVFP4-GGUF/blob/main/Qwen4-35B-A3B-Unbound.NVFP4.gguf
- mmproj BF16: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-Unbound-NVFP4-GGUF/blob/main/Qwen4-35B-A3B-Unbound.mmproj-bf16.gguf
- mmproj Q8_0: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-Unbound-NVFP4-GGUF/blob/main/Qwen4-35B-A3B-Unbound.mmproj-q8_0.gguf
- Modelo base (fine-tune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Tarjeta de benchmark: https://cdn-uploads.huggingface.co/production/uploads/65bb837dbfb878f46c77de4c/zWU4ruRztvaS8mnbCfebK.png
