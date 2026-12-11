# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una version cuantizada del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. Se trata de una conversion a formato NVFP4 (punto flotante de 4 bits con escalado de bloque, segun la especificacion de NVIDIA) realizada con ModelOpt y una tecnica propietaria de cuantizacion post-entrenamiento denominada Full-Hessian Block-OBS + Intra-Block GPTQ. El objetivo es reducir el peso del modelo desde los aproximadamente 16 GB en BF16 hasta unos 6,03 GB, manteniendo una fidelidad alta respecto a la referencia en BF16.

El modelo conserva la arquitectura y las capacidades del Llama 3.1 8B Instruct original: transformer decoder denso de 8.030.261.248 parametros, ventana de contexto de 128.000 tokens y licencia Llama 3.1 Community. La relevancia de esta ficha reside en que permite desplegar un modelo de 8B en GPUs con menos memoria y con aceleracion nativa de FP4 en hardware Blackwell, reduciendo el coste de inferencia sin reentrenar.

La publicacion es reciente (diciembre de 2026) y tiene un volumen de descargas bajo (41 descargas, 0 likes en el momento de la consulta), por lo que debe considerarse una alternativa experimental frente a otras cuantizaciones mas consolidadas como GPTQ, AWQ o las variantes oficiales de NVIDIA. La model card reporta metricas de divergencia KL frente al modelo en BF16, lo que permite evaluar la perdida de calidad de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base Llama 3.1) |
| Tipos de cuantizacion | NVFP4 (FP4 con escalado por bloque, W4A4) via ModelOpt |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.1 es multilingue: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (repo de 6,0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.1 8B Instruct: un transformer decoder denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con un corpus de aproximadamente 15 billones de tokens y un proceso de alineacion que incluye SFT y RLHF con DPO. Esta version no reentrena el modelo: parte de los pesos originales (commit `0e9e39f2`) y aplica cuantizacion post-entrenamiento.

La innovacion tecnica de esta ficha es el metodo de cuantizacion: Full-Hessian Block-OBS combinado con GPTQ intra-bloque, integrado en el pipeline de ModelOpt de NVIDIA para producir pesos NVFP4. La model card indica que se cuantizaron 224 proyecciones lineales y que la reduccion MSE respecto a RTN (round-to-nearest) es del 0,00 % en el bloque Full-H, con una KL media W4A4 de 0,0758 frente a 0,1101 de la version de NVIDIA y 0,0989 de la de RedHatAI. No se especifican datos de calibracion ni el numero de muestras usadas, por lo que ese detalle queda como no disponible.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del Llama 3.1 8B Instruct.
- Razonamiento de un solo turno y multi-turno, con soporte para system prompts.
- Generacion de codigo en lenguajes habituales (Python, Java, C++, etc.) y explicacion de codigo.
- Razonamiento matematico basico y resolución de problemas aritmeticos.
- Soporte de tool calling / function calling segun el formato de Llama 3.1 Instruct (no validado especificamente en esta cuantizacion).
- Capacidad multilingue heredada del modelo base (ocho idiomas oficialmente soportados por Meta).
- No incluye vision, audio ni modo thinking explicito.
- No se documentan capacidades de agente autonomo mas alla de las del modelo base.

## Casos de uso

- Despliegue en GPUs Blackwell con soporte nativo de FP4: el modelo ocupa 6,03 GB y puede servirse con TensorRT-LLM o vLLM en hardware que acelere NVFP4, reduciendo el coste por token frente a BF16.
- Atencion al cliente automatizada: con 128.000 tokens de contexto, permite mantener conversaciones largas con historial extenso y documentos adjuntos sin truncar.
- Generacion de codigo en pipelines de CI/CD: puede integrarse en herramientas de revision automatica de parches o generacion de tests, siempre que se valide la calidad tras la cuantizacion.
- Asistente interno sobre documentacion corporativa: combinado con RAG, el contexto largo permite inyectar varios documentos y mantener coherencia en la respuesta.
- Prototipado rapido en estaciones de trabajo con una sola GPU consumer de gama alta (RTX 4090/5090) gracias al reducido tamano del checkpoint.
- Evaluacion comparativa de metodos de cuantizacion: util como referencia para medir la perdida de calidad de NVFP4 frente a BF16, GPTQ, AWQ y otras variantes.
- Fine-tuning ligero con QLoRA sobre la version cuantizada, si el framework lo soporta, para adaptar el modelo a dominios especificos con recursos limitados.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a la referencia BF16 en GPU completa (control de auto-KL de 0,000000). No se publican resultados en benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), por lo que esos datos quedan como no disponibles.

