# Xylolabs/LingSante-3.1-air-VL-NVFP4

## Resumen

LingSante-3.1-air-VL-NVFP4 es una cuantizacion NVFP4 del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) con vision, disenado para tareas de image-text-to-text, que ha sido comprimido a 4 bits (FP4 E2M1) manteniendo en BF16 las partes criticas para la calidad. El resultado ocupa 76,08 GB en disco, lo que permite servirlo en hardware mas modesto que el checkpoint BF16 original.

La relevancia de esta ficha radica en que es una cuantizacion agresiva pero selectiva: solo se cuantizan las proyecciones de los expertos enrutados del MoE (61.440 proyecciones en las capas 2 a 41), mientras que el encoder de vision, el proyector, las capas densas, la atencion (KDA y Gated MLA), los expertos compartidos, los routers, los embeddings y el `lm_head` se mantienen en BF16 sin perdida. El autor reporta una reduccion del 56,56 % en el error cuadratico de Hessian frente a RTN (round-to-nearest) en la calibracion.

El modelo base tiene 124.848.460.496 parametros totales segun los safetensors, y esta disponible bajo licencia MIT, lo que facilita su uso comercial. La cuantizacion esta pensada para ejecutarse con vLLM y `--trust-remote-code`, usando el formato `compressed-tensors` con `nvfp4-pack-quantized`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con atencion KDA y Gated MLA (familia bailing_moe_v3_vl) |
| Parametros totales | 124.848.460.496 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) con escalas FP8 E4M3; resto en BF16; soporta ejecucion W4A16 y W4A4 |
| Idiomas soportados | no disponible (calibracion bilingue segun el autor, idiomas concretos no especificados) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, `compressed-tensors` nvfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia `bailing_moe_v3_vl`. La arquitectura combina atencion KDA (Kernelized Differential Attention) y Gated MLA (Multi-head Latent Attention), con 512 expertos enrutados por capa en las capas 2 a 41, ademas de expertos compartidos y routers. Incluye un encoder de vision (`model.visual.*`) con 333 tensores y un proyector, lo que habilita la entrada de imagenes junto con texto.

Esta version concreta no reentrena el modelo: es una cuantizacion post-entrenamiento. El proceso aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque de 16 columnas, shrinkage empirico de Bayes ponderado por aciertos para expertos con pocos datos, refit Gauss-Seidel de escalas FP8 E4M3 y descenso por coordenadas E2M1. La calibracion se realiza sobre 128 x 1024 tokens bilingues limpios, con cero solapamiento de 48 caracteres respecto a los textos de evaluacion. Se unifican las escalas globales por experto de `gate_proj` y `up_proj` para compatibilidad exacta con FusedMoE de vLLM, y se calibran tensores `input_global_scale` por proyeccion para soportar tanto W4A16 como W4A4.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y generacion de codigo (heredado del modelo base, no verificado en esta cuantizacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el autor menciona calibracion bilingue, pero no detalla los idiomas.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia visual conversacional: el modelo acepta imagenes y texto, por lo que puede usarse en interfaces de chat que respondan a capturas de pantalla, diagramas o fotografias, manteniendo el encoder de vision en BF16 para preservar la calidad perceptiva.
- Despliegue en servidores con VRAM limitada: al ocupar 76,08 GB en FP4 en lugar del checkpoint BF16, permite servir un modelo de 124.000 millones de parametros en configuraciones multi-GPU mas economicas mediante vLLM.
- Procesamiento de documentos con imagen: extraccion y descripcion de contenido visual en pipelines de digitalizacion, aprovechando la parte multimodal intacta.
- Investigacion en cuantizacion: sirve como referencia reproducible para comparar W4A16 frente a W4A4 y frente a RTN, con metricas KL y top-1 publicadas.
- Evaluacion de calidad de cuantizacion en produccion: los datos de KL y top-1 por conjunto (WikiText-2, Chat, Held-out) permiten estimar la degradacion esperada antes de adoptar el modelo.
- Prototipado de asistentes multimodales bajo licencia MIT: al ser permisiva, facilita pruebas comerciales sin restricciones de licencia del modelo base cuantizado.

## Benchmarks y rendimiento

Datos de la model card, medidos frente al checkpoint BF16 completo (KL menor es mejor; top-1 mayor es mejor):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 76,08 GB | 0,072730 | 91,38 % | 0,023648 | 95,23 % | 0,035247 | 93,47 % | 0,043875 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 76,08 GB | 0,136103 | 88,28 % | 0,041655 | 93,42 % | 0,065250 | 90,42 % | 0,081002 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 76,08 GB | 0,086580 | 90,92 % | 0,030016 | 94,08 % | 0,045153 | 91,75 % | 0,053916 | - |
| RTN NVFP4 mismo tamano (W4A4) | 76,08 GB | 0,147897 | 87,73 % | 0,047137 | 92,84 % | 0,075950 | 89,33 % | 0,090328 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso ocupa 76,08 GB; con overhead de activaciones y cache KV, se recomienda al menos 96-100 GB de VRAM para W4A16, y algo mas para W4A4.
- GPU recomendadas: configuraciones multi-GPU con A100 80 GB (2 unidades), H100 80 GB (2 unidades) o H200. Una sola GPU de 80 GB no es suficiente para el checkpoint completo.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB); requeriria varias GPUs o particionado, no documentado.
- Opciones de despliegue: vLLM con `--trust-remote-code` (comando indicado en la model card). Otros motores (llama.cpp, Ollama, TGI) no estan documentados para este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-NVFP4 (este) | 124,85 B | no disponible | NVFP4 safetensors | MIT | Hugging Face |
| inclusionAI/LingSante-3.1-air-VL (base) | 124,85 B | no disponible | BF16 safetensors | MIT | Hugging Face |
| RTN NVFP4 mismo tamano | 124,85 B | no disponible | NVFP4 safetensors | no disponible | referencia en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,043875 en W4A16 y 0,081002 en W4A4 frente a BF16, con caidas de top-1 de hasta ~3 puntos en W4A4.
- Solo se han cuantizado las proyecciones de expertos enrutados; el resto en BF16 implica que el ahorro de memoria es parcial respecto a una cuantizacion completa.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.
- Riesgo de alucinacion: no cuantificado en esta ficha; el modelo base no documenta mitigaciones especificas.
- Limitaciones de contexto e idioma: no disponibles; la calibracion se describe como bilingue sin especificar idiomas.
- Licencia MIT permisiva, pero conviene verificar las condiciones del modelo base inclusionAI/LingSante-3.1-air-VL por si impone restricciones adicionales.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio; auditar antes de usar en produccion.
- El formato NVFP4 limita la portabilidad a motores que soporten `compressed-tensors` nvfp4-pack-quantized.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio del modelo)
