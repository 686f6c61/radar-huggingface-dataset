# Xylolabs/Ornith-1.5-35B-A3B-NVFP4

## Resumen

Ornith-1.5-35B-A3B-NVFP4 es una version cuantizada del modelo multimodal Ornith-1.5-35B-A3B, publicado por Xylolabs a partir del checkpoint original de ornith-ai. Se trata de un transformer de tipo Mixture of Experts (MoE) con 35.951.822.704 parametros totales y 3B de parametros activos por token (segun indica el sufijo A3B), disenado para tareas de image-text-to-text, es decir, comprension conjunta de imagenes y texto con generacion de respuestas conversacionales.

La relevancia de esta publicacion no reside en el modelo base sino en el proceso de cuantizacion: Xylolabs aplica una combinacion de ModelOpt en formato `MIXED_PRECISION` que asigna `W4A16_NVFP4` a 30.841 proyecciones lineales (expertos enrutados y compartidos del MoE, mas `lm_head`) y FP8 a 130 proyecciones de atencion, manteniendo el encoder visual y los pesos de prediccion multi-token (MTP) en BF16 bit-exacto. El resultado ocupa 23,420 GB en 5 shards, lo que reduce drasticamente el espacio frente a una version BF16 y facilita el despliegue en GPUs con memoria limitada.

