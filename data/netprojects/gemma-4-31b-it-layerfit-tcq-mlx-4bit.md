# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit

## Resumen

`netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit` es una cuantizacion comunitaria en 4 bits del modelo `google/gemma-4-31B-it` de Google DeepMind, preparada por el usuario `netprojects` para su ejecucion en Apple Silicon mediante MLX. El modelo base es un transformer denso de 31.000 millones de parametros con capacidad multimodal (entrada de texto e imagen) y soporte de tool calling, orientado a generacion de texto, programacion y razonamiento.

La relevancia de esta build reside en la tecnica de cuantizacion: TCQ (trellis-coded quantization) codifica los pesos de cada capa del lenguaje conjuntamente a lo largo de un trellis a 4 bits por peso, y despues ajusta las escalas contra las respuestas del modelo original. Segun la model card, esto mantiene la fidelidad respecto al BF16 mucho mas cerca que una cuantizacion escalar independiente: el 96,5 % de los siguientes tokens coinciden con el original en las respuestas propias del modelo, con una KL de 0,026.

El repositorio ocupa 16,7 GB, de los cuales 15,5 GB corresponden al modelo de texto (14,4 GiB). Incluye el decodificador `gemma_trellis.py`, por lo que requiere `trust_remote_code`. La licencia declarada es Apache 2.0, con enlace a la licencia oficial de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto e imagen), con decodificador TCQ personalizado en MLX |
| Parametros totales | 31B (modelo base, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits por peso (TCQ, trellis-coded quantization); embeddings y cabeza de salida a 4 bits; torre de vision en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (16,7 GB de repositorio; 15,5 GB de modelo de texto, 14,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en su variante instruct (`google/gemma-4-31B-it`), un transformer denso de 31.000 millones de parametros de Google DeepMind que procesa texto e imagenes y genera texto. Esta build concreta se deriva de la revision `842da379` de los pesos de Google y aplica cuantizacion TCQ capa a capa sobre los pesos del modelo de lenguaje, codificando los pesos de cada capa junto con un trellis a 4 bits por peso y ajustando posteriormente las escalas frente a las respuestas del modelo original. Las muestras de texto empleadas comienzan con el token de inicio del modelo, que pondera de forma adicional cuando se redondean los pesos de clave y valor de la atencion. Los embeddings y la cabeza de salida se cuantizan tambien a 4 bits, mientras que la torre de vision permanece en bfloat16. El decodificador descomprime los pesos en la GPU durante la propia multiplicacion.

El formato STQ y la herramienta de redondeo provienen de Sushi (enlace truncado en la model card). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre procesos de RLHF o DPO; esos datos corresponderian a la model card del modelo base. La model card de esta build remite a la card original de Google para el modo de razonamiento, los ajustes de muestreo y los benchmarks publicados. Los detalles del proceso de cuantizacion se documentan en `layerfit-recipe.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (pipeline `image-text-to-text`).
- Entrada multimodal: lectura de imagenes y texto, con la torre de vision en bfloat16.
- Razonamiento y modo de pensamiento (thinking mode) heredados de Gemma 4, segun la card original.
- Generacion de codigo y resolucion de problemas matematicos (la model card reporta 194/200 en GSM8K con decodificacion voraz).
- Soporte de tool calling y function calling, verificado segun la card ("Image input and tool calls work").
- Capacidad multilingue mencionada de forma generica en la descripcion del modelo base; la lista de idiomas no esta disponible.
- Ejecucion local en Apple Silicon mediante MLX, con servidor compatible con OpenAI en mlx-tcq y MLX-VLM.

## Casos de uso

- Asistente de programacion local en un Mac: el modelo genera y completa funciones (el ejemplo de la card es una funcion de fusion de listas ordenadas) y puede servirse mediante `mlx-tcq server` en un endpoint compatible con la API de OpenAI, sin enviar codigo a la nube.
- Atencion al cliente o chat multi-turno en local: el modelo maneja conversaciones con plantilla de chat y tool calling, lo que permite conectarlo a funciones internas sin salida de datos del dispositivo.
- Analisis de documentos e imagenes: al aceptar entrada de imagen y texto, sirve para extraer informacion de capturas, diagramas o documentos escaneados y resumirlos en texto.
- Resolucion de problemas matematicos y razonamiento paso a paso: con 194/200 en GSM8K segun la card, resulta adecuado para tutoria o verificacion de calculos en un entorno privado.
- Generacion aumentada por recuperacion (RAG) sobre corpus propios: la fidelidad de 85,3 % de siguiente token y KL de 0,234 sobre documentos no usados en la cuantizacion indica que la cuantizacion degrada mas la prediccion sobre texto ajeno que sobre sus propias respuestas, dato a tener en cuenta al dimensionar la calidad.
- Prototipado de agentes con herramientas: la combinacion de tool calling, vision y un servidor OpenAI-compatible permite integrar el modelo en flujos de agentes locales con MLX-VLM u oMLX.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de TCQ frente a cuantizacion escalar usando las builds hermanas del mismo autor (3, 2,5 y 4 bits LayerFit).

## Benchmarks y rendimiento

La model card de esta build compara la fidelidad de varias cuantizaciones frente al BF16 de Google ejecutado en MLX (medido en un MacBook Pro M5 Max de 128 GB en diciembre de 2026):

| Build | Tamano | Mismo siguiente token (respuestas propias) | KL (respuestas propias) | Mismo siguiente token (documentos) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ (esta build) | 16,6 GB | 96,5 % | 0,026 | 85,3 % | 0,234 | 194/200 | 18,7 GB |
| 3-bit LayerFit TCQ | 13,0 GB | 93,4 % | 0,101 | 79,0 % | 0,391 | 194/200 | 15,1 GB |
| 2,5-bit LayerFit TCQ | 11,1 GB | 90,2 % | 0,216 | 73,7 % | 0,582 | 194/200 | 13,3 GB |
| 2,5-bit LayerFit | 14,1 GB | 88,4 % | 0,289 | 64,8 % | 1,087 | 194/200 | 16,1 GB |

Notas de medicion segun la card: "respuestas propias" son 4.955 tokens escritos por el modelo BF16 para prompts de chat; "documentos" son 16.409 posiciones de tokens de prosa, codigo, matematicas y otros idiomas que no se usaron al construir la build. GSM8K se ejecuto con decodificacion voraz. Ademas, se evaluo con la herramienta de QuantMark el 29 de diciembre de 2026 obteniendo KL 0,034 (fidelidad 96,7 %) sobre sus 210 filas publicas, marcado como resultado comunitario aun no verificado por QuantMark; sus textos difieren de los de la tabla, por lo que los valores de KL no son comparables.

## Requisitos de hardware

- Plataforma: exclusivamente Macs con Apple Silicon (MLX). No hay soporte documentado para CUDA.
- VRAM/unified memory estimada: la card recomienda un Mac de 32 GB o mas y califica 24 GB como ajustado. Memoria pico medida: 18,7 GB en los tests de cuantizacion, 17,1 GB con un prompt de 64 tokens y 20,6 GB con un prompt de 4.096 tokens.
- Cabe en equipos de consumo Apple: MacBook Pro M5 Max de 128 GB (probado); equipos de 32 GB en adelante son el minimo recomendado por el autor.
- Opciones de despliegue: `mlx-tcq` (recomendado, incluye servidor OpenAI-compatible), MLX-VLM >= 0.8.6 con `--trust-remote-code`, y oMLX con Trust Remote Code activado. La card indica que para LM Studio hay que usar la build 4-bit LayerFit sin TCQ (18,4 GB).
- Rendimiento medido en un MacBook Pro M5 Max: 24 a 27 tokens por segundo en generacion y 385 a 640 tokens por segundo de prompt.
- Otros frameworks (vLLM, TGI, llama.cpp) no estan soportados segun la informacion disponible.

## Comparativa con modelos similares

| Build | Tamano | Fidelidad siguiente token (respuestas propias) | KL (respuestas propias) | GSM8K | Memoria pico | Ejecutable en |
|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ (esta build) | 16,6 GB | 96,5 % | 0,026 | 194/200 | 18,7 GB | mlx-tcq, MLX-VLM, oMLX |
| 4-bit LayerFit | 18,4 GB | No disponible | No disponible | No disponible | No disponible | Apps MLX incluidas LM Studio |
| 3-bit LayerFit TCQ | 13,0 GB | 93,4 % | 0,101 | 194/200 | 15,1 GB | mlx-tcq, MLX-VLM, oMLX |

Frente a las builds hermanas, esta version consume 3,7 GB mas que la 3-bit TCQ a cambio de reducir la KL aproximadamente a una cuarta parte en respuestas propias y un 40 % en documentos. Comparada con la 4-bit LayerFit sin TCQ requiere menos espacio, pero no hay datos publicados de fidelidad para esa ultima en la informacion disponible. Las alternativas de otras plataformas (GGUF para llama.cpp o cuantizaciones CUDA) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code=True` en MLX-VLM y oMLX porque el repositorio incluye codigo personalizado (`gemma_trellis.py`), con el riesgo de seguridad que implica ejecutar codigo del autor de la cuantizacion.
- La cuantizacion a 4 bits introduce degradacion: el 3,5 % de los siguientes tokens difieren del BF16 en las respuestas del modelo y el 14,7 % en documentos externos, con KL de 0,234 en este ultimo caso.
- La licencia declarada en la ficha es Apache 2.0, pero el enlace remite a la licencia oficial de Gemma 4; conviene verificar los terminos aplicables a la redistribucion del modelo derivado antes de uso comercial.
- La lista de idiomas soportados no esta disponible; no se puede asumir cobertura equivalente a la del modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base en la informacion disponible.
- El repositorio no ha sido verificado por el recuento de parametros de Hugging Face y el resultado de QuantMark es comunitario, no verificado.
- El modelo solo es ejecutable en Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para despliegues en servidor Linux.
- La model card esta truncada al final (enlace a STQ/Sushi incompleto); pueden faltar detalles del formato y del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio LayerFit y explicacion de TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- oMLX: https://github.com/jundot/omlx
- QuantMark (modelo Gemma 4 31B): https://kindlingai.github.io/quantmark/models/gemma4-31b/
- Build 4-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
