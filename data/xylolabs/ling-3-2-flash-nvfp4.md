# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una cuantizacion en formato NVFP4 del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por Xylolabs. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con capacidad de vision y lenguaje, orientado a tareas de image-text-to-text, generacion de texto y conversacion. La cuantizacion emplea el formato NVFP4 (FP4 E2M1 con grupos de 16) mediante la libreria compressed-tensors y el algoritmo OBS/GPTQ, lo que reduce el peso del repositorio a 346,5 GB frente al checkpoint original en FP8/BF16.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada a 4 bits del modelo base, manteniendo las capas criticas (encoder de vision, proyecciones densas, atencion, routers, embeddings y lm_head) en BF16 para preservar la precision. El modelo esta pensado para despliegue en hardware NVIDIA de ultima generacion (H200, SM90 en adelante) con soporte de vLLM.

La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de produccion, siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con encoder de vision y proyector |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (arquitectura MoE, pero no se indica el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16), W4A16 y W4A4; capas criticas en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized); tambien disponible en GGUF |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.2-flash, un modelo MoE multimodal con arquitectura bailing_moe_v3_vl. La version NVFP4 cuantiza las proyecciones de los expertos enrutados de las capas 4 a 71 y la capa MTP 72, mientras que las 333 tensores del encoder de vision y del proyector, las capas densas 0 a 3, los modulos de atencion, los expertos compartidos, los routers, las normas, los embeddings y el lm_head permanecen en BF16. La cuantizacion se realizo con el algoritmo OBS/GPTQ sobre el checkpoint FP8 del modelo base (revision e3042e5f03c6).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el uso de NVFP4 con cuantizacion por grupos de 16 y la preservacion selectiva de capas criticas en BF16, lo que permite reducir el tamano del modelo sin degradar significativamente la calidad. Se ofrecen dos variantes de cuantizacion: W4A16 (pesos a 4 bits, activaciones a 16 bits) y W4A4 (pesos y activaciones a 4 bits), con la primera mostrando mejor fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y comprension de imagen-texto (pipeline image-text-to-text).
- Capacidad multimodal: procesamiento de imagenes junto con texto mediante encoder de vision y proyector.
- Soporte de arquitectura MoE con expertos enrutados y expertos compartidos.
- Capacidad de generacion de codigo y matematicas (inferida de la categoria general del modelo base, no confirmada en la documentacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno que incluyan imagenes (capturas de pantalla, fotos de productos) gracias a su pipeline image-text-to-text, integrandose en sistemas de soporte que requieran interpretar contenido visual junto con texto.
- Generacion de descripciones y analisis de imagenes en produccion: el encoder de vision en BF16 preserva la precision para tareas de captioning, moderacion de contenido visual o extraccion de informacion de documentos escaneados.
- Despliegue en infraestructura NVIDIA de ultima generacion: al estar cuantizado en NVFP4 y soportado por vLLM, es adecuado para servir el modelo en GPUs H200 o superiores, reduciendo el consumo de memoria frente al checkpoint FP8 original.
- Investigacion en cuantizacion de modelos MoE: las metricas de KL y top-1 agreement publicadas permiten evaluar el impacto de la cuantizacion NVFP4 frente a RTN y al checkpoint FP8 de referencia, sirviendo como base para estudios de compresion.
- Fine-tuning o adaptacion con LoRA: al mantener las capas criticas en BF16 y ofrecer version GGUF, el modelo puede adaptarse a dominios especificos con tecnicas de bajo rango sobre las capas no cuantizadas.
- Evaluacion comparativa de formatos: la disponibilidad de variantes W4A16 y W4A4 permite a equipos de infraestructura medir el trade-off entre latencia y calidad para decidir el formato de despliegue.
- Integracion en pipelines de CI/CD para generacion de codigo asistida: si el modelo base soporta generacion de codigo (no confirmado en la documentacion), la version cuantizada permitiria desplegar asistentes de codigo en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Los datos publicados comparan la cuantizacion NVFP4 de Xylolabs frente a una cuantizacion RTN del mismo tamano, medidos en NVIDIA H200 (PyTorch, transformers, streaming de shards de expertos desde RAM del host; W4A4 emulado por software en SM90) contra el checkpoint FP8 de referencia deconvolucionado a BF16.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22% | 0,022749 | 94,79% | 0,031596 | 93,62% | 0,034972 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97% | 0,038394 | 93,67% | 0,058078 | 91,32% | 0,064940 | 40/40 (33/33 + 7/7) |
| RTN NVFP4 mismo tamano (W4A16) | 346,44 GB | 0,058840 | 93,81% | 0,030728 | 93,99% | 0,037964 | 93,26% | 0,042511 | - |
| RTN NVFP4 mismo tamano (W4A4) | 346,44 GB | 0,107260 | 91,63% | 0,045659 | 92,23% | 0,060534 | 91,14% | 0,071151 | - |

La variante W4A16 de Xylolabs obtiene un Mean KL de 0,034972 frente a 0,042511 de RTN, y un top-1 medio superior en las tres metricas. La variante W4A4 muestra mayor degradacion (Mean KL 0,064940) pero sigue mejorando a RTN (0,071151). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 346,5 GB en disco; en inferencia se requiere cargar los pesos cuantizados, por lo que se necesita al menos una GPU con ~350 GB de memoria o un sistema multi-GPU. No se dispone de una estimacion oficial de VRAM en la documentacion.
- GPU recomendadas: NVIDIA H200 (utilizada para las mediciones de accuracy); se requiere arquitectura SM90 o superior para NVFP4 nativo (W4A4 emulado por software en SM90 segun la model card).
- Cabe en consumer GPU: no, el tamano de 346,5 GB excede la memoria de cualquier GPU de consumo (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: vLLM (soporte indicado en la model card), transformers con compressed-tensors; tambien existe una version GGUF para llama.cpp/Ollama, aunque no se detallan los requisitos de esa variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-NVFP4 | no disponible (MoE) | no disponible | NVFP4 (safetensors), GGUF | MIT | Hugging Face |
| inclusionAI/Ling-3.2-flash (base) | no disponible (MoE) | no disponible | FP8/BF16 | no disponible en esta ficha | Hugging Face |
| RTN NVFP4 mismo tamano (referencia de cuantizacion) | mismo que el base | no disponible | NVFP4 | no disponible | no disponible como modelo independiente |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medible: el Mean KL pasa de 0 (referencia FP8) a 0,034972 en W4A16 y a 0,064940 en W4A4, con caidas de top-1 agreement de hasta ~2,7 puntos porcentuales en W4A4.
- La variante W4A4 en SM90 se emula por software, por lo que el rendimiento real en hardware con soporte nativo de FP4 puede diferir.
- El recuento de parametros no esta verificado y no se debe inferir el tamano del modelo a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia y el NOTICE del modelo base inclusionAI/Ling-3.2-flash para confirmar compatibilidad.
- El despliegue requiere hardware NVIDIA de gama alta (H200 o superior) y no es viable en GPUs de consumo.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar directamente con otros modelos de la misma categoria.
- La model card no detalla el soporte de tool calling, agentes ni modo de pensamiento, por lo que estas capacidades no deben asumirse en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revision del modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Version GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Guia de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/ling-3.2-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
