# Xylolabs/LingSante-3.1-flash-NVFP4

## Resumen

LingSante-3.1-flash-NVFP4 es una version cuantizada en formato NVFP4 del modelo inclusionAI/LingSante-3.1-flash, publicada por Xylolabs. Se trata de un checkpoint derivado (no de un modelo nuevo) que aplica cuantizacion de 4 bits con el esquema `compressed-tensors` `nvfp4-pack-quantized` (grupo de 16, FP4 E2M1) sobre las proyecciones de los expertos enrutados de una arquitectura MoE hibrida denominada `bailing_hybrid`. El objetivo es reducir el peso del checkpoint para su despliegue en hardware con soporte de FP4 (por ejemplo, GPUs Blackwell), manteniendo la fidelidad respecto al checkpoint FP8 original.

La cuantizacion se ha realizado con OBS/GPTQ y afecta a las capas MoE enrutadas (capas 4 a 71 mas la capa MTP 72), que pasan a W4A16 y W4A4. Las capas densas 0 a 3, los modulos de atencion, los expertos compartidos, los routers, las normas, los embeddings y `lm_head` se mantienen en BF16. El repositorio ocupa 345,6 GB y se distribuye bajo licencia MIT, heredada del modelo base.

Su relevancia practica es doble: por un lado, ofrece una alternativa de cuantizacion con perdida medida y documentada frente a una cuantizacion RTN del mismo tamano; por otro, valida el flujo de despliegue de modelos MoE de gran tamano en precision FP4 sobre hardware moderno. No obstante, la ausencia de especificaciones del modelo base en la informacion disponible limita el detalle sobre arquitectura, contexto e idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (`bailing_hybrid`, `moe`) con capa MTP; transformer con expertos enrutados y compartidos |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, grupo 16, FP4 E2M1); variantes W4A16 y W4A4 en expertos enrutados; BF16 en capas densas, atencion, expertos compartidos, routers, normas, embeddings y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); existe version GGUF en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/LingSante-3.1-flash, una arquitectura MoE hibrida identificada en los tags como `bailing_hybrid` y `bailing`, con una capa MTP (multi-token prediction) adicional en la posicion 72. Los expertos enrutados se distribuyen en las capas 4 a 71 y en la capa MTP; las capas 0 a 3 son densas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de este checkpoint es el metodo de cuantizacion: se aplica OBS/GPTQ (cuantizacion con compensacion de error por bloques) en lugar de round-to-nearest (RTN) sobre las proyecciones de los expertos, con granularidad de grupo 16 en FP4 E2M1. Las medidas de fidelidad se realizaron en NVIDIA H200 con PyTorch y `transformers`, cargando los shards de expertos desde RAM del host y emulando W4A4 por software en SM90. La comparacion frente a una cuantizacion RTN del mismo tamano muestra mejoras consistentes en KL y en tasa de acuerdo top-1.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidad especial: prediccion multi-token (capa MTP 72) integrada en la arquitectura.
- Capacidad especial: cuantizacion FP4 con soporte para inferencia W4A16 y W4A4.
- Capacidad especial: vision o audio: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamano en GPUs con soporte FP4: el checkpoint permite servir el modelo en precision de 4 bits con un peso de 345,6 GB, reduciendo el coste de memoria frente al checkpoint FP8/BF16 y manteniendo un KL medio de 0,027 (W4A16) o 0,050 (W4A4) frente al FP8 de referencia.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio incluye CSV y graficas de KL y top-1 por tamano, utiles para investigar el impacto de OBS/GPTQ frente a RTN en modelos MoE.
- Servicio de generacion de texto conversacional: el tag `conversational` y el pipeline `text-generation` lo hacen adecuado para asistentes de chat, siempre que el hardware soporte el peso del checkpoint.
- Integracion en pipelines de transformers: al usar `library_name: transformers` y pesos safetensors con `custom_code`, puede cargarse directamente en entornos PyTorch que soporten `compressed-tensors` y FP4.
- Inferencia con expertos en streaming desde RAM: el flujo de benchmark documentado (carga de shards de expertos desde RAM del host) sirve como referencia para despliegues con memoria GPU limitada.
- Uso como base para cuantizaciones derivadas: al estar bajo MIT y publicarse el manifiesto y los scripts de cuantizacion, puede reutilizarse para generar variantes GGUF u otros formatos.
- Investigacion sobre arquitecturas MoE hibridas con MTP: la capa MTP 72 permite estudiar decodificacion especulativa o prediccion multi-token en modelos cuantizados.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al checkpoint FP8 de referencia deconvolucionado a BF16, medidas en NVIDIA H200 sobre WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 345,53 GB | 0,039235 | 95,02% | 0,017114 | 95,78% | 0,024458 | 94,26% | 0,026936 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 345,53 GB | 0,075445 | 92,91% | 0,028101 | 94,25% | 0,045484 | 91,88% | 0,049677 | 39/40 (33/33 + 6/7) |
| Same-size RTN NVFP4 (W4A16) | 345,53 GB | 0,042818 | 94,69% | 0,021231 | 95,15% | 0,029897 | 93,49% | 0,031315 | no disponible |
| Same-size RTN NVFP4 (W4A4) | 345,53 GB | 0,078658 | 92,51% | 0,032126 | 94,05% | 0,051130 | 91,66% | 0,053971 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 345,53 GB en disco; a titulo orientativo, la carga completa en memoria requiere del orden de 346 GB de VRAM o de una combinacion de VRAM y RAM del host con streaming de expertos, segun el flujo documentado.
- GPU recomendadas: NVIDIA H200 (usada en los benchmarks); GPUs con soporte nativo de FP4 (Blackwell) para aprovechar W4A4; el modo W4A16 puede ejecutarse en hardware SM90 con kernels adecuados.
- Cabe en consumer GPU: no, por el tamano del checkpoint (345,53 GB), salvo despliegues con offload a RAM del host o sharding entre varias GPUs.
- Opciones de despliegue: `transformers` con soporte de `compressed-tensors`; existe una version GGUF publicada por el mismo autor para llama.cpp/Ollama; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible. Los benchmarks solo reportan KL y top-1, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingSante-3.1-flash-NVFP4 (W4A16) | no disponible | no disponible | Mean KL 0,026936; top-1 95,02% en WikiText-2 | MIT | Hugging Face |
| LingSante-3.1-flash-NVFP4 (W4A4) | no disponible | no disponible | Mean KL 0,049677; top-1 92,91% en WikiText-2 | MIT | Hugging Face |
| Same-size RTN NVFP4 (W4A16) | no disponible | no disponible | Mean KL 0,031315; top-1 94,69% en WikiText-2 | no disponible | referencia interna del autor |
| Same-size RTN NVFP4 (W4A4) | no disponible | no disponible | Mean KL 0,053971; top-1 92,51% en WikiText-2 | no disponible | referencia interna del autor |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una cuantizacion del modelo base, hereda los sesgos de inclusionAI/LingSante-3.1-flash, que no se documentan en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la cuantizacion introduce un KL medio de 0,027 (W4A16) a 0,050 (W4A4) frente al FP8, lo que implica pequenas desviaciones en la distribucion de salida.
- Limitaciones de contexto o idioma: no disponibles; no se especifican ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: MIT, permisiva para uso comercial; deben respetarse los avisos de LICENSE y NOTICE del repositorio.
- Caveat para produccion: el checkpoint requiere kernels y librerias que soporten `compressed-tensors` y NVFP4 (grupo 16, FP4 E2M1); W4A4 en SM90 se emula por software, con la penalizacion de rendimiento que ello conlleva.
- Caveat para produccion: el modelo usa `custom_code` en transformers, por lo que la carga requiere `trust_remote_code=True`.
- Caveat para produccion: el tamano del repositorio (345,6 GB) exige infraestructura de almacenamiento y memoria considerable; el despliegue en una sola GPU solo es viable en aceleradores de gran memoria o mediante streaming de expertos desde RAM.
- Caveat para produccion: el recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- Caveat para produccion: las metricas publicadas son de fidelidad de cuantizacion, no de calidad de tarea; no sustituyen a una evaluacion de benchmarks en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Revision upstream citada: https://huggingface.co/inclusionAI/LingSante-3.1-flash/tree/7a6274439e29a425e62f0189dee2b4068ced0301
- Version GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
- CSV de precision por tamano (referenciado en la model card): accuracy-by-size.csv dentro del repositorio del modelo
- Manifiesto (referenciado en la model card): MANIFEST dentro del repositorio del modelo
