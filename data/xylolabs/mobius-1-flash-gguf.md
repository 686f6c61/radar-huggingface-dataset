# Xylolabs/mobius-1-flash-GGUF

## Resumen

mobius-1-flash-GGUF es la distribucion cuantizada en formato GGUF de mobius-1-flash, un modelo base publicado por vllm-sr y empaquetado para llama.cpp por Xylolabs. Con 7.937.729.024 parametros de pesos completos (aproximadamente 7,9 mil millones), el modelo no genera texto libre: responde preguntas de eleccion, si/no y puntuacion sobre un texto, lo que encaja con su etiqueta de pipeline zero-shot-classification y su descripcion como "decision model" conversacional.

La relevancia de esta publicacion reside en la cuantizacion: reduce el peso de 8,5 GB (Q8_0) a 5,1 GB (Q4_K_M) manteniendo una concordancia del 98,79 % con el modelo BF16 en la variante Q4_K_M, con una KL media de 0,00251 y un 88,36 % de respuestas correctas sobre 1.229 preguntas con respuesta conocida. Para desarrolladores que necesitan clasificacion o decision de bajo coste en local, es una alternativa ejecutable sin GPU de datacenter.

El modelo se distribuye bajo licencia Apache-2.0, igual que la version upstream, y el repositorio ocupa 20,1 GB en total. La model card no detalla la longitud de contexto oficial, los idiomas soportados ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformador con 32 capas almacenadas; llama.cpp ejecuta 12 de ellas dos veces, segun la model card) |
| Parametros totales | 7.937.729.024 |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (ficheros GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no describe la topologia interna del modelo base vllm-sr/mobius-1-flash. La model card indica que cada fichero GGUF almacena 32 capas y que llama.cpp ejecuta 12 de ellas dos veces, igual que hace el modelo original; este detalle sugiere una arquitectura con reutilizacion de capas, pero no se especifica el tipo de atencion, la familia de transformer ni la dimension de los estados ocultos.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplico RLHF, DPO o cualquier otro ajuste de alineacion. Las cuantizaciones emplean tecnicas imatrix (el tag `imatrix` aparece en el repositorio) y estan generadas con el pipeline tensix-bfp-gptq de Xylolabs. Requiere una rama propia de llama.cpp, con soporte pendiente de integrarse en el proyecto principal mediante el PR 35867 y una capa adicional con el codigo especifico de mobius-1-flash.

## Capacidades

- Respuesta a preguntas de eleccion multiple sobre un texto.
- Respuesta a preguntas de si/no.
- Respuesta a preguntas de puntuacion (score).
- Clasificacion zero-shot segun la etiqueta de pipeline del Hub.
- Uso conversacional (etiqueta `conversational`), orientado a la toma de decisiones.
- Exposicion via API HTTP compatible con OpenAI mediante el endpoint `/v1/systemone` de la rama de llama-server de Xylolabs.
- No se declaran capacidades de generacion de texto abierta, codigo, matematicas, vision, audio, tool calling ni agentes multietapa.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo compara cada texto con las categorias definidas por el usuario y devuelve la opcion, si/no o la puntuacion de relevancia, con un solo lote por pregunta y sin generar texto libre.
- Enrutado de peticiones internas: decidir entre dos o mas rutas (equipo, servicio, nivel de prioridad) mediante preguntas de eleccion sobre la descripcion de la incidencia.
- Filtrado de contenido y moderacion previa: formular preguntas de si/no sobre politicas concretas (spam, toxicidad, contenido sensible) y usar la probabilidad de respuesta como umbral.
- Verificacion de datos en oleadas: puntuar si un registro cumple criterios (por ejemplo, si un correo es comercial o personal) antes de enviarlo a un pipeline posterior.
- Evaluacion de respuestas de otro modelo: plantear preguntas de si/no tipo "responde la respuesta al problema" para construir un juez automatico ligero ejecutado en local.
- Backoffice y sistemas con requisitos de privacidad: ejecutar la decision en la misma maquina del usuario (ordenador de sobremesa con GPU o portatil) sin salida a internet, gracias al peso de 5,1 GB de Q4_K_M.
- Pruebas A/B de decisiones: comparar probabilidades entre cuantizaciones (Q8_0 frente a Q4_K_M) con la metrica KL y de concordancia que documenta el repositorio para fijar la cuantizacion minima aceptable.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden a 4.559 preguntas de 1.765 peticiones ejecutadas en una NVIDIA H200. La "concordancia" es la proporcion de preguntas cuya respuesta coincide con la del modelo BF16, la KL compara las probabilidades de respuesta con BF16 y las respuestas correctas se contabilizan sobre 1.229 preguntas con solucion conocida.

| Cuantizacion | Tamaño | Concordancia con BF16 | KL media | Respuestas correctas |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,5 GB | 99,50 % | 0,00018 | 89,10 % |
| Xylolabs Q6_K | 6,5 GB | 99,30 % | 0,00051 | 89,26 % |
| Xylolabs Q4_K_M | 5,1 GB | 98,79 % | 0,00251 | 88,36 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF mas el estado de contexto. Con contexto de 8192 y la KV cache completa, el Q4_K_M (5,1 GB) requiere del orden de 6-7 GB; Q6_K (6,5 GB) requiere del orden de 7,5-8,5 GB; Q8_0 (8,5 GB) requiere del orden de 9,5-10,5 GB. Son estimaciones, no cifras publicadas por el autor.
- La model card solo documenta una ejecucion de referencia en NVIDIA H200 con las metricas de la seccion anterior.
- Encaje en GPU de consumo: Q4_K_M cabe en GPU de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) siempre que se ajuste el contexto; Q8_0 necesita 12 GB o mas. En macOS puede ejecutarse sin CUDA, segun indica la model card al omitir `-DGGML_CUDA=ON`.
- Despliegue: obligatoriamente la rama de llama.cpp de Xylolabs y su binario `llama-server`, con `-ngl 99 -np 1 -c 8192 -b 8192 -ub 8192`; cada pregunta debe caber en un solo lote, de modo que los parametros `-b` y `-ub` deben igualar al contexto. La integracion en la rama principal de llama.cpp depende de los PR 35867 y del codigo de mobius-1-flash.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria (modelos de clasificacion y decision de alrededor de 8.000 millones de parametros) para establecer una comparativa con cifras fiables.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| mobius-1-flash-GGUF (Q4_K_M) | 7.937.729.024 | No disponible | GGUF | Apache-2.0 | 88,36 % de respuestas correctas en su propia evaluacion |
| vllm-sr/mobius-1-flash (BF16) | No disponible | No disponible | No disponible | Apache-2.0 | Referencia de la evaluacion anterior |
| Modelos alternativos de clasificacion local | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta disenado para responder preguntas cerradas sobre un texto; no consta que genere texto libre, codigo ni razonamiento abierto, y no debe usarse como modelo conversacional generico.
- Riesgo de alucinacion en respuestas de eleccion y de puntuacion no cuantificado en la documentacion publicada: la concordancia con BF16 no mide la correccion factual.
- Idioma y dominio de entrenamiento no declarados; el comportamiento fuera de la distribucion esperada es desconocido.
- Longitud de contexto oficial no publicada; el ejemplo de despliegue usa 8192 tokens y cada pregunta debe caber en un unico lote, lo que limita el tamano del texto a clasificar.
- Dependencia de una rama no oficial de llama.cpp: sin los cambios de la rama y el PR 35867, el modelo no carga en los binarios estandar del proyecto.
- Licencia Apache-2.0 sin restricciones adicionales declaradas, pero el uso en produccion exige revisar `LICENSE` y `NOTICE`, y las condiciones del modelo base vllm-sr/mobius-1-flash.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, sin evidencia de uso en produccion por terceros.
- La cuantizacion Q4_K_M reduce la concordancia al 98,79 % y las respuestas correctas al 88,36 %; para decisiones sensibles conviene Q8_0 o la version BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/mobius-1-flash-GGUF
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/fa83b9be74c242e6112a88498b9c46972f1ec2ab
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35867
- Resultados de evaluacion: https://huggingface.co/Xylolabs/mobius-1-flash-GGUF/blob/main/BENCHMARKS.md
- Precision por tamaño (CSV): https://huggingface.co/Xylolabs/mobius-1-flash-GGUF/blob/main/accuracy-by-size.csv
