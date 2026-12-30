# Xylolabs/mobius-1-GGUF

## Resumen

mobius-1-GGUF es la version cuantizada para llama.cpp del modelo vllm-sr/mobius-1, publicada por Xylolabs. Se trata de un modelo de ~26.500 millones de parametros (26.511.660.032 segun los metadatos del Hub) orientado a la resolucion de preguntas de decision: eleccion entre opciones, preguntas de si/no y puntuaciones, todo sobre entrada de texto. El pipeline declarado en el Hub es zero-shot-classification.

El modelo no es un generador de texto abierto al uso, sino un "decision model": cada peticion se procesa como un lote unico que debe caber entero en el contexto (por eso la documentacion recomienda fijar `-b` y `-ub` al tamano del contexto). Respondiendo a preguntas de opcion, si/no o puntuacion, encaja en flujos de enrutamiento, clasificacion y filtrado.

La relevancia de esta publicacion es practica: ofrece pesos GGUF con cuantizaciones Q8_0, Q6_K, Q4_K_M e IQ4_XS, con datos de fidelidad frente a BF16 medidas sobre NVIDIA H200, y una licencia Apache-2.0 que coincide con la del modelo original. Requiere una rama especifica de llama.cpp de Xylolabs, a la espera de que el soporte se integre en el arbol principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | 26.511.660.032 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como maximo del modelo; el ejemplo de despliegue usa 8192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS (imatrix) |
| Idiomas soportados | No disponible ("no disponibles" en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada sobre la arquitectura es minima: el Hub declara 26.511.660.032 parametros y el campo `pipeline_tag` es `zero-shot-classification`, con etiquetas `decision-model` y `conversational`. No se especifica si es un transformer denso, MoE, hibrido o de otro tipo, ni la dimension de las capas, atencion o vocabulario. El tag `mobius` aparece como identificador de familia.

Tampoco se publican en esta ficha datos sobre tokens de entrenamiento, composicion del dataset, etapas de RLHF/DPO o innovaciones tecnicas del modelo base. Lo que si se detalla es el proceso de cuantizacion: los pesos se han convertido a GGUF con cuantizacion imatrix a partir del checkpoint `vllm-sr/mobius-1` (revision `e8a96166e1`). Las cuantizaciones se evaluaron sobre 4.591 preguntas procedentes de 1.790 peticiones en una NVIDIA H200, midiendo el acuerdo de respuesta con BF16 y la divergencia KL respecto a BF16.

## Capacidades

- Resolucion de preguntas de eleccion entre opciones (multiple choice).
- Preguntas binarias de si/no.
- Preguntas de puntuacion (score).
- Procesamiento exclusivamente de texto; la model card indica que las preguntas son "about text only".
- Modo conversacional (tag `conversational`).
- Funcionamiento en modo decision-clasificacion, no como generador de texto libre.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de peticiones en una API: dada una consulta y un conjunto finito de categorias, el modelo devuelve la opcion seleccionada, util para decidir a que servicio o modelo derivar cada solicitud.
- Moderacion y filtrado binario: clasificar contenido como aceptable o no aceptable mediante preguntas de si/no, con una latencia baja al ejecutarse en llama.cpp.
- Clasificacion zero-shot sin entrenamiento adicional: usar el modelo directamente para etiquetar documentos, tickets o correos en categorias definidas en tiempo de inferencia.
- Puntuacion de relevancia o calidad: emitir una puntuacion sobre un par consulta-documento para reordenar resultados de busqueda o priorizar una cola de triaje.
- Verificacion de hechos y consistencia en pipelines RAG: preguntar al modelo si una afirmacion es consistente con un fragmento de contexto, como etapa de control antes de mostrar la respuesta final.
- Evaluacion automatica de respuestas generadas por otros modelos: formular preguntas de eleccion o score para comparar candidatos y puntuarlos de forma consistente.
- Despliegue en local o en servidor propio: al estar en GGUF y soportar cuantizacion Q4_K_M (~16,2 GB), puede ejecutarse en una sola GPU consumer de gama alta o en un servidor con GPU profesional.

## Benchmarks y rendimiento

Resultados de fidelidad de cuantizacion publicados en la model card (4.591 preguntas de 1.790 peticiones, NVIDIA H200; "agreement" = porcentaje de preguntas con la misma respuesta que BF16; "correct answers" medido sobre 1.229 preguntas con respuesta conocida):

| Cuantizacion | Tamano | Acuerdo con BF16 | KL medio | Respuestas correctas |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 28,2 GB | 99,67% | 0,00007 | 90,64% |
| Xylolabs Q6_K | 21,8 GB | 99,72% | 0,00016 | 90,89% |
| Xylolabs Q4_K_M | 16,2 GB | 99,06% | 0,00086 | 90,64% |
| Xylolabs IQ4_XS | 14,5 GB | 98,98% | 0,00110 | 90,56% |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares, ni comparativas frente a otros modelos. El CSV `accuracy-by-size.csv` del repositorio amplia estos datos por tamano de fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion, de ~14,5 GB (IQ4_XS) a 28,2 GB (Q8_0) solo para los pesos, mas el coste de KV cache del contexto configurado y los buffers de llama.cpp.
- GPU recomendadas: la evaluacion oficial se hizo en una NVIDIA H200; para Q8_0 conviene una GPU con 40-48 GB o mas (A100 40/80 GB, H100, L40S); para Q4_K_M e IQ4_XS cabe en 24 GB (RTX 4090, RTX 3090, L4 de 24 GB).
- Cabe en GPU consumer: si, con Q4_K_M (16,2 GB) e IQ4_XS (14,5 GB) en tarjetas de 24 GB; Q6_K (21,8 GB) queda muy justa en 24 GB al no dejar margen para contexto.
- Opciones de despliegue: llama.cpp (`llama-server`) en la rama de Xylolabs indicada en la model card, hasta que se integre el PR 35867 de llama.cpp; no se mencionan vLLM, Ollama ni TGI para esta version GGUF.
- Configuracion de servidor recomendada en el ejemplo: `-ngl 99 -np 1 -c 8192 -b 8192 -ub 8192`, es decir, un solo slot y batch igual al contexto; el endpoint expuesto en el ejemplo es `/v1/systemone`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de clasificacion zero-shot ni con otras cuantizaciones GGUF de modelos equivalentes publicadas por otros autores.

## Limitaciones y advertencias

- El modelo esta disenado para responder preguntas de eleccion, si/no y puntuacion sobre texto; no es un generador de texto libre. Usarlo para generacion abierta no es el proposito declarado.
- Cada peticion debe caber en un unico lote; la documentacion exige dimensionar `-b` y `-ub` al tamano del contexto y usar un solo slot (`-np 1`), lo que limita el paralelismo.
- Requiere una rama especifica de llama.cpp de Xylolabs (o esperar a la integracion del PR 35867); no funciona con builds estandar de llama.cpp.
- No se detallan idiomas soportados; el Hub indica "no disponibles", por lo que no hay garantia de rendimiento fuera del idioma principal de entrenamiento.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al ser un modelo de decision, los errores se manifiestan como respuestas incorrectas de eleccion o puntuacion, con un margen de acierto medido de ~90,6% en el conjunto de evaluacion de 1.229 preguntas con respuesta conocida.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio y la model card del modelo base `vllm-sr/mobius-1` por si hubiera condiciones adicionales.
- Repositorio muy reciente (creado y actualizado el 2026-12-29), con 0 descargas y 0 likes en el momento de la consulta; madurez del ecosistema por validar.
- El ejemplo de despliegue usa 8192 tokens de contexto; no se declara la longitud maxima real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/mobius-1-GGUF
- Modelo base: https://huggingface.co/vllm-sr/mobius-1
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/848017e421bc993c7af7fef7b98eb531547796a2
- PR de llama.cpp 35867: https://github.com/ggml-org/llama.cpp/pull/35867
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/mobius-1-GGUF/blob/main/BENCHMARKS.md
- Precisión por tamaño (CSV): https://huggingface.co/Xylolabs/mobius-1-GGUF/blob/main/accuracy-by-size.csv
