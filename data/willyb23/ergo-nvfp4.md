# willyb23/Ergo-NVFP4

## Resumen

Ergo NVFP4 es una cuantización comunitaria de 4 bits del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y unos 55 mil millones activos por token. Lo publica el usuario willyb23 a partir de la versión BF16 oficial de Amazon-FMR, y no está afiliado ni respaldado por Amazon. El objetivo es reducir el peso del modelo de 2.216 GB en BF16 a 660 GB manteniendo la mayor fidelidad posible respecto al original.

La innovación principal es el uso de NVFP4 con redondeo compensado de error (GPTQ) calibrado sobre las propias activaciones del modelo original en código, prosa y chat, aplicado únicamente a los 16.128 expertos enrutados (el 98% de los parámetros). El resto de tensores se conserva byte a byte como en la release de Amazon. Frente a la cuantización MXFP4 oficial de Amazon, este build logra una divergencia KL un 30% menor en código y documentación y entre un 29% y un 38% menor en textos de chat.

Es relevante porque permite servir un modelo de escala frontera en infraestructura mucho más modesta que la necesaria para BF16, con una degradación medida y documentada frente a la alternativa oficial de 4 bits. La model card advierte de que la subida de pesos seguía en curso en el momento de su publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 1,1 billones (1.100B) |
| Parametros activos | ~55B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos enrutados; resto en BF16/FP32 como la release original |
| Idiomas soportados | en (inglés) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (librería vllm) |

## Arquitectura y entrenamiento

El modelo base es Amazon Ergo, un transformer de mezcla de expertos con 63 capas y 256 expertos enrutados por capa (16.128 en total), más expertos compartidos, una capa densa inicial, routers, normas, embeddings y LM head. Los expertos enrutados representan aproximadamente el 98% de los parámetros y son los únicos cuantizados en este build. La cuantización emplea NVFP4: valores FP4 en formato E2M1 con una escala FP8 (E4M3) por cada 16 valores y una escala FP32 por matriz de experto, aplicada mediante GPTQ con redondeo compensado de error y calibración sobre activaciones del propio modelo original en código, prosa y chat. El esquema de ejecución es W4A16: los expertos leen activaciones de 16 bits, mientras que vLLM ejecuta los expertos MXFP4 de Amazon con activaciones de 8 bits (MXFP8).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que indique la model card original de Amazon-FMR/Ergo-bf16. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención alternativa.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: resultados medidos en GSM8K (95,2%) y MATH-500 (86,4% con scorer por respuesta final).
- Conocimiento general y multitema: MMLU (88,4%) y MMLU-Pro (79,2%).
- Comprensión lectora y razonamiento sobre pasajes: DROP (91,8%).
- Programación y código: la calibración incluye código y documentación, y las pruebas de fidelidad se hicieron sobre archivos del proyecto vLLM.
- Capacidad de seguir formato de respuesta con línea final ("The answer is", "Answer:").
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Servicio de inferencia a gran escala con vLLM: el formato NVFP4 y la integración con la librería vllm permiten desplegar el modelo en clústeres multi-GPU con un peso de 660 GB en lugar de 2.216 GB, reduciendo los requisitos de memoria por réplica.
- Razonamiento matemático en producción: con un 95,2% en GSM8K y un 86,4% en MATH-500, es adecuado para sistemas de resolución de problemas aritméticos y de competición donde se necesita precisión en la respuesta final.
- Asistentes conversacionales en inglés: el modelo está orientado a generación de texto conversacional y mantiene una fidelidad del 90,9% en el token superior respecto al original en preguntas GSM8K con formato de chat.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de NVFP4 frente a MXFP4 en modelos MoE de gran escala, con métricas de divergencia KL y coincidencia del token superior ya publicadas.
- Generación y revisión de código: la calibración incluye código y documentación, y las pruebas de fidelidad sobre archivos del proyecto vLLM muestran una divergencia KL de 0,0092, la más baja de las categorías medidas.
- Investigación sobre compresión de modelos: el enfoque GPTQ con escalas FP8 por cada 16 valores y escala FP32 por matriz es un caso de estudio reproducible para técnicas de cuantización de 4 bits en arquitecturas MoE.
- Procesamiento de preguntas de opción múltiple: con un 88,4% en MMLU y un 79,2% en MMLU-Pro, puede emplearse en pipelines de evaluación y clasificación de conocimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando este build con la release MXFP4 de Amazon, ambos con los mismos ajustes y motor, y comparación pregunta a pregunta con la prueba exacta de McNemar:

