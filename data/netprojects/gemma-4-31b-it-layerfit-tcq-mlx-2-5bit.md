# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit

## Resumen

Este repositorio contiene una cuantizacion de 2,5 bits del modelo multimodal `google/gemma-4-31B-it` de Google DeepMind, publicada por el usuario `netprojects` bajo el esquema LayerFit TCQ y empaquetada en formato MLX para Macs con Apple Silicon. Gemma 4 31B es un modelo denso de 31 000 millones de parametros que acepta texto e imagen como entrada y devuelve texto, orientado a generacion de texto, programacion y razonamiento. Esta build reduce el peso descargable a 11,1 GB (10,0 GB para el modelo de texto) frente a los 16,6 GB de la variante de 4 bits del mismo esquema.

La tecnica LayerFit TCQ aplica cuantizacion con codificacion de trellis (trellis-coded quantization) agrupando los pesos de cada capa del modelo de lenguaje, a 2,5 bits por peso, y despues ajusta las escalas contra las respuestas del modelo original. El decodificador (`gemma_trellis.py`) se incluye en el repositorio y se carga en MLX-VLM con `trust_remote_code=True`; las capas de embedding y la cabeza de salida se mantienen en 4 bits y la torre de vision permanece en bfloat16.

Es relevante porque demuestra que se puede ejecutar un modelo multimodal de 31B en memoria unificada de Apple Silicon con un consumo pico medido de 11,7 GB (prompt de 64 tokens), a costa de una perdida de fidelidad medible frente al modelo en BF16. El repositorio incluye comparativas de fidelidad (KL y coincidencia del siguiente token) y resultados en GSM8K a 200 preguntas, lo que permite trazar el compromiso tamano-calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4) con cuantizacion LayerFit TCQ (trellis-coded quantization); decodificador propio `gemma_trellis.py` |
| Parametros totales | 31B segun la model card (recuento no verificado por el autor del repository) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2,5 bits por peso en capas del modelo de lenguaje; 4 bits en embeddings y cabeza de salida; bfloat16 en la torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (licencia de Gemma 4 aplicada a esta build) |
| Formato de pesos | safetensors (libreria MLX); descarga total 11,1 GB, modelo de texto 10,0 GB (9,3 GiB) |

## Arquitectura y entrenamiento

Gemma 4 31B es un modelo denso de 31B parametros desarrollado por Google DeepMind. Esta build parte de la revision `842da379` de los pesos originales de Google. La cuantizacion LayerFit TCQ codifica fuera de linea los pesos de cada capa del modelo de lenguaje de forma conjunta a lo largo de un trellis, a 2,5 bits por peso, y posteriormente ajusta (`fine-tunes`) las escalas contra las respuestas generadas por el modelo original. Los textos de muestra empleados en ese ajuste comienzan con el token de inicio del modelo, que cuenta con peso extra al redondear los pesos de clave y valor de la atencion. El decodificador desempaqueta los pesos en la GPU dentro de la propia multiplicacion.

Los detalles de la receta estan en `layerfit-recipe.json`. El formato STQ y la herramienta de redondeo proceden del proyecto Sushi (MIT). La informacion proporcionada no detalla el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni el uso de RLHF o DPO. La model card remite a la tarjeta original de Google para el modo *thinking*, los ajustes de muestreo y los benchmarks publicados del modelo base.

## Capacidades

- Generacion de texto coherente en conversaciones, con soporte de plantilla de chat via `apply_chat_template`.
- Entrada de imagen (pipeline `image-text-to-text`), con torre de vision conservada en bfloat16.
- Programacion: la model card incluye ejemplo de generacion en Python y valida prompts de codigo.
- Razonamiento y matematicas: GSM8K (200 preguntas, decodificacion greedy) evaluado en esta build.
- Uso de herramientas (*tool-calling* / *function calling*): verificado con prompts especificos segun la model card.
- Modo *thinking*: el modelo base lo soporta; la model card remite a la tarjeta original de Google para sus parametros.
- Multilingue: no disponible; los documentos de evaluacion mencionan otras lenguas distintas del ingles, pero no se enumera el conjunto de idiomas soportados.
- Servidor compatible con la API de OpenAI mediante `python -m mlx_vlm server`, y ejecucion en oMLX.

