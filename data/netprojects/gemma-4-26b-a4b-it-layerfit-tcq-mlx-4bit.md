# netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit

## Resumen

Esta ficha cubre la build cuantizada a 4 bits para Apple Silicon del modelo Gemma 4 26B-A4B-it de Google DeepMind, publicada por NetProjects bajo el identificador `netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit`. Se trata de una cuantizacion en formato MLX con codificacion trellis-coded (TCQ) y ajuste de escalas mediante LayerFit, orientada a ejecutar un modelo mixto de expertos (MoE) de 26.000 millones de parametros en Macs con chip de la serie M.

El modelo base es multimodal (texto e imagen como entrada, texto como salida), con 26B de parametros totales y 3,8B activos por token, pensado para generacion de texto, codigo y razonamiento. La build descarga 14,4 GB en total, de los cuales el modelo de texto ocupa 13,3 GB (12,34 GiB), con una media de 4,20 bits por peso en el conjunto del texto y los expertos a 4 bits.

Su relevancia practica es directa: permite correr un MoE multimodal de 26B en hardware de consumo Apple con 24 GB o mas de memoria unificada, con soporte de tool calling y entrada de imagen, algo que las cuantizaciones convencionales de una sola pasada suelen degradar de forma apreciable. La contrapartida es que depende de un decoder personalizado incluido en el repo y no funciona en LM Studio, Ollama ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de Google DeepMind (Gemma 4) con torre de vision; decoder personalizado `gemma_moe_trellis.py` para MLX |
| Parametros totales | 26B (segun la model card del modelo base) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en expertos, atencion y MLP denso; 4,20 bits de media en el texto; embeddings/head de salida a 5 bits; torre de vision en bfloat16; TCQ (trellis-coded quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, con `custom_code`) |

Datos adicionales del repo: tamano total 14,4 GB; modelo de texto 13,3 GB (12,34 GiB); revision de los pesos base `4d7ae498`; libreria `mlx`; pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo base es un mixto de expertos de 26B de parametros con 3,8B activos por token. La build conserva esa topologia y anade un decoder propio, `gemma_moe_trellis.py`, que desempaqueta los pesos en la GPU durante la multiplicacion. Los expertos, que concentran la mayor parte de los pesos, se cuantizan a 4 bits por peso; atencion y el MLP denso pequeno tambien a 4 bits; los embeddings (que sirven ademas de output head) a 5 bits; y la torre de vision se mantiene en bfloat16, lo que explica buena parte de la diferencia entre los 12,34 GiB del modelo de texto y los 14,4 GB del repo.

El proceso de cuantizacion usa TCQ: en lugar de cuantizar pesos de uno en uno, los codifica conjuntamente a lo largo de un trellis, de modo que una build pequena queda mas cerca del original. A continuacion, las escalas se ajustan por fine-tuning contra las respuestas del modelo original, y cada experto se ajusta sobre los tokens que el propio modelo le envia. Las muestras de texto de ese ajuste siguen el formato de chat de Gemma. La receta detallada esta en `layerfit-recipe.json` y los creditos y formato STQ proceden de Sushi (MIT).

Respecto al entrenamiento original de Gemma 4 (composicion del dataset, numero de tokens, si hubo RLHF o DPO), la informacion proporcionada no incluye esos datos; la model card remite a la ficha original de Google para benchmarks, modo thinking y ajustes de muestreo.

## Capacidades

- Generacion de texto, razonamiento y programacion, segun la descripcion del modelo base.
- Codigo: la model card indica que se verifico la generacion de codigo en MLX-VLM.
- Entrada de imagen (image-text-to-text): soporta prompts con imagen, verificado en MLX-VLM y oMLX.
- Tool calling / function calling: soportado y verificado en MLX-VLM y oMLX.
- Modo thinking: existe en el modelo base, aunque la model card remite a la ficha de Google para los detalles.
- Conversacional con plantilla de chat de Gemma (`apply_chat_template`).
- Capacidades agenticas y de razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada; el modelo base esta orientado a razonamiento, pero aqui no se documenta soporte de agentes.
- Multilinguismo: no disponible.

