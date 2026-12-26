# Xylolabs/gemma-4-26B-A4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-26B-A4B-it-NVFP4 es una version cuantizada en NVFP4 de google/gemma-4-26B-A4B-it, un modelo multimodal de tipo image-text-to-text con arquitectura Gemma 4 y mezcla de expertos (A4B indica 4B parametros activos sobre un total de 26B). El checkpoint original procede de Google y este reempaquetado lo publica la organizacion Xylolabs, orientado a despliegue eficiente en vLLM sobre hardware NVIDIA.

La relevancia principal de esta variante es el ahorro de memoria: los pesos en formato compressed-tensors ocupan 17,14 GB frente a los pesos en BF16 del modelo original. La cuantizacion se aplica con NVFP4 para los expertos, FP8 por fila para la atencion y el MLP denso, y mantiene BF16 para vision, embeddings, la cabeza de salida y los routers, de modo que se conserva la precision en los modulos mas sensibles.

El checkpoint esta publicado el 13 de diciembre de 2026, actualizado el 25 de diciembre de 2026, con licencia Apache 2.0 y 321 descargas registradas. El repositorio ocupa 34,1 GB en total y los metadatos del Hub indican 14.386.943.566 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 con mezcla de expertos (MoE) y torre de vision; pipeline image-text-to-text |
| Parametros totales | 26B nominales; 14.386.943.566 segun metadatos del Hub |
| Parametros activos | 4B (denominacion A4B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de vLLM (max-model-len); no se documenta un limite maximo especifico en la informacion disponible |
| Tipos de cuantizacion | NVFP4 grupo-16 en expertos, FP8 por fila en atencion y MLP denso, BF16 en vision, embeddings, cabeza de salida y routers |
| Idiomas soportados | No disponible (la model card menciona evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (17,14 GB de pesos cuantizados) |
| Tamano del repositorio | 34,1 GB |
| Modelo base | google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-26B-A4B-it: un transformer multimodal con mezcla de expertos, torre de vision y capacidad de recibir imagenes y texto para generar texto. La denominacion A4B indica que, de los aproximadamente 26.000 millones de parametros totales, se activan unos 4.000 millones por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano.

La intervencion de Xylolabs es exclusivamente de cuantizacion post-entrenamiento. El checkpoint se obtiene del original mediante tecnicas de compressed-tensors: los expertos se comprimen en NVFP4 con grupos de 16 elementos, las capas de atencion y el MLP denso pasan a FP8 por fila y los modulos mas sensibles (vision, embeddings, cabeza de salida ligada y routers) permanecen en BF16. El 25 de diciembre de 2026 se publico un changelog que cambia el MLP denso de NVFP4 a FP8 (0,23 GB adicionales) y recalibra los expertos con el token de inicio del modelo. No se detallan en la model card datos del entrenamiento original: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instrucciones (sufijo -it).
- Procesamiento multimodal de imagen y texto, con salida de texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo y matematicas, al heredar las capacidades del modelo Gemma 4 base.
- Capacidades multilingues: la evaluacion publicada cubre ingles y coreano; el resto de idiomas no se documenta.
- Despliegue en vLLM mediante cuantizacion compressed-tensors, con soporte de endpoints compatibles (tag endpoints_compatible).
- Compatibilidad con batching y `--max-num-batched-tokens` en vLLM para cargas concurrentes.
- Uso con agentes de programacion: la propia model card incluye un prompt de inicio rapido para automatizar el despliegue en vLLM.
- No se documentan de forma explicita tool calling, function calling ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: con una ventana de hasta 32.768 tokens y entrada de imagen, el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos escaneados para resolver incidencias.
- Extraccion de informacion de documentos escaneados: clasificacion y resumen de facturas, formularios o justificantes en pipelines por lotes, aprovechando que los pesos NVFP4 reducen la memoria necesaria en produccion.
- Asistentes visuales en movilidad o devices edge con GPU: al ocupar 17,14 GB de pesos cuantizados, puede ejecutarse en estaciones compactas tipo NVIDIA DGX Spark, segun el ejemplo de vLLM de la ficha.
- Generacion de codigo asistida en IDE: el modelo base Gemma 4 mantiene capacidad de codigo y conversacion; la cuantizacion permite servirlo con latencia baja en una GPU de un solo nodo.
- Analisis de imagenes tecnicas en soporte de ingenieria: lectura de esquemas, fotografias de componentes o graficos de telemetria y respuesta textual estructurada.
- Chatbot multilingue en atencion publica: para ingles y coreano existe medicion de fidelidad frente a BF16 (96,62 % y 96,57 % de top-1), y el modelo puede cubrir otros idiomas con la limitacion de que no se han documentado evaluaciones.
- Pipeline de CI/CD con verificacion de calidad: la publicacion incluye metricas KL y top-1 frente a BF16, por lo que un equipo puede comparar su propio caso de uso antes de poner el modelo en produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente al modelo BF16, medidas en fp32 sobre NVIDIA H200. Cada celda muestra KL y acuerdo top-1:

| Metrica | Tamano | Respuestas propias | Ingles | Coreano | WikiText-2 | Held-out |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 17,14 GB | 0,02561 / 96,60 % | 0,02574 / 96,62 % | 0,02550 / 96,57 % | 0,04690 / 93,36 % | 0,03360 / 94,46 % |

No se publican resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 17,14 GB solo para pesos cuantizados; en vLLM conviene reservar overhead de KV cache y activaciones. La orden de ejemplo usa `--gpu-memory-utilization 0.8`.
- GPUs recomendadas: NVIDIA H200 y DGX Spark aparecen como plataformas de referencia en la ficha; NVFP4 es un formato de NVIDIA, por lo que se espera soporte en arquitecturas Hopper y posteriores con kernels compatibles.
- En GPU de consumo: no se documenta soporte en RTX 4090 u otras consumer GPU en la informacion disponible.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1031 o superior con `--quantization compressed-tensors`. La model card apunta ademas al repositorio vllm-project/vllm y a endpoints compatibles.
- Orden de referencia:

```bash
vllm serve Xylolabs/gemma-4-26B-A4B-it-NVFP4 --quantization compressed-tensors --max-model-len 32768 --max-num-batched-tokens 4096 --gpu-memory-utilization 0.8
```

- Latencia y throughput: no disponibles en la informacion proporcionada. En DGX Spark (memoria compartida GPU/CPU) la orden de ejemplo omite `--gpu-memory-utilization` segun la propia ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-NVFP4 | 26B totales, 4B activos (14,39B en metadatos del Hub) | 32.768 tokens en la config de ejemplo | NVFP4 expertos, FP8 atencion/MLP, BF16 resto; 17,14 GB | Apache 2.0 | Hugging Face, 321 descargas |
| google/gemma-4-26B-A4B-it (BF16) | 26B totales, 4B activos | No disponible en esta ficha | Sin cuantizar (BF16) | Apache 2.0 | Hugging Face, checkpoint upstream |
| Otras variantes cuantizadas del mismo base | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

La comparativa se limita al modelo original y a esta variante NVFP4 porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La unica diferencia documentada es el formato de cuantizacion y el consiguiente ahorro de memoria, con una perdida acotada en KL y top-1 frente al checkpoint BF16.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo base de terceros, los sesgos del original se trasladan a la version cuantizada.
- Riesgo de alucinacion: no se ofrecen tasas de alucinacion; la cuantizacion introduce una divergencia medible frente a BF16 (KL de 0,025 en respuestas propias, 0,047 en WikiText-2), por lo que no es equivalente bit a bit al modelo original.
- Contexto: la configuracion de ejemplo limita a 32.768 tokens y no se especifica si el modelo soporta ventanas mayores.
- Idiomas: solo hay evaluacion documentada para ingles y coreano; el rendimiento en castellano u otros idiomas no esta medido en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base original antes de distribuir artefactos derivados.
- Hardware: NVFP4 depende de kernels y GPUs NVIDIA compatibles; en equipos sin soporte de NVFP4 o con memoria compartida GPU/CPU hay que revisar el despliegue, como indica la propia ficha con la opcion `--gpu-memory-utilization`.
- Ecosistema: ha sido publicado hace 12 dias (creado el 13 de diciembre de 2026) y cuenta con 0 likes, por lo que la validacion de la comunidad es baja.
- No se documentan capacidades de tool calling ni de modo de razonamiento; conviene validarlas antes de disenar flujos de agentes con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guia de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/accuracy-by-size.csv
- Grafico KL: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico top-1: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/NOTICE
