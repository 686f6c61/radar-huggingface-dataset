# Xylolabs/Muse-Glimmer-1.5-30B-EXL3-4.8bpw

## Resumen
Muse Glimmer 1.5 30B EXL3 4.8bpw es una cuantizacion EXL3 del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, publicada por Xylolabs. El modelo original es un transformer causal denso de unos 29.6B parametros con un codificador de percepcion dedicado para entrada de imagen y video, disenado para flujos de trabajo agenticos y de programacion con enfasis en despliegue local eficiente.

La cuantizacion reduce los pesos BF16 originales a un repositorio de 18.78 GB con una media de 4.8 bits por peso en las capas de texto, 8 bits en la capa de salida y el embedding, y 4 bits en el codificador de imagen. Segun la model card, la divergencia KL media frente al modelo BF16 es de 0.0339 y la coincidencia Top-1 es del 96.17 %, lo que sitúa esta variante por delante de cuantizaciones GGUF Q4_K_M (KL 0.0640) y de otras alternativas EXL3 de menor precision.

Es relevante ahora porque permite ejecutar un modelo multimodal de casi 30B parametros con contexto de mas de 1M de tokens en una unica GPU NVIDIA de 24 GB o superior mediante ExLlamaV3, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (perception encoder); atencion \[Local, Local, Local, Global\] repetida, ventana deslizante de 2048, GQA 32/2 (ratio 16:1), atencion con compuerta |
| Parametros totales | ~29.6B en el modelo base; 9,392,012,288 segun metadatos de pesos del Hub (no coinciden; el dato de los metadatos Hub puede referirse a un conteo parcial) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Mas de 1M de tokens en el modelo base |
| Tipos de cuantizacion | EXL3 con media de 4.8 bits por peso en capas de texto, 8 bits en capa de salida y embedding, 4 bits en el codificador de imagen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3), safetensors |
| Dimension oculta | 6656 |
| Capas | 52 |
| Tamano del repositorio | 18.8 GB |
| Libreria requerida | exllamav3 |

## Arquitectura y entrenamiento
El modelo base Muse Glimmer 1.5 es un transformer causal denso de 29.6B parametros (incluyendo el codificador de vision) con dimension oculta 6656 y 52 capas. El patron de atencion repite tres capas locales seguidas de una global, con ventana deslizante de 2048 tokens y atencion con compuerta, lo que reduce el coste computacional en contexto largo. Usa GQA con 32 cabezas de consulta y 2 de clave/valor.

Segun la model card del modelo base, Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0 e incorpora entrenamiento con contexto extendido para soportar mas de 1M de tokens, destilacion con reconocimiento de cuantizacion (quantization-aware distillation) y decodificacion especulativa para acelerar la inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

Esta variante concreta ha sido cuantizada por Xylolabs a partir de los pesos BF16 del modelo base mediante EXL3, sin informacion publicada sobre el proceso exacto de calibracion.

## Capacidades
- Generacion de texto y razonamiento en formato conversacional.
- Programacion y tareas agenticas de multiples pasos.
- Comprension multimodal nativa de imagenes y video (pipeline image-text-to-text).
- Razonamiento de contexto largo, con soporte para mas de 1M de tokens en el modelo base.
- Uso de herramientas y llamadas a funciones, con secuencias de tool calling mas concisas segun la model card.
- Capacidad de razonamiento con trazas mas cortas (etiquetas think mencionadas de forma implicita en la model card).
- Decodificacion especulativa integrada para acelerar la inferencia en hardware compatible.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Asistente de programacion local: ejecutar el modelo en una workstation con GPU de 24 GB para autocompletado, refactorizacion y explicacion de codigo sin depender de la nube, gracias a la cuantizacion a 4.8 bpw y al soporte de ExLlamaV3.
- Agente autonomo en repositorios largos: el contexto de mas de 1M de tokens permite trabajar sobre codebases extensos, manteniendo el plan de tareas y el historial de llamadas a herramientas en una sola sesion.
- Analisis de documentos con imagenes: interpretar capturas, diagramas o tablas escaneadas combinando el codificador de vision con la generacion de texto del LLM.
- Procesamiento de video para resumenes: usar la entrada de video nativa para generar transcripciones, descripciones o extraccion de eventos en pipelines locales.
- Atencion al cliente multimodal: gestionar conversaciones multi-turno con imagenes adjuntas (recibos, capturas de pantalla) en un despliegue on-premise por la licencia Apache 2.0.
- Evaluacion de modelos en investigacion: servir como linea base cuantizada reproducible para comparar calidad frente a BF16 o GGUF, usando las metricas KL y Top-1 publicadas por el autor.
- Generacion aumentada por recuperacion local: alimentar el modelo con grandes corpus (mas de 1M de tokens) sin truncar el contexto, apropiado para bases de conocimiento internas.

## Benchmarks y rendimiento
La model card proporciona metricas de fidelidad respecto al modelo BF16 (divergencia KL media y coincidencia Top-1 en WikiText-2, chat y texto reservado), asi como una prueba de percepcion visual con 80 imagenes.

