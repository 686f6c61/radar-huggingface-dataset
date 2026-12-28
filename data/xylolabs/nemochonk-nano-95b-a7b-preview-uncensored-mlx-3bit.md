# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored, publicado por el usuario Xylolabs sobre el trabajo previo de hletrd. El modelo original deriva de Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition, con 95,2B parametros totales y 6,7B activos.

Este checkpoint concreto aplica cuantizacion de 3 bits a los pesos de lenguaje y mantiene los pesos de vision en BF16, reduciendo el tamano del repositorio a 48,2 GB para que pueda ejecutarse en Apple Silicon mediante la libreria MLX. La variante "Uncensored" o "abliterated" elimina parcialmente los mecanismos de rechazo del modelo base, lo que la hace relevante para investigadores que necesitan evaluar comportamientos sin filtros o desarrollar aplicaciones con politicas de contenido propias.

El modelo ofrece una ventana de contexto de 1M de tokens, entrada multimodal de texto e imagen, razonamiento configurable (low, high, max) y un tokenizer n4-v6 de aproximadamente 262k entradas. El modelo base esta pensado para desplegarse en una unica H100 o H200; esta version MLX esta orientada a equipos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral Large 5 (`mistral_large5`) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | 3 bits en pesos de lenguaje con pesos de vision en BF16 (MLX); el modelo base usa MXFP4 |
| Idiomas soportados | Aproximadamente 50 idiomas segun la model card del modelo base; la ficha de esta cuantizacion no indica un listado propio |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`, archivo `LICENSE.md` y `NOTICE`) |
| Formato de pesos | Safetensors para MLX; tokenizer `tekken.json`; incluye script `mlx_mistral_large5.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos de la familia Mistral Large 5, con 95,2B parametros totales y 6,7B activos por token. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a traves de la Nemotron Coalition, y la model card del base indica que es el primer modelo preentrenado de forma conjunta en esa iniciativa. El tokenizer es n4-v6 con un vocabulario aproximado de 262k entradas. El checkpoint emplea cuantizacion MXFP4 en el modelo base; esta version de Xylolabs aplica cuantizacion de 3 bits en MLX (3-bit + 8-bit segun la tabla de precision del autor) manteniendo los pesos de vision en BF16.

