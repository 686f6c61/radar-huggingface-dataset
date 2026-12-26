# roman220220/granite-4.2-3b-gptq-mlx-jang

## Resumen

Granite 4.2 3B GPTQ MLX JANG es una conversión cuantizada del modelo IBM Granite 4.2 3B, publicada por el usuario roman220220 en diciembre de 2026. Se trata de un modelo de generación de texto de 3B parámetros con contexto de 128K tokens, soporte opcional de "thinking" y de llamadas a herramientas, y cobertura de 12 idiomas (árabe, checo, alemán, español, francés, inglés, italiano, japonés, coreano, neerlandés, portugués y chino).

El problema que resuelve es el despliegue local en Apple Silicon: los pesos originales en BF16 ocupan 7,3 GB, mientras que esta versión cuantizada con GPTQ a 8 bits en atención y 6 bits en el MLP (group size 64) se reduce a un repositorio de 3,3 GB, con una degradación de perplejidad del 0,1–0,3 % respecto al BF16 y un KL entre 0,0043 y 0,0092.

Es relevante ahora porque permite ejecutar un modelo con ventana de 128K y capacidad de tool use en equipos con memoria unificada modesta, usando mlx-lm (verificado con 0.32.2), sin necesidad de infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia IBM Granite 4.2; detalles finos de la arquitectura base no disponibles) |
| Parametros totales | 3B (según denominación del modelo base; recuento exacto no disponible en esta ficha) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GPTQ 8 bits en atención, 6 bits en MLP, group size 64; embedding 8 bits y matriz de salida 8 bits con redondeo simple; escalas y sesgos en BF16. Existe también una variante más pequeña (6/5 bits, 2,6 GB) y una versión GGUF |
| Idiomas soportados | 12: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 (la misma que el modelo base) |
| Formato de pesos | Safetensors para MLX (librería mlx); el modelo base está en BF16 y existe conversión a GGUF aparte |

## Arquitectura y entrenamiento

La información disponible describe únicamente la cuantización, no la arquitectura del modelo base. Se sabe que Granite 4.2 3B es un modelo de texto de IBM con soporte opcional de "thinking" (modo de razonamiento) y de llamadas a herramientas, y una ventana de 128K tokens. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni de si hubo RLHF o DPO en esta ficha.

La innovación técnica de esta publicación es el proceso de cuantización: GPTQ a 8 bits en las capas de atención y 6 bits en el MLP con group size 64, con escalas y sesgos redondeados a BF16 antes de elegir los códigos, de modo que GPTQ corrige también ese redondeo. El calibrado usa 384 muestras de 512 tokens: un cuarto de wikitext-2, un cuarto de código Python y la mitad de prompts y respuestas escritos por humanos del dataset Aya, en inglés, ruso, chino, japonés y cinco lenguas europeas, con el formato de chat del modelo. El pipeline utilizado es quant-ternary (repositorio del autor). El autor también comprobó la implementación de mlx-lm frente al código de Transformers sobre los pesos BF16 a 4096 tokens en fp32, obteniendo un KL medio de 6e-5.

## Capacidades

- Generación de texto conversacional en 12 idiomas, con turnos multiturno.
- Razonamiento opcional mediante etiquetas think, desactivable con `"chat_template_kwargs": {"enable_thinking": false}`.
- Llamadas a herramientas (tool calling / function calling), verificadas con mlx-lm 0.32.2.
- Resolución de tareas de código (diagnóstico de errores, generación), SQL, JSON y aritmética.
- Resumen de documentos y extracción de hechos.
- Ventana de contexto larga de 128K tokens para conversaciones o documentos extensos.
- Capacidad multilingüe, aunque el autor advierte que el modelo es más débil en algunos idiomas y recomienda usar los parámetros de muestreo de llama.cpp (`--top-k 40 --min-p 0.05`) para evitar palabras y símbolos extraños.

## Casos de uso

- Atención al cliente en macOS: servir el modelo con `mlx_lm.server` (API compatible con OpenAI) y gestionar conversaciones multi-turno con las 12 lenguas soportadas y ventana de 128K tokens, sin salir del equipo.
- Asistente de código local: el modelo resuelve diagnóstico de errores en una línea de código y tareas SQL/JSON cuando se le da un contexto acotado; con el modo thinking desactivado se obtiene latencia menor para completado.
- Agentes locales con tool calling: integrar el modelo en flujos de agentes en Apple Silicon que invoquen herramientas externas, aprovechando la API compatible con OpenAI que expone mlx-lm.
- Procesamiento de documentos largos: resúmenes y extracción de hechos sobre textos de hasta 128K tokens, útil en entornos con requisitos de privacidad donde no se quieren enviar datos a la nube.
- Resolución de problemas en idiomas minoritarios dentro del conjunto soportado (checo, neerlandés, coreano, árabe): traducción o redacción asistida con el parámetro de muestreo recomendado para estabilizar las salidas.
- Prototipado de aplicaciones de chat en equipos de desarrollo con poca memoria: el tamaño de 3,3 GB permite cargar el modelo en Macs con 8–16 GB de memoria unificada, evitando GPU dedicadas.
- Traducción asistida entre inglés y las lenguas europeas o asiáticas soportadas, para pipelines de localización de bajo coste.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de fidelidad frente al modelo BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K no se reportan):