El modelo conserva la licencia MIT del checkpoint upstream y esta pensado para cargarse con `transformers` (version 5.27.0 en las pruebas del autor). Es una opcion practica para quien necesite un MoE multimodal de ~36B con cuantizacion agresiva pero calibrada, sin renunciar a la fidelidad del encoder visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal image-text-to-text, con encoder visual y modulo MTP; tipo `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (indicado por el sufijo A3B; no se detalla el reparto exacto por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `W4A16_NVFP4` en 30.841 lineales (expertos enrutados y compartidos, `lm_head`); FP8 E4M3 en 130 proyecciones de atencion; BF16 bit-exacto en vision, MTP, embeddings, routers y norms |
| Idiomas soportados | no disponible (la model card menciona evaluacion multilingue pero no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, ModelOpt `MIXED_PRECISION` (`config.json` `quantization_config` y `hf_quant_config.json`), 5 shards, 23,420 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con expertos enrutados y expertos compartidos, segun se desprende de la descripcion de las proyecciones cuantizadas. Incorpora un encoder visual (`model.visual.*`, 333 tensores) y un modulo nativo de prediccion multi-token (`mtp.*`, 785 tensores), ambos preservados en BF16 bit-exacto tras la cuantizacion. El tag `qwen3_5_moe` sugiere una arquitectura derivada de la familia Qwen 3.5 MoE, aunque la model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens utilizados.

La innovacion tecnica de esta ficha es el pipeline de cuantizacion: Full-Hessian Block-OBS combinado con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas. Segun el autor, este proceso logra una reduccion del 71,83% en el error cuadratico medio (MSE) completo frente a una cuantizacion RTN del mismo tamano. Las 130 proyecciones de atencion se calibran con Hessianas y se almacenan en FP8, mientras que el resto de lineales usan NVFP4 empaquetado en `uint8` con escalas `weight_scale` FP8 E4M3 y `weight_scale_2` FP32. No se documenta en la informacion disponible si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Ornith-1.5-35B-A3B.
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), con encoder visual preservado en BF16.
- Prediccion multi-token nativa (modulo MTP), orientada a decodificacion especulativa y generacion acelerada.
- Razonamiento y respuesta a preguntas evaluados en el conjunto de control de 40 respuestas (`39/40`, frente a `37/40` en BF16).
- Capacidades multilingues: la model card menciona un conjunto held-out multilingue/codigo/prosa, pero no detalla los idiomas cubiertos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no verificadas de forma especifica en la informacion disponible.

## Casos de uso

- Despliegue de un asistente multimodal en GPUs de 24-48 GB: al ocupar 23,420 GB en NVFP4, el modelo cabe en una unica GPU consumer de gama alta o en una GPU profesional de memoria media, permitiendo conversaciones con imagen y texto sin recurrir a parallelism.
- Analisis de documentos con imagenes: el encoder visual en BF16 permite procesar capturas, diagramas o formularios y generar descripciones o extracciones textuales en un mismo pipeline `transformers`.
- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta imagenes (productos, errores de pantalla) y el modelo responde en texto, siempre que la ventana de contexto lo permita (longitud no especificada).
- Prototipado de agentes multimodales: el modulo MTP nativo facilita la decodificacion especulativa, util en entornos de investigacion que necesiten generar varios tokens por paso con latencia reducida.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para comparar NVFP4 frente a BF16 en tareas de vision-lenguaje, con metricas KL y top-1 publicadas sobre WikiText-2, chat y un conjunto held-out.
- Fine-tuning ligero o adaptacion con LoRA: al estar en formato `transformers` y licencia MIT, puede servir de base para adaptaciones especificas, aunque la cuantizacion NVFP4 puede complicar el entrenamiento directo y requerir tecnicas de QLoRA.
- Investigacion en eficiencia de inferencia: util para medir throughput y precision en GPUs SM90 (H200) con kernels NVFP4, comparando el rendimiento frente al modelo BF16 original.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad de la cuantizacion frente a la referencia BF16, no rendimiento absoluto en tareas estandar. Se obtuvieron en una NVIDIA H200 (SM90) con `transformers 5.27.0`, usando pesos dequantizados en proceso y hooks de emulacion software para activaciones FP8.

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 23,420 GB | 0,057174 | 89,70% | 0,080168 | 91,13% | 0,055544 | 91,17% | 39/40 (BF16 37/40; 0 regresiones) |

El autor reporta ademas una reduccion del 71,83% en MSE completo frente a RTN del mismo tamano, y valores de KL para W4A16 puro (3-text mean KL 0,064295) y W4A16 + FP8A8 (0,067636). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,4 GB solo para pesos; con overhead de activaciones y cache KV, se recomienda al menos 28-32 GB para contextos moderados.
- GPU recomendadas: NVIDIA H200 (SM90) es la plataforma de referencia del autor; tambien cabe en A100 40 GB, L40S 48 GB y RTX 4090 24 GB (esta ultima muy justa y probablemente requiera contextos cortos o offload).
- Cabe en GPU consumer: si, en RTX 4090 24 GB de forma ajustada; en GPUs de 32 GB o mas con mayor holgura.
- Opciones de despliegue: la model card indica `transformers` 5.27.0 como via principal; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad, solo de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-35B-A3B-NVFP4 | 35,95B totales / 3B activos | no disponible | NVFP4 + FP8 + BF16 mixto | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35,95B totales / 3B activos | no disponible | BF16 (sin cuantizar) | MIT | Hugging Face |
| Alternativas MoE multimodales de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el checkpoint upstream en BF16, que ofrece mayor fidelidad numerica a costa de un tamano notablemente superior (no publicado en la informacion disponible, pero proporcional a ~4 veces el tamano NVFP4). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto a BF16: KL de 0,057-0,080 y top-1 de 89,70-91,17% en los conjuntos evaluados, lo que puede afectar a tareas sensibles a la precision numerica.
- Las mediciones de precision se obtuvieron con dequantizacion en proceso y emulacion software de FP8, no con kernels de serving reales; el autor no reclama haber ejecutado un motor de serving externo.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Longitud de contexto no especificada, lo que impide garantizar conversaciones de contexto largo.
- Idiomas soportados no enumerados; la evaluacion multilingue es agregada y no permite concluir cobertura por idioma.
- Licencia MIT permite uso comercial, pero se incluyen avisos adicionales (`UPSTREAM_QWEN_LICENSE`, `NOTICE`) que conviene revisar por posibles obligaciones heredadas del modelo base.
- El soporte de tool calling, agentes y decodificacion especulativa con MTP en produccion no esta verificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- BENCHMARKS.md (relativo al repo): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (relativo al repo): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia upstream Qwen (referenciada en el repo): https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-NVFP4/blob/main/UPSTREAM_QWEN_LICENSE