## Casos de uso

- Atencion al cliente en local: ejecucion en un MacBook con Apple Silicon sin salida de datos a servicios externos, usando el servidor compatible con la API de OpenAI de MLX-VLM para integrar conversaciones multi-turno con contexto de 64 a 4 096 tokens (memoria pico medida entre 11,7 y 15,1 GB).
- Asistente de programacion en el escritorio: generacion de codigo Python y formulas, tal como el ejemplo merge de listas ordenadas, con 28-32 tokens por segundo de generacion, adecuado para autocompletado interactivo en un entorno de desarrollo local.
- Procesamiento de imagenes con descripcion textual: el repositorio mantiene la torre de vision en bfloat16 y el pipeline es `image-text-to-text`, por lo que admite tareas de descripcion y consulta visual de bajo volumen en un equipo personal.
- Agente con llamadas a herramientas sobre documentos: la build verifica tool calls y permite construir flujos de razonamiento multi-paso conectados a APIs locales; con 73,7 % de coincidencia de siguiente token sobre documentos frente al BF16, conviene usarla en tareas tolerantes al error y reservar la variante 3-bit (79,0 %) para documentos sensibles.
- Evaluacion academica y prototipado de investigacion en Apple Silicon: el autor medida la fidelidad con KL y coincidencia de siguiente token contra BF16, y la evaluacion publica de QuantMark (KL 0,186, fidelidad 83,0 % sobre 210 filas), lo que da una referencia reproducible para estudios de cuantizacion.
- Clasificacion y resumen de informes largos en memoria unificada: con prompts de 4 096 tokens y 15,1 GB de pico, cabe en Macs de 32 GB o mas y evita el coste de GPU dedicada para cargas por lotes *offline*.
- Despliegue en oMLX para pequenos equipos: interfaz web en `http://localhost:8000/admin/chat` y API `/v1`, activando *Trust Remote Code* en los ajustes del modelo.

## Benchmarks y rendimiento

La model card compara cuatro builds de la misma familia contra el modelo BF16 de Google ejecutado en MLX, medido en un MacBook Pro M5 Max (128 GB) en diciembre de 2026. "Propias respuestas" son 4 955 tokens generados por el BF16; "documentos" son 16 409 posiciones de token de prosa, codigo, matematicas y otras lenguas no incluidas en la creacion de la build. Menor KL es mejor.

| Build | Tamano | Mismo siguiente token (propias respuestas) | KL (propias respuestas) | Mismo siguiente token (documentos) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ | 16,6 GB | 96,5 % | 0,026 | 85,3 % | 0,234 | 194/200 | 18,7 GB |
| 3-bit LayerFit TCQ | 13,0 GB | 93,4 % | 0,101 | 79,0 % | 0,391 | 194/200 | 15,1 GB |
| **2,5-bit LayerFit TCQ (esta build)** | 11,1 GB | 90,2 % | 0,216 | 73,7 % | 0,582 | 194/200 | 13,3 GB |
| 2,5-bit LayerFit | 14,1 GB | 88,4 % | 0,289 | 64,8 % | 1,087 | 194/200 | 16,1 GB |

Evaluacion independiente recogida en la model card: QuantMark, 29 de diciembre de 2026, KL 0,186 (fidelidad 83,0 %) sobre sus 210 filas publicas, con resultado de comunidad no verificado aun, y con textos distintos que impiden comparar el KL con la tabla anterior.

No se publican en la informacion proporcionada resultados de MMLU, HumanEval ni otros benchmarks del modelo base; la model card remite a la tarjeta original de Gemma 4 para las puntuaciones publicadas por Google.

## Requisitos de hardware

