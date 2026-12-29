# polecat19/Muse-Glimmer-1.5-30B-IQ6R-V4-DFlash2-Radiance

## Resumen

Muse-Glimmer-1.5-30B-IQ6R-V4-DFlash2-Radiance es una cuantizacion calibrada en 6 bits del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario polecat19 y empaquetada en el formato propietario `.rad` del motor de inferencia Radiance. El archivo integra en un unico contenedor el modelo principal, el drafter DFlash2 para decodificacion especulativa, el tokenizador y la plantilla de chat, lo que simplifica el despliegue en produccion sobre GPU AMD Radeon.

La relevancia de esta publicacion radica en que demuestra que una cuantizacion de 6 bits con calibracion GPTQ por capas (mezcla de 6 y 7 bits en la atencion) iguala o mejora ligeramente la fidelidad de un fichero de 8 bits round-to-nearest —KL media de 0,0024 frente a 0,0026— con un tamano de pesos de 26,72 GiB y un paso de decodificacion de 22,3 ms en configuracion TP=2. El modelo base es de 30.000 millones de parametros, admite entrada de imagen y texto (`image-text-to-text`) y esta licenciado bajo Apache-2.0.

Es importante senalar que este checkpoint **no es compatible con GGUF, vLLM ni Transformers**: solo funciona con Radiance 2.14.0 o superior, y las mediciones de calidad y velocidad se han realizado exclusivamente sobre texto de codigo y documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer multimodal del modelo base) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 622.592 tokens (max-model-len configurado en Radiance) |
| Tipos de cuantizacion | IQ6R-V4: 6 bits con capas de atencion a 7 bits; drafter a 4 bits (atencion) y 3 bits (FFN) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato Radiance; no GGUF, no safetensors estandar) |
| Tamano en disco | 28,7 GB en repositorio; 26,72 GiB de pesos |
| Metodo de cuantizacion | GPTQ calibrado (matrices Gram del modelo BF16 a TP=2) |
| Cache KV | int8 |
| Pipeline | image-text-to-text (torre de vision incluida) |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B, es un modelo de 30.000 millones de parametros con capacidad multimodal (entrada de imagen y texto) del que esta publicacion redistribuye unicamente los pesos cuantizados. No se dispone de informacion detallada en la ficha sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (datos, tokens, RLHF/DPO), por lo que estos datos quedan como no disponibles.

El proceso de cuantizacion si esta documentado: se genero con `rad-convert` de Radiance 2.14.0 usando la receta `museglimmer-1.5-30b-iq6r-v4.recipe`. La precision se distribuye por capas segun la receta —clase 6 bits, con algunas capas de salida de atencion a 7 bits— y todas las capas marcadas para calibracion se cuantizaron con GPTQ calibrado sobre aproximadamente 307.000 tokens de codigo y documentacion tecnica (Python, shell, YAML, Markdown). El drafter DFlash2 (Muse-Glimmer-1.5-30B-assistant) se cuantizo a 4 bits en atencion y 3 bits en FFN; dado que el modelo principal verifica cada token especulado, la precision del drafter afecta a la velocidad pero no a la calidad de la salida. El repositorio incluye tambien la torre de vision, aunque no se han publicado pruebas especificas de vision con este fichero.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 622.592 tokens configurados).
- Entrada multimodal imagen-texto (`image-text-to-text`): la torre de vision esta empaquetada, aunque no se ha validado por separado en este fichero.
- Decodificacion especulativa integrada mediante drafter DFlash2 con 15 tokens especulativos propuestos por iteracion.
- Modo de servicio en produccion con pares de tensores TP=2 y cable de intercambio `wht6` (cuantizado en 6 bits).
- Gestion de KV cache en int8, con capacidad de 3.735.616 tokens en 12 GiB por tarjeta.
- Soporte de tool calling, agentes, multilingueismo y modo de razonamiento: no disponible (no documentado en la informacion proporcionada).

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede mantener conversaciones de multiples turnos con ventanas de hasta 622.592 tokens, lo que permite concatenar historial, politicas corporativas y documentacion de producto sin truncar.
- **Asistencia a la programacion en gran repositorio**: con contexto de 622K tokens puede cargar grandes bases de codigo y responder preguntas transversales, aprovechando la decodificacion especulativa para reducir la latencia en sesiones interactivas.
- **Generacion de codigo en pipelines**: al estar empaquetado con el tokenizador y la plantilla de chat en un unico `.rad`, resulta adecuado para despliegues automatizados en Radiance con configuracion declarativa de `max-num-seqs` y `max-num-batched-tokens`.
- **Documentacion tecnica y resumenes largos**: dado que la calibracion se realizo sobre texto tecnico (YAML, Markdown, shell), el modelo mantiene una fidelidad muy alta (98,46% de acuerdo top-1 frente al BF16) en tareas de generacion y resumen de documentacion.
- **Servicio de inferencia dedicado en GPU AMD**: su optimizacion para ROCm y Radeon R9700 permite desplegar un modelo de 30B en formato 6-bit con hasta 6 secuencias concurrentes de 622K tokens en dos tarjetas.
- **Evaluacion comparativa de cuantizaciones**: el fichero esta disenado para ser comparado directamente con los hermanos IQ8R e IQ4R-V4 en las mismas condiciones (KL divergencia, perplejidad y throughput), sirviendo como banco de pruebas para elegir el punto de equilibrio precision-tamano.