## Casos de uso

- Asistente de programacion local en Mac: el modelo genera codigo y admite tool calling, de modo que puede integrarse en un flujo de autocompletado o de explicacion de funciones invocando herramientas locales, sin salir del equipo ni depender de la nube.
- Analisis de documentos con capturas o diagramas: al aceptar imagen y texto, sirve para extractar datos de capturas de pantalla, infografias o diagramas de arquitectura y devolver un resumen estructurado en una sola peticion.
- Prototipado de agentes con herramientas: con tool calling verificado y un servidor compatible con OpenAI (`python -m mlx_vlm server`), se puede enchufar a frameworks de agentes que hablen con la API `/v1` para pruebas de integracion en local.
- Atencion a desarrolladores sobre una base de codigo: peticiones con prompt de 4.096 tokens entran en 16,4 GB de pico de memoria, por lo que cabe incluir varios ficheros de codigo en el contexto y pedir refactorizaciones o explicaciones en una Mac de 24 GB o mas.
- Asistencia a investigacion y prototipado de modelos MoE: al mantener la fidelidad respecto a BF16 (KL 0,0432 y 92,8% de mismo siguiente token en QuantMark), es util para validar pipelines y evaluaciones antes de desplegar la version completa.
- Ordenacion y clasificacion de imagenes con etiquetas textuales: al ser multimodal y soportar chat multi-turno, permite pedirle descripciones normalizadas o categorizacion de imagenes en lotes en un flujo local.
- Chat privado sobre documentacion sensible: ejecucion completamente local via MLX-VLM u oMLX, sin salida de datos a servicios externos, adecuado para material que no puede subirse a una API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card si aporta metricas de fidelidad de la cuantizacion y de la prueba GSM8K, que reproducimos como caracterizacion de la build, no como benchmark comparativo del modelo base.

| Metrica | 4-bit TCQ (esta build) | 3.5-bit TCQ | 3-bit TCQ | 2.5-bit TCQ |
|---|---|---|---|---|
| Descarga | 14,4 GB | 12,6 GB | 11,1 GB | 9,9 GB |
| Modelo de texto | 12,34 GiB | 10,63 GiB | 9,26 GiB | 8,15 GiB |
| Bits en expertos | 4 | 3,375 | 2,875 | 2,5 |
| Media de bits | 4,20 | 3,62 | 3,15 | 2,77 |
| KL vs BF16 | 0,0432 | 0,0623 | 0,0929 | 0,1352 |
| Mismo siguiente token | 92,8% | 91,4% | 89,6% | 87,6% |
| GSM8K (200 preguntas, greedy, sin thinking) | 192/200 | 194/200 | 191/200 | 191/200 |
| Memoria pico con prompt de 4.096 tokens | 16,4 GB | 14,6 GB | 13,1 GB | 11,9 GB |

KL y "mismo siguiente token" provienen de QuantMark (210 filas publicas) frente a la release BF16 de Google; el autor indica que la medicion se ejecuto el 30 de diciembre de 2026 y que aun no figura en la tabla de QuantMark. Fidelidad reportada: 95,8%.

Rendimiento en MacBook Pro M5 Max (128 GB): 115 a 126 tokens escritos por segundo y lectura de 1.232 a 3.843 tokens de prompt por segundo; memoria pico de 14,8 GB con prompt de 64 tokens y 16,4 GB con prompt de 4.096 tokens.

## Requisitos de hardware

