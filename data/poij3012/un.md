# Poij3012/Un

## Resumen

`Poij3012/Un` es un repositorio de cuantizaciones GGUF y safetensors del modelo de generación de imágenes **Qwen-Image-2.1**, publicado por el usuario Poij3012 bajo el identificador "Qwen-Image-2.1 Uncensored GGUF". No es un modelo entrenado desde cero: es una redistribución cuantizada de los pesos del modelo base `Qwen/Qwen-Image-2.1` de Alibaba, orientada a su uso local en ComfyUI mediante el nodo ComfyUI-GGUF. El pipeline declarado es `text-to-image` y la librería es `gguf`.

El repositorio empaqueta el transformador de difusión en múltiples precisiones (de BF16 a Q4_0), junto con los componentes auxiliares necesarios para la inferencia: un text encoder basado en Qwen3-VL de 8B parámetros (en BF16 e INT8) y un VAE en BF16. Los metadatos del Hub indican 7.115.124.736 parámetros de pesos completos y un tamaño total de repositorio de 105,2 GB, coherente con la suma de todas las variantes cuantizadas y los ficheros auxiliares.

Su relevancia es limitada pero concreta: permite ejecutar un modelo de difusión de última generación en GPUs de consumo mediante cuantización agresiva (Q4_K_M de 4,60 GB), algo imposible con los pesos originales en BF16. La etiqueta "Uncensored" indica que se han retirado o relajado las restricciones de contenido del modelo base, lo que tiene implicaciones legales y de seguridad que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-image) basado en Qwen-Image-2.1; arquitectura interna no detallada en la información disponible |
| Parametros totales | 7.115.124.736 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, NVFP4, MLX 4-bit/6-bit/8-bit, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponibles (el pipeline es text-to-image; el text encoder es Qwen3-VL 8B) |
| Licencia | `qwen-research` (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF y safetensors |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Tamaño del repositorio | 105,2 GB |
| Text encoder | Qwen3-VL 8B (BF16: 17,53 GB; INT8 ConvRot: 9,35 GB) |
| VAE | qwen_image_2.1_vae_bf16.safetensors (676 MB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo de difusión ni los datos de entrenamiento. La información disponible se limita a indicar que se trata de cuantizaciones de los pesos originales de `Qwen/Qwen-Image-2.1` ("using the original upstream base weights"), es decir, no hay reentrenamiento ni fine-tuning posterior por parte del autor del repositorio. La única modificación declarada es la eliminación de censura ("Uncensored"), cuyo método concreto (abliteración, edición de pesos, ajuste de safety checker o simple omisión del filtro) no se especifica.

Los componentes auxiliares sí están identificados: el text encoder es un Qwen3-VL de 8B parámetros, lo que sugiere que el pipeline acepta prompts multimodales (texto e imagen) además de texto puro, aunque el pipeline declarado es únicamente `text-to-image`. El VAE se distribuye en BF16 con un tamaño de 676 MB. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline de difusión de Qwen-Image-2.1.
- Ejecución local en ComfyUI mediante el nodo `Unet Loader (GGUF)` y el fork `leejet/ComfyUI-GGUF`.
- Carga de text encoder Qwen3-VL 8B a través del nodo `CLIPLoader` con `type` configurado como `qwen_image`.
- Cuantizaciones desde BF16 hasta Q4_0, permitiendo ajustar el equilibrio entre calidad y memoria.
- Variantes MLX (4, 6 y 8 bits) para hardware Apple Silicon.
- Variante NVFP4 para GPUs NVIDIA con soporte de punto flotante de 4 bits.
- Contenido sin censura según la denominación del repositorio (implicaciones detalladas en limitaciones).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- **Generación de ilustraciones para prototipado de producto**: el modelo puede producir bocetos visuales a partir de descripciones textuales en una estación de trabajo con GPU de consumo usando la cuantización Q4_K_M (4,60 GB), suficiente para iterar rápidamente sobre conceptos antes de encargar arte final.
- **Creación de assets para videojuegos indie**: con ComfyUI como frontend, se pueden generar sprites, fondos o texturas en lotes mediante workflows automatizados, aprovechando las variantes Q5_K_M o Q6_K para mayor fidelidad cuando la VRAM lo permite.
- **Investigación en modelos de difusión**: el repositorio facilita comparar el efecto de distintas cuantizaciones (BF16 frente a Q8_0, Q4_K_M, NVFP4) sobre la calidad de salida en un mismo modelo base, algo útil para estudiar degradación por cuantización.
- **Despliegue en equipos con Apple Silicon**: las variantes MLX 4-bit (4,00 GB) y 6-bit (5,78 GB) permiten ejecutar el modelo en Macs con memoria unificada, integrándolo en flujos de trabajo locales sin GPU dedicada.
- **Generación de contenido sin restricciones de filtro**: el etiquetado "Uncensored" apunta a casos de uso creativos o de investigación donde el safety checker del modelo original bloquea prompts legítimos (arte figurativo, escenas de terror, etc.), aunque con las advertencias legales correspondientes.
- **Pipelines de aumento de datos sintéticos**: para entrenar clasificadores o detectores que necesiten imágenes diversas, el modelo puede generar datasets sintéticos controlados por prompt, ejecutándose en local para evitar costes de API y problemas de privacidad.
- **Integración en ComfyUI para flujos multimodales**: al usar Qwen3-VL como text encoder, es posible construir workflows que combinen descripción textual e imagen de referencia, útil para edición guiada o variaciones de estilo.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) que no se ha podido extraer en formato tabular desde la información proporcionada. No se dispone de cifras numéricas de MMLU, HumanEval, GSM8K ni métricas específicas de generación de imágenes (FID, CLIP score, etc.) en el texto disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantización elegida. Q4_0 (4,15 GB) y Q4_K_M (4,60 GB) permiten inferencia en GPUs de 8 GB si se suma el text encoder INT8 (9,35 GB) o BF16 (17,53 GB) y el VAE (676 MB). Con text encoder INT8, el pico de memoria ronda los 15-16 GB; con BF16, supera los 23 GB.
- **GPU recomendadas**: RTX 4090 (24 GB) o superior para BF16 completo; RTX 3090/4080 (16-24 GB) con Q4_K_M y text encoder INT8; GPUs de 8-12 GB solo con cuantizaciones agresivas y posible offload a RAM.
- **Cabe en consumer GPU**: sí, en configuraciones con 16 GB o más usando Q4_K_M + text encoder INT8. En GPUs de 8 GB requiere descarga parcial a memoria del sistema.
- **Opciones de despliegue**: ComfyUI con el fork `leejet/ComfyUI-GGUF` (recomendado por el autor); llama.cpp no aplica para modelos de difusión; vLLM y TGI no soportan este tipo de pipeline; MLX para Apple Silicon.
- **Latencia y throughput**: no disponibles en la información proporcionada. Dependerán del número de pasos de muestreo, resolución y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Poij3012/Un (Qwen-Image-2.1 Uncensored GGUF) | 7,1B | No disponible | qwen-research | GGUF, safetensors | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen-Image-2.1 (base) | 7,1B (según metadatos) | No disponible | qwen-research | safetensors | Hugging Face (oficial) |
| FLUX.1-dev | No disponible en esta ficha | No disponible | no comercial | safetensors | Hugging Face (oficial) |
| Stable Diffusion 3.5 | No disponible en esta ficha | No disponible | community | safetensors | Hugging Face (oficial) |

La comparación cuantitativa con FLUX.1-dev y Stable Diffusion 3.5 no está respaldada por datos en la información proporcionada; se incluyen como referencias de categoría (modelos de difusión text-to-image de tamaño similar) sin afirmar cifras. La ventaja diferencial de este repositorio es la disponibilidad de cuantizaciones GGUF listas para ComfyUI y la variante sin censura, ausentes en los modelos oficiales.

## Limitaciones y advertencias

- **Licencia `qwen-research`**: restringe el uso a fines de investigación. El uso comercial puede requerir permisos adicionales de Alibaba; conviene revisar los términos completos antes de desplegar en producción.
- **Etiqueta "Uncensored"**: la eliminación de filtros de contenido puede facilitar la generación de material inapropiado o ilegal. El usuario asume la responsabilidad legal y ética del contenido generado; en la Unión Europea aplican obligaciones del AI Act y normativa sobre contenido ilícito.
- **Riesgo de alucinación visual**: como todo modelo de difusión, puede producir artefactos, anatomías incorrectas, texto ilegible y sesgos en la representación de personas.
- **Sesgos conocidos**: no documentados en la información disponible, pero heredados del modelo base Qwen-Image-2.1 y de su dataset de entrenamiento.
- **Repositorio no verificado**: 0 descargas y 0 likes en el momento de la consulta; el autor (Poij3012) no es el desarrollador original. Los pesos podrían haber sido modificados sin auditoría independiente.
- **Model card con referencias a otro repositorio**: los enlaces de descarga de la model card apuntan a `abenzerps/Qwen-Image-2.1-Uncensored-GGUF`, no a `Poij3012/Un`. Esto sugiere que el repositorio es una copia o espejo y conviene verificar la procedencia de los ficheros.
- **Dependencia de un fork específico**: requiere `leejet/ComfyUI-GGUF` para soporte nativo de Qwen-Image 2.1; el fork `city96/ComfyUI-GGUF` puede fallar con `Unknown model architecture!`.
- **Tamaño del repositorio**: 105,2 GB, lo que implica un coste significativo de almacenamiento y descarga si se quieren todas las variantes.
- **Idiomas no especificados**: no hay información sobre el rendimiento multilingüe del text encoder para prompts en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Poij3012/Un
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio referenciado en la model card (posible origen de los ficheros): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork recomendado): https://github.com/leejet/ComfyUI-GGUF
