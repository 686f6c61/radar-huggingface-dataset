# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw es un checkpoint cuantizado del modelo SmolLM2-360M-Instruct de HuggingFaceTB, publicado por el usuario xv0y5ncu. Se ha obtenido aplicando la herramienta GLQ sobre el modelo original para reducir los pesos a 3 bits por peso (3 bpw) mediante un codebook de tipo trellis (TCQ, quantization trellis) en la variante sin búsqueda tabular denominada 3INST, con una tasa uniforme en todas las capas.

El resultado ocupa aproximadamente 0,2 GiB de pesos cargados en memoria, frente a los 0,31 GiB de la variante a 6 bpw y al modelo en bf16, lo que lo sitúa como la variante más agresiva de una escalera de cuantizaciones publicada por el mismo autor (6, 5, 4 y 3 bpw). A cambio, el modelo paga un coste medible en perplejidad: 14,173 en wikitext-2 frente a 12,735 del modelo en bf16, es decir, un incremento del 11,3 % en perplejidad.

Es relevante ahora porque demuestra la viabilidad práctica de cuantizar por debajo de 4 bits con decodificación acelerada sobre vLLM en una GPU Blackwell, y porque permite ejecutar y servir un modelo de 360 millones de parámetros con menos de 0,25 GiB de pesos, un régimen útil para entornos con memoria muy restringida. No obstante, la propia model card advierte de que no se han ejecutado evaluaciones de tareas a este tamaño, por lo que las cifras disponibles miden únicamente el compromiso entre huella, velocidad y perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base SmolLM2-360M-Instruct; cuantizacion GLQ con codebook trellis/TCQ, variante 3INST, tasa uniforme en todas las capas) |
| Parametros totales | 106.773.440 segun los metadatos del Hub (correspondientes a los tensores del checkpoint cuantizado); el modelo base SmolLM2-360M-Instruct tiene 360 millones de parametros |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits por peso (3 bpw) con codebook trellis (TCQ) y variante 3INST; el autor publica tambien variantes a 6, 5 y 4 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `trellis`) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo instruct SmolLM2-360M-Instruct. El proceso de cuantizacion utiliza GLQ con el codebook `trellis` (TCQ) a 3 bpw y la variante `3inst`, ejecutada con el comando `glq-quantize --codebook trellis --bpw 3 --nsamples 128 --seqlen 2048`, lo que indica que la calibracion se realizó con 128 muestras de longitud 2048. Según la model card, `trellis` y `3inst` son los valores por defecto desde glq 0.8.8, y se explicitan para garantizar la reproducibilidad.

El autor despliega una escalera de cuatro niveles (6, 5, 4 y 3 bpw) medidos en una misma sesión sobre una RTX PRO 6000 Blackwell con vLLM 0.27.1, glq 0.8.8, CUDA graphs completos y decodificacion de 256 tokens. Las variantes de 5 y 6 bpw pagan una segunda etapa de RVQ apilado, mientras que los niveles inferiores decodifican más rápido por el menor tráfico de memoria. La perplejidad se midió de forma teacher-forced en wikitext-2 (longitud de secuencia 2048, 128 ventanas no solapadas) a través de vLLM, con la referencia bf16 ejecutada en la misma sesión, de modo que las diferencias son comparables internamente pero no deben mezclarse con series de perplejidad medidas con Hugging Face.

El modelo base SmolLM2-360M-Instruct fue entrenado por HuggingFaceTB sobre 4 billones de tokens con una combinación de FineWeb-Edu, DCLM, The Stack y conjuntos filtrados propios; la versión instruct se obtuvo mediante SFT sobre datasets públicos y propios, seguida de DPO con UltraFeedback. Los datos de Argilla (Synth-APIGen-v0.1) se emplearon para tareas como reescritura, resumen y function calling, aunque la model card original asocia el function calling específicamente al modelo de 1.7B.

## Capacidades

- Generacion de texto en formato de chat: la model card indica que todas las variantes de la escalera produjeron salida coherente con la plantilla de chat en la prueba de humo.
- Razonamiento y conocimiento heredados del modelo base SmolLM2-360M-Instruct, que el autor describe como avances sobre SmolLM1 en instrucciones, conocimiento y razonamiento.
- Reescritura de texto y resumen, segun las tareas documentadas para la versión instruct.
- Soporte de function calling en la versión instruct del modelo base, según los datasets de Argilla utilizados; la model card original lo atribuye al modelo de 1.7B.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles en la información proporcionada.
- Decodificacion acelerada por cuantizacion: al reducir el tráfico de memoria, los niveles de 3 y 4 bpw decodifican más rápido que los de 5 y 6 bpw.

## Casos de uso

- Inferencia en dispositivos con memoria muy limitada: con 0,20 GiB de pesos cargados, el modelo cabe en entornos embebidos o contenedores con presupuesto de RAM/VRAM inferior a 1 GiB, donde un modelo en bf16 de 360 millones de parámetros sería inviable.
- Servicio de chat de bajo consumo en vLLM: el autor valida el despliegue con `vllm serve ... --quantization glq`, con TTFT de 16 ms a B=1 y 6.650 tokens/s agregados a B=32, por lo que es adecuado para endpoints de generación de texto con requisitos de latencia estrictos y carga concurrente moderada.
- Prototipado rápido de pipelines de instrucciones: la salida coherente con la plantilla de chat permite validar flujos de conversación multi-turno y plantillas de chat antes de escalar a modelos mayores.
- Generación de texto auxiliar en herramientas de búsqueda o autocompletado: el bajo coste de memoria permite incrustar el modelo en agentes ligeros que generan resúmenes o reformulaciones cortas.
- Evaluación de técnicas de cuantización: la escalera publicada (3, 4, 5 y 6 bpw) sirve como banco de pruebas reproducible para comparar la pérdida de perplejidad frente a la ganancia de velocidad y la reducción de huella.
- Aplicaciones de reescritura y resumen en entornos de recursos compartidos: las tareas documentadas en la versión instruct (reescritura, resumen) se benefician de un modelo de 0,2 GiB que puede convivir con otros servicios en la misma GPU.
- Experimentación académica sobre codebooks trellis: investigación reproducible con el comando exacto de cuantización proporcionado por el autor, útil para comparar variantes de codebook sin grandes requerimientos de cómputo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX PRO 6000 Blackwell, vLLM 0.27.1, glq 0.8.8, CUDA graphs completos, decodificacion de 256 tokens, perplejidad teacher-forced en wikitext-2 con length 2048 y 128 ventanas no solapadas, medida a través de vLLM):

