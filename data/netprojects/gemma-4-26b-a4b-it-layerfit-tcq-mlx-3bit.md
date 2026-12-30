# netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit

## Resumen

`netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit` es una cuantizacion de 3 bits en formato MLX de Gemma 4 26B-A4B-it, el modelo de mezcla de expertos (MoE) de Google DeepMind con 26.000 millones de parametros totales y 3.800 millones activos por token. La build esta orientada exclusivamente a Apple Silicon y se ejecuta en MLX-VLM y oMLX, no en llama.cpp, Ollama ni LM Studio. El repositorio ocupa 11,1 GB, de los que 9,9 GB (9,26 GiB) corresponden al modelo de texto.

La innovacion principal es la cuantizacion TCQ (trellis-coded quantization) junto con el metodo LayerFit: los pesos se codifican de forma conjunta a lo largo de un trellis en lugar de elemento a elemento, y despues se reajustan las escalas contra las respuestas del modelo original. Los expertos se almacenan a 2,875 bits por peso, la atencion y el MLP denso pequeno a 4 bits, y el promedio global del modelo de texto queda en 3,15 bits. Los embeddings, que tambien hacen de cabeza de salida, estan a 5 bits, y la torre de vision se mantiene en bfloat16.

Es relevante porque permite ejecutar un MoE multimodal de 26B en Macs con 24 GB o mas de memoria unificada, con un pico medido de 13,1 GB para un prompt de 4.096 tokens, manteniendo 191/200 en GSM8K y un 89,6 % de coincidencia de siguiente token frente a la version BF16 de Google. El decodificador propio (`gemma_moe_trellis.py`) se incluye en el repo y requiere `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer con vision tower; decodificador MLX personalizado (`gemma_moe_trellis.py`) |
| Parametros totales | 26B (26.000 millones) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | no disponible (la model card no indica la ventana maxima; se han medido prompts de hasta 4.096 tokens) |
| Tipos de cuantizacion | 3 bits efectivos (expertos 2,875 bits, atencion y MLP denso 4 bits, embeddings/salida 5 bits; promedio 3,15 bits); torre de vision en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `license_link` a la licencia de Gemma 4 en ai.google.dev) |
| Formato de pesos | safetensors con cuantizacion MLX; libreria `mlx`; requiere `custom_code` |
| Tamano del repositorio | 11,1 GB (modelo de texto: 9,9 GB / 9,26 GiB) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it (revision `4d7ae498`) |
| Autor de la build | Paris Michalas, NetProjects |

## Arquitectura y entrenamiento

El modelo base es un MoE de Google DeepMind con 26B de parametros totales y 3,8B activos por token, capacitado para entrada de texto e imagen y salida de texto. Esta build no reentrena el modelo: cuantiza los pesos originales en BF16 (revision `4d7ae498`) mediante LayerFit TCQ. En ese proceso, las capas de lenguaje se codifican conjuntamente a lo largo de un trellis y despues se fine-tunean las escalas contra las respuestas del modelo original; cada experto se ajusta sobre los tokens que el modelo le enruta. Las muestras de texto usadas en el ajuste siguen el formato de chat de Gemma.

Detalles tecnicos de la cuantizacion: los expertos, que concentran la mayor parte de los pesos, quedan a 2,875 bits por peso; la atencion y el MLP denso pequeno a 4 bits; los embeddings, que actuan tambien como cabeza de salida, a 5 bits; y la torre de vision permanece en bfloat16. El decodificador descomprime los pesos en la GPU dentro de la propia multiplicacion. La receta completa esta en `layerfit-recipe.json` del repositorio. El formato STQ y la herramienta de redondeo provienen del proyecto Sushi (licencia MIT). No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento y resolucion de problemas matematicos (GSM8K evaluado con decodificacion greedy y sin modo thinking).
- Generacion y edicion de codigo, verificado en MLX-VLM.
- Entrada de imagen (pipeline image-text-to-text), con la torre de vision en bfloat16.
- Tool calling / function calling, verificado en MLX-VLM y oMLX.
- Modo thinking: la model card remite a la ficha original de Google para la configuracion de thinking mode y los parametros de muestreo; las etiquetas think se gestionan a traves de la plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Servidor compatible con OpenAI mediante `python -m mlx_vlm server` y API en `http://localhost:8000/v1` en oMLX.

