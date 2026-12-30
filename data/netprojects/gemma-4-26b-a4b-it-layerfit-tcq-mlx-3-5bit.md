# netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit

## Resumen

Gemma 4 26B-A4B-it-LayerFit-TCQ-MLX-3.5bit es una cuantizacion de 3,5 bits del modelo multimodal gemma-4-26B-A4B-it de Google DeepMind, realizada por NetProjects (Paris Michalas) para ejecutarse en Macs con Apple Silicon mediante MLX. El modelo original es un mixture-of-experts de 26B parametros con 3,8B activos por token, capaz de procesar texto e imagenes, generar texto y soportar tool calling, codigo y razonamiento.

La relevancia de esta build radica en que comprime el modelo base hasta un paquete de 12,6 GB (11,4 GB correspondientes al modelo de texto, 10,63 GiB), manteniendo una fidelidad alta respecto al original (KL 0,0623, 94,0% de fidelidad y 91,4% de coincidencia en el siguiente token) y un rendimiento de 194/200 en GSM8K. Utiliza cuantizacion TCQ (trellis-coded quantization) y el esquema LayerFit, que agrupa los pesos por capas a lo largo de un trellis y ajusta las escalas contra las respuestas del modelo original.

La build incluye un decoder custom (`gemma_moe_trellis.py`) y requiere MLX-VLM (>=0.8.6) u oMLX con `trust_remote_code` activado. No es compatible con llama.cpp, Ollama ni LM Studio. Su proposito es habilitar la ejecucion local de un modelo multimodal de tipo MoE en equipos Apple Silicon con al menos 24 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower (bfloat16); decoder custom `gemma_moe_trellis.py` |
| Parametros totales | 26B (modelo base Gemma 4 26B-A4B) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | No disponible (la model card no especifica la ventana del base; las pruebas de memoria se hicieron con prompts de hasta 4.096 tokens) |
| Tipos de cuantizacion | 3,5 bits (expertos a 3,375 bits; atencion y MLP denso a 4 bits; embeddings/output head a 5 bits; media 3,62 bits en el modelo de texto); TCQ + LayerFit; vision tower en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`, custom_code) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B-A4B-it es un transformer mixture-of-experts de Google DeepMind con 26B parametros y 3,8B activos por token, disenado para generacion de texto, codigo, razonamiento y comprension de imagenes. La build de NetProjects congela la estructura pero transforma el formato de pesos: cada capa de lenguaje se codifica conjuntamente a lo largo de un trellis mediante TCQ, y a continuacion se ajustan las escalas contra las respuestas del modelo original. Cada experto se ajusta sobre los tokens que el modelo base envia a ese experto.

Los textos de muestra empleados para el ajuste estan en el formato de chat de Gemma. El decoder descomprime los pesos en la GPU dentro de la propia operacion de multiplicacion. Los embeddings (que tambien actuan como output head) se almacenan a 5 bits y el vision tower permanece en bfloat16. La build se genero a partir de la revision `4d7ae498` de los pesos de Google. El formato STQ y la herramienta de redondeo provienen de Sushi (licencia MIT). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO), y la model card remite a la ficha original de Google para esos datos.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`).
- Codigo y razonamiento (validado con prompts de codigo en MLX-VLM).
- Tool calling / function calling (verificado en MLX-VLM y oMLX).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Pensamiento extendido (thinking mode): la model card remite a la ficha original de Gemma 4 para los detalles de thinking mode y ajustes de muestreo; las pruebas de GSM8K se hicieron sin thinking.
- Ejecucion local en Apple Silicon con MLX-VLM y oMLX; servidor compatible con OpenAI en MLX-VLM.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera codigo (validado con prompts de codigo en MLX-VLM) y soporta tool calling, por lo que puede integrarse en un flujo de desarrollo local con un servidor compatible OpenAI en `localhost:8000` sin enviar codigo a la nube.
- Procesamiento de imagenes con texto: el pipeline `image-text-to-text` permite describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre el contenido visual, con el vision tower en bfloat16 para mantener calidad.
- Agente conversacional con memoria larga: la capacidad de tool calling y el soporte de chat format de Gemma lo hacen apto para agentes multi-paso; con prompts de hasta 4.096 tokens la memoria pico se mantiene en 14,6 GB, permitiendo conversaciones con historia extensa en un Mac de 24 GB.
- Razonamiento matematico asistido: GSM8K de 194/200 con decodificacion greedy y sin thinking indica que puede resolver problemas aritmeticos de varios pasos en local, adecuado para tutoria o validacion de calculo en entornos sin conexion.
- Prototipado offline de aplicaciones VLM: desarrolladores que necesitan probar prompts de vision-lenguaje en un MacBook sin GPU dedicada pueden ejecutar el modelo en MLX-VLM con `trust_remote_code=True` y un servidor OpenAI-compatible.
- Investigacion sobre cuantizacion: la build expone el recetario en `layerfit-recipe.json`, lo que la hace util como referencia reproducible para estudiar el impacto de TCQ y LayerFit en fidelidad (KL 0,0623, 91,4% de coincidencia en el siguiente token) frente a alternativas de 4, 3 y 2,5 bits.

## Benchmarks y rendimiento

Datos publicados en la model card para esta build (GSM8K con decodificacion greedy, sin thinking; KL y coincidencia en el siguiente token medidos con QuantMark sobre 210 filas publicas contra el BF16 de Google):