| Variante | Pesos cargados | PPL wikitext-2 | Delta PPL vs bf16 | SQNR medio de pesos | Tok/s B=1 | Tok/s agregados B=32 |
|---|---|---|---|---|---|---|
| bf16 (referencia) | — | 12,735 | — | — | — | — |
| 6 bpw | 0,31 GiB | 12,755 | +0,16 % | 33,20 dB | 264 | 4.466 |
| 5 bpw | 0,27 GiB | 12,834 | +0,78 % | 27,67 dB | 264 | 4.383 |
| 4 bpw | 0,24 GiB | 13,085 | +2,7 % | 22,04 dB | 303 | 6.478 |
| 3 bpw (este modelo) | 0,20 GiB | 14,173 | +11,3 % | 16,19 dB | 294 | 6.650 |

El TTFT fue de 16 ms a B=1 en todos los niveles. El autor señala que no se ejecutaron evaluaciones de tareas a este tamaño de modelo y que las cifras de perplejidad no deben mezclarse con series medidas con Hugging Face. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,20 GiB de pesos cargados en el nivel de 3 bpw; debe añadirse el espacio de la caché KV, que no se detalla en la información proporcionada. Con una secuencia corta y un lote reducido, el total debería quedar holgadamente por debajo de 1 GiB.
- GPU recomendadas por el autor: los datos de rendimiento se midieron en una NVIDIA RTX PRO 6000 Blackwell; no se publican mediciones en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no se ha verificado de forma explícita en la información disponible. Por huella de pesos (0,20 GiB) el modelo cabe teóricamente en cualquier GPU de consumo, pero el soporte de cuantización GLQ depende del runtime.
- Opciones de despliegue: vLLM con `glq` >= 0,8.8 (`pip install glq vllm` y `vllm serve xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw --quantization glq`). La ruta de Hugging Face Transformers está sin probar para este checkpoint, según el autor. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 16 ms a B=1, 294 tokens/s a B=1 y 6.650 tokens/s agregados a B=32 en la RTX PRO 6000 Blackwell con vLLM y CUDA graphs completos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw | 360M base (106.773.440 en metadatos del checkpoint) | 3 bpw, codebook trellis/TCQ | 14,173 (+11,3 % vs bf16) | Apache 2.0 | Hugging Face, 45 descargas, 0 likes |
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw | 360M base | 4 bpw, codebook trellis/TCQ | 13,085 (+2,7 % vs bf16) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw | 360M base | 5 bpw, codebook trellis/TCQ | 12,834 (+0,78 % vs bf16) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw | 360M base | 6 bpw, codebook trellis/TCQ | 12,755 (+0,16 % vs bf16) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (bf16) | 360M | bf16 | 12,735 | Apache 2.0 | Hugging Face |

Las alternativas más directas son las otras variantes de la misma escalera publicadas por el autor y el modelo base sin cuantizar. Una alternativa de otro ecosistema equivalente a este tamaño no se proporciona en la información disponible; por tanto, no se pueden ofrecer cifras comparativas fuera de esta familia.

## Limitaciones y advertencias

- Pérdida de calidad medible: la perplejidad aumenta un 11,3 % respecto al modelo en bf16, con un SQNR medio de pesos de 16,19 dB, el más bajo de la escalera. El autor describe este coste como real.
- Ausencia de evaluaciones de tareas: no se ejecutaron benchmarks de evaluación a este tamaño, por lo que no hay garantía cuantificada de que la calidad en instrucciones, razonamiento o resumen se mantenga.
- Riesgo de alucinación: al ser un modelo de 360 millones de parámetros, la capacidad de conocimiento factual es limitada; la cuantización agresiva puede agravar este problema. No hay datos específicos de alucinación en la información disponible.
- Compatibilidad de runtime restringida: la ruta de Hugging Face Transformers está sin probar para este checkpoint; solo está validada en vLLM con glq >= 0,8.8. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Idiomas: no se especifican idiomas soportados; la model card original no proporciona una lista detallada para el modelo base.
- Restricciones de licencia: el modelo base y el cuantizado declaran Apache 2.0, que permite uso comercial; no obstante, conviene revisar las condiciones de las dependencias de software (vLLM, glq) antes de desplegar.
- Trazabilidad y mantenimiento: el modelo lo publica un usuario individual (xv0y5ncu) con 0 likes y 45 descargas, por lo que no cuenta con el mismo nivel de soporte ni verificación que publicaciones oficiales.
- Metadatos incompletos: el Hub informa de 106.773.440 parámetros en los pesos, muy por debajo de los 360 millones nominales del modelo base; el autor no explica la causa en la model card.
- Caveat de medición: las cifras de perplejidad se midieron a través de vLLM con una metodología propia y el autor advierte explícitamente de que no deben mezclarse con series de perplejidad medidas con Hugging Face.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-3bpw
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Recetas de alineación (alignment handbook): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Variante 6 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Variante 5 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Variante 4 bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
