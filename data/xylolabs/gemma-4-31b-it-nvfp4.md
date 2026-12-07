# Xylolabs/gemma-4-31B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-31B-it-NVFP4` es una cuantizacion NVFP4 (4 bits en pesos y activaciones, W4A4) del modelo multimodal `google/gemma-4-31B-it`, publicada por Xylolabs. El modelo base es un transformer denso de 31.273.088.876 parametros (unos 31,3 mil millones) desarrollado por Google, capaz de procesar entradas de imagen y texto y generar texto (pipeline `image-text-to-text`). Esta version reduce el peso de los pesos a aproximadamente 32,63 GB en disco, frente a los cerca de 62 GB que ocuparia una referencia BF16 del mismo modelo.

La relevancia de esta ficha radica en que se trata de una cuantizacion agresiva a 4 bits con calibracion de segundo orden (Hessian completo, Block-OBS + GPTQ intra-bloque) mediante NVIDIA ModelOpt, un enfoque pensado para maximizar la fidelidad numerica respecto al modelo original sin renunciar a un factor de compresion cercano a 2x. El autor reporta metricas de divergencia KL y de acuerdo top-1 frente a la referencia BF16 completa, lo que permite evaluar el coste real de la cuantizacion.

El modelo se publica bajo licencia Apache 2.0, con fecha de creacion el 7 de diciembre de 2026, y esta pensado para su uso con `transformers` en runtimes que soporten el formato NVFP4 (tipicamente GPUs Blackwell de NVIDIA). No obstante, la informacion publica disponible es escasa: no se detallan los idiomas soportados, ni los datos de entrenamiento del modelo base, ni resultados de benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); modelo base Gemma 4 |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, 4 bits en pesos y activaciones), generada con NVIDIA ModelOpt; 180 proyecciones lineales cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,7 GB; pesos cuantizados de 32,63 GB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer denso de aproximadamente 31,3 mil millones de parametros con capacidad multimodal de entrada (imagen y texto) y salida de texto. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento NVFP4 sobre 180 proyecciones lineales, empleando una tecnica de "Full-Hessian Block-OBS + Intra-Block GPTQ" implementada con NVIDIA ModelOpt. El autor indica que la reduccion de MSE frente a la cuantizacion RTN (round-to-nearest) es del 0,00 % en la metrica Full-H, y reporta un KL medio en texto de 0,6910 para W4A4 frente a 0,7959 de la version de referencia de NVIDIA, lo que sugiere una fidelidad superior a la cuantizacion NVFP4 estandar de NVIDIA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card remite a la ficha de Google para esos detalles. Tampoco se documentan innovaciones adicionales de decodificacion o atencion en esta version cuantizada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el modelo base).
- Procesamiento de entradas multimodal imagen-texto para generar respuestas de texto.
- Razonamiento y respuesta a instrucciones (sufijo `-it` del modelo base).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio especial: no disponible; solo se confirma la entrada de imagen y texto.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imagenes junto con texto y mantener dialogos multi-turno, adecuado para interfaces de atencion al cliente que necesiten interpretar capturas, documentos escaneados o fotos de producto.
- Descripcion y analisis de imagenes en pipelines de accesibilidad: generacion automatica de texto alternativo o descripciones detalladas para catalogos y repositorios de imagenes, aprovechando la entrada image-text-to-text.
- Extraccion de informacion de documentos: dada una imagen de factura, ticket o formulario, el modelo puede transcribir y estructurar los datos en texto, util para automatizacion de back-office.
- Despliegue en GPUs Blackwell con VRAM limitada: al ocupar unos 32,63 GB en NVFP4, permite servir un modelo de 31 B en una unica GPU de 48 GB o en configuraciones con menos memoria que una version BF16, reduciendo coste por instancia.
- Prototipado rapido de aplicaciones multimodales: integracion via `transformers` en notebooks o servicios de inferencia que ya soporten el modelo base, sin necesidad de reentrenar.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de texto y chat, gracias a las metricas KL y top-1 publicadas por el autor.
- Moderacion de contenido visual asistida: clasificacion y descripcion de imagenes enviadas por usuarios en plataformas, con el modelo generando texto explicativo para revision humana.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 completa (control self-KL de 0,000000), no benchmarks de capacidad estandar:

| Metrica | Valor |
|---|---|
| Tamano | 32,63 GB |
| WikiText-2 KL | 0,550583 |
| WikiText-2 top-1 | 79,61 % |
| Chat KL | 0,372336 |
| Chat top-1 | 83,80 % |
| Held-out KL | 0,473569 |
| Held-out top-1 | 80,38 % |
| Answer check | 7/7 |
| KL medio W4A4 (texto) | 0,6910 (frente a 0,7959 de NVIDIA) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan aproximadamente 32,63 GB; con overhead de activaciones y cache KV se recomienda al menos 40-48 GB de VRAM.
- GPU recomendadas: GPUs NVIDIA Blackwell (serie B200, RTX 50) por soporte nativo de NVFP4; el formato puede requerir runtimes especificos y no es compatible con GPUs anteriores sin emulacion.
- Cabe en consumer GPU: no en GPUs de 24 GB o menos; si en GPUs profesionales de 48 GB o superiores.
- Opciones de despliegue: `transformers` con runtime que soporte `google/gemma-4-31B-it` y NVFP4; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-NVFP4 | 31,3 B | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (BF16) | 31,3 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| NVFP4 de referencia NVIDIA (mencionado en la model card) | 31,3 B | no disponible | NVFP4 W4A4 | no disponible | no disponible |

No se dispone de datos de rendimiento de capacidad (benchmarks) para comparar con alternativas de la misma categoria; la unica comparacion publicada es de fidelidad KL frente a la cuantizacion NVFP4 de NVIDIA.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce divergencia respecto al modelo BF16: KL de 0,55 en WikiText-2 y top-1 del 79,61 %, lo que implica degradacion medible en tareas sensibles.
- El soporte de NVFP4 depende de hardware NVIDIA Blackwell y de runtimes especificos; no funcionara en GPUs mas antiguas sin conversion adicional.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible; deben asumirse los del modelo base Gemma 4.
- La licencia Apache 2.0 se declara en la model card, pero conviene verificar los terminos del modelo base de Google antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validacion independiente de las metricas reportadas.
- No se confirma soporte para tool calling, agentes ni modos de razonamiento especiales; no asumir estas capacidades sin verificar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de la herramienta de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/BENCHMARKS.md
- Grafico de KL medio: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/resolve/main/accuracy-top1-dark.png