| Metrica | Esta build (3,5-bit TCQ) | 4-bit TCQ | 3-bit TCQ | 2,5-bit TCQ |
|---|---|---|---|---|
| Descarga del repo | 12,6 GB | 14,4 GB | 11,1 GB | 9,9 GB |
| Modelo de texto | 10,63 GiB | 12,34 GiB | 9,26 GiB | 8,15 GiB |
| Bits en expertos | 3,375 | 4 | 2,875 | 2,5 |
| Bits medios | 3,62 | 4,20 | 3,15 | 2,77 |
| KL | 0,0623 | 0,0432 | 0,0929 | 0,1352 |
| Fidelidad (QuantMark) | 94,0% | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Mismo siguiente token | 91,4% | 92,8% | 89,6% | 87,6% |
| GSM8K (200 preguntas) | 194/200 | 192/200 | 191/200 | 191/200 |
| Memoria pico (prompt de 4.096 tokens) | 14,6 GB | 16,4 GB | 13,1 GB | 11,9 GB |

Velocidad medida en MacBook Pro M5 Max (128 GB): 100-109 tokens/s de generacion y 1.007-3.388 tokens/s de lectura de prompt. Memoria pico: 12,9 GB con prompt de 64 tokens y 14,6 GB con prompt de 4.096 tokens.

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la informacion disponible; la ficha remite a la card original de Gemma 4.

## Requisitos de hardware

- VRAM/memoria unificada: minimo 24 GB en Mac con Apple Silicon segun la model card; memoria pico observada de 12,9 GB (prompt de 64 tokens) y 14,6 GB (prompt de 4.096 tokens).
- GPU recomendadas: exclusivamente Apple Silicon (M-series); no soportado en GPU NVIDIA/AMD mediante esta build.
- Cabe en equipos consumer: si, en Macs con al menos 24 GB de memoria unificada.
- Opciones de despliegue: MLX-VLM (>=0.8.6) con `pip install -U "mlx-vlm>=0.8.6"` y `trust_remote_code=True`; servidor OpenAI-compatible con `python -m mlx_vlm server`; oMLX (activando Trust Remote Code). No funciona en LM Studio, Ollama ni llama.cpp (para LM Studio existe la 4-bit LayerFit).
- Latencia y throughput: 100-109 tokens/s de generacion y 1.007-3.388 tokens/s de prompt en MacBook Pro M5 Max (128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano descarga | Contexto | GSM8K (200) | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Gemma 4 26B-A4B LayerFit TCQ 3,5-bit (esta build) | 26B (3,8B activos) | 3,62 bits medios, TCQ | 12,6 GB | no disponible | 194/200 | Apache 2.0 | Apple Silicon (MLX-VLM, oMLX) |
| Gemma 4 26B-A4B LayerFit TCQ 4-bit | 26B (3,8B activos) | 4,20 bits medios, TCQ | 14,4 GB | no disponible | 192/200 | Apache 2.0 | Apple Silicon (MLX-VLM, oMLX) |
| Gemma 4 26B-A4B LayerFit MLX 4-bit | 26B (3,8B activos) | 4 bits | no disponible | no disponible | no disponible | Apache 2.0 | Apple Silicon (incluye LM Studio) |
| google/gemma-4-26B-A4B-it (base BF16) | 26B (3,8B activos) | BF16 | no disponible | no disponible | no disponible | Apache 2.0 | Multiplataforma |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros vendedores de tamano equivalente.

## Limitaciones y advertencias

- Restriccion de plataforma: solo ejecuta en Apple Silicon con MLX-VLM u oMLX; no es compatible con llama.cpp, Ollama ni LM Studio.
- Requiere `--trust-remote-code` / `trust_remote_code=True` porque el decoder `gemma_moe_trellis.py` es codigo personalizado; esto implica ejecutar codigo de terceros.
- La cuantizacion introduce una perdida de fidelidad medible: KL 0,0623 y 91,4% de coincidencia en el siguiente token frente al BF16; en tareas sensibles a precision puede degradar respecto al modelo original.
- La model card no documenta sesgos, idiomas soportados ni datos de entrenamiento del base; deben consultarse en la ficha original de Google.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- El contexto maximo del modelo base no se especifica en la card; las mediciones de memoria solo cubren hasta 4.096 tokens.
- La licencia Apache 2.0 se aplica a esta build segun la model card, pero la ficha original de Google enlaza la licencia de Gemma 4; conviene revisar ambas antes de uso comercial.
- La build fue creada el 30 de diciembre de 2026 y sus resultados de QuantMark no estan todavia en la tabla publica; el autor indica que la modelo card se basa en pruebas propias.
- LayerFit es marca registrada de NetProjects; Sushi (STQ) tiene licencia MIT y se detalla en `THIRD_PARTY_NOTICE.md`.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Modelo base Google/Gemma 4 26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Receta y creditos de LayerFit: https://github.com/internet-projects/layerfit#credits
- Build 4-bit LayerFit (MLX, compatible con LM Studio): https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Coleccion de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
- QuantMark: https://kindlingai.github.io/quantmark/
- oMLX: https://github.com/jundot/omlx
- Sushi (formato STQ): https://github.com/beamivalice/sushi
- NetProjects: https://netprojects.com