La variante Uncensored procede de hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored y el autor la describe como "abliterated", un proceso de modificacion de pesos orientado a reducir los rechazos del modelo. Las mediciones del autor sobre la variante MXFP4_MOE en GGUF comparan el comportamiento frente al base: MMLU 5-shot 83,43% vs 81,61%, GSM8K 5-shot 93,86% vs 92,65% (modo estricto), ARC-Challenge 25-shot 72,78% vs 72,10% y HellaSwag 10-shot 83,92% vs 83,78%. No se detallan en la informacion disponible los datos de entrenamiento concretos (numero de tokens, composicion del dataset, fases de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable en tres niveles: low, high (por defecto) y max.
- Entrada multimodal de texto e imagen y salida de texto (pipeline `image-text-to-text`).
- Generacion de codigo y tareas de programacion (el checkpoint incluye un flujo de inicio rapido para usarlo desde agentes de programacion).
- Matematicas y resolucion de problemas con cadenas de razonamiento (evaluado en GSM8K).
- Razonamiento agentico y de multiples pasos gracias a una ventana de contexto de 1M tokens.
- Capacidades multilingues en aproximadamente 50 idiomas segun el modelo base.
- Modo de razonamiento con etiquetas think (el autor documenta evaluaciones con el bloque de razonamiento cerrado).
- Uso de tool calling: no se detalla de forma explicita en la informacion disponible para esta cuantizacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de interacciones y documentos de producto sin truncar el contexto.
- Asistentes de programacion en local sobre Apple Silicon: con 48,2 GB de pesos y soporte MLX, puede integrarse en flujos de desarrollo en equipos Mac para autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Analisis de documentos extensos: su ventana de 1M tokens permite procesar informes, libros tecnicos o expedientes completos en una sola llamada, apto para resumen y extraccion de datos.
- Procesamiento multimodal de documentos: al aceptar imagenes, puede extraer informacion de capturas, diagramas y documentos escaneados junto con texto.
- Investigacion sobre comportamiento de modelos: la version Uncensored permite estudiar las diferencias de comportamiento frente al modelo alineado, util para analisis de seguridad y evaluacion de sesgos.
- Despliegue de bajo coste en produccion: con 6,7B parametros activos, el coste de inferencia por token es bajo en cargas de alto volumen, como resumen y traduccion automatica en aproximadamente 50 idiomas.

## Benchmarks y rendimiento

Resultados proporcionados por el autor, evaluados en GGUF MXFP4_MOE con llama.cpp, decodificacion greedy (`temperature=0`), `reasoning_effort="low"`, bloque think cerrado y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

Fidelidad de la cuantizacion MLX-3bit frente al checkpoint original de Mistral, medida en WikiText-2, Mistral v15 chat y texto reservado (160 x 512 tokens):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 0,07734 | 0,07160 | 0,06119 | 0,09922 | 89,11% |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 48,2 GB, por lo que se requiere memoria unificada o RAM suficiente para cargar los pesos completos mas un margen para KV cache y activaciones; no se publica una cifra exacta de memoria en uso.
- Orientado a equipos Apple Silicon (la libreria es MLX); se ejecuta con `mlx` y `mistral-common` instalados.
- El modelo base Mistral 5 Nano Preview esta disenado para una unica H100 o H200; esta cuantizacion de 3 bits esta pensada para hardware de escritorio de Apple, no para GPUs NVIDIA.
- No cabe en GPUs de consumo convencionales (24 GB) por el tamano de los pesos (48,2 GB).
- Opciones de despliegue: MLX con el script incluido `mlx_mistral_large5.py` y `tekken.json`; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para esta cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit | 95,2B totales / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Disponible, 57 descargas |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B totales / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Modelo base de esta cuantizacion |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | Texto e imagen | Mistral 5 Ecosystem Open-Weight | Modelo base original (MXFP4) |

Las tres variantes comparten arquitectura y contexto; difieren en la cuantizacion (3 bits MLX frente a MXFP4) y en el ajuste de pesos para eliminar rechazos. No se dispone de comparativas con modelos de otros proveedores en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo generativo de lenguaje, puede producir informacion falsa; la model card del base lo desaconseja para diagnostico medico, asesoria legal o decisiones de alto impacto sin revision humana.
- Sesgos: no se documentan en la informacion disponible los sesgos concretos; el proceso de "abliteration" puede alterar la distribucion de respuestas y no garantiza ausencia de sesgos.
- La variante Uncensored reduce los rechazos, lo que implica menor control de contenido y mayor responsabilidad en la aplicacion cliente para filtrar salidas.
- Impacto de la cuantizacion: se observa un descenso de 1,82 pp en MMLU y de hasta 9,78 pp en GSM8K flex respecto al base; la fidelidad frente al checkpoint original (Mean KL 0,07734, Top-1 89,11%) indica perdida de precision no trivial en 3 bits.
- En la evaluacion de GSM8K la metrica Flex cae de 91,51% a 81,73%, lo que sugiere mayor fragilidad en el razonamiento matematico con formatos flexibles.
- Soporte de idiomas: la model card indica aproximadamente 50 idiomas para el base, pero no hay listado verificable para esta cuantizacion.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License puede imponer condiciones al uso comercial; es necesario revisar `LICENSE.md` y `NOTICE` antes de productos en produccion.
- Disponibilidad: solo 57 descargas y 0 likes, lo que sugiere que la cuantizacion no ha sido ampliamente validada por la comunidad; el script de carga depende de `mlx` y `mistral-common`, versiones concretas de ambas.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base de la cuantizacion: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks de la cuantizacion: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/resolve/main/BENCHMARKS.md
- Grafico de divergencia KL: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo Top-1: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/LICENSE.md
- Aviso legal (NOTICE): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/NOTICE
- Pagina de Mistral AI en Hugging Face: https://huggingface.co/mistralai
