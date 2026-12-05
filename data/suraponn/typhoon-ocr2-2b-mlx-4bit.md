# Suraponn/typhoon-ocr2-2b-MLX-4bit

## Resumen

Typhoon OCR V2 2B es un modelo de vision-lenguaje especializado en el analisis y la extraccion de documentos, desarrollado por Typhoon AI (SCB 10X) para el idioma tailandes y el ingles. Dada la imagen de una pagina, devuelve los elementos de maquetacion en orden de lectura, cada uno con su categoria, su caja delimitadora (bbox) y su texto: las tablas se emiten como HTML, las formulas como LaTeX y el texto corrido como Markdown. Ademas, responde preguntas sobre el documento y extrae informacion clave en formato JSON.

Esta ficha describe la conversion a MLX en cuantizacion 4-bit afín con tamano de grupo 64, publicada por el usuario Suraponn sobre los pesos originales `typhoon-ai/typhoon-ocr2-2b`. El modelo cuenta con 2.213.241.664 parametros y ocupa 1,74 GB en disco, lo que permite ejecutarlo en hardware Apple Silicon mediante la libreria `mlx-vlm`. La relevancia de esta variante concreta es la reduccion de huella de memoria a costa de una perdida de precision medible, especialmente en tailandes.

La arquitectura se etiqueta como `qwen3_5` y el modelo base es un transformer multimodal con torre de vision y decodificador de lenguaje; la model card remite al informe tecnico (arXiv:2611.27494) para los detalles de entrenamiento y evaluacion. La licencia declarada es Apache 2.0, aunque el uso queda sujeto a los terminos y condiciones de OpenTyphoon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (etiqueta `qwen3_5`); torre de vision mas decodificador de lenguaje |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card limita `max_tokens` de salida a 16.384) |
| Tipos de cuantizacion | 4-bit afín, group size 64 (esta variante); existen variantes MLX bf16 y 8-bit afín del mismo modelo base |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | Apache 2.0, con sujecion a OpenTyphoon Terms and Conditions |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` / `mlx-vlm` |
| Tamano del repositorio | 1,7 GB (pesos 4-bit: 1,74 GB) |
| Pipeline | image-text-to-text |
| Modelo base | typhoon-ai/typhoon-ocr2-2b |
| Descargas / likes | 146 / 0 |

## Arquitectura y entrenamiento

La model card de esta variante no detalla el entrenamiento: solo indica que es una conversion del modelo original `typhoon-ai/typhoon-ocr2-2b` a MLX mediante `mlx-vlm`, con cuantizacion 4-bit afín y tamano de grupo 64. La arquitectura se corresponde con un transformer multimodal que combina un codificador de imagenes con un decodificador de lenguaje; la etiqueta de Hugging Face es `qwen3_5`, lo que sugiere una base de la familia Qwen 3.5 adaptada al dominio OCR. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y posibles fases de RLHF o DPO no estan disponibles en la informacion proporcionada y se remiten al informe tecnico arXiv:2611.27494 y a la model card del modelo base.

La innovacion practica de esta variante es la conversion a MLX con cuantizacion afín de grupo 64, que reduce el peso de 4,45 GB (bf16) a 1,74 GB. El modelo se entreno con un conjunto fijo de prompts: para el analisis de pagina completa debe usarse exactamente el prompt publicado, que exige salida JSON con bbox, categoria y texto por elemento, tablas en HTML, formulas en LaTeX y texto en Markdown. La decodificacion recomendada es greedy (temperatura 0,0) y con el modo thinking desactivado.

## Capacidades

- Analisis de maquetacion de documentos: devuelve elementos en orden de lectura con categoria (header, title, text, figure, table, formula, caption, footnote, footer), bbox y texto.
- Conversion de tablas a HTML y de formulas a LaTeX; el resto de texto se emite en Markdown.
- Extraccion de texto fiel a la imagen, sin traduccion ni reescritura.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Extraccion de informacion clave en formato JSON.
- Procesamiento de documentos digitales y de paginas fotografiadas.
- Soporte bilingue tailandes-ingles.
- Entrada de imagen con resolucion de hasta 16,7 MP (16.777.216 pixeles) mediante `--max-pixels`.
- Servidor compatible con la API de OpenAI a traves de `mlx_vlm.server`.
- No se documenta soporte de tool calling ni de razonamiento multi-paso con agentes en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos tailandeses: conversion de PDF escaneados y fotografias de paginas a Markdown estructurado, preservando el orden de lectura y la jerarquia de titulos, adecuado por su soporte nativo de tailandes y su salida JSON con bbox.
- Extraccion de tablas financieras: el modelo emite tablas como HTML, lo que permite parsearlas directamente a dataframes en pipelines de contabilidad o reporteria, sin postprocesado geometrico.
- Procesamiento de facturas y formularios: mediante el modo de extraccion JSON se obtienen campos clave de documentos administrativos, con la ventaja de un modelo de 2,2 B ejecutable en local.
- Conversion de articulos cientificos: las formulas se devuelven en LaTeX y el texto en Markdown, lo que facilita su reutilizacion en publicaciones o bases de conocimiento.
- Atencion al ciudadano y back office: lectura de documentos oficiales bilingues en entornos con requisitos de privacidad, al poder desplegarse en hardware Apple sin enviar datos a la nube.
- Indexacion de corpus documentales para RAG: la salida estructurada por elementos y bbox permite trocear el documento de forma semantica antes de la vectorizacion.
- Prototipado en portatiles Apple Silicon: el peso de 1,74 GB permite iterar rapidamente en un Mac sin GPU dedicada, aunque con menor precision en tailandes que la variante 8-bit.

## Benchmarks y rendimiento

Resultados de MDPBench (320 paginas tailandesas e inglesas, digitales y fotografiadas), decodificacion greedy, thinking off, imagenes de hasta 16,7 MP:

| Pesos | Tamano | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Originales (bf16, vLLM) | – | 79,8 | 81,3 |
| MLX bf16 (sin cuantizar) | 4,45 GB | 78,9 | 80,0 |
| MLX 8-bit afín, grupo 64 | 2,68 GB | 79,3 | 80,6 |
| MLX 4-bit afín, grupo 64 (este repo) | 1,74 GB | 73,3 | 70,5 |

Las puntuaciones MLX se obtuvieron con `mlx_vlm.server` (mlx 0.32.4 con mlx-cuda-13, mlx-vlm 0.7.12) sobre una NVIDIA H100 con el build CUDA de MLX en Linux; el autor no dispone de hardware Apple y no ha verificado las salidas en Mac. La variante 4-bit pierde unos 5,6 puntos en MDPBench global y unos 10,1 puntos en tailandes respecto a la 8-bit.

## Requisitos de hardware

- VRAM/peso en memoria: 1,74 GB de pesos en 4-bit; con overhead de activaciones y KV cache, un presupuesto de 3-4 GB resulta razonable en la practica.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) mediante MLX; el autor valido los pesos con el build CUDA de MLX en una NVIDIA H100.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, etc.) usando el build CUDA de MLX; en Mac, en modelos con 8 GB de memoria unificada o mas.
- Despliegue: `mlx_vlm.server` con endpoint compatible con OpenAI; tambien carga directa en Python con `mlx_vlm.load` y `generate`.
- Parametros de servicio recomendados: `--min-pixels 2048 --max-pixels 16777216 --max-tokens 16384`, thinking desactivado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de entrada: ampliar la imagen para que el lado largo tenga al menos 1.600 pixeles antes de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench / Thai | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| typhoon-ocr2-2b MLX 4-bit (este) | 2,21 B | no disponible | 73,3 / 70,5 | Apache 2.0 + OpenTyphoon T&C | MLX, safetensors |
| typhoon-ocr2-2b MLX 8-bit | 2,21 B | no disponible | 79,3 / 80,6 | Apache 2.0 + OpenTyphoon T&C | MLX, safetensors |
| typhoon-ocr2-2b MLX bf16 | 2,21 B | no disponible | 78,9 / 80,0 | Apache 2.0 + OpenTyphoon T&C | MLX, safetensors |
| typhoon-ocr2-2b original (bf16, vLLM) | 2,21 B | no disponible | 79,8 / 81,3 | Apache 2.0 + OpenTyphoon T&C | safetensors, vLLM |

No se dispone de datos de benchmarks de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision significativa en tailandes con la cuantizacion 4-bit: 70,5 frente a 80,6 de la variante 8-bit (unos 10 puntos). El propio autor recomienda la version 8-bit y desaconseja la 4-bit para documentos en tailandes.
- Requiere usar exactamente el prompt de entrenamiento para el analisis de pagina completa; otros prompts pueden degradar la salida.
- Necesita ampliar las imagenes a un lado largo minimo de 1.600 pixeles; las imagenes pequenas se leen mal, especialmente en tailandes.
- El modo thinking debe permanecer desactivado; activarlo no esta soportado para este modelo.
- Las puntuaciones MLX se obtuvieron en Linux con CUDA, no en Apple Silicon; el comportamiento en Mac no ha sido verificado por el autor.
- Riesgo de alucinacion y de omision de texto en documentos densos o de baja calidad, no cuantificado en la informacion disponible.
- Cobertura limitada a tailandes e ingles; otros idiomas no estan soportados de forma declarada.
- Licencia Apache 2.0 sujeta a los OpenTyphoon Terms and Conditions, que pueden imponer restricciones adicionales al uso comercial; conviene revisarlos antes de desplegar en produccion.
- El limite de pixeles del procesador del repositorio es de 4 MP por defecto; hay que sobrescribirlo explicitamente para aprovechar los 16,7 MP.
- Modelo con 0 likes y 146 descargas: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Suraponn/typhoon-ocr2-2b-MLX-4bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Variante MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-bf16
- Variante MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Terminos y condiciones OpenTyphoon: https://opentyphoon.ai/tac
