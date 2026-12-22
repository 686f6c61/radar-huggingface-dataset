# woodsonl/Qwen4-35B-Alembic-v1-NVFP4

## Resumen

Qwen4-35B-Alembic-v1-NVFP4 es una version cuantizada en NVFP4 del modelo xero0000/Qwen4-35B-Alembic-v1, un fine-tune especializado en kernels de GPU e inferencia de LLM construido sobre el backbone de Qwen/Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario woodsonl con licencia Apache 2.0.

La relevancia de esta ficha radica en que combina el fine-tune de Alembic con una cuantizacion NVFP4 (W4A4 en los expertos enrutados y FP8 E4M3 en la tabla de embeddings n-gram PLE de 20.500 millones de parametros), reduciendo el peso total a 46,9 GB (43,7 GiB). La cuantizacion se realizo con NVIDIA Model Optimizer y mantiene la misma nomenclatura de tensores y layout que el checkpoint de referencia nvidia/Qwen4-35B-NVFP4, lo que facilita su despliegue en vLLM o SGLang con soporte de Qwen4 y precision mixta ModelOpt.

El modelo esta pensado para cargas de trabajo de generacion de codigo, kernels de GPU y sistemas, con soporte de modo de razonamiento (thinking mode) y un esfuerzo de razonamiento configurable. Su uso requiere GPU de clase Blackwell para aprovechar los kernels nativos FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion, Gated DeltaNet, hyper-connections y MTP head; backbone Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (grupo 16); FP8 E4M3 en tabla PLE n-gram; BF16 en atencion, Gated DeltaNet, expertos compartidos, router, hyper-connections, vision tower, MTP head, embeddings y `lm_head`; sin cuantizacion de KV-cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB / 43,7 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, que incorpora atencion, Gated DeltaNet, hyper-connections y una cabeza MTP (Multi-Token Prediction). Sobre ese backbone, xero0000 publico Alembic-v1 como un LoRA de rango 64 (lora-peft, alpha 128) especializado en kernels de GPU e inferencia de LLM. El proceso de construccion de esta version NVFP4 consistio en fusionar los 604 pares de adaptadores en los pesos BF16 base a escala 2.0 (verificado contra el GGUF Q8_0 de Alembic en `ple.value_proj`), y posteriormente cuantizar con NVIDIA Model Optimizer mediante `hf_ptq.py` con calibracion por capas.

La calibracion utilizo 512 muestras de 2.048 tokens del conjunto por defecto `cnn_nemotron_v2_mix` (cnn_dailymail mas los splits de stem, chat, math y code de nvidia/Nemotron-Post-Training-Dataset-v2). Los expertos enrutados (40 capas x 256 expertos) se cuantizaron a NVFP4 W4A4 con grupo 16, usando escalas de peso derivadas de un barrido MSE de escalas FP8 y escalas de entrada por max calibration. La tabla de embeddings n-gram PLE (20.500 millones de parametros) se cuantizo a FP8 E4M3 con una escala por tensor (amax / 448) dividida en 128 shards. El resto de componentes permanece en BF16. No se aplico cuantizacion a la KV-cache.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Razonamiento con modo de pensamiento (thinking mode) y esfuerzo de razonamiento configurable (`reasoning_effort="high"` para kernels y sistemas, `"low"` para bucles rapidos de codigo).
- Especializacion en kernels de GPU e inferencia de LLM heredada del fine-tune Alembic-v1.
- Generacion de codigo y tareas de sistemas, segun la especializacion declarada del fine-tune.
- Capacidades multimodales potenciales por la presencia de vision tower en la arquitectura, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Plantilla de chat incluida (`chat_template.jinja`) con parametros de muestreo recomendados: `temperature=0.6`, `top_p=0.95`, `top_k=20`; no usar decodificacion greedy con thinking mode.

## Casos de uso

