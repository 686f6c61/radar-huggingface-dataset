# Xylolabs/PaddleOCR-VL-1.8-MLX-6bit

## Resumen

PaddleOCR-VL-1.8-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo PaddleOCR-VL-1.8 de PaddlePaddle, preparada por Xylolabs para su ejecucion con `mlx-vlm` en Apple Silicon. El modelo original es un sistema de reconocimiento optico de caracteres y comprension de documentos basado en un modelo de vision-lenguaje (pipeline `image-text-to-text`), disenado para extraer texto, tablas y estructura de imagenes de documentos.

Esta variante reduce el peso a 0,90 GB mediante cuantizacion calibrada de 6 bits, lo que permite ejecutar OCR de documentos en equipos con memoria unificada limitada (portatiles Mac con chip Apple). El autor publica tambien variantes de 4 y 8 bits con sus respectivas metricas de divergencia KL frente al modelo BF16.

La relevancia actual radica en la posibilidad de desplegar un modelo OCR-VL de forma local y sin GPU dedicada, manteniendo una fidelidad razonable (KL medio de 0,060 y Top-1 del 82,21 % frente al modelo original en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje del tipo transformer, pipeline `image-text-to-text`) |
| Parametros totales | no disponible (el recuento de parametros de la ficha de Hugging Face no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el autor ofrece tambien 4 bits y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base PaddleOCR-VL-1.8. Se trata de un modelo de vision-lenguaje orientado a OCR y parseo de documentos, con pipeline `image-text-to-text` y libreria `mlx`. El modelo base es PaddlePaddle/PaddleOCR-VL-1.8 (revision `7ce6ff8e4aac`).

Esta version concreta es una cuantizacion post-entrenamiento de 6 bits calibrada para `mlx-vlm` en Apple Silicon. El autor indica que las mediciones de precision se realizaron en NVIDIA H200 (PyTorch 2.15.0+cu132, TF32 desactivado) comparando frente a BF16 sobre WikiText-2 (40x512), chat (40x512) y texto reservado (40x512). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Parseo de documentos (`document-parsing`): extraccion de texto y estructura.
- Generacion de texto condicionada por imagen (`image-text-to-text`).
- Conversacion multimodal (tag `conversational`).
- Ejecucion local en Apple Silicon mediante `mlx-vlm`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion de facturas y recibos en local: el modelo puede extraer texto de imagenes de documentos en un Mac sin GPU dedicada, gracias a su peso de 0,90 GB en 6 bits, adecuado para procesar lotes pequenos en equipos de sobremesa.
- Extraccion de texto de escaneos en flujos de archivo personal: al ejecutarse con `mlx-vlm` en Apple Silicon, permite indexar documentos privados sin enviar imagenes a servicios en la nube.
- Preprocesado para pipelines RAG documental: el OCR genera texto que alimenta un indice vectorial; su tamano reducido facilita incluirlo como paso previo en un pipeline local.
- Procesamiento de documentos en portatiles con memoria unificada limitada: la variante de 6 bits (0,90 GB) es un compromiso entre la de 4 bits (0,70 GB, Top-1 53,26 %) y la de 8 bits (1,09 GB, Top-1 94,68 %), adecuada cuando la memoria es restringida pero se requiere mas fidelidad que en 4 bits.
- Prototipado de aplicaciones de parseo de documentos: la inferencia con `python -m mlx_vlm.generate` permite validar rapidamente la calidad del OCR sobre paginas de ejemplo antes de escalar.
- Clasificacion y extraccion de campos en formularios: el modelo puede recibir una imagen de formulario con un prompt de extraccion y devolver el texto reconocido, integrable en scripts de automatizacion locales.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16 (medidas en NVIDIA H200, PyTorch 2.15.0+cu132, TF32 desactivado, sobre WikiText-2 40x512, chat 40x512 y texto reservado 40x512):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,70 GB | 0,363060 | 0,610685 | 0,429683 | 0,467809 | 53,26 % |
| Xylolabs MLX 6-bit | 0,90 GB | 0,025840 | 0,111693 | 0,043137 | 0,060223 | 82,21 % |
| Xylolabs MLX 8-bit | 1,09 GB | 0,001888 | 0,004708 | 0,009697 | 0,005431 | 94,68 % |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 0,90 GB, por lo que la inferencia requiere aproximadamente 1-2 GB de memoria unificada en Apple Silicon, dependiendo de la longitud de la imagen y del contexto.
- GPU recomendadas: el modelo esta pensado para Apple Silicon (chips M-series) mediante `mlx-vlm`; no se documentan requisitos para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se indica compatibilidad con GPU de consumo NVIDIA en esta variante MLX.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate --model Xylolabs/PaddleOCR-VL-1.8-MLX-6bit --image page.png --prompt "OCR:" --max-tokens 1024`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Top-1 vs BF16 | Licencia | Formato |
|---|---:|---|---:|---|---|
| Xylolabs MLX 4-bit | 0,70 GB | 4 bits | 53,26 % | Apache-2.0 | MLX safetensors |
| Xylolabs MLX 6-bit (este) | 0,90 GB | 6 bits | 82,21 % | Apache-2.0 | MLX safetensors |
| Xylolabs MLX 8-bit | 1,09 GB | 8 bits | 94,68 % | Apache-2.0 | MLX safetensors |
| PaddlePaddle/PaddleOCR-VL-1.8 (BF16) | no disponible | BF16 | referencia | Apache-2.0 | safetensors |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos OCR-VL de terceros (parametros, contexto o rendimiento).

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce una divergencia medible frente al modelo BF16 (KL medio 0,060, Top-1 82,21 %), por lo que puede degradar la precision del OCR en documentos complejos.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe usarse para estimar tamano de pesos o VRAM.
- La informacion sobre idiomas soportados no esta disponible; no se garantiza cobertura multilingue.
- La longitud de contexto no esta documentada, lo que limita el diseno de prompts largos o documentos de muchas paginas.
- El modelo esta orientado a Apple Silicon via MLX; no se documenta su uso en otros entornos de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Riesgo de alucinacion en la generacion de texto asociado a modelos de vision-lenguaje; no se han publicado evaluaciones especificas de este aspecto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para conocer las modificaciones respecto al modelo base.
- El modelo fue creado y actualizado el 20 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-6bit
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante 4-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/PaddleOCR-VL-1.8-MLX-8bit
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv indicada en las etiquetas: arxiv:2612.04209 (no verificada en la informacion disponible)