## Casos de uso

- Asistencia de codigo en local en un Mac: el modelo genera funciones y explica codigo desde MLX-VLM u oMLX, sin enviar codigo propietario a servicios externos, con 104-115 tokens/s de generacion en un M5 Max.
- Analisis de imagenes con preguntas en lenguaje natural: al aceptar entrada de imagen y texto (pipeline image-text-to-text), sirve para extraer informacion de capturas, diagramas o documentos escaneados en un flujo local.
- Agentes con tool calling: el soporte verificado de llamadas a herramientas permite construir flujos multi-paso (busqueda, calculo, consulta a APIs) ejecutados enteramente en Apple Silicon.
- Prototipado de aplicaciones con API compatible con OpenAI: el servidor de MLX-VLM expone un endpoint compatible que permite sustituir llamadas a la nube por inferencia local durante el desarrollo.
- Experimentacion en investigacion sobre cuantizacion: el repo incluye la receta (`layerfit-recipe.json`) y el decodificador, lo que permite reproducir el metodo TCQ y comparar fidelidad (KL 0,0929) frente a otras builds de la misma familia.
- Razonamiento matematico de uso general en local: con 191/200 en GSM8K sin modo thinking, es adecuado para resolver problemas aritmeticos y de varios pasos en entornos sin conexion.
- Evaluacion de calidad de cuantizacion en produccion: al publicar metricas comparativas entre builds de 4, 3,5, 3 y 2,5 bits (KL, coincidencia de siguiente token, memoria pico), sirve para decidir el compromiso entre huella de memoria y fidelidad.

## Benchmarks y rendimiento

Metricas publicadas por el autor para esta build (3-bit LayerFit TCQ) y sus hermanas, medidas contra la version BF16 de Google:

| Build | Descarga | Modelo de texto | Bits en expertos | Bits promedio | KL | Mismo siguiente token | GSM8K (200 preguntas) | Memoria pico, prompt de 4.096 tokens |
|---|---|---|---|---|---|---|---|---|
| 4-bit LayerFit TCQ | 14,4 GB | 12,34 GiB | 4 | 4,20 | 0,0432 | 92,8 % | 192/200 | 16,4 GB |
| 3,5-bit LayerFit TCQ | 12,6 GB | 10,63 GiB | 3,375 | 3,62 | 0,0623 | 91,4 % | 194/200 | 14,6 GB |
| 3-bit LayerFit TCQ (esta build) | 11,1 GB | 9,26 GiB | 2,875 | 3,15 | 0,0929 | 89,6 % | 191/200 | 13,1 GB |
| 2,5-bit LayerFit TCQ | 9,9 GB | 8,15 GiB | 2,5 | 2,77 | 0,1352 | 87,6 % | 191/200 | 11,9 GB |

Las metricas de KL y coincidencia de siguiente token provienen de la herramienta de QuantMark sobre sus 210 filas publicas, comparadas con la release BF16 de Google; la puntuacion de esta build (KL 0,0929, fidelidad 91,1 %) se midio el 30 de diciembre de 2026 y aun no figura en la tabla de QuantMark. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks del modelo base; la model card remite a la ficha original de Google para las puntuaciones publicadas.

Rendimiento medido en un MacBook Pro M5 Max (128 GB):