## Benchmarks y rendimiento

Calidad medida contra el modelo BF16 sobre 158.780 posiciones de token procedentes de 15 documentos del mismo tipo de texto, en int8 KV, `wht6` TP=2 y sin decodificacion especulativa:

| Metrica | IQ6R-V4 (este) | IQ8R (RTN) | IQ4R-V4 |
|---|---|---|---|
| KL divergencia media | 0,0024 | 0,0026 | 0,0099 |
| KL p99,9 | 0,151 | 0,173 | 0,491 |
| KL p99,99 | 0,954 | 1,547 | 2,003 |
| Acuerdo top-1 | 98,46% | 98,49% | 96,85% |
| Perplejidad vs BF16 | x1,0004 | x1,0001 | x1,0061 |
| Top token cambiado con BF16 >=99% | 2 de 89.355 | 2 de 89.355 | 5 de 89.355 |

Rendimiento en 2x AMD Radeon AI PRO R9700 (gfx1201), TP=2, Radiance 2.14.0:

- Paso de decodificacion mas rapido: 22,3 ms (frente a 29,0 ms en IQ8R y 21,2 ms en IQ4R-V4).
- Una finalizacion de chat de 1.500 tokens: 172,6 tok/s con DFlash2 (muestra unica).
- Capacidad KV en int8: 3.735.616 tokens en 12 GiB por tarjeta (6 secuencias de 622.592 tokens).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,72 GiB de pesos mas cache KV en int8; el despliegue publicado usa 12 GiB de KV por tarjeta en dos GPU, es decir, aproximadamente 27-40 GiB totales en funcion de la longitud de contexto activa.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (configuracion validada por el autor, gfx1201); no hay datos de despliegue en NVIDIA.
- Cabe en GPU de consumo: no en una unica tarjeta de 24 GB; no se han publicado pruebas en configuraciones consumer.
- Opciones de despliegue: exclusivamente Radiance 2.14.0 o superior con el fichero `.rad`. No es compatible con vLLM, TGI, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: 22,3 ms por paso de decodificacion y 172,6 tok/s en una finalizacion de 1.500 tokens con DFlash2, en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Fidelidad (KL) | Notas |
|---|---|---|---|---|---|---|
| IQ6R-V4 (este) | 30B | 622.592 | 6/7 bits | Apache-2.0 | 0,0024 | Incluye drafter DFlash2 |
| IQ8R (RTN) | 30B | No disponible | 8 bits | Apache-2.0 | 0,0026 | 29,0 ms por paso |
| IQ4R-V4 | 30B | No disponible | 4 bits | Apache-2.0 | 0,0099 | 21,2 ms por paso, menor fidelidad |
| Muse-Glimmer-1.5-30B (BF16) | 30B | No disponible | 16 bits | Apache-2.0 | Referencia | Base sin cuantizar |

## Limitaciones y advertencias

- El fichero solo es utilizable con el motor Radiance 2.14.0 o superior; intentar cargarlo en vLLM, Transformers, llama.cpp u Ollama fallara.
- La evaluacion de calidad se realizo unicamente sobre texto de codigo y documentacion tecnica; el comportamiento en prosa, conversacion general o contenido multilingue no esta medido.
- La torre de vision esta incluida pero el autor no ha validado la calidad de vision con este fichero, por lo que el uso multimodal debe tratarse como no verificado.
- Las mediciones de velocidad proceden de una muestra unica (una finalizacion de 1.500 tokens), lo que limita la fiabilidad estadistica de las cifras de throughput.
- No hay datos publicados de sesgos, alucinaciones ni idiomas soportados del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero obliga a conservar avisos de copyright y a declarar los cambios realizados respecto de los pesos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre el fichero.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/polecat19/Muse-Glimmer-1.5-30B-IQ6R-V4-DFlash2-Radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Version IQ8R: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance
- Version IQ4R-V4: https://huggingface.co/polecat19/Muse-Glimmer-1.5-30B-IQ4R-V4-DFlash2-Radiance