| Texto | PPL BF16 | PPL esta versión | KL | Mismo token top |
|---|---|---|---|---|
| wikitext | 13.442 | 13.467 (+0,2 %) | 0.0092 | 95,8 % |
| code | 3.919 | 3.924 (+0,1 %) | 0.0043 | 98,0 % |
| seis lenguas | 10.331 | 10.367 (+0,3 %) | 0.0057 | 96,5 % |

El autor también indicó que la versión respondió los mismos 18 prompts que el BF16 (código, aritmética, SQL, JSON, resumen, cinco hechos, diagnóstico de un log y llamadas a herramientas) con el modo thinking activado, una ejecución por prompt, sin publicar las respuestas. La velocidad en Mac no está medida según la propia model card. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,3 GB en formato MLX, por lo que debería caber en memoria unificada de 8 GB en Apple Silicon (no verificado por el autor; no se infiere un tamaño de pesos exacto distinto del tamaño del repo).
- GPUs recomendadas: el modelo está pensado para Apple Silicon (MLX); no se reporta soporte de CUDA en esta versión. Para el modelo base BF16 de 7,3 GB se necesita hardware con al menos 16 GB de memoria.
- Consumer GPU: en Apple Silicon con 8–16 GB de memoria unificada; el autor no publica mediciones concretas.
- Despliegue: `mlx_lm.server --model roman220220/granite-4.2-3b-gptq-mlx-jang --temp 1.0 --top-p 0.95 --top-k 40 --min-p 0.05`, verificado con mlx-lm 0.32.2. Existe versión GGUF para llama.cpp (granite-4.2-3b-GGUF-jang-imatrix) y una versión más pequeña de 2,6 GB (granite-4.2-3b-gptq-mlx-jang-small).
- Latencia y throughput: no medidos según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Quantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.2 3B BF16 (IBM) | 3B | 128K | BF16 (7,3 GB) | Apache 2.0 | Hugging Face |
| Esta versión (GPTQ MLX JANG) | 3B | 128K | 8/6 bits, 3,3 GB | Apache 2.0 | Hugging Face |
| granite-4.2-3b-gptq-mlx-jang-small | 3B | 128K | 6/5 bits, 2,6 GB | Apache 2.0 | Hugging Face |
| granite-4.2-3b-GGUF-jang-imatrix | 3B | 128K | GGUF, no disponible detalle | Apache 2.0 | Hugging Face |

La versión cuantizada añade a la BF16 un requisito de memoria aproximadamente la mitad (3,3 GB frente a 7,3 GB) con pérdida de perplejidad del 0,1–0,3 %. La variante small (2,6 GB) sacrifica fidelidad por tamaño; el autor no publica sus métricas. No se dispone de comparación con otros modelos de 3B de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: el autor advierte que con el modo thinking activado las respuestas pueden ser muy largas (entre 769 y 7.853 tokens en una prueba de 8 ejecuciones, tocando el límite de 8.000 tokens dos veces con la versión 8/6 bits). Hay que fijar un límite de tokens.
- Idiomas: el modelo es más débil en algunos idiomas; sin los parámetros `--top-k` y `--min-p` pueden aparecer palabras y símbolos extraños.
- Licencia: Apache 2.0, igual que el modelo base; sin restricciones comerciales documentadas, pero el uso debe cumplir las condiciones del modelo base y la legislación aplicable.
- Disclaimer del autor: la cuantización se ofrece "tal cual", sin garantía; IPSupport LLC no entrenó el modelo y no se responsabiliza de su comportamiento.
- Producción: no hay mediciones de velocidad o latencia en Mac; la fidelidad se ha comprobado con métricas de perplejidad y KL, no con benchmarks de tareas.
- Calidad de la ficha: es una conversión de terceros con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria aún.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roman220220/granite-4.2-3b-gptq-mlx-jang
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante small: https://huggingface.co/roman220220/granite-4.2-3b-gptq-mlx-jang-small
- Versión GGUF: https://huggingface.co/roman220220/granite-4.2-3b-GGUF-jang-imatrix
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