- Generacion y optimizacion de kernels de GPU: el modelo esta especializado en kernels y sistemas, por lo que puede usarse para proponer implementaciones CUDA/Triton y revisar codigo de bajo nivel con `reasoning_effort="high"`, aprovechando el modo de razonamiento para tareas de alta complejidad tecnica.
- Asistencia en inferencia de LLM en produccion: dado su enfoque en inferencia de LLM, es adecuado para generar configuraciones de despliegue, diagnosticar cuellos de botella y proponer optimizaciones en pipelines de serving con vLLM o SGLang.
- Bucles rapidos de desarrollo de codigo: con `reasoning_effort="low"` y los parametros de muestreo recomendados, el modelo ofrece respuestas agiles para autocompletado, refactorizacion y revision de codigo en editores e IDE.
- Despliegue de alto rendimiento en GPU Blackwell: al usar NVFP4 con kernels nativos FP4, el modelo reduce el peso a 46,9 GB y permite servir un MoE de 35B en una unica GPU de clase Blackwell con vLLM o SGLang y soporte ModelOpt mixed-precision.
- Conversaciones tecnicas multi-turno con contexto largo: la ventana de 131.072 tokens permite mantener sesiones extensas de depuracion o analisis de repositorios completos sin truncar el historial.
- Evaluacion comparativa de cuantizacion: al compartir layout de tensores con nvidia/Qwen4-35B-NVFP4, sirve como referencia para validar errores de reconstruccion y calidad de cuantizacion en pipelines propios de PTQ.
- Integracion como base para fine-tunes posteriores: al estar bajo Apache 2.0 y en formato safetensors, puede reutilizarse como punto de partida para adaptaciones LoRA o nuevos procesos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de xero0000/Qwen4-35B-Alembic-v1 para metodos de entrenamiento, benchmarks y limitaciones, pero no incluye cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 46,9 GB (43,7 GiB); con overhead de activaciones, KV-cache y buffers de ejecucion, se requiere una GPU con al menos 80 GB de memoria para contexto largo (no se proporciona una cifra oficial de VRAM total).
- GPU recomendadas: GPU de clase Blackwell para kernels nativos FP4 (requisito explicito de NVFP4); no se especifican modelos concretos en la informacion disponible.
- Compatibilidad con GPU consumer: no disponible; el requisito de kernels FP4 nativos apunta a GPUs profesionales Blackwell, no a consumer.
- Opciones de despliegue: vLLM o SGLang con soporte de Qwen4 y ModelOpt mixed-precision. Ejemplo oficial: `vllm serve woodsonl/Qwen4-35B-Alembic-v1-NVFP4 --max-model-len 131072`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| woodsonl/Qwen4-35B-Alembic-v1-NVFP4 | 35B / 3B | 131.072 tokens | NVFP4 W4A4 (expertos) + FP8 E4M3 (PLE) + BF16 | Apache 2.0 | Hugging Face (49 descargas) |
| nvidia/Qwen4-35B-NVFP4 | 35B / 3B (backbone Qwen4-35B) | no disponible | NVFP4 con layout de referencia | no disponible | Hugging Face (referencia NVIDIA) |
| xero0000/Qwen4-35B-Alembic-v1 | 35B / 3B | no disponible | BF16 base con LoRA rango 64 fusionable | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 original | Apache 2.0 | Hugging Face |

La diferencia clave frente a nvidia/Qwen4-35B-NVFP4 es que esta version incorpora el fine-tune Alembic (especializado en kernels e inferencia) manteniendo el mismo layout de cuantizacion, mientras que el checkpoint de NVIDIA parte del modelo base sin ese fine-tune. Frente a Alembic-v1 en BF16, esta version reduce el peso a 46,9 GB mediante cuantizacion NVFP4/FP8.

## Limitaciones y advertencias

- Requiere GPU de clase Blackwell para aprovechar los kernels nativos FP4; en hardware anterior el rendimiento o la compatibilidad pueden verse degradados.
- La cuantizacion NVFP4 W4A4 introduce error de reconstruccion en los expertos enrutados; aunque el autor verifica que el error coincide con la referencia NVIDIA, no se aportan evaluaciones de calidad downstream.
- No se recomienda decodificacion greedy con thinking mode; deben usarse los parametros de muestreo indicados (`temperature=0.6`, `top_p=0.95`, `top_k=20`).
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo de proposito general y especializado en codigo, puede generar APIs o kernels inexistentes.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base y del fine-tune original.
- El modelo tiene un uso muy bajo (49 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- El recuento de parametros no esta verificado por la plataforma; el tamano de pesos debe tomarse del repo (46,9 GB), no inferirse del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/woodsonl/Qwen4-35B-Alembic-v1-NVFP4
- Modelo base (fine-tune): https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Modelo base (backbone): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de cuantizacion NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
