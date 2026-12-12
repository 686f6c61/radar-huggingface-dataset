# Xylolabs/Qwen3.5-9B-NVFP4

## Resumen

Qwen3.5-9B-NVFP4 es una cuantizacion de precision FP4 (NVFP4) del modelo multimodal Qwen/Qwen3.5-9B, publicada por Xylolabs. El modelo base es un transformer multimodal de tipo image-text-to-text desarrollado por Alibaba Qwen, con aproximadamente 9.650 millones de parametros totales y una arquitectura que combina un decodificador de texto con un codificador visual (pipeline image-text-to-text). Esta version cuantizada reduce el peso total del repositorio a 9,36 GB, lo que la hace desplegable en hardware con menos memoria que el checkpoint BF16 original.

La relevancia de esta ficha reside en el metodo de cuantizacion empleado: Full-Hessian Block-OBS combinado con GPTQ intra-bloque y refit de escalas FP8 E4M3, aplicado sobre las 248 proyecciones lineales del decodificador de texto en 32 capas, con formato group-16 FP4 E2M1 de ModelOpt. Segun la model card, esta tecnica reduce el error KL medio un 30,33% en modo W4A4 y un 54,87% en modo W4A16 frente a AxionML con el mismo tamano de 9,36 GB, y mantiene intactos el codificador visual, `embed_tokens`, `lm_head` y las 15 tensores MTP.

El modelo esta pensado para despliegue en produccion con vLLM usando la cuantizacion `modelopt_fp4`, y conserva la licencia Apache 2.0 del modelo base. No se han publicado datos de benchmarks de tareas (MMLU, HumanEval, etc.) en la informacion disponible; las metricas publicadas son de fidelidad de cuantizacion (KL y top-1 agreement), no de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (decodificador de texto de 32 capas + codificador visual + tensores MTP) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) en proyecciones lineales del decodificador de texto; resto de tensores en precision original (lossless) |
| Idiomas soportados | no disponible (la calibracion uso tokens bilingues, pero no se declara el conjunto de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, ModelOpt NVFP4 con `weight`, `weight_scale`, `weight_scale_2`, `input_scale`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal con un decodificador de texto de 32 capas y un codificador visual, disenado para tareas image-text-to-text. La cuantizacion afecta exclusivamente a las 248 proyecciones lineales del decodificador de texto, que se almacenan en ModelOpt group-16 NVFP4 (FP4 E2M1). Permanecen en su precision original, sin perdida, los 333 tensores del codificador visual (`model.visual`), `embed_tokens`, `lm_head`, las normas FP32 de atencion lineal (`A_log`/`norm`) y los 15 tensores MTP (multi-token prediction). El repositorio incluye tambien un modo W4A4 ademas del W4A16, segun la tabla de precision.

El proceso de cuantizacion emplea Full-Hessian Block-OBS, GPTQ intra-bloque ordenado por activaciones en columnas de 16, refit de escalas FP8 E4M3 y descenso de coordenadas con Hessiano completo, calibrado sobre 128 x 1024 tokens bilingues limpios sin solapamiento con los textos de evaluacion. La model card declara una reduccion del 73,53% en MSE respecto a RTN, y una mejora del error KL medio de -54,87% (W4A16) y -30,33% (W4A4) frente a AxionML al mismo tamano de 9,36 GB. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset ni fases de RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversacional declarado en los tags).
- Procesamiento de imagen y texto de entrada (image-text-to-text) gracias al codificador visual conservado sin cuantizar.
- Razonamiento y generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen3.5-9B, no documentadas de forma especifica en esta ficha.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no documentadas; la calibracion uso tokens bilingues pero no se declara el conjunto de idiomas soportados.
- Modo thinking: la model card del modelo base no se incluye en la informacion disponible; no se confirma el uso de etiquetas think.
- Multi-token prediction (MTP): el repositorio conserva los 15 tensores MTP del modelo base, lo que permite decodificacion especulativa si el runtime lo soporta.

## Casos de uso

