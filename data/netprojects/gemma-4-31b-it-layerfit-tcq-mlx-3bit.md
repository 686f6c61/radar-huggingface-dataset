# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit

## Resumen

`netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit` es una build cuantizada a 3 bits del modelo denso `google/gemma-4-31B-it` de Google DeepMind, preparada por el usuario netprojects para ejecutarse en Apple Silicon mediante MLX y MLX-VLM. El modelo base es multimodal (entrada de texto e imagen, salida de texto) con cerca de 31.000 millones de parámetros y orientado a generación de texto, código y razonamiento.

La particularidad de esta build es el uso de cuantización trellis-coded (TCQ), una técnica derivada del paper QTIP que codifica los pesos como un camino a través de una tabla de estados en lugar de redondearlos de forma independiente, consiguiendo mayor fidelidad con el mismo número de bits. Sobre esa cuantización se aplica un ajuste de escalas (LayerFit) contra las respuestas del modelo original. El resultado pesa 13,0 GB en disco (11,8 GB para el modelo de texto) y conserva vision y tool calling.

Su relevancia es práctica: permite ejecutar un modelo multimodal de 31B en Macs con Apple Silicon desde 24 GB de memoria unificada, algo inviable con el peso en bfloat16. La contrapartida es que depende de código personalizado incluido en el propio repositorio y no es compatible con LM Studio, Ollama ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), heredada de `google/gemma-4-31B-it`; decodificador TCQ personalizado (`gemma_trellis.py`) |
| Parametros totales | Aproximadamente 31.000 millones (modelo base); el recuento del repositorio cuantizado no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TCQ a 3 bits por peso en las capas de lenguaje; embeddings y cabeza de salida a 4 bits; torre de vision en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (la model card enlaza adicionalmente la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX), con codigo personalizado y requisito de `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Google DeepMind con unos 31.000 millones de parámetros, pensado para generación de texto, programación y razonamiento, y con capacidad de entrada de imágenes. Esta build no reentrena el modelo: parte de la revisión `842da379` de los pesos de Google y aplica una cuantizacion TCQ a 3 bits por peso en todas las capas de lenguaje. A diferencia del redondeo independiente, TCQ codifica los pesos conjuntamente como una trayectoria en una tabla (trellis), de modo que el mismo número de bits describe los pesos con menor error.

Sobre esa cuantizacion se ejecuta un ajuste de escalas (LayerFit) contra las respuestas del modelo en bfloat16, con textos de calibracion que incluyen el token de inicio del modelo para dar un peso extra a esa posicion al redondear los pesos de clave y valor de la atencion. Los embeddings y la cabeza de salida se mantienen a 4 bits y la torre de vision permanece en bfloat16. El decodificador descomprime los pesos en la GPU dentro de la propia multiplicacion. La model card indica que el formato trellis y la herramienta de redondeo provienen de Sushi (MIT), cuyo procedimiento sigue a ExLlamaV3 (MIT), y que la idea de codigos trellis para modelos de lenguaje procede del paper QTIP. La sintonizacion de escalas se inspira en DWQ de `mlx-lm`. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat, en modo multirruso.
- Comprension de imagenes conjuntamente con texto (pipeline `image-text-to-text`).
- Razonamiento y resolucion de problemas matematicos: en la evaluacion del autor acierta 194 de 200 preguntas de GSM8K con decodificacion voraz.
- Generacion de codigo; la propia model card muestra un ejemplo de funcion en Python para fusionar dos listas ordenadas.
- Tool calling y function calling, confirmado explicitamente en la model card.
- Capacidades de vision y tool calling verificadas con prompts de texto, codigo, imagen y llamadas a herramientas.
- Modo de razonamiento (thinking mode) heredado del modelo base segun la model card original; no se especifican detalles adicionales.
- Uso como servidor con API compatible con OpenAI a traves de `mlx_vlm server`.

## Casos de uso

- Asistente de desarrollo en local: en un Mac con Apple Silicon y al menos 24 GB, el modelo se carga con MLX-VLM y se usa desde Python o desde un servidor compatible con OpenAI, sin enviar codigo a la nube. Es adecuado porque mantiene tool calling y un nivel de fidelidad alto respecto al modelo original (KL 0.101 en las respuestas propias).
- Analisis de documentos e imagenes: al conservar la torre de vision en bfloat16 y soportar `image-text-to-text`, puede describir capturas, diagramas o documentos escaneados junto a una consulta de texto en la misma conversacion.
- Automatizacion de flujos con herramientas: el soporte de tool calling permite conectar el modelo a funciones locales o a un servidor `mlx_vlm server` en el puerto 8000 para pipelines de agentes de varios pasos en un entorno de desarrollo personal.
- Evaluacion de calidad de cuantizacion: para investigadores que comparan metodos de compresion, esta build incluye las cifras de fidelidad (porcentaje de mismo siguiente token, KL frente a BF16) y la evaluacion con QuantMark, lo que facilita reproducir comparativas frente a las builds de 2,5 y 4 bits del mismo autor.
- Prototipado offline en portatiles: con 13,0 GB de descarga y un pico de memoria medido entre 13,5 GB y 17,0 GB segun el tamano del prompt, es viable trabajar sin conexion en un MacBook Pro, por ejemplo para resumir notas, responder preguntas sobre documentacion tecnica o generar scripts.
- Inferencia de baja latencia en escritorio: con 26-31 tokens por segundo de generacion y 400-610 tokens por segundo de lectura de prompt medidos en un M5 Max, sirve para asistentes interactivos locales donde la privacidad pesa mas que la latencia de un servicio remoto.

## Benchmarks y rendimiento

La model card del autor publica una comparativa entre builds cuantizadas, realizada en diciembre de 2026 sobre un MacBook Pro M5 Max con 128 GB contra la version BF16 de Google ejecutada en MLX:

| Metrica | 3-bit LayerFit TCQ (esta build) | 2,5-bit LayerFit TCQ | 2,5-bit LayerFit |
|---|---|---|---|
| Tamano | 13,0 GB | 11,1 GB | 14,1 GB |
| Mismo siguiente token, respuestas propias | 93,4 % | 89,7 % | 88,4 % |
| KL, respuestas propias | 0,101 | 0,243 | 0,289 |
| Mismo siguiente token, documentos | 79,0 % | 69,1 % | 64,8 % |
| KL, documentos | 0,391 | 0,928 | 1,087 |
| GSM8K (200 preguntas) | 194/200 | 195/200 | 194/200 |
| Pico de memoria en las pruebas | 15,1 GB | 13,3 GB | 16,1 GB |

Las "respuestas propias" corresponden a 4.955 tokens generados por el modelo BF16 ante prompts de chat y los "documentos" a 16.409 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados para construir la build. GSM8K se ejecuto con decodificacion voraz. De forma independiente, la model card recoge una evaluacion con la herramienta QuantMark el 28 de diciembre de 2026: KL 0,099 y fidelidad del 90,6 % sobre sus 210 filas publicas, resultado que aun no figura en el tablero de QuantMark y que no es comparable con la tabla anterior porque los textos difieren.

Rendimiento medido en el mismo equipo: 26-31 tokens por segundo en generacion, 400-610 tokens por segundo de lectura de prompt y pico de memoria de 13,5 GB con un prompt de 64 tokens y de 17,0 GB con uno de 4.096 tokens. No se publican porcentajes de MMLU, HumanEval ni otros benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor recomienda un Mac con Apple Silicon y 24 GB o mas. El pico medido es de 13,5 GB con prompts cortos y de 17,0 GB con prompts de 4.096 tokens, por lo que equipos con 24 GB tienen margen.
- Disco: 13,0 GB de descarga, de los cuales 11,8 GB corresponden al modelo de texto.
- GPU compatibles: exclusivamente Apple Silicon. No se ha verificado su funcionamiento en GPU NVIDIA, AMD ni en CPU, y el autor indica explicitamente que no funciona en LM Studio, Ollama ni llama.cpp.
- Opciones de despliegue: MLX-VLM 0.8.6 o superior con `trust_remote_code=True` para cargar `gemma_trellis.py`, servidor compatible con OpenAI mediante `python -m mlx_vlm server --model ... --trust-remote-code --port 8000`, y oMLX activando la opcion Trust Remote Code en los ajustes del modelo.
- Alternativas segun necesidades: si se requiere compatibilidad con mas aplicaciones MLX, el autor remite a sus builds LayerFit de 3 bits (para LM Studio) y de 4 bits; si se busca menor huella de memoria, la build de 2,5 bits TCQ baja a 11,1 GB y 13,3 GB de pico.
- Latencia y throughput: 26-31 tokens por segundo de generacion y 400-610 tokens por segundo de lectura de prompt, en un MacBook Pro M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (3-bit LayerFit TCQ) | ~31B (base denso) | 13,0 GB | No disponible | GSM8K 194/200; KL 0,101 en respuestas propias | Apache-2.0 | MLX-VLM y oMLX con codigo personalizado |
| `gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit` | ~31B (base denso) | 11,1 GB | No disponible | GSM8K 195/200; KL 0,243 en respuestas propias | Apache-2.0 | MLX-VLM y oMLX con codigo personalizado |
| `gemma-4-31B-it-LayerFit-MLX-2.5bit` | ~31B (base denso) | 14,1 GB | No disponible | GSM8K 194/200; KL 0,289 en respuestas propias | Apache-2.0 | Cualquier app MLX compatible con Gemma 4 |
| `gemma-4-31B-it-LayerFit-MLX-3bit` | ~31B (base denso) | No disponible | No disponible | No disponible | Apache-2.0 | MLX, incluido LM Studio |
| `google/gemma-4-31B-it` (BF16) | ~31B | No disponible en la informacion | No disponible | Referencia de la comparativa | Licencia de Gemma 4 | MLX, vLLM y otros runtimes |

No se han encontrado en la informacion disponible comparativas frente a modelos de otras familias de tamano equivalente.

## Limitaciones y advertencias

- Dependencia de codigo personalizado: la carga exige `trust_remote_code=True` para ejecutar `gemma_trellis.py`; conviene revisar ese archivo antes de desplegarlo en entornos de produccion.
- Compatibilidad restringida: solo funciona en Apple Silicon con MLX-VLM u oMLX, y no en LM Studio, Ollama ni llama.cpp. Para LM Studio el autor recomienda la build LayerFit de 3 bits.
- Huella de memoria: aunque la descarga es de 13,0 GB, el pico de memoria con prompts largos llega a 17,0 GB, por lo que equipos de 16 GB pueden quedarse cortos.
- Perdida de fidelidad frente al BF16: el KL es de 0,101 en respuestas propias y de 0,391 en documentos, con un 21 % de posiciones en documentos donde el siguiente token diverge del modelo original; en tareas de recuperacion fiel de texto puede notarse.
- Riesgo de alucinacion: no se aportan datos especificos; el modelo base es un modelo de lenguaje generativo y conserva los riesgos habituales, agravados en parte por la cuantizacion a 3 bits.
- Sesgos e idiomas: la model card en esta informacion no detalla sesgos conocidos ni la lista de idiomas soportados, pese a que los documentos de evaluacion incluyen otros idiomas ademas del ingles; no se puede confirmar la calidad en castellano.
- Contexto: no se indica la longitud de contexto del modelo base ni de la build, y los picos de memoria crecen con el prompt, lo que limita el uso de ventanas muy largas.
- Licencia: la etiqueta del repositorio es Apache-2.0 pero se enlaza la licencia de Gemma 4 de Google, por lo que conviene revisar las condiciones reales de uso comercial del modelo base antes de produccion.
- Origen y soporte: la build la mantiene un autor individual (netprojects), tiene 0 descargas y 0 likes en el momento de la consulta, y su evaluacion QuantMark no esta aun publicada en el tablero oficial.
- Advertencia de los propios datos: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Paper QTIP (trellis-coded quantization): https://arxiv.org/abs/2406.11235
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta Sushi (formato trellis y redondeo): https://github.com/beamivalice/sushi
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- oMLX: https://github.com/jundot/omlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Evaluacion QuantMark del modelo: https://kindlingai.github.io/quantmark/models/gemma4-31b/