| Modelo | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| GGUF Q8_0 | 29.61 GB | 0.0128 | 98.30 % |
| GGUF Q6_K | 22.86 GB | 0.0205 | 97.51 % |
| GGUF Q5_K_M | 19.19 GB | 0.0359 | 96.17 % |
| spiritbuun EXL3 4.35 bpw | 18.92 GB | 0.0511 | 95.53 % |
| **Xylolabs EXL3 4.8 bpw (este modelo)** | 18.78 GB | 0.0339 | 96.17 % |
| GGUF Q4_K_M | 16.93 GB | 0.0640 | 94.48 % |
| GGUF Q4_K_S | 15.69 GB | 0.0850 | 93.90 % |
| GGUF IQ4_XS | 15.22 GB | 0.0521 | 94.35 % |

En las 80 imagenes de prueba (lectura de numeros y palabras, conteo, lados y alturas de barras), los archivos respondieron 79 correctamente, igual que el modelo BF16.

No se proporcionan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el autor recomienda una GPU NVIDIA con 24 GB o mas para ejecutar esta cuantizacion; el repositorio ocupa 18.78 GB en disco.
- GPU recomendadas: segun la model card, cualquier NVIDIA con 24 GB o mas; no detalla modelos concretos (A100, H100, RTX 4090 aparecen como opciones plausibles por VRAM, pero no se enumeran explicitamente).
- Cabida en GPU de consumo: si, en GPUs NVIDIA de 24 GB o superiores como RTX 3090/4090, dado el requisito explicito del autor.
- Opciones de despliegue: ExLlamaV3 (libreria obligatoria para este formato); el proyecto GGUF del mismo autor (Xylolabs GGUF) cubre despliegues con llama.cpp u Ollama, aunque esta variante concreta no es GGUF.
- Latencia y throughput: no se publican valores concretos en la informacion disponible; la model card menciona el uso de decodificacion especulativa para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs Muse-Glimmer-1.5-30B EXL3 4.8bpw (este) | ~29.6B | Mas de 1M tokens | EXL3 | Apache 2.0 | 18.78 GB |
| Muse-Glimmer-1.5-30B BF16 | ~29.6B | Mas de 1M tokens | safetensors BF16 | Apache 2.0 | No disponible (referencia) |
| Xylolabs GGUF Q5_K_M | ~29.6B | Mas de 1M tokens | GGUF | Apache 2.0 | 19.19 GB |
| Xylolabs GGUF Q4_K_M | ~29.6B | Mas de 1M tokens | GGUF | Apache 2.0 | 16.93 GB |
| spiritbuun EXL3 4.35 bpw | ~29.6B | Mas de 1M tokens | EXL3 | Apache 2.0 | 18.92 GB |

Rendimiento comparado (segun la tabla de la model card): la variante EXL3 4.8 bpw obtiene KL 0.0339 y Top-1 96.17 %, mejor que GGUF Q4_K_M (KL 0.0640) con un tamano similar (18.78 GB frente a 16.93 GB), y por delante de la variante EXL3 4.35 bpw de spiritbuun (KL 0.0511) con tamano practicamente identico. No se dispone de comparaciones con modelos de otros proveedores.

## Limitaciones y advertencias
- Los idiomas soportados no estan documentados en la informacion disponible; el rendimiento en castellano no esta verificado.
- El modelo es cuantizado: la divergencia KL de 0.0339 y el Top-1 del 96.17 % implican una perdida no nula frente al BF16 que puede afectar a tareas sensibles.
- Los metadatos del Hub indican 9,392,012,288 parametros mientras que la model card declara ~29.6B; esta discrepancia no se explica en la informacion disponible y debe considerarse al dimensionar recursos.
- Los pesos requieren ExLlamaV3 v1.7.5 o similar; no hay soporte nativo en motores populares segun la model card del modelo base, que remite a una guia temporal de inicio.
- Riesgo de alucinacion no cuantificado en la model card; como todo LLM generativo, requiere validacion en produccion.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribucion; existen ademas archivos USAGE_POLICY.md y NOTICE que deben revisarse.
- La cuantizacion de 4 bits en el codificador de imagen reduce la fidelidad visual; aunque la prueba de 80 imagenes igualo al BF16, no garantiza el mismo resultado en otros dominios visuales.
- El contexto declarado de mas de 1M de tokens pertenece al modelo base; no se ha verificado su comportamiento tras la cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado su funcionamiento.

## Enlaces
- Repositorio del modelo: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-EXL3-4.8bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio temporal: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante GGUF del mismo autor: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Variante EXL3 4.35 bpw alternativa: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-EXL3-4.8bpw/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-EXL3-4.8bpw/blob/main/accuracy-by-size.csv
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Repositorio Xylolabs Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv citadas en los tags: arxiv:2504.13181 y arxiv:2609.19969 (contenido no verificado en la informacion disponible)
