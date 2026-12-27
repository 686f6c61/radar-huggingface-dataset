# Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado originalmente por Qwen (Alibaba). Se trata de un modelo de imagen-y-texto-a-texto pensado para ejecutarse en hardware de Apple Silicon mediante la librería `mlx-lm`, lo que permite desplegar un modelo de visión y lenguaje de 8.000 millones de parámetros en ordenadores Mac de escritorio y portátiles.

El interés de esta versión radica en que reduce el peso de los pesos a 8,703 GB manteniendo una fidelidad numérica alta frente al modelo base en BF16: el autor reporta un 98,2 % de acuerdo Top-1 y una divergencia KL media de 0,0017 sobre WikiText-2, chats y texto reservado. Es una alternativa práctica para desarrolladores e investigadores que necesitan capacidades conversacionales multimodales en local, sin GPU CUDA, en contextos de hasta 8K en Mac de 16 GB o 32K en Mac de 24 GB.

La ficha describe únicamente la publicación cuantizada de Xylolabs; los datos de arquitectura interna y entrenamiento del modelo base no aparecen detallados en la información proporcionada y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (arquitectura multimodal imagen-texto del modelo base; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8B segun el nombre del modelo base; recuento de parametros no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda 8K en Mac de 16 GB y 32K en Mac de 24 GB |
| Tipos de cuantizacion | 8-bit MLX (el autor publica tambien variantes 3-bit, 4-bit y 6-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano del repositorio 8,7 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento a 8 bits, realizada por Xylolabs, de Qwen/Qwen3-VL-8B-Instruct. Los pesos están en formato MLX safetensors y se consumen con la librería `mlx-lm` de Apple, orientada a inferencia en Apple Silicon (M-series). El autor indica que los pesos 3-bit y 4-bit quedan por debajo de 4,5 bits por peso (bpw), pero no detalla el método exacto de cuantización aplicado en la variante de 8 bits.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base Qwen3-VL-8B-Instruct. La única métrica de fidelidad publicada es la comparación frente a BF16 en WikiText-2, conversación y texto reservado, que arroja una divergencia KL media de 0,0017 y un acuerdo Top-1 del 98,2 % para esta variante de 8 bits.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`): el modelo acepta entradas de imagen y texto y produce respuestas conversacionales.
- Conversación multimodal: etiqueta `conversational` en Hugging Face, apta para diálogo multi-turno.
- Capacidades específicas de razonamiento, código, matemáticas o tool calling del modelo base: no disponibles en la información proporcionada; conviene consultar la model card de Qwen/Qwen3-VL-8B-Instruct.
- Capacidades multilingües: no disponibles.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU CUDA.

## Casos de uso

- Asistente visual en local para Mac: consultas sobre capturas de pantalla, documentos escaneados o fotografías usando `mlx-lm` con contexto de 8K-32K según la memoria disponible.
- Automatización de descripción y etiquetado de imágenes en flujos de trabajo personales o de investigación en Apple Silicon, sin enviar datos a la nube.
- Prototipado de agentes multimodales en portátiles Mac: el pipeline `image-text-to-text` permite construir prototipos de asistentes que razonan sobre imágenes y texto.
- Análisis de documentación técnica con imágenes en entornos de desarrollo en Mac, aprovechando la ventana de contexto recomendada de 32K en equipos de 24 GB.
- Evaluación comparativa de cuantizaciones: útil como referencia 8-bit para medir degradación frente a BF16 con las métricas KL y Top-1 publicadas por el autor.
- Investigación en eficiencia de inferencia en hardware Apple: permite reproducir las cifras de fidelidad del autor y comparar con las variantes 3/4/6-bit del mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16:

| Pesos | Tamano (GB) | KL media | Top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,315 | 0,0758 | 88,5 % |
| Xylolabs MLX 4-bit | 4,717 | 0,0224 | 93,3 % |
| Xylolabs MLX 6-bit | 7,086 | 0,0020 | 97,9 % |
| Xylolabs MLX 8-bit | 8,703 | 0,0017 | 98,2 % |

Las métricas KL y Top-1 se calculan sobre WikiText-2, conversación y texto reservado frente al modelo en BF16.

## Requisitos de hardware

- Los pesos 8-bit ocupan 8,703 GB; el repositorio completo mide 8,7 GB.
- Según el autor, se recomienda contexto de 8K en un Mac de 16 GB y de 32K en un Mac de 24 GB.
- Está pensado para Apple Silicon (Mac M-series) mediante `mlx-lm`; no es un formato para GPU CUDA.
- Despliegue: `mlx_lm.generate --model Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit --prompt "Hello"` y la librería `ml-explore/mlx-lm`.
- No se dispone de datos de latencia o throughput publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Tamano pesos | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8B (no verificado) | safetensors MLX 8-bit | 8,703 GB | Apache 2.0 | 98,2 % Top-1 frente a BF16 |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8B (no verificado) | safetensors MLX 4-bit | 4,717 GB | Apache 2.0 | 93,3 % Top-1, menor huella |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit | 8B (no verificado) | safetensors MLX 3-bit | 4,315 GB | Apache 2.0 | 88,5 % Top-1, máxima compresión |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | BF16 | no disponible | Apache 2.0 (segun el modelo base) | Referencia de fidelidad BF16 |

No se han proporcionado comparaciones con modelos de otra familia o proveedor.

## Limitaciones y advertencias

- Es una cuantización: introduce una pequeña degradación frente a BF16 (0,0017 de KL media y 98,2 % de Top-1), medible especialmente en tareas sensibles a la precisión numérica.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de la arquitectura a partir de las etiquetas.
- La información sobre idiomas soportados, tool calling, capacidades de código/matemáticas y contexto máximo real no figura en la model card; debe consultarse la documentación del modelo base.
- La ventana de contexto efectiva depende de la memoria disponible: 8K en 16 GB y 32K en 24 GB según el autor, sin datos oficiales de contexto máximo del modelo base.
- Compatible únicamente con MLX / Apple Silicon; no es directamente utilizable en vLLM, TGI, llama.cpp u otros backends CUDA/CPU.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y avisos correspondientes; conviene revisar la licencia del modelo base Qwen3-VL-8B-Instruct.
- Riesgo de alucinación propio de los modelos de lenguaje de 8B; no hay datos publicados de mitigaciones específicas en esta ficha.
- Solo 387 descargas y 0 "likes" en la fecha de consulta: adopción limitada, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas comparativas: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md
