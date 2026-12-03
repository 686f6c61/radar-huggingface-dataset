# rnikhilcom/Inkling-2-Mini-tweet-writer-GGUF

## Resumen

Inkling-2-Mini Tweet Writer es un fine-tune de tipo LoRA, fusionado y cuantizado a GGUF, del modelo base thinkingmachines/Inkling-2-Mini, un transformer de arquitectura MoE con 26.070.385.152 parametros totales y aproximadamente 5B activos. Lo desarrolla el usuario rnikhilcom como reproduccion local y descargable del sampler original poseljacob/Inkling-2-Mini-tweet-v5, que solo existia como checkpoint alojado en Tinker y no podia descargarse. El objetivo es concreto: transformar notas escuetas ("sparks") en borradores de tuit con voz humana, evitando el registro reconocible de asistente de IA.

La relevancia practica esta en que permite ejecutar el modelo en local con Ollama o llama.cpp, sin dependencia de servicios en la nube, y con un flujo de prompt disenado y validado contra el renderizador de entrenamiento original. El repositorio incluye un unico archivo Q8_0 de 27,8 GB mas un proyector de vision BF16 de 0,6 GB, y declara un consumo de memoria de aproximadamente 31 GB con contexto de 32k.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato GGUF, y esta orientado a generacion de texto conversacional. No se han publicado datos de idiomas soportados ni resultados completos de benchmarks mas alla de la evaluacion cualitativa del autor sobre 71 sparks reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos, 128 expertos por capa segun la receta LoRA) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~5B |
| Longitud de contexto | 32k (configuracion de memoria declarada a 32k) |
| Tipos de cuantizacion | Q8_0 (GGUF); el base usa NVFP4 en capas 0-19 y MXFP8 en capas 20-23, dequantizados a bf16 durante la fusion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, 27,8 GB) + mmproj BF16 para vision (0,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 26,4B parametros totales y unos 5B activos, con 128 expertos por capa segun la receta de LoRA aplicada. El checkpoint original distribuye los expertos en formatos de baja precision (NVFP4 en las capas 0-19 y MXFP8 en las 20-23), que el autor dequantizo a bf16 de forma bit-exacta replicando el conversor de llama.cpp antes de fusionar el adaptador.

El entrenamiento se hizo en dos etapas sobre Tinker. La primera fue un SFT con la receta publica del autor: LoRA de rango 32 sobre todas las capas lineales (incluidos los 128 expertos y el lm_head), 3 epocas, batch 16, Adam con beta2 0,95, learning rate 9e-5 con decaimiento lineal hasta 3e-5 y thinking effort 0. La perdida por epoca fue 1,97, 1,66 y 1,44. La segunda etapa sustituyo la fase ReST del autor por una destilacion: para cada uno de los 619 sparks se muestrearon 8 borradores a temperatura 0,76 con el writer original publicado, se conservaron los 567 que pasaron el verificador anti-slop `voice_gate_v5` y una comprobacion de fidelidad al spark, y se reentreno 2 epocas a lr 3e-5 mezclando esos borradores con 567 tuits reales (perdida 1,07 y 0,86). El dataset de partida, poseljacob/tweet-human-vs-ai-v5, contiene 619 tuits humanos reales de 64 cuentas (533 publicaciones originales y 86 citas), con 71 tuits de 10 autores reservados para evaluacion. El coste de entrenamiento declarado es de aproximadamente 1-2 dolares.

La exportacion produjo un adaptador PEFT de 1,4 GB en F32 que cubre atencion q/k/v/o, gate_attn, wr_du, los expertos w1/w2/w3 con factores A o B compartidos y el lm_head. La fusion se hizo capa a capa en streaming, con solo unos GB de RAM, aplicando B·A con escala alfa/r = 1, y ubicando w1 (gate) en filas pares y w3 (up) en impares del banco w13 apilado. La conversion a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp b12910 y la cuantizacion Q8_0 con el `llama-quantize` de Ollama. La plantilla de chat embebida fija thinking effort 0,0 (frente a 0,9 original) para coincidir con el entrenamiento, y se verifico que el prompt renderizado por Ollama coincide token a token con el renderizador de Tinker (168 tokens en el prompt de referencia), con salida greedy identica.

## Capacidades

- Generacion de texto conversacional breve orientada a redes sociales, con registro humano y sin patrones de "AI slop".
- Redaccion de tuits originales a partir de notas escuetas en formato `Spark: <notas>`.
- Redaccion de quote tweets a partir de la forma `Quote-tweeting:\n"<texto>"\n\nSpark: <notas>`.
- Control de tono mediante palabras clave en el spark ("excited", "annoyed", "hot take", "dark joke").
- Fidelidad a datos: el modelo esta entrenado para no inventar cifras, handles ni enlaces que no aparezcan en el spark.
- Capacidad multimodal de vision por la presencia del proyector `mmproj-Inkling-2-Mini-BF16.gguf`, aunque la model card no detalla casos de uso de vision para este fine-tune.
- Modo thinking desactivable: la plantilla embebida usa effort 0 por defecto, por lo que responde directamente sin razonamiento oculto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el fine-tune esta especializado en una tarea unica.
- Capacidades multilingues: no disponible.

## Casos de uso

- Redaccion de borradores de tuit para creadores tecnicos: se introducen 8-20 palabras de notas con los hechos y el modelo devuelve un borrador con voz personal; el flujo recomendado es generar 3-5 variantes y elegir una.
- Gestion de cuentas de marca en redes: con el tono ajustado por palabras clave en el spark, se pueden producir variantes "entusiasta" o "critica" de un mismo mensaje para test A/B de engagement.
- Quote tweets de actualidad: la forma de prompt especifica permite citar un tuit existente y anadir un comentario breve, util para equipos de social media que reaccionan a noticias del sector.
- Prototipado de contenido sin salida a servicios cloud: al ejecutarse en local con Ollama o llama.cpp, encaja en entornos con requisitos de confidencialidad donde no se pueden enviar borradores a APIs externas.
- Generacion de variantes para experimentacion editorial: la temperatura 0,76 y el muestreo multiple permiten obtener diversidad de redacciones sobre el mismo hecho sin cambiar de modelo.
- Integracion en pipelines internos via API compatible con Ollama: el endpoint `/api/chat` permite automatizar la generacion de borradores desde un CMS o una hoja de calculo con notas estructuradas.
- Evaluacion de detectores de texto IA: al estar entrenado contra un verificador anti-slop, sirve como muestra negativa dificil para probar clasificadores humano/IA.

## Benchmarks y rendimiento

La model card incluye una evaluacion sobre 71 sparks reservados de 10 autores no vistos, con temperatura 0,7 y una muestra por spark, midiendo el porcentaje que pasa el verificador `voice_gate_v5` del autor. La tabla original queda truncada en la informacion disponible ("Mea..."), por lo que no se puede reproducir el valor numerico.

| Metrica | Resultado |
|---|---|
| Tasa de paso de `voice_gate_v5` (71 sparks reservados) | no disponible (dato truncado en la fuente) |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Throughput en Apple Silicon de 48 GB | ~27 tokens/s con Ollama 0.40.19 |
| Latencia por tuit | ~3 segundos |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 31 GB cargado a contexto de 32k con el Q8_0 de 27,8 GB.
- GPU recomendadas: GPU con 32 GB o mas de VRAM; Apple Silicon con 48 GB o mas de memoria unificada.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o menos con Q8_0 a contexto completo; se requeriria una cuantizacion menor no publicada en este repositorio.
- Opciones de despliegue: Ollama >= 0.40.18 (recomendado, con `system` y `params` automaticos), llama.cpp b12910 o superior con `--jinja`, LM Studio y cualquier runtime que aplique la plantilla de chat embebida.
- Throughput medido: ~27 tokens/s en un Mac M-series de 48 GB con Ollama 0.40.19.
- Nota: para llama.cpp y LM Studio hay que pasar manualmente el system prompt del archivo `system`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Tweet Writer (este) | 26,07B totales / ~5B activos | 32k | Fine-tune LoRA para redaccion de tuits con voz humana | Apache 2.0 | GGUF descargable, Ollama/llama.cpp |
| poseljacob/Inkling-2-Mini-tweet-v5 | no disponible | no disponible | Writer original del que deriva este | no disponible | Solo como sampler en Tinker, no descargable |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~5B activos | no disponible | Modelo generalista MoE | no disponible | Pesos en NVFP4/MXFP8 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El fine-tune esta especializado en una unica tarea: no es un modelo generalista y su uso fuera de la redaccion de tuits producira resultados pobres.
- Riesgo de alucinacion en cifras, handles y enlaces si no se incluyen explicitamente en el spark; el autor recomienda verificar siempre antes de publicar.
- El modelo esta entrenado para no inventar datos, pero esa garantia es estadistica, no determinista.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset de entrenamiento son 619 tuits de 64 cuentas, una muestra pequena y no representativa.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento se hizo sobre tuits en ingles presumiblemente, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini tiene licencia no disponible en esta ficha, lo que puede condicionar la redistribucion.
- El modelo base usa formatos de baja precision (NVFP4, MXFP8) que obligan a dequantizar; la fusion se valido con pruebas sinteticas y revision por un segundo modelo, pero no hay garantia formal de equivalencia con el writer original.
- Requiere hardware con 32 GB de VRAM o 48 GB de memoria unificada para Q8_0 a 32k, lo que excluye la mayoria de equipos de consumo.
- La evaluacion publicada es cualitativa y sobre 71 muestras; no hay benchmarks estandar que permitan comparar con alternativas.
- El repositorio tiene 0 descargas y 5 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rnikhilcom/Inkling-2-Mini-tweet-writer-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writer original: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Plataforma de entrenamiento Tinker: https://thinkingmachines.ai/tinker/
