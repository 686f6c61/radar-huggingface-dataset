# ukisai/Swift-1.5-Ornith-9B

## Resumen

Swift-1.5-Ornith-9B es un modelo derivado por ukisai (UkisAI) a partir de Ornith-1.5-9B mediante post-entrenamiento orientado a la eficiencia del razonamiento. El objetivo no es aumentar la capacidad bruta, sino reducir el numero de tokens generados en la traza de razonamiento (etiquetas think) sin degradar la precision: segun la model card, logra un 33,1 % menos de tokens de pensamiento en mediana y 1,52 puntos porcentuales mas en GPQA-Diamond que el modelo base.

El modelo tiene 9.653.104.368 parametros (unos 9,65 mil millones) y se distribuye en formato safetensors con la libreria transformers, con pipeline declarado image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto). La arquitectura subyacente corresponde a la familia qwen3_5 segun los tags del repositorio, aunque la model card no detalla la configuracion exacta.

Su relevancia actual radica en el coste de inferencia de los modelos con modo de razonamiento: trazas de decenas de miles de tokens encarecen el despliegue en produccion. Swift 1.5 ataca ese problema penalizando tokens asociados a sobrepensamiento patologico en lugar de recortar la longitud directamente. El modelo se etiqueta como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (aprox. 9,65 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; existe repositorio GGUF del autor (ukisai/Swift-1.5-Ornith-9B-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 19,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Ornith-1.5-9B (base_model_relation: finetune) con arquitectura de la familia qwen3_5, segun los tags del Hub. La model card no publica el numero de capas, dimensiones, mecanismo de atencion ni la ventana de contexto, por lo que esos datos deben considerarse no disponibles.

El entrenamiento se describe como un post-entrenamiento centrado en la eficiencia: el autor identifica que tokens estan ligados a sobrepensamiento patologico y los penaliza sin atacar directamente la longitud del razonamiento, lo que produce trazas "comprimidas". El dataset asociado es ukisai/Qwen3.8-27B-multi-turn-agent-sft, aunque la model card aclara que no se usa tal cual, sino re-muestreado y convertido en entornos de RL. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO de forma explicita, mas alla de la mencion a entornos de RL.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento con etiquetas think, con trazas mas cortas que el modelo base.
- Razonamiento cientifico de nivel avanzado (evaluado en GPQA-Diamond con 84,51 %).
- Razonamiento matematico (AIME 2026 con 90,67 %).
- Seguimiento de instrucciones complejas (IFBench con 40,47 %).
- Entrada multimodal imagen-texto segun pipeline_tag image-text-to-text; el alcance exacto (vision, OCR, diagramas) no esta detallado en la model card.
- Capacidades conversacionales y de agente heredadas del entrenamiento multi-turno de agente del dataset de SFT.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Razonamiento cientifico asistido en investigacion: el modelo mantiene 84,51 % en GPQA-Diamond con un 25,2 % menos de tokens medios, lo que reduce el coste de ejecutar preguntas de nivel doctorado en pipelines de evaluacion o asistencia a investigadores.
- Generacion de soluciones matematicas en produccion: con 90,67 % en AIME 2026 y un 29,2 % menos de tokens en mediana, resulta adecuado para tutoria o resolucion automatica de problemas donde el coste por consulta importa.
- Agentes conversacionales multi-turno: el fine-tune parte de un dataset de SFT de agente multi-turno, por lo que puede usarse en flujos de atencion al cliente o asistentes con historial, aunque la longitud de contexto no esta publicada y debe verificarse en la configuracion del modelo.
- Analisis de imagenes con texto asociado: al declararse pipeline image-text-to-text, puede emplearse en tareas de descripcion o interpretacion de imagenes acompanadas de instrucciones, siempre que se valide empiricamente el alcance multimodal.
- Evaluacion y benchmarking de eficiencia de razonamiento: sirve como referencia para comparar tecnicas de compresion de trazas frente al modelo base Ornith-1.5-9B con los mismos protocolos de evaluacion.
- Despliegue en entornos con presupuesto de tokens limitado: al reducir tokens medios y medianos, encaja en servicios con cuotas de salida o latencia estricta donde un modelo de razonamiento completo seria demasiado caro.
- Prototipado de pipelines de RL y post-entrenamiento: el dataset y el enfoque de penalizacion de tokens de sobrepensamiento son reutilizables por equipos que quieran replicar la metodologia en otros modelos base.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando el modelo base Ornith-1.5-9B y Swift 1.5 (porcentajes agregados finales):

| Benchmark | Base | Swift 1.5 | Tokens medios (base) | Tokens medios (Swift 1.5) | Reduccion media | Reduccion mediana |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 83,00 % | 84,51 % | 15.760 | 11.782 | 25,2 % | 33,1 % |
| IFBench | 42,60 % | 40,47 % | 13.409 | 10.790 | 19,5 % | 24,7 % |
| AIME 2026 | 92,67 % | 90,67 % | 37.872 | 35.460 | 6,4 % | 29,2 % |

La model card incluye mas filas de la tabla de evaluacion que no estan completas en la informacion disponible, por lo que no se reproducen. No hay datos de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 19-20 GB solo para pesos, mas memoria para KV cache y activaciones; el repo pesa 19,3 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 6-7 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) viable en bf16 con contexto moderado o en cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB o superiores usando cuantizacion GGUF de 4-8 bits; el autor publica un repositorio GGUF especifico.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama a traves del repositorio GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La reduccion de tokens de razonamiento (hasta 33,1 % en mediana en GPQA-Diamond) implica una reduccion proporcional del coste de decodificacion en modo pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Ornith-9B | 9,65 B | No disponible | GPQA-Diamond 84,51 %; AIME 2026 90,67 % | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Ornith-1.5-9B (base) | 9 B (aprox.) | No disponible | GPQA-Diamond 83,00 %; AIME 2026 92,67 % | No disponible | Hugging Face |
| Otras alternativas de ~9 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la mas relevante: Swift 1.5 mejora GPQA-Diamond (+1,52 pp) y reduce tokens, pero empeora ligeramente en IFBench (-2,13 pp) y AIME 2026 (-2,00 pp). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental por el autor: no debe asumirse estabilidad de comportamiento en produccion sin validacion propia.
- Riesgo de alucinacion no cuantificado; no hay datos publicados de tasas de error factual.
- La compresion de trazas puede degradar tareas que requieren razonamiento extenso: se observa una caida de 2,13 pp en IFBench y de 2,00 pp en AIME 2026 frente al base.
- Longitud de contexto no publicada: hay que inspeccionar la configuracion del modelo antes de disenar flujos con contexto largo.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- El alcance real de la capacidad multimodal (image-text-to-text) no esta documentado en la model card.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no obstante, el modelo base Ornith-1.5-9B tiene condiciones no detalladas en la informacion disponible y conviene revisar su licencia antes de un despliegue comercial.
- El dataset de entrenamiento declarado es de otro modelo (Qwen3.8-27B-multi-turn-agent-sft) y se re-muestrea; no hay detalle publico de la composicion final ni de posibles sesgos heredados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Repositorio GGUF: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Web del autor: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
