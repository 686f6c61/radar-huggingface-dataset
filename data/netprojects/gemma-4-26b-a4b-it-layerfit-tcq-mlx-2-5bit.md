# netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit

## Resumen

`netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit` es una cuantización a 2,5 bits del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y 3.800 millones activos por token, capaz de procesar texto e imágenes mediante un pipeline `image-text-to-text`. Esta build aplica cuantización trellis-coded (TCQ) junto con la metodología LayerFit del autor, reduciendo el repositorio a 9,9 GB con un modelo de texto de 8,7 GB (8,15 GiB).

La relevancia de esta build radica en que permite ejecutar un MoE de 26B en Macs con Apple Silicon de 24 GB o más, algo imposible con los pesos originales en bfloat16. Los expertos se cuantizan a 2,5 bits por peso, mientras que la atención y el MLP denso pequeño se mantienen a 4 bits, con una media global de 2,77 bits para el modelo de texto. Incluye decodificador propio (`gemma_moe_trellis.py`) que requiere `--trust-remote-code` en MLX-VLM u oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de visión; decodificador MLX personalizado (`gemma_moe_trellis.py`) |
| Parametros totales | 26 B (modelo base) |
| Parametros activos | 3,8 B por token (MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base la documenta en su model card) |
| Tipos de cuantizacion | 2,5 bits TCQ en expertos, 4 bits en atención/MLP denso/embeddings, bfloat16 en torre de visión; media 2,77 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx`); requiere `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26B con 3,8B parámetros activos por token, entrenado por Google DeepMind para generación de texto, código, razonamiento y comprensión de imágenes. Esta cuantización se generó a partir de la revisión `4d7ae498` de los pesos originales mediante LayerFit TCQ: el método codifica los pesos de cada capa del lenguaje conjuntamente a lo largo de un trellis (trellis-coded quantization, TCQ) y posteriormente ajusta las escalas de cuantización contra las respuestas del modelo original. Cada experto se ajusta con los tokens que el propio modelo enruta hacia él, usando textos de muestra en formato de chat de Gemma.

