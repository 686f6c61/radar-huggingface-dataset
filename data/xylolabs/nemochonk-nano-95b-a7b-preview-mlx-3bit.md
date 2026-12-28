# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de la familia Mistral 5 Nano, desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, con 95.2B parametros totales y 6.7B parametros activos por token.

La relevancia de esta version cuantizada radica en que reduce el peso del modelo base (originalmente en MXFP4) a 48.16 GB en disco, lo que permite ejecutar un modelo frontera de 95B en hardware Apple con memoria unificada, manteniendo un 92.7% de acuerdo top-1 frente a la referencia MXFP4+BF16. El modelo base soporta entrada multimodal (texto e imagen), una ventana de contexto de 1M tokens y un esfuerzo de razonamiento configurable (low/high/max).

Esta ficha describe principalmente la cuantizacion MLX 3-bit y, cuando corresponde, las caracteristicas heredadas del modelo base Mistral 5 Nano Preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Mistral 5 / Mistral Large 5 |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit MLX (esta version); el base en MXFP4; existen variantes MLX 2-bit y 4-bit de Xylolabs |
| Idiomas soportados | Aproximadamente 50 idiomas (segun model card del base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | MLX safetensors (repo de 48.2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 95.2B parametros totales y 6.7B activos, lo que reduce el coste de inferencia a niveles comparables a un modelo denso de ~7B manteniendo capacidad de modelo frontera. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens. La model card indica que Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition; no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La cuantizacion publicada por Xylolabs aplica 3 bits a los pesos del modelo base MXFP4 para MLX, con un pipeline de calibracion propio (el repo de referencia es tensix-bfp-gptq). La model card de la cuantizacion reporta metricas de fidelidad frente a la referencia nativa MXFP4+BF16: KL media de 0.0374 y acuerdo top-1 del 92.7% sobre WikiText-2, chat de Mistral v15 y prosa reservada. El modelo base conserva la capacidad de ajustar el esfuerzo de razonamiento (low/high/max) por peticion.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max; por defecto high).
- Entrada multimodal: texto e imagen como entrada, texto como salida (pipeline image-text-to-text).
- Generacion de codigo y tareas de programacion (mencionado en usos previstos del base).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extensas.
- Capacidades agenticas y de razonamiento multi-paso (recomendado descomponer tareas y definir herramientas en la model card).
- Multilingue en aproximadamente 50 idiomas, incluyendo traduccion y resumen.
- No se menciona soporte explicito de tool calling/function calling en la informacion disponible; la model card sugiere definir herramientas para flujos agenticos, pero no detalla el mecanismo.

## Casos de uso

- Ejecucion local en Apple Silicon: la cuantizacion 3-bit (48.16 GB) permite cargar el modelo en Macs con memoria unificada suficiente usando MLX y el loader Metal incluido, sin depender de GPUs NVIDIA.
- Asistentes de chat y copilotos de alta concurrencia: el modelo base, con solo 6.7B parametros activos, mantiene bajo el coste por token en cargas de produccion con muchas peticiones simultaneas.
- Generacion de codigo en pipelines de desarrollo: el base esta orientado a generacion de codigo; con esfuerzo de razonamiento alto o max se puede usar para tareas de refactorizacion y revision, siempre con validacion humana.
- Procesamiento de documentos largos: la ventana de 1M tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Flujos agenticos multi-paso: la model card recomienda descomponer tareas en pasos explicitos y definir herramientas; el contexto de 1M tokens mantiene el historial de sesiones largas.
- Analisis de imagenes con salida de texto: el pipeline image-text-to-text permite describir capturas, extraer texto de imagenes o responder preguntas sobre figuras tecnicas.
- Traduccion y resumen multilingue: cobertura de aproximadamente 50 idiomas segun el modelo base.
- Investigacion y fine-tuning local: el base se ofrece tambien para investigadores que quieran ejecutar y ajustar el modelo en local; la version MLX facilita experimentacion en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente a la referencia MXFP4+BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit | 32.48 GB | 0.2327 | 0.1762 | 0.2875 | 0.2322 | 81.5% |
| MLX 3-bit | 48.16 GB | 0.0352 | 0.0253 | 0.0518 | 0.0374 | 92.7% |
| MLX 4-bit | 56.62 GB | 0.0017 | 0.0013 | 0.0025 | 0.0018 | 98.4% |

## Requisitos de hardware

- Esta cuantizacion MLX 3-bit ocupa 48.16 GB en disco; se necesita memoria unificada disponible de al menos ese orden en Apple Silicon, mas margen para el contexto KV y el runtime de MLX.
- El modelo base en MXFP4 requiere, segun la model card, 1x H100 o 1x H200 (FP8).
- La cuantizacion esta pensada para Apple Silicon mediante ml-explore/mlx y el loader Metal incluido en el repo (mlx_mistral_large5).
- No se indican GPUs consumer NVIDIA compatibles para esta version; las variantes MLX no estan orientadas a CUDA.
- Opciones de despliegue: MLX (recomendado para esta version); el modelo base puede servirse en GPUs NVIDIA con frameworks compatibles con MXFP4, aunque no se detallan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-MLX-3bit (esta) | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs), 48.16 GB |
| NemoChonk-Nano-95B-A7B-Preview-MLX-4bit | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs), 56.62 GB, 98.4% top-1 |
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit | 95.2B / 6.7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs), 32.48 GB, 81.5% top-1 |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos frontera de tamano similar; la comparativa se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- La model card del base indica que no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- La cuantizacion a 3 bits introduce degradacion medible: 92.7% de acuerdo top-1 y KL media de 0.0374 frente a la referencia; para tareas sensibles a precision puede ser preferible la variante 4-bit (98.4% top-1).
- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas); la calidad en esos dominios no esta verificada en la informacion disponible.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento.
- El soporte de tool calling/function calling no se describe explicitamente; los flujos agenticos dependen de prompting estructurado.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en produccion.
- Esta version MLX esta restringida a Apple Silicon; no es directamente portable a CUDA.
- El contexto de 1M tokens puede requerir memoria KV considerable; no se especifica en la informacion disponible el coste de memoria por token de contexto.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante MLX 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-mlx-3bit/
- ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
