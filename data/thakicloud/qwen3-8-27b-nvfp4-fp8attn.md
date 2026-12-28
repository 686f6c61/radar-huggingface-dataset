# ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN

## Resumen

ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN es una version cuantizada en precision mixta del modelo vision-language Qwen/Qwen3.8-27B, publicada por ThakiCloud. Combina NVFP4 (4 bits, W4A4 con group_size 16) en la pila MLP con FP8 (8 bits, W8A8 dinamico) en todas las proyecciones de atencion, dejando la torre de vision, `lm_head` y las normas en BF16. El resultado ocupa 22,90 GB en disco frente a los 55,59 GB del checkpoint bf16 original, una reduccion de 2,43x.

El modelo esta pensado para servir inferencia de un VLM de 27B en GPUs con memoria limitada (por ejemplo, B200 o H100) usando vLLM, manteniendo calidad cercana a bf16 en tareas de vision-lenguaje y razonamiento general. La cuantizacion se construyo con llm-compressor mediante GPTQ oneshot sobre 1.024 muestras de calibracion textual.

Su relevancia actual reside en que demuestra empiricamente que aplicar FP8 a la atencion en lugar de 4 bits de forma indiscriminada reduce el tamano y aumenta el throughput simultaneamente (de 3.186 a 3.513 tokens/s a concurrencia 128), aunque con una perdida potencial en razonamiento matematico que el propio autor marca como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion estandar (16 capas `self_attn`) y atencion lineal/SSM (48 capas `linear_attn`), mas torre de vision; inferido de la model card |
| Parametros totales | 27,36 B (checkpoint publicado) / 27,78 B (checkpoint original) / 18.800.348.400 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio medida (`max_model_len=32768`) |
| Tipos de cuantizacion | NVFP4 W4A4 group_size 16 (MLP), FP8 W8A8 dinamico (atencion), BF16 (torre de vision, `lm_head`, normas); ~6,59 bits por peso sobre el original / ~6,69 sobre el publicado |
| Idiomas soportados | en, ko (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B presenta una arquitectura hibrida: 16 capas con atencion estandar (`self_attn`) y 48 capas con atencion lineal (`linear_attn`, de tipo SSM), lo que suma 64 capas de lenguaje, mas una torre de vision para entrada image-text-to-text. La model card indica que el checkpoint original incluye una cabeza de prediccion multi-token de 0,42 B de parametros que esta version no incluye, de ahi la diferencia entre 27,78 B y 27,36 B.

La cuantizacion se realizo con llm-compressor mediante GPTQ oneshot sobre 1.024 muestras de calibracion textual. Los modulos MLP (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a NVFP4 W4A4 con group_size 16; todas las proyecciones de atencion (`self_attn.*` y `linear_attn.*`) pasan a FP8 W8A8 dinamico; la torre de vision, `lm_head` y las normas de `linear_attn` permanecen en BF16. El autor justifica esta mezcla comparando con su version NVFP4 pura (solo MLP a 4 bits): cuantizar la atencion a 8 bits reduce el peso total de 30,14 GB a 22,90 GB y aumenta el throughput, porque la atencion concentraba trafico de memoria que el paso a 4 bits del MLP no tocaba. No hay informacion en la model card sobre el entrenamiento original del modelo base (tokens, dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y comprension de imagenes (image-text-to-text).
- Razonamiento multimodal: evaluado en MMMU en modo multiple-choice.
- Razonamiento matematico: evaluado en GSM8K (resultados no verificados, ver advertencias).
- Razonamiento general: evaluado en ARC-Challenge.
- Seguimiento de instrucciones: evaluado en IFEval prompt-strict.
- Capacidades multilingues en ingles y coreano: evaluadas con HAERAE, KoBEST y belebele-ko.
- Modo de razonamiento extendido (thinking): la model card menciona que el modelo puede generar respuestas largas de razonamiento que se truncan con presupuestos cortos; el checkpoint base genera etiquetas think, no documentadas de forma explicita para esta version.
- Inferencia optimizada para vLLM con `CompilationMode.VLLM_COMPILE` y opcion `--kv-cache-dtype fp8`.
- Tool calling / function calling y comportamiento de agente: no documentados en la informacion disponible.

## Casos de uso

- Servicio de VLM en produccion con vLLM sobre B200 o H100: el checkpoint de 22,90 GB permite servir un modelo de 27B con `max_model_len=32768` y `gpu_memory_utilization=0.90` liberando memoria para el KV cache, algo inviable con el bf16 de 55,59 GB en una unica GPU de 80 GB.
- Analisis de documentos con imagenes: entrada image-text-to-text combinada con ventana de 32.768 tokens permite procesar paginas escaneadas, tablas o capturas junto con texto largo en una sola peticion.
- Atencion al cliente multimodal multi-turno: el modelo mantiene conversaciones con imagenes adjuntas (capturas de error, productos) y turnos largos dentro del contexto de 32k.
- Modulo de razonamiento visual en pipelines de extraccion estructurada: el modelo se usaria como etapa de verificacion o descripcion sobre imagenes antes de pasar el texto a otro sistema, con el throughput de 3.513 tokens/s a concurrencia 128 como referencia para dimensionar el servicio.
- Despliegue en mercados coreano e ingles: las evaluaciones en HAERAE, KoBEST y belebele-ko muestran que la cuantizacion no degrada de forma medible el rendimiento en coreano (diferencias de -0,17 a -1,00 pp con p > 0,7), por lo que es adecuado para productos bilngues eno-coreano.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para equipos que quieran reproducir el trade-off NVFP4 en MLP + FP8 en atencion frente a cuantizaciones uniformes, con las metricas de throughput y MMMU ya publicadas.

## Benchmarks y rendimiento

Throughput en tokens/s (in=2048, out=256, una sola B200, mediana de tres repeticiones por nivel, configuracion comun `max_num_seqs=256`, `max_model_len=32768`, `gpu_memory_utilization=0.90`, `CompilationMode.VLLM_COMPILE`):

| Build | Tamano | c=1 | c=128 | c=128 vs bf16 |
|---|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16) | 55,59 GB | 86,5 | 2.141,4 | — |
| NVFP4 puro (solo MLP) | 30,14 GB | 126,3 | 3.186,2 | 1,488x |
| Esta build | 22,90 GB | 138,8 | 3.513,3 | 1,641x |
| Esta build + `--kv-cache-dtype fp8` | 22,90 GB | 138,9 | 3.586,3 | 1,675x |

Calidad en MMMU validation (multiple-choice, `max_new_tokens=16384`, temperatura 0, 232 items emparejados):

| Build | MMMU-val MC (232 paired) | McNemar vs bf16 | Pares discordantes |
|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16) | 0,8836 | — | — |
| NVFP4 puro `-txt` | 0,8922 | p = 0,688 | 6 |
| Esta build | 0,8707 | p = 0,581 | 13 |
| Esta build + KV FP8 | 0,9009 | p = 0,344 | 10 |

Calidad en otras tareas (n = 600, vLLM v0.27.1 + lm-eval 0.4.12):

| Tarea | bf16 | Esta build | Delta | p |
|---|---|---|---|---|
| GSM8K strict-match | 0,5333 | 0,4500 | −8,33 pp | 0,004 (no verificado) |
| HAERAE | 0,7709 | 0,7654 | −0,55 pp | 0,821 |
| KoBEST | 0,6770 | 0,6670 | −1,00 pp | 0,712 |
| belebele-ko | 0,9000 | 0,8983 | −0,17 pp | 0,922 |
| ARC-Challenge | 0,5700 | 0,5733 | +0,33 pp | — |
| IFEval prompt-strict | 0,3050 | 0,3179 | +1,29 pp | — |

## Requisitos de hardware

- VRAM estimada para inferencia: 22,90 GB de pesos; el autor sirvio con `gpu_memory_utilization=0.90` en una B200 y `max_model_len=32768`, lo que deja el KV cache y activaciones en el resto de la memoria asignada. No se indica la VRAM total medida.
- GPU recomendadas: B200 (configuracion usada en las mediciones); una H100 de 80 GB es el entorno natural para servir con 32.768 tokens de contexto y `max_num_seqs=256` dado el tamano del checkpoint.
- GPU de consumo: no confirmado en la informacion disponible; 22,90 GB de pesos mas KV cache de 32k exigiria una tarjeta con al menos 24 GB en configuraciones reducidas de contexto y concurrencia, no verificadas por el autor.
- Opciones de despliegue: vLLM (soportado, etiqueta `vllm`, con `CompilationMode.VLLM_COMPILE` y `--kv-cache-dtype fp8`); transformers (libreria declarada); llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Throughput medido: 138,8 tokens/s a concurrencia 1 y 3.513,3 tokens/s a concurrencia 128 en B200; 3.586,3 tokens/s con KV cache FP8. Latencia individual no publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento MMMU / throughput c=128 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16) | 27,78 B | no disponible (servido a 32k) | bf16 | MMMU 0,8836 / 2.141,4 t/s | no disponible en la informacion | Hugging Face |
| NVFP4 puro de ThakiCloud (`-NVFP4-GPTQ-txt`) | no disponible | no disponible | NVFP4 solo MLP | MMMU 0,8922 / 3.186,2 t/s | apache-2.0 | Hugging Face |
| Esta build (NVFP4 + FP8 attn) | 27,36 B | 32.768 tokens | NVFP4 MLP + FP8 atencion | MMMU 0,8707 / 3.513,3 t/s | apache-2.0 | Hugging Face |
| unsloth/Qwen3.8-27B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | no disponible | Hugging Face (mencionado en la model card) |

