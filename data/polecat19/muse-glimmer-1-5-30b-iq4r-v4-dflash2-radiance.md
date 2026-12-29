# polecat19/Muse-Glimmer-1.5-30B-IQ4R-V4-DFlash2-Radiance

## Resumen

Muse-Glimmer-1.5-30B-IQ4R-V4-DFlash2-Radiance es una cuantizacion calibrada de 4 bits del modelo multimodal image-text-to-text Muse-Glimmer-1.5-30B, publicada por el usuario polecat19 para el motor de inferencia Radiance. El archivo `.rad` de 23,5 GB (21,89 GiB de pesos) empaqueta en un unico contenedor el modelo principal cuantizado, un drafter DFlash2 para decodificacion especulativa, el tokenizador y la plantilla de chat.

El modelo resuelve el problema de servir un modelo de 30B parametros con vision en hardware consumer o de gama profesional con VRAM limitada, manteniendo una fidelidad alta frente al modelo BF16 original: KL divergence media de 0,0099 y acuerdo top-1 del 96,85% sobre texto de codigo y documentacion tecnica. Es relevante ahora porque demuestra un flujo de cuantizacion 4-bit agresivo (trellis IQ4R en atencion y FFN) combinado con decodificacion especulativa integrada en el mismo archivo, con metricas de velocidad medidas en GPU AMD Radeon AI PRO R9700.

La ficha documenta exclusivamente los datos publicados por el autor en la model card; el resto de parametros del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (arquitectura interna exacta del modelo base no disponible) |
| Parametros totales | 30B (segun nombre del modelo base); el archivo cuantizado ocupa 21,89 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 622.592 tokens por secuencia en la configuracion de servicio medida (capacidad KV de 3.735.616 tokens) |
| Tipos de cuantizacion | IQ4R-V4 (trellis 4-bit en q/k/v/gate de atencion y FFN con GPTQ calibrado; 5-bit en salida de atencion); drafter con atencion 4-bit y FFN 3-bit; embeddings, normas, cabeza de salida y vision tower sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato propietario de Radiance); no es GGUF, vLLM ni Transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 Muse-Glimmer-1.5-30B realizada con `rad-convert` de Radiance 2.14.0, usando la receta `museglimmer-30b-iq4r-v4.recipe`. Las matrices q, k, v y gate de la atencion se cuantizan a 4 bits con cuantizacion trellis, la proyeccion de salida de atencion a 5 bits y el bloque FFN a 4 bits mediante GPTQ calibrado. Las embeddings, normas, cabeza de salida y el vision tower se mantienen en la precision del checkpoint original.

La calibracion se realizo con aproximadamente 307.000 tokens de codigo y documentacion tecnica (Python, shell, YAML, Markdown), capturando matrices de Gram completas del modelo BF16 con TP=2 mediante la pasada de calibracion de Radiance. En el mismo archivo se incluye el drafter DFlash2 (Muse-Glimmer-1.5-30B-assistant) cuantizado a 4 bits en atencion y 3 bits en FFN; el modelo principal verifica cada token propuesto, por lo que la precision del drafter afecta solo a la velocidad y no a la salida. No se dispone de datos sobre el entrenamiento original del modelo base (composicion del dataset, RLHF/DPO, numero de tokens).

## Capacidades

- Generacion de texto y procesamiento multimodal image-text-to-text (pipeline declarado); el vision tower esta incluido en el archivo, aunque el autor indica que la vision no se probo por separado con esta cuantizacion.
- Razonamiento y generacion de codigo en dominios cubiertos por la calibracion (Python, shell, YAML, Markdown).
- Decodificacion especulativa integrada mediante DFlash2 con hasta 15 tokens especulativos por paso.
- Ventana de contexto muy larga: hasta 622.592 tokens por secuencia con KV cache int8 y 6 secuencias simultaneas.
- Tool calling, function calling, capacidades de agente, thinking mode y multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia sobre repositorios de codigo extensos: con hasta 622.592 tokens de contexto por secuencia, el modelo puede cargar ficheros completos, documentacion y trazas de build para responder preguntas con el contexto integro en una sola pasada.
- Generacion de codigo en entornos con GPU AMD: el archivo esta optimizado para Radiance sobre ROCm (gfx1201) con TP=2, siendo una opcion para equipos con Radeon AI PRO R9700 a los que que no se orientan los checkpoints GGUF o vLLM estandar.
- Servicio de chat de baja latencia con decodificacion especulativa: DFlash2 alcanza un paso de decodificacion de 21,2 ms y 182 tok/s en una finalizacion de 1.500 tokens, adecuado para asistentes interactivos en produccion.
- Procesamiento masivo de documentacion tecnica en lote: la capacidad de 6 secuencias de 622.592 tokens en 12 GiB de KV cache int8 por tarjeta permite paralelizar analisis de documentos largos sin fragmentar el contexto.
- Analisis multimodal con imagenes: el pipeline image-text-to-text y el vision tower preservado permiten clasificar, describir o razonar sobre capturas de pantalla y diagramas tecnicos, siempre que se valide el comportamiento en vision, no probado por el autor.
- Evaluacion de tecnicas de cuantizacion en investigacion: las metricas de KL divergence, acuerdo top-1 y perplexity frente a BF16 publicadas permiten usar el checkpoint como referencia reproducible en estudios de cuantizacion 4-bit con trellis y GPTQ.

