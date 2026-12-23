# Xylolabs/Qwen3.6-35B-A3B-NVFP4

## Resumen

Qwen3.6-35B-A3B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. El modelo emplea una arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, disenada para tareas de imagen-texto-a-texto (image-text-to-text) y conversacion. La cuantizacion se ha realizado con la tecnica OBS/GPTQ de ModelOpt en modo MIXED_PRECISION.

La relevancia de esta ficha radica en que ofrece una version comprimida del modelo base que reduce el tamano del checkpoint a 23,424 GB, manteniendo una divergencia KL media muy baja frente al modelo original en BF16 (0,026 en WikiText-2, 0,040 en chat y 0,043 en texto reservado). Segun el autor, el modelo puede servirse en una unica GPU NVIDIA H200 con vLLM 0.35.0 y una longitud de contexto maxima de 32.768 tokens, lo que lo hace atractivo para despliegues de inferencia con restricciones de memoria.

El modelo conserva las capacidades multimodales del original (vision integrada en `model.visual.*`) y el modulo de prediccion multi-token nativa (`mtp.*`), ambos mantenidos en BF16 para preservar la precision. La licencia Apache-2.0 del modelo base se mantiene en esta version cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision integrada y MTP nativo; tipo `qwen3_5_moe` |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM; maximo del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 W4A16 para expertos MoE enrutados y compartidos y `lm_head`; FP8 para proyecciones de atencion; BF16 para vision, MTP, embeddings, routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, 23,5 GB de repo) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base Qwen/Qwen3.6-35B-A3B (revision `345d467b117d1fd5eda9b879a5988de9ae5f47a7`). La arquitectura subyacente es un transformer MoE con capacidades multimodales (pipeline `image-text-to-text`) y un modulo de prediccion multi-token nativa (`mtp.*`). La cuantizacion se ha aplicado con la tecnica OBS/GPTQ de ModelOpt en modo MIXED_PRECISION: los expertos MoE enrutados y compartidos, junto con `lm_head`, usan NVFP4 con activaciones W4A16; las proyecciones de atencion usan FP8; y el modulo de vision (`model.visual.*`), el MTP nativo (`mtp.*`), los embeddings, los routers y las normas permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta version cuantizada remite a la model card original de Qwen/Qwen3.6-35B-A3B. La innovacion tecnica destacable de esta version es la propia cuantizacion mixta: segun las mediciones del autor en una H200 con PyTorch y transformers 5.27.0, la divergencia KL media frente al BF16 es de 0,026 en WikiText-2 (top-1 del 92,57 %), 0,040 en chat (top-1 del 93,74 %) y 0,043 en texto reservado (top-1 del 92,65 %), con una verificacion de respuestas de 40/40 frente a 39/40 del BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes y texto combinados (capacidad multimodal heredada del modelo base).
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen3.6, no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Prediccion multi-token nativa (MTP) conservada en BF16, lo que puede habilitar decodificacion especulativa.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en produccion: el modelo acepta entradas de imagen y texto, por lo que puede desplegarse con vLLM (`vllm serve Xylolabs/Qwen3.6-35B-A3B-NVFP4 --max-model-len 32768 --max-num-seqs 64`) para atender consultas sobre imagenes con hasta 32.768 tokens de contexto en una unica H200.
- Asistentes conversacionales de contexto largo: con 32.768 tokens de ventana y un checkpoint de 23,4 GB, es adecuado para chats multi-turno con historial extenso en entornos donde la memoria de GPU es limitada.
- Procesamiento de documentos con imagenes: al combinar vision y texto, puede extraer informacion de capturas, diagramas o documentos escaneados acompanados de instrucciones textuales.
- Despliegue con restricciones de VRAM: la cuantizacion NVFP4 W4A16 reduce el peso del modelo frente al BF16, permitiendo servir el modelo en GPUs con menos memoria que las necesarias para el checkpoint original.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de KL y top-1 frente a BF16 y frente a `Q4_K_M` de llama.cpp (0,83x), lo que lo convierte en un punto de referencia para estudios de compresion.
- Integracion en pipelines de transformers: al estar en formato safetensors y usar la libreria transformers, puede cargarse directamente en flujos de Python para prototipado e investigacion.
- Generacion de codigo asistida: aunque no se detallan benchmarks de codigo, la familia Qwen3.6 esta orientada a tareas de programacion; su uso en este escenario requeriria validacion propia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en NVIDIA H200, PyTorch, transformers 5.27.0, W4A16, frente a BF16):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (referencia) |
|---|---:|---:|
| Tamano del checkpoint | 23,424 GB | no disponible |
| WikiText-2 KL | 0,026132 | no disponible |
| WikiText-2 top-1 | 92,57 % | no disponible |
| Chat KL | 0,040305 | no disponible |
| Chat top-1 | 93,74 % | no disponible |
| Held-out KL | 0,043316 | no disponible |
| Held-out top-1 | 92,65 % | no disponible |
| Answer check (33 + 7) | 40/40 | 39/40 |
| Perplejidad WikiText-2 | 9,4 | 9,3 |
| Perplejidad texto reservado | 12,6 | 12,5 |

El autor menciona ademas una comparacion con el baseline `Q4_K_M` de llama.cpp (0,83x) y comparaciones con checkpoints externos, detalladas en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 23,424 GB en disco; en la model card se indica que el comando de vLLM arranca en una unica NVIDIA H200. No se proporciona una estimacion de VRAM adicional para el cache KV ni para activaciones.
- GPU recomendadas: NVIDIA H200 (validada por el autor). No se indican otras GPU compatibles con NVFP4.
- Cabe en GPU consumer: no disponible; NVFP4 requiere hardware con soporte para ese formato, y no se confirma compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM 0.35.0 (comando de ejemplo con `--max-model-len 32768 --max-num-seqs 64`); transformers (libreria declarada); llama.cpp se menciona solo como baseline de comparacion (`Q4_K_M`), no como opcion de despliegue de este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-NVFP4 | 35B totales / 3B activos (segun nombre) | 32.768 (config. vLLM) | NVFP4 W4A16 + FP8 atencion | Apache-2.0 | Hugging Face, 169 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Baseline llama.cpp Q4_K_M | no disponible | no disponible | Q4_K_M (4 bits) | no disponible | mencionado en BENCHMARKS.md |

La comparacion con el modelo base muestra que la version NVFP4 reduce el tamano a 23,424 GB con una perdida de perplejidad de 0,1 puntos en WikiText-2 (9,4 frente a 9,3) y en texto reservado (12,6 frente a 12,5). Frente al baseline Q4_K_M de llama.cpp, el autor reporta una relacion de 0,83x en la metrica comparada, sin mas detalle en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible frente a BF16: KL de 0,026 a 0,043 y top-1 de 92,57 % a 93,74 % segun el conjunto. Para tareas sensibles a la precision puede ser necesario validar con datos propios.
- El soporte de NVFP4 depende de hardware y software especificos (validado en H200 con vLLM 0.35.0 y transformers 5.27.0); no se garantiza su funcionamiento en otras GPU o versiones.
- Los idiomas soportados no estan documentados en esta ficha; no se puede asumir cobertura multilingue sin consultar la model card del modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especializados en la informacion disponible.
- El recuento de parametros (35B totales / 3B activos) proviene del nombre del modelo y no ha sido verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repositorio, asi como la model card del modelo base para condiciones adicionales.
- El modelo tiene pocas descargas (169) y cero likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- No se dispone de datos de latencia ni throughput, lo que impide estimar costes de produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
