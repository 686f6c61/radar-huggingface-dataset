# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en convertir imagenes en codigo SVG. Lo publica Xylolabs y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm (version 0.8.1 o superior). La arquitectura subyacente es un transformer con mezcla de expertos (MoE), etiquetado como deepseekocr en los metadatos de Hugging Face, que combina un codificador de vision con un decodificador de lenguaje.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar localmente una tarea de vision-lenguaje exigente (generacion de SVG de alta fidelidad) en hardware de consumo Apple, con un peso de repositorio de 3,9 GB. La cuantizacion aplica 8 bits afines con grupo 64 a las capas lineales del decodificador, embeddings y cabeza de salida, mientras que el codificador de vision, el proyector, el router de expertos y las normalizaciones se mantienen en BF16.

El modelo base fue desarrollado por Baidu y publicado bajo licencia MIT, con paper tecnico en arXiv (2612.24780) y un benchmark propio, Unlimited SVG Bench, de 500 imagenes y 22.796 comprobaciones visuales. Esta version cuantizada conserva la licencia MIT y declara una divergencia KL media de 0,010599 respecto a BF16 y un 96,29 % de acuerdo top-1 en ocho imagenes de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), etiquetado deepseekocr |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines con grupo 64 en capas lineales del decodificador, embeddings y cabeza de salida; BF16 en codificador de vision, proyector, router de expertos y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 3,9 GB |
| Libreria | mlx-vlm 0.8.1 |
| Modelo base | baidu/Unlimited-SVG (commit 63a509cb38ff) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-01 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal image-text-to-text con arquitectura de mezcla de expertos (MoE), identificado en los metadatos como deepseekocr. La cuantizacion de Xylolabs actua sobre el decodificador: las capas lineales, los embeddings y la cabeza de salida pasan a 8 bits afines con grupo 64, mientras que el codificador de vision, el proyector, el router de expertos y las normalizaciones permanecen en BF16. El script de inferencia incluido (unlimited_svg_mlx.py) ejecuta el codificador de vision y el proyector en float32, lo que sugiere que la precision de esa parte es critica para la calidad de salida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo base de Baidu cuenta con un informe tecnico en arXiv (2612.24780) y un benchmark especifico, Unlimited SVG Bench, con 500 imagenes en 15 categorias y 22.796 comprobaciones visuales finas, evaluado mediante una mesa redonda multimodal. La version cuantizada se actualizo el 30 de diciembre de 2026 para incorporar la actualizacion de Baidu del 14 de diciembre.

## Capacidades

- Generacion de codigo SVG a partir de una imagen de entrada (image-to-SVG), con salida en texto estructurado XML.
- Procesamiento multimodal image-text-to-text: acepta imagenes y prompts textuales.
- Generacion de SVG de alta fidelidad visual, evaluada con metricas de SSIM y PSNR en el repositorio.
- Modo conversacional segun el pipeline declarado (conversational).
- Soporte de cuantizacion en 8, 6, 5 y 4 bits con scripts de inferencia incluidos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni audio en la informacion disponible.

## Casos de uso

- Conversion de fotografias a SVG vectorial: el modelo recibe una imagen y devuelve codigo SVG; Baidu recomienda temperatura 0.6 para fotografias, lo que lo hace adecuado para digitalizar ilustraciones o logotipos en pipelines de diseno.
- Vectorizacion automatica de activos graficos en produccion: integrable en un flujo que reciba PNG o JPG y genere SVG editable, reduciendo el trabajo manual de redibujado.
- Generacion de iconografia y diagramas para interfaces: a partir de capturas o bocetos, el modelo produce SVG que pueden incrustarse directamente en HTML o en sistemas de diseno.
- Evaluacion de calidad de modelos de vision-lenguaje: el script incluido y las metricas de divergencia KL permiten comparar cuantizaciones (8, 6, 5 y 4 bits) sobre un conjunto de imagenes de control.
- Prototipado local en Apple Silicon: al ejecutarse con mlx-vlm en Macs con chip Apple, sirve para experimentar con image-to-SVG sin depender de GPU dedicadas ni de servicios en la nube.
- Investigacion en generacion de codigo vectorial: el modelo base y su benchmark Unlimited SVG Bench (500 imagenes, 22.796 comprobaciones) permiten reproducir evaluaciones academicas de fidelidad visual y precision semantica.
- Automatizacion de documentacion tecnica: convertir diagramas o esquemas escaneados en SVG vectorial para manuales y wikis internas.

## Benchmarks y rendimiento

La model card de la version cuantizada publica metricas de fidelidad respecto a BF16 en mlx-vlm 0.8.1 sobre ocho imagenes de evaluacion (9.174 tokens SVG con la imagen en contexto; la foto SVG se trunca a sus primeros 4.000 tokens):

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,010599 | 96,29 % | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,011779 | 95,97 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,016969 | 95,24 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,045011 | 93,31 % | 8/8 |

Se considera SVG valido aquel que cierra la etiqueta de cierre de SVG y parsea como XML. El repositorio incluye BENCHMARKS.md y accuracy-by-size.csv con metricas completas y SSIM/PSNR renderizados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 3,9 GB en 8 bits; el consumo en memoria sera del orden de esa cifra mas las activaciones, aunque no se proporciona una estimacion oficial.
- GPU recomendadas: no disponible; el modelo esta empaquetado para MLX, orientado a Apple Silicon (chips M de Apple).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar los 3,9 GB de pesos mas el contexto; no se especifica el minimo exacto.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script unlimited_svg_mlx.py incluido en el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | KL media | Top-1 | Licencia |
|---|---:|---|---:|---:|---|
| Xylolabs Unlimited-SVG-MLX-8bit | 3,92 GB | 8 bits | 0,010599 | 96,29 % | MIT |
| Xylolabs Unlimited-SVG-MLX-6bit | 3,32 GB | 6 bits | 0,011779 | 95,97 % | MIT |
| Xylolabs Unlimited-SVG-MLX-5bit | 3,01 GB | 5 bits | 0,016969 | 95,24 % | MIT |
| Xylolabs Unlimited-SVG-MLX-4bit | 2,71 GB | 4 bits | 0,045011 | 93,31 % | MIT |

No se dispone de datos de otros modelos comparables de image-to-SVG en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La evaluacion de fidelidad se limita a ocho imagenes y a 9.174 tokens SVG, por lo que las metricas KL y top-1 pueden no ser representativas de dominios muy distintos.
- La foto SVG de evaluacion se trunca a sus primeros 4.000 tokens, lo que indica que imagenes complejas pueden superar la longitud de contexto y perder detalle.
- El modelo requiere mlx-vlm 0.8.1 y el script unlimited_svg_mlx.py del repositorio; no es un modelo generico de transformers.
- Solo se documenta ejecucion en MLX (Apple Silicon); no hay soporte declarado para CUDA ni para otros runtimes.
- No se especifican idiomas soportados ni sesgos conocidos; el uso se centra en generacion de SVG y no en dialogo general.
- Riesgo de alucinacion en la reconstruccion visual: el SVG generado puede diferir de la imagen original en detalles finos; conviene validar el XML y renderizar el resultado antes de usarlo en produccion.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para conocer los cambios de conversion respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-8bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio del modelo base: https://github.com/baidu/Unlimited-SVG
- Paper tecnico en arXiv: https://arxiv.org/abs/2612.24780
- Blog del proyecto: https://Unlimited-SVG.github.io
- Benchmark Unlimited SVG Bench: https://github.com/ernie-research/Unlimited-SVG-Bench
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Cuantizacion 6 bits: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Cuantizacion 5 bits: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantizacion 4 bits: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