- VRAM minima: entre 14,8 GB (prompt corto) y 16,4 GB (prompt de 4.096 tokens) de memoria unificada en un M5 Max de 128 GB; el autor recomienda un Mac con 24 GB o mas.
- Hardware soportado: Macs con Apple Silicon (MLX). Tamaño de descarga 14,4 GB, que en disco exige holgura adicional para el repo y el entorno.
- GPU consumer: si, en chips Apple M. No funciona en GPU NVIDIA ni en LM Studio, Ollama o llama.cpp; para LM Studio existe la build 4-bit LayerFit MLX-4bit del mismo autor.
- Despliegue: MLX-VLM >= 0.8.6 con `--trust-remote-code` (carga `gemma_moe_trellis.py`), servidor compatible con OpenAI mediante `python -m mlx_vlm server --model ... --trust-remote-code --port 8000`, y oMLX activando Trust Remote Code.
- Latencia y throughput: 115-126 tok/s en generacion y 1.232-3.843 tok/s de lectura de prompt en un M5 Max de 128 GB.
- Alternativas de menor huella: builds TCQ de 3,5, 3 y 2,5 bits, que bajan la memoria pico hasta 14,6, 13,1 y 11,9 GB respectivamente con prompt de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Gemma 4 26B-A4B-it LayerFit TCQ MLX 4-bit) | 26B (+3,8B activos) | No disponible | GSM8K 192/200; KL 0,0432 vs BF16; 115-126 tok/s en M5 Max | Apache 2.0 | Hugging Face (repo MLX) |
| Gemma 4 26B-A4B-it (original, BF16) | 26B (+3,8B activos) | No disponible | Referencia de las metricas de esta build | Apache 2.0 | Hugging Face (Google) |
| Gemma 4 26B-A4B-it LayerFit TCQ MLX 3.5-bit | 26B (+3,8B activos) | No disponible | GSM8K 194/200; KL 0,0623; pico 14,6 GB | Apache 2.0 | Hugging Face (netprojects) |
| Gemma 4 26B-A4B-it LayerFit MLX 4-bit (estandar) | 26B (+3,8B activos) | No disponible | No disponible | Apache 2.0 | Hugging Face (netprojects), compatible con mas apps |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de codigo remoto: la carga exige `trust_remote_code=True` para ejecutar `gemma_moe_trellis.py`; conviene revisar ese fichero antes de desplegarlo en entornos controlados.
- Compatibilidad restringida: no funciona en LM Studio, Ollama ni llama.cpp. Si se necesita compatibilidad amplia, hay que usar las builds LayerFit estandar.
- Requisito de plataforma: solo Apple Silicon via MLX; no hay ruta para CUDA.
- Cuantizacion con perdida: frente a BF16 se reporta KL 0,0432 y un 92,8% de coincidencia de siguiente token, asi que hay deriva medible respecto al original; para tareas sensibles conviene validar con el modelo completo.
- Resolución incompleta del contexto: la longitud de contexto no se especifica en la informacion disponible; los datos de memoria son para prompts de hasta 4.096 tokens.
- Idiomas y sesgos: no se documentan idiomas soportados ni evaluaciones de sesgo; no hay informacion que permita descartar sesgos del modelo base.
- Riesgo de alucinacion: no medido en esta ficha. Como el resto de modelos de lenguaje, el modelo puede producir contenido incorrecto; es una build derivada de Gemma 4 y no se aportan evaluaciones especificas de fidelidad factual.
- Licencia de la build: Apache 2.0, aplicable a esta cuantizacion segun el autor, con `NOTICE` describiendo los cambios y `THIRD_PARTY_NOTICE.md` con la licencia MIT de Sushi. La model card enlaza la licencia de Gemma 4 en `https://ai.google.dev/gemma/docs/gemma_4_license`; conviene leer ambos textos antes de uso comercial.
- Estado de publicacion: la ficha del repo lleva menos de un dia en el momento de la consulta (creada el 30 de diciembre de 2026), con 0 descargas y 0 likes, y los resultados de QuantMark no estan aun en la tabla publica.
- Reproducibilidad: el benchmark GSM8K se ejecuto con decodificacion greedy y sin modo thinking, por lo que los valores no son comparables con ejecuciones con muestreo o razonamiento activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build hermana 3.5-bit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Build hermana 3-bit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Build hermana 2.5-bit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Build 4-bit LayerFit (compatible con mas apps): https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build 2.5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Creditos y receta LayerFit: https://github.com/internet-projects/layerfit#credits
- QuantMark: https://kindlingai.github.io/quantmark/
- Sushi (formato STQ): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- NetProjects: https://netprojects.com
