# Xylolabs/Qwen3.5-4B-Base-MLX-6bit

## Resumen
Xylolabs/Qwen3.5-4B-Base-MLX-6bit es una cuantizacion en 6 bits (formato MLX) del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo original es un modelo fundacional causal con codificador de vision de Qwen, de 4B parametros, entrenado con fusion temprana multimodal y una arquitectura hibrida que combina Gated Delta Networks con atencion dispersa.

La cuantizacion aplica OBS/GPTQ sobre las matrices de proyeccion (atencion, MLP y embeddings, con lm_head atado) en precision afin de 6 bits con group_size=64, manteniendo en BF16/FP32 las normas y los parametros internos de GatedDeltaNet (A_log, dt_bias, conv1d). El repositorio ocupa 3,6 GB e incluye un draft model MTP en 8 bits de 140 MB para decodificacion especulativa en oMLX >= 0.8.6rc1.

Es relevante porque permite ejecutar un modelo multimodal de 4B en portatiles Mac con memoria unificada moderada, con una perdida de fidelidad muy reducida frente al BF16 de referencia (KL de 0,002718 en WikiText-2 y 96,88 % de coincidencia top-1), lo que lo hace atractivo para prototipado local de tareas de imagen-texto y texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida Gated Delta Networks + Mixture-of-Experts disperso (segun model card de Qwen3.5) |
| Parametros totales | 4B (modelo base); dimension oculta 2560; 32 capas; vocabulario 248320 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (OBS/GPTQ, group_size=64, afin); variantes hermanas 4-bit y 8-bit publicadas por el mismo autor |
| Idiomas soportados | no disponibles en esta ficha; la model card de Qwen3.5 cita cobertura de 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 3,6 GB; incluye model-mtp.safetensors de 140 MB (8-bit) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-4B-Base combina un transformer causal con capas hibridas Gated Delta Network y Mixture-of-Experts disperso, con dimension oculta 2560, 32 capas y vocabulario de 248320 tokens. Incluye un codificador de vision entrenado con fusion temprana sobre tokens multimodales, lo que segun la model card de Qwen alcanza paridad con Qwen3 y supera a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento del base incluye pre-entrenamiento y post-entrenamiento con RL a gran escala en entornos multiagente; la model card no detalla el numero de tokens ni la composicion exacta del dataset.

La version de Xylolabs es una cuantizacion post-entrenamiento: los pesos del checkpoint `1001bb4d826a` se convierten a MLX y se cuantizan con OBS/GPTQ a 6 bits con group_size=64 para embeddings, proyecciones de atencion, capas `linear_attn.*` y MLP; las normas y los parametros A_log/dt_bias/conv1d de GatedDeltaNet permanecen en BF16/FP32. Se añade el 2026-12-20 un drafter MTP en 8 bits (29 tensores `language_model.mtp.*`) para decodificacion especulativa bajo oMLX >= 0.8.6rc1.

## Capacidades
- Generacion de texto autoregresiva en modo conversacional (pipeline image-text-to-text).
- Comprension de imagenes y texto combinados mediante el codificador de vision del base.
- Razonamiento, codigo y matematicas heredados del base Qwen3.5-4B-Base (segun la model card del base).
- Soporte de decodificacion especulativa MTP en oMLX >= 0.8.6rc1.
- Adecuado para fine-tuning e in-context learning experimental: los tokens de control `im_start`/`im_end` estan entrenados para LoRA/PEFT eficiente sin reentrenar embeddings.
- Capacidades de agentes y multi-paso: la model card del base cita RL en entornos multiagente, pero no se documenta tool calling ni function calling en esta ficha.

