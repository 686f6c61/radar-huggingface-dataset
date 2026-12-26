# Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit

## Resumen

Outlier Vision 35B-A3B (MLX 4-bit) es una cuantizacion en 4 bits para Apple Silicon de Qwen/Qwen3.6-35B-A3B, un modelo multimodal de arquitectura mixture-of-experts que acepta imagen y texto y genera texto. Lo publica Outlier-Ai para ejecutarse en local en Macs con chip M1-M4 mediante los frameworks mlx-lm y mlx_vlm. El modelo base tiene 35B parametros con aproximadamente 3,6B activos por token, lo que permite razonamiento y entrada visual con un coste de computo por token de un modelo mucho menor.

La variante publicada es una conversion de pesos a MLX en 4 bits (repositorio de 20,4 GB), etiquetada por el autor como checkpoint de investigacion y no incluida en la aplicacion Outlier. Su interes practico es que facilita inferencia multimodal fuera de la nube en hardware de Apple: soporta tool calling, modo de razonamiento con etiquetas think y un amplio conjunto de 13 idiomas. La licencia Apache 2.0 heredada del modelo base la hace viable tanto para pruebas como para integraciones locales.

La informacion disponible es la ficha de Hugging Face y la model card; no hay documentacion adicional sobre datos de entrenamiento, arquitectura interna ni benchmarks verificados del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (tag qwen3_5_moe) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | Aproximadamente 3,6B por token (segun model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX 4bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada a 4 bits del checkpoint base Qwen/Qwen3.6-35B-A3B. La arquitectura es mixture-of-experts: de los 35B parametros totales se activan aproximadamente 3,6B por token, aunque el recuento de parametros de la ficha no ha sido verificado. Al tratarse de una conversion de pesos, no hay informacion sobre preentrenamiento, todavia, datos de ajuste, RLHF o DPO especifica de esta variante.

El unico detalle tecnico accesible es el pipeline image-text-to-text y el uso declarado de los frameworks MLX y MLX-VLM para inferencia en Metal sobre Apple Silicon. Tampoco se detalla si el checkpoint base incorpora innovaciones como atencion lineal o decodificacion especulativa.

## Capacidades

- Generacion de texto multimodal a partir de imagen y texto.
- Visual question answering (VQA) e image-to-text.
- Razonamiento explicito con modo thinking (etiquetas think).
- Tool calling y function calling, segun los tags del repositorio.
- Conversacion multi-turno de tipo chat e instruct.
- Multilingue en 13 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita y tailandes.
- Ejecucion local sin nube en Apple Silicon con Metal.

## Casos de uso

- Analisis de imagenes en local: el modelo permite describir y etiquetar imagenes con privacidad total, sin enviar archivos a APIs externas, gracias a su pipeline image-text-to-text y a la ejecucion con MLX.
- Automatizacion documental con vision: extraccion de informacion de capturas, tickets o documentos escaneados usando VQA y seguimiento de instrucciones que soporta.
- Agentes de escritorio con tool calling: integrado en aplicaciones macOS que necesitan decidir llamadas a funciones locales tras analizar una imagen o un texto.
- Chat conversacional en dispositivos: asistencia offline en MacBook Air o Mac Mini con un historial multi-turno, dado el coste por token bajo de los aproximadamente 3,6B parametros activos.
- Analisis privado de imagenes sensibles: en entornos legales, medicos o de investigacion donde no se permite subir imagenes a servicios en la nube.
- Soporte multilingue local: respuestas en espanol, aleman, frances, japones y otros 9 idiomas para equipos que trabajan con contenido internacional.
- Prototipado en investigacion: comprobacion de comportamientos multimodales en Apple Silicon sin dependencias de servidores GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tags como mmlu-verified, pero no incluye cifras ni enlaza una tabla de resultados para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parametros no ha sido verificado por el repositorio; el checkpoint 4-bit ocupa 20,4 GB en disco).
- GPU recomendadas: Apple Silicon con Metal; los tags indican M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac Mini, Mac Studio).
- Compatibilidad con consumer GPU: no hay soporte para GPU NVIDIA ni AMD indicado; solo Apple Silicon.
- Opciones de despliegue: mlx-lm (texto) y mlx_vlm (multimodal); no se listan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier Vision 35B-A3B (MLX 4-bit) | 35B totales / ~3,6B activos | No disponible | Apache 2.0 | Hugging Face, MLX |
| Outlier Core 27B (MLX 4-bit) | 27B | No disponible | Apache 2.0 (heredada) | Hugging Face, MLX |
| Outlier Quick 26B (MLX 4-bit) | 26B | No disponible | Apache 2.0 (heredada) | Hugging Face, MLX |
| Outlier Vision 3.8 27B (MLX 4-bit) | 27B | No disponible | Apache 2.0 (heredada) | Hugging Face, MLX |

Los modelos comparados comparten el mismo ecosistema MLX y licencia; no hay datos publicos de rendimiento comparativo entre ellos en la informacion disponible.

## Limitaciones y advertencias

- La model card la identifica como research checkpoint y no como parte de los modelos distribuidos en la aplicacion Outlier; puede cambiar o retirarse.
- Es una conversion de pesos: no hay documentacion de ajuste ni de rendimiento propio; los resultados de benchmarks del modelo base no se han trasladado a este 4-bit.
- Solo funciona en Apple Silicon con MLX/Metal; no es desplegable en GPUs NVIDIA o entornos Linux habituales.
- El autor desaconseja su uso para generacion de codigo y recomienda otros modelos de la familia para esa tarea.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El contexto maximo no se especifica, por lo que no conviene asumir ventanas largas.
- Aunque la licencia es Apache 2.0, deben verificarse los terminos del modelo base Qwen/Qwen3.6-35B-A3B para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Datos y benchmarks de la suite Outlier: https://outlier.host/data/
- Aplicacion Outlier: https://outlier.host/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Resultados de busqueda web: https://outlier.ai/, https://app.outlier.ai/, https://playoutlier.com/, https://www.outlier.org/ (no relacionados con el modelo, pertenecen a entidades distintas con el mismo nombre).
