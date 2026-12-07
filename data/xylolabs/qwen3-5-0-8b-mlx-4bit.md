# Xylolabs/Qwen3.5-0.8B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-0.8B-MLX-4bit es una version cuantizada a 4 bits del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por Xylolabs y orientada especificamente al runtime MLX de Apple. El modelo base es un image-text-to-text de la familia Qwen3.5 con aproximadamente 853 millones de parametros totales, lo que lo situa en la gama ultraligera de modelos multimodales. La cuantizacion emplea una tecnica propietaria de Xylolabs denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque, preservando la torre de vision en BF16.

El interes de esta ficha reside en que demuestra el estado del arte en compresion de modelos multimodales pequenos para hardware de consumo Apple Silicon. El checkpoint ocupa 0,63 GB en disco, lo que permite ejecutarlo en Macs con memoria unificada modesta. Su licencia Apache 2.0 facilita el uso comercial, aunque la ficha original del modelo base no detalla la composicion exacta del dataset ni los idiomas soportados.

Al ser una cuantizacion, no aporta arquitectura nueva: hereda la del Qwen3.5-0.8B original y anade el pipeline de cuantizacion de Xylolabs. Es relevante para desarrolladores que necesiten un modelo multimodal pequeno, desplegable localmente en macOS, con una degradacion de calidad medida y documentada frente al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-0.8B; cuantizacion Full-Hessian Block-OBS + GPTQ intra-bloque |
| Parametros totales | 852.985.920 (~0,85 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (este repo); el autor publica tambien variantes de 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), torre de vision en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer multimodal de tipo image-text-to-text de la familia Qwen3.5, con 852.985.920 parametros totales. Esta publicacion no modifica la arquitectura: aplica una cuantizacion de 4 bits sobre los pesos originales (commit `2fc06364` del modelo base) mediante una tecnica que el autor denomina Full-Hessian Block-OBS combinada con GPTQ intra-bloque. La torre de vision se mantiene en BF16 para preservar la calidad de las representaciones visuales, mientras que el resto del modelo se cuantiza a 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La model card de esta cuantizacion remite a la model card upstream de Qwen/Qwen3.5-0.8B para esos detalles, que no se incluyen en la informacion proporcionada. La innovacion tecnica destacable es el pipeline de cuantizacion de Xylolabs, que reporta metricas de divergencia KL frente a la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text), segun el pipeline declarado.
- Procesamiento de imagenes junto con texto de entrada, gracias a la torre de vision preservada en BF16.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-0.8B (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado multimodal local en macOS: cargar el modelo con MLX en un Mac con Apple Silicon para experimentar con entradas imagen-texto sin depender de la nube, aprovechando el tamano de 0,63 GB.
- Asistentes de escritorio ligeros: integrar el modelo en aplicaciones nativas de macOS que necesiten describir imagenes o responder preguntas sobre capturas de pantalla, con latencia baja por el reducido numero de parametros.
- Clasificacion y etiquetado de imagenes asistido por texto: usar el modelo para generar descripciones o etiquetas a partir de imagenes en pipelines de preprocesado de datos, donde el coste por inferencia es critico.
- Educacion y demos interactivas: desplegar el modelo en portatiles de gama media para talleres o demos de IA multimodal, ya que cabe en memoria unificada modesta y no requiere GPU dedicada.
- Investigacion en cuantizacion: servir como referencia practica para estudiar la degradacion de calidad de tecnicas como Block-OBS + GPTQ en modelos multimodales pequenos, comparando las variantes de 4, 6 y 8 bits del mismo autor.
- Aplicaciones de accesibilidad: generar descripciones de imagenes en tiempo real en dispositivos Apple para usuarios con discapacidad visual, donde el tamano reducido permite ejecucion local y privacidad de los datos.
- Filtrado y moderacion de contenido visual: preclasificar imagenes con texto asociado en flujos de moderacion, usando el modelo como primera etapa barata antes de modelos mayores.

## Benchmarks y rendimiento

Metricas de cuantizacion reportadas por el autor frente a la referencia BF16 en GPU completa (auto-KL de control 0,000000):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,63 GB | 0,063234 | 84,86% | 0,082466 | 84,34% | 0,076741 | 84,17% | 6/7 |
| Xylolabs MLX 6-bit | 0,81 GB | 0,004391 | 96,00% | 0,005776 | 95,62% | 0,005256 | 95,62% | 6/7 |
| Xylolabs MLX 8-bit | 1,00 GB | 0,001132 | 97,99% | 0,001239 | 98,09% | 0,001217 | 97,89% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad de la cuantizacion respecto al BF16, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,63 GB de pesos en 4 bits; con overhead de runtime MLX, el consumo real sera algo superior (no cuantificado en la informacion disponible).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el runtime MLX esta disenado para estos chips.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos unos pocos GB de memoria unificada. En GPUs NVIDIA no es directamente compatible por el formato MLX.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | ~0,85 B | no disponible | 4 bits (MLX) | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-6bit | ~0,85 B | no disponible | 6 bits (MLX) | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | ~0,85 B | no disponible | 8 bits (MLX) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,85 B | no disponible | BF16 | apache-2.0 | Hugging Face |

Las alternativas mas directas son las propias variantes del mismo autor (6 y 8 bits), que ofrecen mayor fidelidad a cambio de mas tamano (0,81 GB y 1,00 GB respectivamente). Frente al modelo base BF16, esta version reduce el tamano a 0,63 GB con una perdida de top-1 de aproximadamente 12-13 puntos porcentuales en las metricas de fidelidad reportadas. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la calidad de forma notable: el top-1 cae a ~84% frente al ~98% de la variante de 8 bits en las metricas de fidelidad del autor.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los del modelo base Qwen3.5-0.8B.
- Riesgo de alucinacion: no cuantificado; los modelos de ~0,85 B tienden a alucinar mas que modelos mayores, aunque no hay datos especificos.
- Limitaciones de contexto e idioma: no se detallan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base upstream por si hubiera terminos adicionales.
- Compatibilidad: el formato MLX limita el despliegue a entornos Apple Silicon; no es portable a CUDA sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La torre de vision en BF16 implica que parte del modelo no esta cuantizada, lo que afecta al tamano final y al consumo de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit/blob/main/BENCHMARKS.md