## Benchmarks y rendimiento

Fidelidad frente al modelo BF16 sobre 158.780 posiciones de tokens de un conjunto separado de 15 documentos de codigo y documentacion, con KV cache int8, `wht6` TP wire, TP=2 y decodificacion especulativa desactivada:

| Metrica | IQ4R-V4 (este archivo) | IQ8R (RTN) |
|---|---|---|
| KL divergence media | 0,0099 | 0,0026 |
| KL divergence p99.9 | 0,49 | 0,17 |
| Acuerdo top-1 | 96,85% | 98,49% |
| Perplexity vs BF16 | x1,0061 | x1,0001 |
| Top token cambiado donde BF16 >= 99% seguro | 5 de 89.355 | 2 de 89.355 |

Rendimiento medido en 2x AMD Radeon AI PRO R9700 (gfx1201), TP=2, Radiance 2.14.0:

| Metrica | Valor |
|---|---|
| Paso de decodificacion mas rapido | 21,2 ms (IQ8R en la misma maquina: 29,0 ms) |
| Finalizacion de chat de 1.500 tokens | 182 tok/s con DFlash2 (muestra unica) |
| Capacidad KV en int8 | 3.735.616 tokens en 12 GiB por tarjeta |
| Secuencias concurrentes | 6 de 622.592 tokens cada una |

No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el archivo pesa 23,5 GB (21,89 GiB de pesos); con TP=2 sobre 2x Radeon AI PRO R9700 el autor configura 12 GiB de KV cache por tarjeta, lo que implica al menos 24 GB de VRAM total repartidos en dos tarjetas.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201) con ROCm es la unica configuracion medida.
- GPU consumer: no hay datos de ejecucion en una unica GPU consumer; el formato `.rad` y la configuracion TP=2 evaluada no permiten confirmar compatibilidad.
- Opciones de despliegue: exclusivamente Radiance (2.14.0) sobre ROCm; el archivo no es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 21,2 ms por paso de decodificacion y 182 tok/s en una finalizacion de 1.500 tokens con 15 tokens especulativos; no hay medidas de latencia de prefill ni throughput agregado con 6 secuencias.
- Configuracion de servicio de referencia: KV cache `i8`, `tp-wire: wht6`, `tp: 2`, `max-num-seqs: 6`, `max-model-len: 622592`, `max-num-batched-tokens: 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento fidelidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-IQ4R-V4-DFlash2-Radiance (este) | 30B | hasta 622.592 tokens (config. Radiance) | `.rad` | Apache-2.0 | KL media 0,0099; top-1 96,85% vs BF16 |
| Muse-Glimmer-1.5-30B-IQ8R-Radiance | 30B | no disponible | `.rad` | Apache-2.0 (modelo base) | KL media 0,0026; top-1 98,49% vs BF16 |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B | no disponible | safetensors/Transformers (no confirmado) | Apache-2.0 | referencia |
| Muse-Glimmer-1.5-30B-assistant (drafter) | no disponible | no disponible | no disponible | Apache-2.0 | usado como DFlash2 en este archivo |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de fidelidad se realizo solo con texto de codigo y documentacion; el comportamiento en otros dominios (lenguaje natural, matematicas, idiomas) no se midio.
- La vision tower esta incluida pero la funcionalidad de vision no se probo por separado con este archivo; no hay garantia de calidad multimodal.
- El archivo es exclusivo de Radiance: no puede cargarse en vLLM, llama.cpp, Ollama, TGI ni Transformers, lo que limita su portabilidad.
- La calibracion de 307.000 tokens esta sesgada hacia codigo y documentacion tecnica; tareas fuera de ese dominio pueden degradarse respecto al modelo BF16 más de lo reflejado en las metricas.
- El pico p99.9 de KL divergence (0,49 frente a 0,17 en IQ8R) indica colas de error mas largas que pueden traducirse en degradaciones puntuales en tareas sensibles.
- Los datos de velocidad provienen de una unica muestra (182 tok/s) y de una configuracion concreta TP=2; no hay evaluacion de estabilidad en carga concurrente.
- Licencia Apache-2.0 heredada del modelo base y del drafter; el repositorio contiene versiones modificadas (re-cuantizadas y empaquetadas en `.rad`), por lo que las obligaciones de atribucion de Apache-2.0 siguen aplicando.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polecat19/Muse-Glimmer-1.5-30B-IQ4R-V4-DFlash2-Radiance
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter (DFlash2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint IQ8R de referencia: https://huggingface.co/Danielkgr/Muse-Glimmer-1.5-30B-IQ8R-Radiance
