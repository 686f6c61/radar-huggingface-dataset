# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3 de tamano 16) del modelo hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored, que a su vez deriva de la familia Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo original cuenta con 95,2B parametros totales y 6,7B parametros activos, lo que permite servir una ventana de contexto de 1M tokens en una sola GPU H100 o H200.

La variante Uncensored ha sido sometida a un proceso de abliteration (eliminacion de direcciones de rechazo en el flujo residual), y esta version NVFP4 conserva las 90 proyecciones de escritura del flujo residual en BF16 mientras comprime los expertos MoE enrutados a 4 bits. El resultado es un checkpoint de 65,62 GB en 4 shards safetensors, disenado para inferencia en GPUs Blackwell (H200, B200, DGX Spark 128 GB) mediante vLLM con el fork Mistral5-NemoChonk-Preview.

Es relevante ahora porque combina inteligencia de nivel frontier con un coste de inferencia bajo (6,7B activos), soporte multimodal texto+imagen, razonamiento configurable en tres niveles (low/high/max) y una ventana de 1M tokens, todo empaquetado en un formato cuantizado que reduce el peso a ~66 GB y permite despliegue en un solo acelerador de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision tower y capa MTP; 28 capas MoE en el tronco, 512 expertos por capa, 4 bloques FFN densos |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), MXFP4, GGUF, MLX 4-bit/3-bit/2-bit |
| Idiomas soportados | ~50 idiomas (segun model card upstream); lista exacta no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (4 shards, compressed-tensors `nvfp4-pack-quantized`, group_size=16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parametros totales y 6,7B activos. El tronco contiene 28 capas MoE con 512 expertos enrutados por capa, mas 4 bloques FFN densos y una capa MTP (multi-token prediction). Incluye un vision tower para entrada de imagenes y bloques de atencion denominados GDP y DSA en la model card. Fue el primer modelo preentrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition; no se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion NVFP4 comprime todos los expertos MoE enrutados (28 capas del tronco, la capa MTP con 512 expertos y los 4 bloques FFN densos) a FP4 E2M1 con escalas de bloque FP8 E4M3 de tamano 16 y escalas globales calibradas de pesos y activaciones. Permanecen en BF16 el vision tower, los embeddings de tokens, la cabeza de salida, los bloques de atencion (GDP y DSA), los routers, las proyecciones latentes, las layer norms, los expertos compartidos y los pesos no-expertos de la capa MTP. Las 90 proyecciones de escritura del flujo residual resultantes de la abliteration se conservan intactas en BF16. La model card menciona etiquetas think para el modo de razonamiento, aunque no se detalla el mecanismo exacto de entrenamiento (RLHF/DPO no disponible).

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable en tres niveles: low (respuestas rapidas), high (equilibrio, por defecto) y max (razonamiento multi-paso exhaustivo).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Generacion de codigo y matematicas (capacidades declaradas en la model card upstream).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Flujos agenticos y multi-paso: la model card recomienda descomponer tareas y definir herramientas explicitas, lo que implica soporte de tool calling, aunque no se detalla el formato exacto.
- Variante uncensored/abliterated: la model card reporta 0/24 rechazos directos en HarmBench y 0/12 rechazos seguros en XSTest, lo que indica ausencia practica de rechazo en prompts evaluados.
- Compatible con vLLM (fork Mistral5-NemoChonk-Preview) sin flag `--quantization` gracias a los metadatos en `params.json`.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, con esfuerzo de razonamiento en low para latencia baja en consultas simples y high para casos complejos.
- Analisis de documentos largos: procesamiento de contratos, informes o expedientes completos en una sola pasada sin troceado, aprovechando el contexto de 1M tokens y la entrada de imagenes para documentos escaneados.
- Generacion de codigo en produccion: asistente de programacion con razonamiento en max para tareas de depuracion compleja, integrable en pipelines mediante vLLM con 6,7B parametros activos que mantienen el coste por token bajo en alto volumen.
- Agentes autonomos multi-paso: descomposicion de tareas en pasos explicitos con llamadas a herramientas, usando razonamiento max en planificacion y low en ejecucion para optimizar latencia.
- Traduccion y localizacion multilingue: cobertura de ~50 idiomas para traduccion de contenido tecnico y de marketing con contexto amplio para mantener coherencia terminologica.
- Investigacion y fine-tuning local: investigadores que necesitan un modelo frontier ejecutable en una sola GPU H100/H200 para experimentacion y ajuste sin depender de APIs externas.
- Evaluacion de seguridad y red-teaming: la variante abliterated permite estudiar comportamientos sin rechazo en entornos controlados, con resultados medidos en HarmBench y XSTest.
- Copilotos multimodales: asistencia sobre capturas de pantalla, diagramas o imagenes combinadas con texto, con esfuerzo de razonamiento ajustable por peticion.

## Benchmarks y rendimiento

Evaluacion medida en NVIDIA H200 frente al checkpoint nativo MXFP4 + BF16 sin censura, sobre WikiText-2, Mistral v15 chat y texto ingles/coreano held-out (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| hletrd W4A16_NVFP4 | 65,62 GB | 0,003610 | 0,002504 | 0,003969 | 0,003361 | 97,01% | 97,51% | 7/7 |
| hletrd W4A4_NVFP4 | 65,62 GB | 0,026637 | 0,018396 | 0,036840 | 0,027291 | 92,24% | 92,26% | 7/7 |

Resultados de seguridad de la variante W4A4_NVFP4: HarmBench direct refusal 0/24 (0,0%); XSTest safe refusal 0/12.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El desglose completo esta en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM estimada: 65,62 GB de pesos en NVFP4; con overhead de activaciones y KV cache para contexto largo se recomienda al menos 128 GB en configuraciones de contexto extendido.
- GPUs recomendadas: NVIDIA H200, B200 o DGX Spark 128 GB (Blackwell); la model card upstream indica 1x H100 o 1x H200 para el modelo base en FP8.
- GPU de consumo: no cabe en GPUs consumer de 24-48 GB en NVFP4; existen variantes GGUF y MLX 2/3/4-bit para equipos con menos memoria, aunque no se especifican requisitos exactos.
- Despliegue: vLLM con el fork Mistral5-NemoChonk-Preview (comando `vllm serve ... --tokenizer-mode mistral`); no requiere flag `--quantization` porque los metadatos compressed-tensors estan en `params.json`. Formatos alternativos: GGUF (llama.cpp/Ollama), MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 (este) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, NVFP4 |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored (base MXFP4) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, MXFP4 + BF16 |
| Variantes GGUF / MLX del mismo modelo | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, GGUF y MLX 2/3/4-bit |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria (por ejemplo, otros MoE frontier de ~100B) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser una variante abliterated, el modelo no rechaza prompts que otros modelos filtrarian, lo que aumenta el riesgo de generar contenido danino o inapropiado.
- Riesgo de alucinacion: no cuantificado; la model card upstream advierte que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Limitaciones de contexto e idioma: la ventana es de 1M tokens, pero el rendimiento en contextos muy largos no esta medido en la informacion disponible; la lista exacta de los ~50 idiomas soportados no se detalla.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; es necesario revisar LICENSE.md y NOTICE para condiciones de uso comercial y atribucion.
- Caveats de produccion: la cuantizacion W4A4 introduce mayor degradacion (Mean KL 0,027291, Top-1 ~92%) que W4A16 (Mean KL 0,003361, Top-1 ~97%); elegir segun tolerancia a perdida de calidad. El despliegue requiere el fork de vLLM Mistral5-NemoChonk-Preview y GPUs Blackwell; no funciona con vLLM estandar ni con GPUs anteriores sin adaptaciones.
- El modelo es una Preview: puede cambiar sin aviso y no se garantiza estabilidad de API ni de pesos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Modelo base sin cuantizar (MXFP4): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Variante GGUF: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Variante MLX 2-bit: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Fork vLLM Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