| Metrica | Valor |
|---|---|
| Velocidad de generacion | 104-115 tokens/s |
| Velocidad de lectura de prompt | 1.030-3.387 tokens/s |
| Memoria pico con prompt de 64 tokens | 11,5 GB |
| Memoria pico con prompt de 4.096 tokens | 13,1 GB |

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 11,5 GB con prompt de 64 tokens y 13,1 GB con prompt de 4.096 tokens; el autor recomienda un Mac con 24 GB o mas.
- Hardware soportado: exclusivamente Apple Silicon (MLX). No funciona en GPU NVIDIA ni en CPU x86 con los runtimes indicados.
- GPU recomendadas: no se indica un modelo concreto de chip; las mediciones son sobre MacBook Pro M5 Max de 128 GB. Con 24 GB de memoria unificada deberia caber segun los picos reportados.
- Cabe en equipos de consumo: si, en Macs Apple Silicon con 24 GB o mas (MacBook Pro/Air, Mac mini, Mac Studio).
- Opciones de despliegue: MLX-VLM >= 0.8.6 con `trust_remote_code=True`, servidor OpenAI-compatible de MLX-VLM (`python -m mlx_vlm server`), y oMLX con la opcion Trust Remote Code activada. No es compatible con LM Studio, Ollama ni llama.cpp; para LM Studio el autor ofrece una build 3-bit LayerFit distinta.
- Latencia y throughput: 104-115 tokens/s de generacion y 1.030-3.387 tokens/s de procesamiento de prompt en M5 Max (128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Esta build (3-bit LayerFit TCQ) | 26B totales / 3,8B activos | no disponible | Apache 2.0 | Solo Apple Silicon (MLX-VLM, oMLX) |
| gemma-4-26B-A4B-it (BF16, Google) | 26B totales / 3,8B activos | no disponible | Apache 2.0 | Multiplataforma, referencia de calidad |
| LayerFit TCQ 4-bit | 26B / 3,8B | no disponible | Apache 2.0 | Apple Silicon; 14,4 GB, KL 0,0432, 192/200 en GSM8K |
| LayerFit 3-bit (sin TCQ, para LM Studio) | 26B / 3,8B | no disponible | Apache 2.0 | Apple Silicon; compatible con LM Studio |

La comparativa principal es con las otras builds de la misma familia: frente a la de 4 bits, esta reduce la descarga de 14,4 GB a 11,1 GB y la memoria pico de 16,4 GB a 13,1 GB a cambio de bajar de 192/200 a 191/200 en GSM8K y de 92,8 % a 89,6 % de coincidencia de siguiente token. No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de codigo personalizado: requiere `trust_remote_code=True` en MLX-VLM y activar Trust Remote Code en oMLX; esto ejecuta el archivo `gemma_moe_trellis.py` del repositorio, por lo que conviene revisarlo antes de usar en produccion.
- Incompatibilidad de ecosistema: no funciona en LM Studio, Ollama ni llama.cpp; solo Apple Silicon.
- Perdida de fidelidad por cuantizacion: KL 0,0929 y 89,6 % de coincidencia de siguiente token frente a BF16 implican degradacion medible respecto al modelo original, que conviene validar tarea por tarea.
- Metrica no consolidada: la puntuacion de QuantMark se midio el 30 de diciembre de 2026 y no esta todavia en la tabla publica de QuantMark.
- Rama de vision sin cuantizar: la torre de vision permanece en bfloat16, lo que consume memoria adicional en flujos con imagen.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada; no puede asumirse mas de 4.096 tokens sin verificar la ficha del modelo base.
- Riesgo de alucinacion: no hay datos especificos publicados para esta build; el comportamiento hereda el del modelo base de Google.
- Licencia: Apache 2.0 segun el repositorio, con enlace a la licencia de Gemma 4 de Google; el autor indica que la licencia Apache 2.0 se aplica a esta build. `NOTICE` y `THIRD_PARTY_NOTICE.md` detallan los cambios y la licencia MIT de Sushi. Conviene verificar los terminos de uso de Gemma 4 antes de desplegar comercialmente.
- Reputacion del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una build de terceros, no oficial de Google DeepMind, y el autor declara no estar afiliado a Google ni a Sushi.
- Estado de parametros y tamanos de pesos no verificados en los metadatos de Hugging Face; las cifras provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Receta y creditos de LayerFit: https://github.com/internet-projects/layerfit#credits
- QuantMark (herramienta de evaluacion de cuantizacion): https://kindlingai.github.io/quantmark/
- oMLX (runtime compatible): https://github.com/jundot/omlx
- Proyecto Sushi (formato STQ, licencia MIT): https://github.com/beamivalice/sushi
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
- Build 3-bit LayerFit para LM Studio: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Build 3,5-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Autor de la build: https://netprojects.com
