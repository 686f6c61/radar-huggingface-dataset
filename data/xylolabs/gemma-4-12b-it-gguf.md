# Xylolabs/gemma-4-12B-it-GGUF

## Resumen

Gemma 4 12B it GGUF es la cuantización en formato GGUF del modelo google/gemma-4-12B-it, realizada por Xylolabs con el objetivo de ejecutar el modelo en llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer multimodal de Google DeepMind, con 11.907 millones de parámetros (según los metadatos del Hub), que forma parte de la familia Gemma 4 y está disponible bajo licencia Apache 2.0. La cuantización mantiene los pesos en varios niveles de baja precisión para reducir el tamaño de despliegue, y distribuye los proyectores multimodales como archivos `mmproj` separados.

Esta ficha es relevante porque la cuantización permite ejecutar un modelo de 12B parámetros en hardware de consumo, con opciones desde unos 3,5 GB hasta 12,7 GB según el nivel de bits. Xylolabs publica además métricas de divergencia KL frente a BF16 para cada cuantización, lo que permite estimar de forma objetiva la pérdida de calidad.

La ficha recoge la información disponible en la model card y en los metadatos del Hub. Algunos datos técnicos del modelo base (longitud exacta de contexto de la variante 12B, número de tokens de entrenamiento) no aparecen en la información proporcionada y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante Dense; la model card no especifica la arquitectura interna de la variante 12B) |
| Parametros totales | 11.907.350.576 (según metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE (la arquitectura MoE existe en la familia con las variantes 26B A4B, no en la variante 12B) |
| Longitud de contexto | No se indica un valor específico para la variante 12B; la familia Gemma 4 soporta hasta 256K tokens y la model card señala 128K para los modelos pequeños. El ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M con imatrix, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | Inglés y coreano según los metadatos del Hub (la model card aguas arriba declara soporte multilingüe en más de 140 idiomas para la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y archivos `mmproj` separados para los proyectores multimodales |

## Arquitectura y entrenamiento

La cuantización GGUF mantiene la estructura del modelo base google/gemma-4-12B-it (revisión `43c9d014`). Gemma 4 es una familia de modelos multimodales de Google DeepMind que procesa texto, imagen y, en las variantes E2B, E4B y 12B, audio, con salida de texto. La model card aguas arriba describe una arquitectura de tipo transformer, con variantes densas y Mixture-of-Experts, y una ventana de contexto de hasta 256K tokens para la familia. Esta cuantización conserva los proyectores multimodales como archivos externos `mmproj`, que habilitan la entrada de imagen y audio.

Xylolabs no documenta el entrenamiento del modelo base, solo el proceso de cuantización. El autor publica métricas de divergencia KL frente a BF16: para Q8_0 obtiene 0,0026 en chat, 0,0038 en WikiText-2 y 0,0033 en texto retenido (coreano y código), mientras que las cuantizaciones por debajo de 4,5 bits por peso muestran divergencias mucho mayores (IQ2_M llega a 0,5865 en chat). La cuantización Q3_K_M utiliza imatrix, y la ficha indica que las variantes IQ2_XS e IQ2_XXS responden muchas preguntas de forma incorrecta. El número de tokens de entrenamiento y los datos de RLHF/DPO del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y coreano, con soporte multilingüe declarado en más de 140 idiomas por la familia Gemma 4.
- Razonamiento con modos de pensamiento configurables (etiquetas think), según la model card de la familia.
- Capacidad multimodal: entrada de imagen y audio mediante el archivo `mmproj` separado; soporte de vídeo declarado en la familia Gemma 4.
- Razonamiento, código y matemáticas, según las tareas para las que está diseñada la familia Gemma 4.
- La librería GGUF y llama.cpp permiten plantillas de chat con `--jinja`, lo que facilita la integración con flujos de agentes.
- No se documentan en la información disponible capacidades específicas de tool calling o function calling para esta cuantización.

## Casos de uso

- Despliegue local de un asistente multimodal en un equipo con GPU de consumo: el archivo Q4_K_M (7,119 GB) cabe en una GPU de 16 GB junto con el proyector `mmproj` Q8_0 y un contexto de 16K, permitiendo conversaciones con entrada de imagen y audio sin servidores externos.
- Procesamiento de documentos con imágenes y transcripción de audio en entornos sin conexión: el proyector habilita la entrada de audio e imagen y el modelo devuelve texto, útil para equipos de investigación que no pueden enviar datos a la nube.
- Generación de código y textos en coreano en pipelines de desarrollo: los metadatos declaran soporte de inglés y coreano, y las métricas KL del autor incluyen texto retenido en coreano y código para estimar la degradación de la cuantización.
- Prototipado de aplicaciones de chat con llama.cpp: el ejemplo de despliegue con `llama-server --jinja -ngl 99 -c 16384` permite levantar un servidor compatible con endpoints y probar agentes antes de pasar a producción.
- Evaluación de cuantizaciones para ajustar calidad y memoria: las métricas de divergencia KL por cuantización permiten elegir el nivel de bits (por ejemplo, Q5_K_M con 0,0134 de KL en chat) según la memoria disponible.
- Inferencia en CPU o Apple Silicon: llama.cpp soporta Metal y CPU, por lo que las variantes IQ3_M (5,734 GB) o IQ2_M (4,213 GB) permiten ejecutar el modelo en portátiles sin GPU dedicada, asumiendo la pérdida de precisión documentada.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a BF16 por cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano (GB) | Chat KL | WikiText-2 KL | Retenido KL |
|---|---:|---:|---:|---:|
| Q8_0 | 12,655 | 0,0026 | 0,0038 | 0,0033 |
| Q6_K | 9,786 | 0,0082 | 0,0105 | 0,0093 |
| Q5_K_M | 8,414 | 0,0134 | 0,0116 | 0,0111 |
| Q4_K_M | 7,119 | 0,0510 | 0,0409 | 0,0392 |
| Q4_K_S | 6,765 | 0,0693 | 0,0657 | 0,0606 |
| IQ4_NL | 6,716 | 0,0738 | 0,0671 | 0,0664 |
| IQ4_XS | 6,376 | 0,0851 | 0,0713 | 0,0656 |
| Q3_K_M-imat | 6,023 | 0,1797 | 0,1382 | 0,1160 |
| IQ3_M | 5,734 | 0,1853 | 0,1847 | 0,1719 |
| Q3_S | 5,528 | 0,2284 | 0,2473 | 0,2155 |
| Q2_K | 4,643 | 0,3981 | 0,3656 | 0,3139 |
| IQ3_XXS | 4,640 | 0,3836 | 0,3435 | 0,2971 |
| IQ2_M | 4,213 | 0,5865 | 0,4932 | 0,4469 |
| IQ2_S | 4,080 | 0,7889 | 0,6977 | 0,6400 |
| IQ2_XS | 3,888 | 1,1804 | 1,2400 | 0,9801 |
| IQ2_XXS | 3,568 | 1,4052 | 1,6921 | 1,4356 |

Las métricas de chat se calculan comparando las respuestas del modelo cuantizado con las de BF16 sobre 120 preguntas; las de WikiText-2 y del texto retenido (coreano y código) se calculan dentro de un turno del modelo.

## Requisitos de hardware

- VRAM estimada: el autor indica que Q8_0 (12,655 GB) cabe en una GPU de 16 GB con contexto de 32K. Con ese mismo margen, Q4_K_M (7,119 GB) cabe holgadamente en 8-12 GB, y las variantes IQ2 (3,6-4,3 GB) caben en GPU de 4-6 GB.
- GPU recomendadas: cualquier GPU compatible con CUDA o Metal y suficiente VRAM según la cuantización; no se recomienda hardware específico más allá de la mención a una GPU de 16 GB para Q8_0.
- GPU de consumo: sí cabe; con Q4_K_M y unos 7 GB de pesos más el proyector, es viable en tarjetas de 8-16 GB. Las variantes Q2/IQ2 permiten tarjetas de 4-6 GB.
- Opciones de despliegue: llama.cpp, con `llama-server` y la plantilla `--jinja`; soporte de CUDA, Metal y CPU. Los proyectores multimodales se cargan con `--mmproj`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado datos de comparación con otros modelos en la información disponible. La model card aguas arriba menciona otras variantes de la familia Gemma 4 (E2B, E4B, 12B, 26B A4B y 31B), de las que solo la 12B está representada por esta cuantización; no se proporcionan tablas comparativas de rendimiento entre ellas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma 4 12B it GGUF (esta cuantización) | 11.907 M | No disponible para la variante; hasta 256K en la familia | Apache 2.0 | GGUF |
| Gemma 4 E2B | No disponible | Hasta 256K (familia) | Apache 2.0 | No disponible |
| Gemma 4 E4B | No disponible | Hasta 256K (familia) | Apache 2.0 | No disponible |
| Gemma 4 26B A4B (MoE) | No disponible | Hasta 256K (familia) | Apache 2.0 | No disponible |
| Gemma 4 31B | No disponible | Hasta 256K (familia) | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M-imat, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS) muestran una divergencia KL elevada frente a BF16; el autor advierte que IQ2_XS e IQ2_XXS responden muchas preguntas de forma incorrecta.
- Las cuantizaciones IQ1_M e IQ1_S se retiraron el 2026-12-29 porque no acertaban ninguna de las 40 preguntas de prueba; no deben usarse.
- Riesgo de alucinación inherente a los modelos de lenguaje y agravado por la cuantización en niveles bajos de bits.
- Los metadatos del Hub declaran soporte de inglés y coreano; la model card aguas arriba declara más de 140 idiomas, pero el rendimiento en castellano no está verificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, con las obligaciones de la licencia (incluido el archivo NOTICE).
- No se documentan capacidades de tool calling ni de agentes específicas para esta cuantización; la integración con agentes dependerá de la plantilla de chat y del soporte de llama.cpp.
- La variante multimodal requiere descargar y cargar el archivo `mmproj` separado; sin él, solo hay entrada de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