La build conserva los embeddings (que también sirven como cabeza de salida) a 4 bits, la torre de visión en bfloat16 y descomprime los pesos en GPU dentro de la operación de multiplicación. El formato STQ y la herramienta de redondeo provienen del proyecto Sushi (MIT). La receta detallada se encuentra en `layerfit-recipe.json`. No se dispone de información sobre el entrenamiento original del modelo base (datos, número de tokens, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto en modalidad conversacional (`conversational`).
- Comprensión imagen-texto (pipeline `image-text-to-text`): acepta entrada de imagen y produce texto.
- Razonamiento y generación de código: la build reporta comprobaciones de prompts de código en MLX-VLM.
- Soporte de tool calling / function calling (etiqueta `tool-calling`, verificado en la model card).
- Capacidad de agentes multi-paso (implícita en la etiqueta `tool-calling` y reportada como verificada en MLX-VLM y oMLX).
- Modo thinking del modelo base, gestionado según la model card original de `google/gemma-4-26B-A4B-it`.
- Capacidades multilingües no detalladas en la información disponible.

## Casos de uso

- Asistente local en Mac: desplegado con MLX-VLM u oMLX en un MacBook con 24 GB o más, el modelo atiende conversaciones multi-turno con picos de memoria de 11,9 GB para prompts de 4.096 tokens (medido en M5 Max).
- Análisis de documentos con imagen: la torre de visión en bfloat16 permite procesar capturas, diagramas o documentos escaneados sin salir del Mac, con la ventaja de que todo el cómputo permanece local.
- Generación de código asistida en el portátil: el modelo base está orientado a coding y, aunque la build es 2,5 bits, la model card reporta que el código se comprobó en MLX-VLM.
- Agentes con tool calling: gracias al soporte de función/tool calling verificado, se puede integrar en flujos de agente donde el modelo invoque herramientas locales (shell, navegador, ficheros) a través de un servidor compatible con OpenAI (`mlx_vlm server`).
- Servidor chat local compatible con OpenAI: lanzando `python -m mlx_vlm server ... --port 8000` se expone una API en `http://localhost:8000/v1` para integrar en aplicaciones locales sin depender de APIs externas.
- Prototipado de pipelines RAG con contexto medio: los 4.096 tokens de prompt medidos a 1.321–3.894 tokens/s permiten iterar rápidamente en prototipos de recuperación-aumentada antes de pasar a un servidor de producción.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (GSM8K con decodificación greedy y sin thinking; "same next token" y KL sobre las 210 filas públicas de QuantMark frente a la versión BF16 de Google):

| Metricas | 4-bit TCQ | 3.5-bit TCQ | 3-bit TCQ | 2.5-bit TCQ (esta build) |
|---|---|---|---|---|
| Descarga | 14,4 GB | 12,6 GB | 11,1 GB | 9,9 GB |
| Modelo texto | 12,34 GiB | 10,63 GiB | 9,26 GiB | 8,15 GiB |
| Bits en expertos | 4 | 3,375 | 2,875 | 2,5 |
| Bits promedio | 4,20 | 3,62 | 3,15 | 2,77 |
| KL | 0,0432 | 0,0623 | 0,0929 | 0,1352 |
| Mismo siguiente token | 92,8 % | 91,4 % | 89,6 % | 87,6 % |
| GSM8K (200 preguntas) | 192/200 | 194/200 | 191/200 | 191/200 |
| Memoria pico (prompt 4.096 tokens) | 16,4 GB | 14,6 GB | 13,1 GB | 11,9 GB |

Rendimiento en MacBook Pro M5 Max (128 GB): 128–139 tokens/s de generación y 1.321–3.894 tokens/s de lectura de prompt. Memoria pico: 10,3 GB con prompt de 64 tokens y 11,9 GB con prompt de 4.096 tokens. La build 2,5 bits obtiene KL 0,1352 (fidelidad 87,4 %) medido el 30 de diciembre de 2026 y no está todavía incorporado a la tabla pública de QuantMark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,3 GB en prompt de 64 tokens y 11,9 GB en prompt de 4.096 tokens (medido en M5 Max de 128 GB). El autor recomienda un Mac con 24 GB o más.
- GPU recomendadas: exclusivamente Apple Silicon (Macs con chip M). No se ha publicado compatibilidad con NVIDIA/AMD en esta librería.
- Compatibilidad con GPU de consumo: sí, en Apple Silicon; no se soporta en LM Studio, Ollama ni llama.cpp (para LM Studio, el autor remite a su build LayerFit MLX-2.5bit).
- Opciones de despliegue: MLX-VLM (>= 0.8.6) con `--trust-remote-code`; oMLX (activando Trust Remote Code en la configuración del modelo); servidor OpenAI-compatible `python -m mlx_vlm server`.
- Latencia y throughput: 128–139 tok/s de generación y 1.321–3.894 tok/s de prompt en M5 Max (128 GB).

## Comparativa con modelos similares

Se compara con las otras builds del mismo autor del modelo base (misma arquitectura, distinto nivel de cuantización):

| Build | Descarga | Modelo texto | Bits expertos | Media | KL | GSM8K (200) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit TCQ 4-bit | 14,4 GB | 12,34 GiB | 4 | 4,20 | 0,0432 | 192/200 | 16,4 GB |
| LayerFit TCQ 3.5-bit | 12,6 GB | 10,63 GiB | 3,375 | 3,62 | 0,0623 | 194/200 | 14,6 GB |
| LayerFit TCQ 3-bit | 11,1 GB | 9,26 GiB | 2,875 | 3,15 | 0,0929 | 191/200 | 13,1 GB |
| LayerFit TCQ 2.5-bit (esta) | 9,9 GB | 8,15 GiB | 2,5 | 2,77 | 0,1352 | 191/200 | 11,9 GB |
| LayerFit (no TCQ) MLX-2.5bit | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Otras alternativas comparables (p. ej. cuantizaciones GGUF de Gemma 4 26B-A4B para llama.cpp/Ollama o builds 4-bit para LM Studio): no se dispone de datos concretos de parámetros, contexto, rendimiento ni licencia en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce degradación medible frente al BF16 (KL 0,1352; 87,6 % de coincidencia en el siguiente token), aunque GSM8K se mantiene en 191/200.
- Solo se ejecuta en Apple Silicon con MLX-VLM u oMLX; no funciona en LM Studio, Ollama ni llama.cpp.
- Requiere `--trust-remote-code` (o activar Trust Remote Code en oMLX) porque el decodificador `gemma_moe_trellis.py` es código personalizado incluido en el repositorio; esto implica ejecutar código no auditado por el pipeline estándar.
- Es un modelo multimodal: la torre de visión se mantiene en bfloat16, por lo que los picos de memoria con entrada de imagen pueden ser mayores que los de solo texto.
- Memoria mínima práctica: 24 GB de memoria unificada recomendada por el autor; el medido (11,9 GB pico para 4.096 tokens) no incluye el consumo adicional del SO y de la torre de visión en bfloat16.
- Licencia Apache 2.0 heredada del modelo base; se debe respetar el archivo `NOTICE` y `THIRD_PARTY_NOTICE.md` (licencia MIT de Sushi). "LayerFit" es marca registrada de NetProjects; el autor declara no estar afiliado a Google ni a Sushi.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; se remite a la model card original de Gemma 4 para estos detalles.
- Idiomas soportados y longitud de contexto: no disponibles en esta documentación; consulte la model card de `google/gemma-4-26B-A4B-it`.
- Esta build concreta tiene 0 descargas y 0 likes en el momento del análisis; el autor indica que la medición KL no está aún en la tabla pública de QuantMark.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Metodología LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Créditos y receta LayerFit: https://github.com/internet-projects/layerfit#credits
- QuantMark: https://kindlingai.github.io/quantmark/
- oMLX: https://github.com/jundot/omlx
- Formato STQ y herramienta de redondeo (Sushi, MIT): https://github.com/beamivalice/sushi
- Build 4-bit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-4bit
- Build 3.5-bit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3.5bit
- Build 3-bit TCQ: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-TCQ-MLX-3bit
- Build 2.5-bit LayerFit (sin TCQ, para LM Studio): https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Colección de builds LayerFit: https://huggingface.co/collections/netprojects/layerfit-builds-6b0ad24ace6f450872d036e5
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- NetProjects: https://netprojects.com