| Benchmark (preguntas) | Este build | Amazon MXFP4 | Solo aquí / solo allí | p |
|---|---:|---:|---:|---:|
| GSM8K (1.319, todas) | 95,2% | 95,1% | 26 / 24 | 0,89 |
| MMLU (3.000) | 88,4% | 88,8% | 105 / 116 | 0,50 |
| DROP (2.000) | 91,8% | 91,9% | 37 / 39 | 0,91 |
| MMLU-Pro (3.000) | 79,2% | 78,9% | 160 / 151 | 0,65 |
| MATH-500 (500, todas) | 86,4% | 89,2% | 22 / 36 | 0,087 |

Con los scorers estrictos de exact-match de los propios benchmarks: GSM8K 85,9% frente a 89,2% (diferencia significativa, p = 0,0001) y MATH-500 50,6% frente a 47,6% (no significativa, p = 0,24). En las cinco pruebas agrupadas, 350 preguntas acertadas solo por este build y 366 solo por el de Amazon (p = 0,58).

Fidelidad respecto al BF16 original (teacher forced, capa a capa, textos fuera del conjunto de calibración):

| Textos (posiciones) | Este build: KL / mismo token superior | MXFP4 de Amazon en vLLM |
|---|---:|---:|
| Código y documentación (23.520) | 0,0092 / 96,9% | 0,0132 / 96,3% |
| GSM8K con formato de chat (43.039) | 0,119 / 90,9% | 0,192 / 89,9% |
| MMLU y MMLU-Pro con formato de chat (51.836) | 0,225 / 86,2% | 0,319 / 84,9% |
| Todos los anteriores (118.395) | 0,144 / 90,0% | 0,212 / 89,0% |

## Requisitos de hardware

- Peso en disco y en memoria: 660 GB en NVFP4, frente a 2.216 GB en BF16 y 626 GB en MXFP4 de Amazon.
- VRAM estimada para inferencia: al menos 660 GB solo para pesos, más espacio para caché KV y activaciones; el autor indica que el BF16 original no se puede servir en sus máquinas.
- GPU recomendadas: no disponibles de forma explícita; por el volumen de pesos se requiere un despliegue multi-GPU (clúster con GPUs de centro de datos tipo A100 o H100).
- GPU de consumo: no cabe en ninguna GPU de consumo individual; requiere agregación de memoria entre varias GPUs.
- Opciones de despliegue: vLLM es la librería declarada; el autor menciona un parche propio y código de servicio multi-máquina no publicado. No se documentan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | GSM8K | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Ergo NVFP4 (este build) | 1,1B totales / ~55B activos | NVFP4 W4A16 | no disponible | 95,2% | 88,4% | amazon-ergo-open-weight-license |
| Amazon Ergo MXFP4 | 1,1B totales / ~55B activos | MXFP4 | no disponible | 95,1% | 88,8% | amazon-ergo-open-weight-license |
| Amazon Ergo BF16 | 1,1B totales / ~55B activos | BF16 | no disponible | no disponible | no disponible | amazon-ergo-open-weight-license |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Build no oficial: no está afiliado ni respaldado por Amazon.
- La subida de pesos estaba en curso en el momento de publicación (660 GB); la model card indica esperar a que todos los archivos estén en el Hub con checksum verificado antes de descargar.
- Solo soporta inglés según la model card.
- No se dispone de información sobre la longitud de contexto.
- Diferencia significativa en GSM8K con scorer estricto (85,9% frente a 89,2%, p = 0,0001): este build añade con más frecuencia unidades o símbolos de moneda junto al número final.
- Posible degradación real en MATH-500 (86,4% frente a 89,2%, p = 0,087), coherente con un build anterior del mismo autor (86,8%).
- Los benchmarks comparan con el build MXFP4 de Amazon, no con el original BF16, porque el autor no puede servir este último.
- Los textos de evaluación de fidelidad no son una muestra aleatoria: el código proviene de un proyecto cuyos otros archivos sí están en el conjunto de calibración.
- Riesgo de alucinación no cuantificado en la información disponible; no se documentan sesgos conocidos.
- Restricciones de uso comercial sujetas a la amazon-ergo-open-weight-license, que debe consultarse antes de cualquier despliegue en producción.
- Requiere infraestructura multi-GPU de centro de datos; no es viable en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/Ergo-NVFP4
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: LICENSE.md (referenciada desde la model card del repositorio)