- Despliegue de un modelo multimodal de ~9,6B en GPUs con 12-16 GB de VRAM: al ocupar 9,36 GB en FP4, permite servir image-text-to-text en hardware consumer de gama alta, algo inviable con el checkpoint BF16.
- Asistente conversacional con entrada de imagenes: el codificador visual intacto permite tareas de descripcion de imagenes, VQA y conversacion sobre capturas o documentos escaneados.
- Inferencia de bajo coste en produccion con vLLM: el comando `vllm serve ... --quantization modelopt_fp4` esta documentado por el autor, lo que facilita integracion en pipelines existentes de vLLM.
- Evaluacion de tecnicas de cuantizacion FP4: el repositorio publica metricas de KL y top-1 agreement frente a RTN y AxionML, util para investigadores que comparen metodos de cuantizacion a igual tamano.
- Prototipado en estaciones de trabajo con una sola GPU: el tamano de 9,36 GB permite cargar el modelo en una RTX 4090 o similar y experimentar con tareas multimodales sin infraestructura de centro de datos.
- Despliegue en aceleradores Tenstorrent: el autor publica una variante Tenstorrent-Tensix, lo que sugiere soporte para hardware no NVIDIA en entornos de inferencia especializados.
- Fine-tuning o adaptacion posterior: al mantener `embed_tokens`, `lm_head` y el codificador visual en precision original, es posible aplicar adaptadores o ajustes sobre esas partes sin degradar la fidelidad de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion frente al checkpoint BF16 de referencia:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,36 GB | 0,028028 | 93,00% | 0,012168 | 95,58% | 0,021303 | 93,28% | 0,020500 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 9,36 GB | 0,064561 | 88,73% | 0,036281 | 92,01% | 0,061846 | 88,81% | 0,054229 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 9,36 GB | 0,050888 | 90,09% | 0,034898 | 92,36% | 0,052048 | 89,74% | 0,045944 | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 9,36 GB | 0,086086 | 87,21% | 0,059245 | 89,87% | 0,096683 | 86,17% | 0,080671 | no disponible |

Las mediciones se realizaron contra el checkpoint BF16 completo (control self-KL 0,000000) sobre tres textos de evaluacion compartidos (WikiText-2, Chat, Held-out) en las posiciones 256..510.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,36 GB solo de pesos; se recomienda al menos 12-16 GB de VRAM para margen de activaciones y KV cache.
- GPU recomendadas: NVIDIA A100, H100, L40S y GPUs con soporte de FP4 (Blackwell) para aprovechar el formato NVFP4; el modo W4A16 puede ejecutarse en GPUs Ampere o Ada con kernels compatibles.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080 Super, RTX 5080/5090). En 12 GB el margen es ajustado.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (documentado por el autor); el resto de runtimes (llama.cpp, Ollama, TGI) no se confirman en la informacion disponible. El autor publica variantes GGUF y MLX para otros entornos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-NVFP4 | 9,65B | no disponible | NVFP4 (W4A16 / W4A4) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | BF16 | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-GGUF | 9,65B | no disponible | GGUF (varias) | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit / 6bit / 4bit / 3bit | 9,65B | no disponible | MLX cuantizado | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix | 9,65B | no disponible | especifico Tensix | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de otros autores; la comparacion se limita a variantes del mismo modelo base y a formatos de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion FP4 introduce perdida de fidelidad medible: el error KL medio es 0,020500 en W4A16 y 0,054229 en W4A4, con top-1 agreement del 93-95% y 88-92% respectivamente; no es equivalente al checkpoint BF16.
- El modo W4A4 degrada mas la fidelidad que W4A16; para produccion conviene evaluar cual de los dos modos se ajusta al caso de uso.
- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas, vision), por lo que el rendimiento real en capacidades no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede amplificarlo en casos limite, aunque no se documenta de forma especifica.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no declarados; la calibracion fue bilingue pero no se garantiza cobertura multilingue amplia.
- Longitud de contexto: no disponible; conviene verificar la model card del modelo base antes de desplegar en escenarios de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del autor; el modelo base es de Alibaba Qwen y la cuantizacion es una modificacion de Xylolabs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en la informacion disponible; no asumir estas capacidades sin verificar la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision upstream: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
