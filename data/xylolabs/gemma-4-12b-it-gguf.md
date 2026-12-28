# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

`Xylolabs/gemma-4-12B-it-GGUF` es una colección de cuantizaciones GGUF del modelo `google/gemma-4-12B-it` de Google DeepMind, publicada por Xylolabs para su ejecución en llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer denso de 11.907.350.576 parámetros (~12B) con capacidades multimodales nativas (texto, imagen, audio y vídeo), ventana de contexto de hasta 256K tokens y soporte para más de 140 idiomas. La cuantización permite desplegarlo en GPU de consumo y estaciones locales sin depender de infraestructura en la nube.

El repo ocupa 106,7 GB e incluye 18 variantes de cuantización desde Q8_0 (12,655 GB) hasta IQ1_S (2,984 GB), más proyectores `mmproj` separados que habilitan la entrada de imagen y audio. La licencia es Apache 2.0, lo que facilita el uso comercial. Con 72.891 descargas desde su publicación el 14 de noviembre de 2026, es una de las opciones prácticas para probar Gemma 4 12B en entornos locales.

La relevancia de esta ficha radica en que documenta el compromiso entre tamaño en disco y fidelidad numérica medido en divergencia KL frente a BF16, con datos empíricos que permiten elegir la cuantización adecuada según la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Gemma 4) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M-imat, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Más de 140 idiomas según el modelo base; metadatos del repo: en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores `mmproj` separados |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es parte de la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts según el tamaño. La variante 12B es densa y multimodal de forma nativa: procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio sin encoders separados, lo que la model card describe como un enfoque «encoder-free» orientado a dispositivos de consumo. Todos los modelos de la familia incorporan modos de pensamiento configurables (etiquetas think) para razonamiento.

El repositorio de Xylolabs no documenta el proceso de entrenamiento ni los datos utilizados; remite al informe técnico de Gemma 4 (arXiv:2607.02770) y a la model card de Google. Las cuantizaciones se generaron con fines de ejecución local, usando `imatrix` en las variantes de baja precisión (marcadas con asterisco en la tabla de precisión). No se dispone de información sobre RLHF, DPO o composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento y codificación con modos de pensamiento configurables (etiquetas think).
- Comprensión multimodal: imagen, audio y vídeo como entrada, con salida de texto; los proyectores `mmproj` habilitan imagen y audio en llama.cpp.
- Soporte multilingüe para más de 140 idiomas según el modelo base, aunque los metadatos del repo declaran solo inglés y coreano.
- Conversación multi-turno con ventana de contexto de hasta 256K tokens en el modelo base.
- Compatible con `llama-server --jinja`, lo que facilita plantillas de chat y formato de herramientas.
- Ejecución en CUDA, Metal y CPU a través de llama.cpp.
- No se documenta en el repo soporte explícito de tool calling o function calling; depende de la capacidad del modelo base y de la plantilla aplicada.

## Casos de uso

- Asistente local de código en portátil o estación de trabajo: con Q4_K_M (7,119 GB) y 16K de contexto se puede usar en tarjetas de 8-12 GB de VRAM para autocompletado y explicación de código sin conexión.
- Atención al cliente multilingüe en ancho de banda limitado: la ventana de 256K del modelo base permite conversaciones largas, y las cuantizaciones ligeras (Q3/IQ3) reducen el coste de servicio en hardware modesto.
- Procesamiento de documentos con imagen y audio: el proyector `mmproj` permite extraer información de capturas, diagramas o grabaciones directamente en llama.cpp, sin pipelines externos de OCR o ASR.
- Generación de resúmenes y extracción de información en inglés y coreano, idiomas declarados en los metadatos, sobre corpus técnicos en entornos sin acceso a la nube.
- Prototipado de investigación de modelos multimodales: la tabla de divergencia KL por cuantización permite comparar el efecto de la compresión numérica en tareas de chat, WikiText-2 y textos de dominio.
- Despliegue en entornos con memoria muy limitada: Q2_K (4,643 GB) e IQ2_M (4,213 GB) permiten cargar el modelo en GPU de 6-8 GB o en CPU, asumiendo una degradación notable de la calidad.
- Integración en agentes de edición local mediante `llama-server --jinja`, si el modelo base soporta el formato de herramientas de la plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) del modelo base en la información disponible. El repositorio sí publica una tabla propia de divergencia KL frente a BF16, que mide la fidelidad de cada cuantización:

| Cuantizacion | Tamano | Chat KL | WikiText-2 KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 12.655 GB | 0.0026 | 0.0038 | 0.0033 |
| Q6_K | 9.786 GB | 0.0082 | 0.0105 | 0.0093 |
| Q5_K_M | 8.414 GB | 0.0134 | 0.0116 | 0.0111 |
| Q4_K_M | 7.119 GB | 0.0510 | 0.0409 | 0.0392 |
| Q4_K_S | 6.765 GB | 0.0693 | 0.0657 | 0.0606 |
| IQ4_NL | 6.716 GB | 0.0738 | 0.0671 | 0.0664 |
| IQ4_XS | 6.376 GB | 0.0851 | 0.0713 | 0.0656 |
| Q3_K_M-imat | 6.023 GB | 0.1797 | 0.1382 | 0.1160 |
| IQ3_M | 5.734 GB | 0.1853 | 0.1847 | 0.1719 |
| IQ3_S | 5.528 GB | 0.2284 | 0.2473 | 0.2155 |
| Q2_K | 4.643 GB | 0.3981 | 0.3656 | 0.3139 |
| IQ3_XXS | 4.640 GB | 0.3836 | 0.3435 | 0.2971 |
| IQ2_M | 4.213 GB | 0.5865 | 0.4932 | 0.4469 |
| IQ2_S | 4.080 GB | 0.7889 | 0.6977 | 0.6400 |
| IQ2_XS | 3.888 GB | 1.1804 | 1.2400 | 0.9801 |
| IQ2_XXS | 3.568 GB | 1.4052 | 1.6921 | 1.4356 |
| IQ1_M | 3.203 GB | 5.6552 | 5.7576 | 5.9622 |
| IQ1_S | 2.984 GB | 12.3476 | 12.3926 | 15.2094 |

El autor advierte que las variantes por debajo de 4,5 bpw van dirigidas a entornos con memoria limitada, que IQ1_M e IQ1_S no producen respuestas utilizables y que IQ2_XS e IQ2_XXS fallan muchas preguntas.

## Requisitos de hardware

- Q8_0 cabe en una GPU de 16 GB con un contexto de 32K, según el autor.
- Q4_K_M (7,119 GB) es la opción recomendada para GPU de 8-12 GB con contexto moderado (16K o menos); Q4_K_S (6,765 GB) e IQ4_XS (6,376 GB) son alternativas algo más ligeras.
- Q3_K_M-imat (6,023 GB) permite cargar en GPU de 8 GB con contexto reducido; Q2_K (4,643 GB) e IQ2_M (4,213 GB) entran en tarjetas de 6 GB.
- En CPU, las variantes Q3/IQ3 son las más realistas; IQ2_XS/IQ2_XXS ocupan menos memoria pero con degradación severa.
- El proyector `mmproj-gemma-4-12B-it-Q8_0.gguf` añade memoria adicional para imagen y audio; hay que sumarla al presupuesto de VRAM.
- Despliegue con llama.cpp (`llama-server` con `--jinja -ngl 99 -c 16384`) en CUDA, Metal o CPU; no se documenta soporte en vLLM, TGI ni Ollama en la información disponible.
- No se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Notas |
|---|---:|---|---|---|---|
| Xylolabs/gemma-4-12B-it-GGUF | ~11,9B | Hasta 256K (base) | Apache 2.0 | GGUF | Cuantizaciones locales con tabla KL documentada |
| google/gemma-4-12B | ~11,9B | Hasta 256K | Apache 2.0 | Safetensors | Modelo base de Google DeepMind, multimodal nativo |
| gemma-4-12B-it (otras cuantizaciones GGUF) | ~11,9B | Hasta 256K | Apache 2.0 | GGUF | Distribuciones de terceros; no se detallan en la info disponible |
| gemma-4-31B | ~31B | Hasta 256K | Apache 2.0 | No disponible | Hermano mayor de la familia, más costoso en VRAM |

No se dispone de datos de otros modelos comparables (Llama, Qwen o Mistral de tamaño equivalente) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación propio de un modelo de 12B; la cuantización añade divergencia numérica respecto a BF16, creciente al bajar de Q4_K_M.
- IQ1_M, IQ1_S, IQ2_XS e IQ2_XXS producen respuestas incorrectas con frecuencia o directamente inutilizables, según el propio autor.
- El modelo base cubre más de 140 idiomas, pero los metadatos del repo solo declaran inglés y coreano; el rendimiento en castellano no está verificado en esta ficha.
- Los datos de divergencia KL se basan en 120 preguntas de chat y muestras de WikiText-2, coreano y código; no sustituyen una evaluación de benchmarks estándar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del aviso `NOTICE` del repo.
- El soporte de herramientas depende de la plantilla `--jinja` en llama.cpp; no se documenta explícitamente en la información disponible.
- El tamaño del repo (106,7 GB) exige planificar la descarga: conviene bajar solo el fichero de la cuantización elegida mediante `hf download`.
- Los proyectores multimodales se publican como `mmproj` separados; olvidarlos deja el modelo en modo solo texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe técnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Página de Gemma en DeepMind: https://deepmind.google/models/gemma/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Logotipo de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