- Plataforma soportada: macOS con Apple Silicon; la model card indica que no funciona en LM Studio, Ollama ni llama.cpp.
- Memoria sincronizada: 11,7 GB de pico con un prompt de 64 tokens y 15,1 GB con un prompt de 4 096 tokens, medidos en un MacBook Pro M5 Max de 128 GB. En la tabla comparativa el pico es de 13,3 GB para esta build.
- VRAM en GPU dedicada: no disponible; MLX no soporta NVIDIA/AMD en esta configuracion.
- Modelos de Mac recomendados: equipos de 24-32 GB o mas para evitar presion de memoria y permitir prompts largos; el resto depende del tamano de la ventana de contexto, dato no disponible.
- Despliegue: MLX-VLM >= 0.8.6 (API de Python y servidor compatible con OpenAI), oMLX con *Trust Remote Code* activado. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Velocidad medida: 28-32 tokens por segundo de generacion y 400-640 tokens por segundo de prefill de prompt en el Mac mencionado.
- Requisito de codigo: hay que cargar con `trust_remote_code=True` para que MLX-VLM use `gemma_trellis.py`; el repositorio contiene codigo personalizado (`custom_code`) que se ejecuta en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de cuantizacion (KL propias respuestas) | Licencia | Plataforma / disponibilidad |
|---|---|---|---|---|---|
| netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit | 31B (denso) | No disponible | 0,216 | Apache 2.0 | MLX (Apple Silicon), 11,1 GB |
| netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit | 31B (denso) | No disponible | 0,101 | Apache 2.0 | MLX (Apple Silicon), 13,0 GB |
| netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit | 31B (denso) | No disponible | 0,026 | Apache 2.0 | MLX (Apple Silicon), 16,6 GB |
| netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit | 31B (denso) | No disponible | 0,289 | Apache 2.0 | Cualquier app MLX compatible con Gemma 4, 14,1 GB |
| google/gemma-4-31B-it (BF16) | 31B (denso) | No disponible | 0 (referencia) | Apache 2.0 | Referencia BF16, tamano no indicado |

Otras alternativas de 31B fuera de esta familia: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Fidelidad decreciente en documentos: la coincidencia del siguiente token baja al 73,7 % frente al BF16 en texto no usado para construir la build, frente al 90,2 % en respuestas propias; el autor recomienda la variante 3-bit o 4-bit para documentos sensibles.
- Riesgo de alucinacion impredecible: el selector cita los valores del selector en la lista; la degradacion del decodificador frente al BF16 se aproxima a KL 0,216 en respuestas propias, de forma mas marcada que la falta de contexto disponible.
- Compatibilidad restringida: no se carga en LM Studio, Ollama ni llama.cpp; requiere MLX-VLM >= 0.8.6 u oMLX. La alternativa "LayerFit 2.5-bit" (sin TCQ) es la indicada para apps MLX genericas.
- Requisito de `trust_remote_code=True`: el repositorio incluye decodificador propio (`gemma_trellis.py`) e importa el formato STQ de Sushi (MIT); implicaciones de ejecucion de codigo no auditado en entornos de produccion.
- Recuento de parametros no verificado: la plataforma indica expresamente alcance de cuenta no verificado y pide no inferir tamano de pesos ni VRAM a partir de el; los datos de memoria proceden de las mediciones del autor.
- Licencia: Apache 2.0 segun la model card, con enlace a la licencia de Gemma 4 de Google; los textos de atribucion (NOTICE, THIRD_PARTY_NOTICE.md) no se han revisado en la informacion disponible, por lo que conviene leerlos antes de un uso comercial.
- Idiomas: no disponibles; no es posible confirmar cobertura mas alla del ingles que aparece en los ejemplos.
- Contexto: la longitud de contexto oficial no se especifica en el repositorio; las pruebas de memoria solo cubren 64 y 4 096 tokens.
- Sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Variante 4-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Variante 3-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Variante 2.5-bit LayerFit (compatible MLX generico): https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Variante 3-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Variante 4-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Creditos y receta: https://github.com/internet-projects/layerfit#credits
- Sushi (formato STQ y redondeo, MIT): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- QuantMark, pagina del modelo: https://kindlingai.github.io/quantmark/models/gemma4-31b/