| Metrica | Xylolabs NVFP4 | Referencia BF16 |
|---|---:|---:|
| Tamano del checkpoint | 6,03 GB | ~16 GB (estimado) |
| WikiText-2 KL | 0,032744 | 0 (referencia) |
| WikiText-2 top-1 agreement | 91,78 % | 100 % |
| Chat KL | 0,022928 | 0 (referencia) |
| Chat top-1 agreement | 93,65 % | 100 % |
| Held-out KL | 0,031570 | 0 (referencia) |
| Held-out top-1 agreement | 91,29 % | 100 % |
| Answer check | 6/7 | 7/7 (esperado) |
| KL media W4A4 (3 textos) | 0,0758 | — |

Comparativa de KL media W4A4 citada en la model card: Xylolabs 0,0758; NVIDIA 0,1101; RedHatAI 0,0989. No se aportan intervalos de confianza ni tamanos de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,1-6,5 GB solo para pesos en FP4; sumar KV cache y overhead del runtime (para 128.000 tokens de contexto la KV cache puede superar los 10 GB adicionales en configuraciones largas).
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) con soporte nativo de NVFP4; tambien puede ejecutarse en Hopper (H100) y Ada (RTX 4090) mediante emulacion o kernels de dequantizacion, con menor ventaja de rendimiento.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB), asi como en GPUs con 8-12 GB si se limita el contexto y se usa un runtime compatible.
- Opciones de despliegue: TensorRT-LLM (soporte nativo de NVFP4), vLLM (soporte de FP4 en versiones recientes), transformers con ModelOpt; llama.cpp y Ollama no soportan NVFP4 de forma nativa en el momento de la publicacion, por lo que requeririan conversion a GGUF u otro formato.
- Latencia y throughput: no disponibles en la model card; dependen del runtime y del hardware. En Blackwell se espera una mejora significativa frente a BF16 en tokens por segundo y en memoria, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-NVFP4 | 8,03 B | 128.000 | NVFP4 (6,03 GB) | Llama 3.1 Community | Hugging Face (41 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | BF16 (~16 GB) | Llama 3.1 Community | Hugging Face (oficial) |
| NVIDIA Llama-3.1-8B-Instruct NVFP4 | 8,03 B | 128.000 | NVFP4 | Llama 3.1 Community | Hugging Face (referencia citada) |
| RedHatAI Llama-3.1-8B-Instruct (cuantizada) | 8,03 B | 128.000 | cuantizacion propia | Llama 3.1 Community | Hugging Face (referencia citada) |

La comparativa se limita a variantes del mismo modelo base, ya que la model card no ofrece comparaciones con otros modelos de 8B (p. ej. Mistral 7B, Qwen2.5 7B). El dato diferencial es la KL media W4A4 mas baja que las alternativas NVFP4 citadas, a costa de un ecosistema de despliegue mas restringido.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de calidad medible: la top-1 agreement frente a BF16 es del 91,29-93,65 % segun el conjunto, y el answer check baja a 6/7.
- El soporte de NVFP4 esta limitado a runtimes y hardware concretos (TensorRT-LLM, vLLM reciente, Blackwell); en otras plataformas el rendimiento puede degradarse o requerir conversion.
- El modelo hereda los sesgos y riesgos de alucinacion del Llama 3.1 8B Instruct original; no se ha realizado una evaluacion de sesgos especifica sobre esta cuantizacion.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama" y cumplimiento de la Acceptable Use Policy).
- El numero de descargas (41) y la ausencia de likes sugieren poca validacion comunitaria; conviene evaluar en el dominio propio antes de usar en produccion.
- No se documentan datos de calibracion, tamanos de muestra ni intervalos de confianza para las metricas KL reportadas.
- El contexto de 128.000 tokens incrementa notablemente el consumo de KV cache; en GPUs consumer puede requerir tecnicas de atencion eficiente o limitar la longitud efectiva.
- La model card no especifica los idiomas soportados en esta version; la cobertura multilingue debe asumirse como la del modelo base y validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Benchmarks detallados: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/USE_POLICY.md
- Documentacion de ModelOpt (NVIDIA): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Documentacion de TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
