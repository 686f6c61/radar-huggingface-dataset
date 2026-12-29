# Xylolabs/Ornith-1.5-35B-A3B-NVFP4

## Resumen
Ornith-1.5-35B-A3B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo multimodal Ornith-1.5-35B-A3B, publicada por Xylolabs. El modelo base lo desarrolla ornith-ai y sigue la arquitectura `qwen3_5_moe`, con pipeline `image-text-to-text`, lo que indica soporte de entrada de imagen y texto en un modelo de tipo mixture-of-experts. La cuantizacion se ha realizado con ModelOpt de NVIDIA en formato NVFP4 con escalas FP8, orientada a la inferencia en vLLM.

La relevancia de esta ficha radica en el equilibrio entre tamano y fidelidad: el checkpoint ocupa 23,420 GB y, segun la model card, alcanza una divergencia KL media de 0,0643 frente a BF16 del modelo original (0,0804 para el checkpoint de ornith-ai del mismo tamano), con una tasa de coincidencia Top-1 del 89,7 % en WikiText-2, 91,1 % en chat y 91,2 % en texto y codigo multilingue retenidos. Es, por tanto, una opcion practica para servir un modelo de 35B con 3B activos en una GPU de 32 GB, como una H200 usada como referencia por el autor.

La licencia MIT, heredada del checkpoint original, facilita el uso comercial. La informacion disponible no detalla la composicion exacta del dataset ni los idiomas soportados, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `qwen3_5_moe`), multimodal imagen-texto |
| Parametros totales | 35B (segun nomenclatura del ID; no verificado) |
| Parametros activos | 3B (segun nomenclatura del ID; no verificado) |
| Longitud de contexto | 32 768 tokens (configuracion usada en el ejemplo de vLLM del autor); limite maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) con escalas FP8, generada con ModelOpt; tag adicional `8-bit` |
| Idiomas soportados | No disponible en la informacion proporcionada; la evaluacion incluye texto multilingue retenido |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 23,4 GB) |

## Arquitectura y entrenamiento
El checkpoint deriva de `ornith-ai/Ornith-1.5-35B-A3B`, un modelo de lenguaje multimodal de arquitectura mixture-of-experts de la familia `qwen3_5_moe`, con 35B parametros totales y 3B activos por token segun la nomenclatura del identificador. El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada y genera texto.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF, DPO o decodificacion especulativa. La innovacion tecnica documentada en esta ficha es la cuantizacion NVFP4 (formato de 4 bits con escalas FP8) realizada con ModelOpt de NVIDIA, pensada para vLLM. El autor reporta que el checkpoint mantiene una divergencia KL media de 0,0643 frente a BF16, con Top-1 de 89,7 % en WikiText-2, 91,1 % en chat y 91,2 % en texto y codigo multilingue retenidos.