## Casos de uso
- Prototipado local de aplicaciones vision-lenguaje en Mac Apple Silicon: el formato MLX 6-bit de 3,6 GB permite cargar el modelo en memoria unificada y consultar imagenes con preguntas en lenguaje natural sin backend GPU.
- Analisis de documentos e imagenes en escritorio: el modelo acepta entrada image-text-to-text y puede resumir capturas, diagramas o capturas de pantalla localmente.
- Fine-tuning experimental con LoRA: la model card del base indica que los tokens de control estan disenados para PEFT eficiente, util para adaptar el modelo a dominios concretos sin reentrenar embeddings.
- Investigacion de cuantizacion: el repositorio publica curvas de KL y top-1 frente a BF16 y frente a sus hermanos 4-bit y 8-bit, sirviendo como referencia de trade-off precision/tamano.
- Evaluacion de decodificacion especulativa: incluye el drafter MTP en 8 bits para probar aceleracion con oMLX >= 0.8.6rc1 en inferencia interactiva.
- Integracion en pipelines de desarrollo para agentes de codigo: la model card ofrece un prompt listo para que un agente de codigo ejecute el modelo en mlx-lm.
- Generacion de codigo asistida en local con contexto medio: el base Qwen3.5 reporta mejoras en codigo y razonamiento segun su model card, aunque el modelo es base y no chat.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente al BF16 PyTorch de referencia (evaluado en fp16 para 8-bit), medidas en WikiText-2 (80x512) y prosa retenida (40x512) con decodificacion greedy en mlx-lm.

| Quant | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 6-bit | 3.559 | 0.002718 | 96.88% | 0.002808 | 96.92% | 7/7 |
| Xylolabs MLX 8-bit | 4.610 | 0.000744 | 97.96% | 0.000733 | 98.17% | no disponible |
| Xylolabs MLX 4-bit | 2.508 | 0.033138 | 89.56% | 0.035189 | 89.90% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K para este repositorio.

## Requisitos de hardware
- Tamano del repo: 3,6 GB (pesos 6-bit mas configuracion); el modelo requiere memoria unificada adicional para activaciones y cache KV segun contexto.
- Entorno de ejecucion: Apple Silicon (formato MLX); no esta pensado para CUDA.
- Cabe en portatiles y equipos Mac con memoria unificada de 16 GB o superior; 8 GB puede ser ajustado segun la longitud de contexto.
- Despliegue: ml-explore/mlx-lm (comando `mlx_lm.generate`) y oMLX >= 0.8.6rc1 (con `mtp_enabled = true` para decodificacion especulativa).
- Latencia y throughput: no disponibles; solo se confirma que la decodificacion especulativa MTP es opcional en oMLX.
- Para servidores con GPU CUDA habria que usar el modelo base Qwen/Qwen3.5-4B-Base en formato Transformers/vLLM/SGLang, fuera del alcance de este repositorio.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-6bit | 4B | no disponible | safetensors MLX 6-bit | apache-2.0 | 3,6 GB | Ghost KL 0.002718 en WikiText-2; answer check 7/7 |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4B | no disponible | safetensors MLX 8-bit | apache-2.0 | 4,610 GB | KL 0.000744, top-1 97,96 % |
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4B | no disponible | safetensors MLX 4-bit | apache-2.0 | 2,508 GB | KL 0.033138, top-1 89,56 % |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | safetensors Transformers BF16 | apache-2.0 | no disponible | Modelo base original; compatible con Transformers, vLLM y SGLang |

## Limitaciones y advertencias
- Es un modelo base pre-entrenado, no instruido ni chat: la model card de Qwen indica que no esta pensado para interaccion directa, sino para fine-tuning o experimentacion.
- La cuantizacion 6-bit introduce divergencia frente al BF16 (KL 0.002718 en WikiText-2); aceptable para inferencia general, pero puede degradar casos sensibles a precision.
- El formato MLX solo es compatible con Apple Silicon y las herramientas mlx-lm/oMLX; no se puede cargar directamente en vLLM, TGI o llama.cpp.
- Fenomeno de alucinacion no evaluado en la informacion disponible; al ser un base, el riesgo de respuestas inventadas es mayor sin ajuste o post-entrenamiento.
- No se documentan longitudes de contexto maximas, sesgos conocidos ni idiomas soportados en esta ficha.
- La licencia apache-2.0 permite uso comercial, pero debe mantenerse el aviso de licencia y la atribucion del base Qwen.
- El drafter MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores no estara disponible la decodificacion especulativa.
- El autor no verifica el recuento de parametros del repo; los datos de tamano se basan en el archivo de pesos y la informacion del base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio Xylolabs (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