## Limitaciones y advertencias

- Riesgo de truncamiento mayor que bf16 en MMMU con presupuesto de 16.384 tokens: 22 items truncados frente a 13 en bf16 (tasa de veredicto 0,896 frente a 0,953). El autor no encuentra explicacion a que razone mas tiempo.
- Las cifras de GSM8K (−8,33 pp con p = 0,004) estan marcadas como no verificadas por el propio autor: lm-eval con `max_gen_toks=256` truncaba el razonamiento y producia un 37,3% de respuestas vacias (medido en unsloth/Qwen3.8-27B-NVFP4, no en este checkpoint). No deben usarse como perdida medida.
- El resultado de MMMU con n=232 solo puede detectar efectos grandes; no descarta diferencias pequenas de calidad.
- La cuantizacion en atencion afecta potencialmente a ejes sensibles como razonamiento matematico; el propio autor reconoce que esta build pierde mas en esa direccion que su variante NVFP4 solo MLP, aunque la medicion sea no concluyente.
- La model card no documenta sesgos conocidos, comportamiento de alucinacion ni pruebas de seguridad.
- Los idiomas oficialmente declarados son ingles y coreano; el resto de idiomas no estan evaluados.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B y sus dependencias de vision.
- No incluye la cabeza de prediccion multi-token del checkpoint original (0,42 B de parametros), por lo que funciones que dependan de ella no estaran disponibles.
- La model card menciona una medicion de "rebuild noise floor" cuyo bloque esta truncado en la informacion disponible; no se puede citar completa.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante NVFP4 solo MLP: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt (referenciada en la model card)
- unsloth/Qwen3.8-27B-NVFP4: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4 (mencionada en la model card)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