## Capacidades
- Generacion de texto conversacional en modo chat, con soporte de contexto de hasta 32 768 tokens en la configuracion recomendada.
- Entrada multimodal imagen-texto: el pipeline `image-text-to-text` indica que el modelo puede procesar imagenes junto con instrucciones textuales.
- Razonamiento y generacion de codigo y matematicas: presencia de evaluaciones en texto y codigo multilingue en la model card; no hay benchmarks de HumanEval o GSM8K publicados en la informacion disponible.
- Multiidioma: la evaluacion incluye texto multilingue retenido, aunque no se enumeran los idiomas soportados.
- Compatibilidad con endpoints: tag `endpoints_compatible`, lo que indica que puede servirse a traves de infraestructura de inferencia estandar.
- Despliegue en vLLM: ejemplo de arranque con `vllm serve` y `--max-model-len 32768 --max-num-seqs 64`.
- No se documenta tool calling, function calling, modo de razonamiento explicito ni capacidad de audio en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: la ventana de 32 768 tokens permite gestionar conversaciones multi-turno con historial extenso; el modelo puede atender consultas de texto y, dado su pipeline image-text-to-text, recibir capturas o imagenes adjuntas del cliente.
- Generacion de codigo asistida: el modelo mantiene una alta fidelidad Top-1 (91,2 %) en texto y codigo retenidos segun el autor, lo que lo hace adecuado para autocompletado y generacion de codigo en entornos de desarrollo con soporte multilingue.
- Analisis de documentos con imagenes: el soporte de entrada imagen-texto permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extraccion de informacion y resumenes.
- Chatbot con contexto largo: el ejemplo oficial de vLLM con `--max-model-len 32768` y `--max-num-seqs 64` esta orientado a servir multiples conversaciones concurrentes, apto para asistentes virtuales con historial prolongado.
- Servicio de inferencia en produccion con GPU de 32 GB: al ocupar los pesos 23,4 GB y requerir unos 0,7 GB de cache para un contexto de 32K (mas los buffers de vLLM), el modelo cabe en un solo acelerador de 32 GB, lo que reduce costes frente a un BF16 de 35B.
- Asistente de investigacion multilingue: la evaluacion del checkpoint incluye texto multilingue retenido con Top-1 de 91,2 %, lo que respalda tareas de traduccion, resumen y问答 en varios idiomas, aunque la lista exacta de idiomas no esta disponible.
- Integracion en pipelines de agentes: el tag `endpoints_compatible` y el soporte de vLLM permiten exponer el modelo mediante una API compatible con OpenAI, facilitando su integracion en orquestadores de agentes existentes.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de la cuantizacion (divergencia KL y Top-1 frente a BF16) en WikiText-2, chat y texto y codigo multilingue retenidos. No se publican resultados en benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Checkpoint | Tamano | Mean KL | WikiText-2 KL | WikiText-2 Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 |
|---|---|---|---|---|---|---|---|---|
| Xylolabs NVFP4 | 23,420 GB | 0,0643 | 0,0572 | 89,7 % | 0,0802 | 91,1 % | 0,0555 | 91,2 % |
| ornith-ai (mismo tamano) | 23,420 GB | 0,0804 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: los pesos ocupan 23,4 GB y la cache para un contexto de 32K unos 0,7 GB; con los buffers de vLLM se recomienda una GPU de 32 GB.
- GPU recomendadas: NVIDIA H200 (usada por el autor como referencia con vLLM 0.35.0); cualquier GPU NVIDIA con soporte de NVFP4 y al menos 32 GB de VRAM.
- Cabe en GPU de consumo: no se garantiza; las GPU de consumo con 24 GB (por ejemplo RTX 4090) no tienen margen suficiente para los 23,4 GB de pesos mas cache y buffers. Una GPU de 32 GB o superior es el escenario realista.
- Opciones de despliegue: vLLM (soportado explicitamente, con ejemplo `vllm serve`); no se documenta soporte en llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el ejemplo de servicio usa `--max-num-seqs 64` y `--max-model-len 32768`, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-35B-A3B-NVFP4 | 35B totales / 3B activos | 32 768 (config. recomendada) | Mean KL 0,0643; Top-1 91,2 % en held-out | MIT | Hugging Face, vLLM |
| ornith-ai/Ornith-1.5-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Reference BF16 | MIT | Hugging Face |
| ornith-ai (checkpoint cuantizado de mismo tamano) | 35B totales / 3B activos | no disponible | Mean KL 0,0804 | MIT | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada; la comparativa se limita al checkpoint original y al checkpoint cuantizado del mismo tamano publicado por ornith-ai.

## Limitaciones y advertencias
- Riesgo de alucinacion: es un modelo generativo de 35B; no se han publicado evaluaciones de factualidad ni de robustez frente a alucinaciones.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Idiomas: no se especifica la lista de idiomas soportados; aunque la evaluacion incluye texto multilingue retenido, el rendimiento por idioma no esta detallado.
- Restricciones de licencia: MIT, heredada del checkpoint original; se recomienda revisar `UPSTREAM_QWEN_LICENSE` y `NOTICE` del repositorio por si existen condiciones adicionales del modelo base de la familia Qwen.
- Requisitos de hardware estrictos: la cuantizacion NVFP4 esta orientada a vLLM y a GPUs NVIDIA con soporte del formato; no se documenta compatibilidad con llama.cpp, Ollama u otros motores, lo que limita las opciones de despliegue.
- Contexto: la configuracion recomendada por el autor es de 32 768 tokens; superar ese limite no esta garantizado.
- Cuantizacion: la perdida de fidelidad frente a BF16 es medible (Mean KL 0,0643); en tareas sensibles a la precision de probabilidades conviene validar con evaluaciones propias.
- Produccion: al ser una cuantizacion de terceros (Xylolabs) sobre un modelo de ornith-ai, conviene verificar la trazabilidad y reproducir las metricas de fidelidad antes de desplegarlo.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- Licencia MIT del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/LICENSE
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/UPSTREAM_QWEN_LICENSE
- Aviso legal del repositorio: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/NOTICE
