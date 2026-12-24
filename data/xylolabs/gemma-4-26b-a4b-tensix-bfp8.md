# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 es una conversión cuantizada del modelo base google/gemma-4-26B-A4B, empaquetada específicamente para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal, tt-nn y tt-forge. La cuantización emplea formatos de coma flotante por bloques (block floating point) propietarios, bfloat4_b y bfloat8_b, aplicados a los módulos de atención, MLP y expertos enrutados del modelo, dejando el resto de los pesos en bf16. El resultado es un modelo multimodal image-text-to-text reducido a entre 17,9 GB (BFP4) y 30,2 GB (BFP8) en formato empaquetado, frente al tamaño en bf16 del modelo base.

El modelo resuelve un problema específico de despliegue: llevar un modelo grande de mezcla de expertos a NPUs de Tenstorrent con la menor degradación posible. Los datos de fidelidad publicados por el autor reportan una KL media de 0,00268 para BFP8 y 0,04541 para BFP4 medida sobre 8.184 posiciones de texto de WikiText-2 y Wikipedia en coreano. La variante BFP8, objeto de esta ficha, mantiene una KL muy inferior a BFP4 a cambio de aproximadamente 12 GB adicionales de almacenamiento.

La relevancia actual es doble: por un lado, el modelo base es un modelo multimodal de última generación con arquitectura de mezcla de expertos de 26.000 millones de parámetros totales; por otro, esta conversión demuestra que es viable ejecutar ese calibre de modelo en hardware alternativo a GPU con decodificación en entorno de producción. El repositorio tiene muy poca tracción por ahora (48 descargas, 1 like) y el último commit es del 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 26.000 millones (según el identificador del modelo base; recuento sin verificar) |
| Parametros activos | 4.000 millones (según el identificador del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat8_b en atención, MLP y expertos enrutados; resto en bf16 (variante BFP8 de esta ficha). El repositorio incluye también BFP4 (bfloat4_b) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (coincide con el modelo base; modificaciones documentadas en NOTICE) |
| Formato de pesos | Safetensors empaquetados en el formato packed de tensix-bfp-gptq; se pueden desempaquetar a bf16 |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B, un modelo multimodal de mezcla de expertos con 26.000 millones de parámetros totales y 4.000 millones activos por token, según el propio identificador del modelo. La conversión de Xylolabs no entrenó el modelo desde cero ni realizó fine-tuning: aplica cuantización post-entrenamiento con el formato de coma flotante por bloques de Tenstorrent (BFP), en concreto bfloat8_b para los módulos de atención, las capas MLP y los expertos enrutados, manteniendo el resto de la red en bf16. Existe además una variante BFP4 cuantizada a bfloat4_b.

El autor no publica detalles sobre el proceso de cuantización (número de ejemplos de calibración, metodología concreta de GPTQ, sensibilidad por capa) más allá de las métricas de fidelidad reportadas. Se evalúa la divergencia en KL frente al modelo base: 0,00268 para BFP8 y 0,04541 para BFP4, calculadas sobre 8.184 posiciones de texto plano de WikiText-2 test y Wikipedia en coreano. En la validación de generación codiciosa de 32 tokens, la salida coincide 32/32 con transformers en todas las configuraciones medidas, con una correlación de Pearson por capa (PCC) de al menos 0,999977. No se indica si el modelo base fue entrenado con RLHF, DPO o alguna variante, ni datos de composición del conjunto de entrenamiento.

## Capacidades

- Procesamiento multimodal image-text-to-text: el pipeline declarado acepta imagen y texto como entrada. En Tenstorrent Blackhole, las ejecuciones con imagen (`--image`) requieren tensix-runner v0.2.0 o superior.
- Generación de texto autoregresiva en decodificación directa (sin decodificación especulativa ni MTP en los benchmarks publicados).
- Operación en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner y tensix-kernels sobre TT-NN 0.83.0.
- Desempaquetado a bf16 con tensix-bfp-gptq para quien necesite el formato estándar.
- Soporte de multi-chip con paralelismo tensorial (TP2 y TP4) en Blackhole para las configuraciones medidas.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada (heredadas potencialmente del modelo base, pero no documentadas en esta model card).
- Idiomas: no documentados; la evaluación de fidelidad de cuantización incluyó coreano y texto en inglés, pero el autor no publica lista oficial de idiomas soportados.

## Casos de uso

- Servicio de inferencia multimodal en infraestructura Tenstorrent: el modelo acepta entrada de imagen y texto, por lo que puede desplegarse en TT-QuietBox 2 con Blackhole para tareas de descripción de imágenes o preguntas y respuestas sobre imágenes sin recurrir a GPUs CUDA.
- Evaluación de hardware alternativo en I+D: con 30,2 GB en BFP8 el modelo entra en un sistema de dos o cuatro Blackhole p300c, lo que permite caracterizar el rendimiento real de NPUs Tenstorrent frente a un modelo de referencia de 26.000 millones de parámetros y 4.000 millones activos.
- Prototipado con control de presupuesto energético: los datos reportados dan 1,181 J/token en la configuración TP2 con BFP8 (87,51 tokens/s, 120,4 W), lo que encaja en entornos con límites térmicos o de potencia donde interesa medir eficiencia energética por token.
- Despliegue on-premise con paralelismo tensorial: la configuración TP2 o TP4 documentada (hasta 105 tokens/s en generación con BFP4 y 87,51 con BFP8 en TP2) permite repartir el modelo entre varias NPUs cuando la aplicación exige más throughput que una sola tarjeta.
- Investigación de cuantización BFP: el modelo sirve como referencia para estudiar la pérdida de calidad (KL media de 0,00268 en BFP8 frente a 0,04541 en BFP4) en bloques de red con mezcla de expertos, con resultados reproducibles a partir de la documentación de BENCHMARKS.md.
- Integración en pipelines que exigen recuento fiel de salida: la coincidencia 32/32 en generación codiciosa de 32 tokens con transformers permite usar esta conversión en tareas donde el determinismo y la paridad numérica con la implementación de referencia son requisitos contractuales.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada simple sin MTP; tensix-runner fuente del 15 al 18 de diciembre de 2026, tensix-kernels del 14 al 17 de diciembre de 2026, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed (BFP4) | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| bfp4-packed (BFP4) | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| bfp4-packed (BFP4) | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| bfp8-packed (BFP8) | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Métricas de fidelidad de cuantización frente al modelo base (8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Tamano empaquetado (GB) | KL media | Coincidencia greedy-32 | PCC por capa |
|---|---:|---:|---:|---:|
| BFP8 (bfp8-packed) | 30,168 | 0,00268 | 32/32 | >= 0,999977 |
| BFP4 (bfp4-packed) | 17,926 | 0,04541 | 32/32 | >= 0,999977 |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) del modelo base ni de la variante cuantizada en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 30,168 GB empaquetados en BFP8 (bfp8-packed); 17,926 GB en BFP4 (bfp4-packed); tamaño total del repositorio en Hugging Face: 44,0 GB.
- Memoria acelerador necesaria: no disponible como cifra de VRAM aislada. No obstante, el modelo entra en el sistema TT-QuietBox 2 con Blackhole en configuraciones de 1 chip (solo BFP4), 2 chips (TP2) y 4 chips (TP4).
- GPU: no apto para GPUs CUDA en su formato actual; está empaquetado para NPUs Tenstorrent Wormhole y Blackhole. Para ejecutarlo en GPU sería necesario desempaquetar a bf16 con tensix-bfp-gptq y desplegar el modelo base.
- Opciones de despliegue: tensix-runner v0.2.0 o superior (con soporte de imagen `--image`) y tensix-kernels, ambos del repositorio GitHub de XylolabsInc, sobre TT-NN 0.83.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento esperado en Blackhole p300c:
  - BFP8 con 2 chips (TP2): prefill de 512 tokens a 2.639,21 tokens/s, generación de 128 tokens a 87,51 tokens/s, decodificación en 4.096 tokens de contexto a 83,47 tokens/s, 101,87 tokens/s en estado estable, 120,4 W y 1,181 J/token.
  - BFP4 con 1 chip: 2.519,67 tokens/s en prefill, 89,28 tokens/s en generación, 80,54 tokens/s a 4.096 tokens de contexto, 101,85 en estado estable, 62,4 W y 0,612 J/token.
  - BFP4 con 2 y 4 chips: hasta 105,24 tokens/s en generación y 123,21 en estado estable, a costa de 199,6 W y 1,620 J/token en TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tensix-BFP8 | 26B totales / 4B activos (sin verificar) | no disponible | Safetensors packed BFP8; NPU Tenstorrent | Apache 2.0 | Hugging Face, 48 descargas |
| Xylolabs/gemma-4-26B-A4B-Tensix (BFP4) | 26B totales / 4B activos (sin verificar) | no disponible | Safetensors packed BFP4; NPU Tenstorrent | Apache 2.0 | Mismo autor, 17,926 GB |
| google/gemma-4-26B-A4B | 26B totales / 4B activos (sin verificar) | no disponible | Formato original del modelo base; no documentado en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al propio modelo base y a la variante BFP4 del mismo autor. No hay información suficiente para contrastar con otros cuantizadores (GPTQ, AWQ, GGUF) ni con otros modelos de mezcla de expertos equivalentes.

## Limitaciones y advertencias

- El formato de pesos empaquetado solo corre en NPUs Tenstorrent con tensix-runner y tensix-kernels; no es usable en GPUs NVIDIA/AMD sin desempaquetado previo a bf16.
- Sesgos: no documentados por el autor. Al ser una cuantización post-entrenamiento del modelo base sin re-entrenamiento, los sesgos del modelo base se conservan íntegramente.
- Riesgo de alucinación: no evaluado en la información disponible. La degradación por cuantización en BFP8 es pequeña en términos de KL (0,00268), pero no se reportan benchmarks de tareas generativas más allá de la coincidencia greedy de 32 tokens.
- La variante BFP4 (KL 0,04541) es aproximadamente diecisiete veces menos fiel que BFP8; se debe elegir BFP8 cuando la exigencia de calidad lo justifique.
- Idiomas: no se publica lista oficial. Las pruebas de fidelidad incluyen inglés y coreano, pero no hay garantía explícita de cobertura multilingüe.
- Restricción de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con la obligación de conservar la licencia y el aviso de modificaciones (NOTICE). El modelo base también es Apache 2.0, lo que evita conflictos de licencia en la redistribución.
- Aviso de marcas: el proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- La generación en los benchmarks se realizó en modo de traza simple con MTP desactivado; el rendimiento con decodificación especulativa activada no está documentado.
- La model card cita un comando de descarga con un identificador de modelo distinto (`Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix`) que no coincide con el identificador del repositorio `Xylolabs/gemma-4-26B-A4B-Tensix-BFP8`; conviene verificar el nombre antes de automatizar la descarga.
- Recuento de descargas muy bajo (48) y un único like: la adopción comunitaria es mínima y el soporte está condicionado a la actividad del repositorio de Xylolabs.
- El recuento de parámetros procede del nombre del modelo y no se ha verificado de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runner en GitHub: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels de Tenstorrent: https://github.com/XylolabsInc/tensix-kernels
- Documentación de benchmarks citada (BENCHMARKS.md): no disponible como enlace directo en la información proporcionada
