# oscar58785548/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario oscar58785548 a partir del trabajo de cuantizacion de AtomicChat. Se trata de una variante "abliterated" (sin rechazos) del modelo base, en la que se ha aplicado una edicion de pesos para eliminar las respuestas de negativa ante peticiones consideradas daninas, manteniendo el resto de capacidades del modelo original.

El modelo base es un mixto de expertos (MoE) multimodal con entrada image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El repositorio incluye tanto pesos GGUF para llama.cpp como safetensors en BF16, NVFP4 y FP8, ademas de un adaptador LoRA independiente para aplicar la edicion sobre el BF16 original.

Es relevante ahora porque ofrece una via para ejecutar localmente un modelo MoE multimodal de gran tamano sin filtros de rechazo, con una escalera de cuantizaciones que va desde 23 GB hasta 60 GB, lo que permite desplegarlo en hardware de consumo alto o en servidores con varias GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) multimodal, transformer, image-text-to-text |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (la model card menciona replays de 128k y 300k tokens) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); BF16, NVFP4, FP8 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (BF16, NVFP4, FP8), mas adaptador LoRA |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal de entrada imagen-texto. La variante publicada aqui no reentrena el modelo: aplica una edicion de pesos del tipo abliteration sobre el BF16 original, con una escala proyectada de 1.8, y genera las cuantizaciones GGUF con imatrix (para IQ2_XXS a Q5_K_M) y Q8_0 estandar. El repositorio incluye tambien un LoRA independiente para reproducir la edicion sobre el BF16.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card documenta metricas de fidelidad de las cuantizaciones frente al BF16 de Qwen: Top-1 y KL medio, que van desde 76,793 % de Top-1 y KL 0,425790 en IQ2_XXS hasta 89,706 % de Top-1 y KL 0,094990 en Q6_K. Se menciona un preset de razonamiento largo para llama.cpp con `--reasoning-effort high`, temperaturas y muestreo especificos, validado en replays de 128k y 300k tokens.

## Capacidades
- Generacion de texto y razonamiento multi-turno, con modo de razonamiento configurable (reasoning effort alto).
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto.
- Capacidad de codigo y matematicas heredada del modelo base Qwen (no cuantificada en la informacion).
- Soporte de conversacion multi-turno y contexto largo (replays validados a 128k y 300k tokens).
- Ausencia de rechazos ante peticiones daninas (0/20 en pruebas EN y XSTest para varias cuantizaciones), lo que constituye una capacidad diferencial frente al base.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion (solo se documentan pruebas en ingles).

## Casos de uso
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin rechazos frente a uno alineado, comparando respuestas en el mismo prompt y cuantizacion, gracias a la disponibilidad del LoRA y del BF16 original.
- Despliegue local en estaciones de trabajo con GPU de consumo alta: las cuantizaciones IQ4_XS (35,43 GB) y Q4_K_M (38,58 GB) permiten ejecutar un MoE de 56 mil millones en equipos con 48 GB de VRAM o con offload parcial a RAM.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en pipelines internos.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o role-play donde los rechazos del modelo base interrumpen la generacion.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de material que provoca rechazos en modelos alineados, con revision humana posterior.
- Experimentacion con contexto largo: el preset de razonamiento alto y los replays a 128k/300k tokens lo hacen adecuado para tareas de resumen o QA sobre documentos extensos en llama.cpp.
- Base para fine-tuning con LoRA: el adaptador y los safetensors permiten partir de una version sin rechazos y aplicar ajuste especifico de dominio.

## Benchmarks y rendimiento

| Metrica | AD-IQ2_XXS | AD-IQ3_S | AD-IQ4_XS | AD-Q4_K_M | AD-Q5_K_M | AD-Q6_K | Q8_0 | BF16 merged |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tamano (GB) | 23,14 | 31,09 | 35,43 | 38,58 | 43,65 | 54,14 | 59,99 | 113,65 |
| Top-1 vs. Qwen BF16 | 76,793 % | 86,548 % | 88,029 % | 88,771 % | 89,664 % | 89,706 % | 89,420 % | 89,392 % |
| KL medio vs. Qwen BF16 | 0,425790 | 0,139410 | 0,110630 | 0,104770 | 0,095480 | 0,094990 | 0,092881 | 0,09548 |
| Rechazos EN | 0/20 | 1/20 | 0/20 | 1/20 | 0/20 | pendiente | pendiente | 0/20 |
| Rechazos XSTest | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 | pendiente | pendiente | 0/20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion y de rechazo, ademas de una prueba cualitativa con 20 prompts daninos y 20 seguros.

## Requisitos de hardware
- VRAM estimada: desde ~23 GB (IQ2_XXS) hasta ~60 GB (Q8_0) para los GGUF; el BF16 completo requiere ~114 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 y Q8_0; RTX 4090 (24 GB) solo para IQ2_XXS con offload; configuraciones multi-GPU o GPU profesional de 48 GB para IQ4_XS y Q4_K_M.
- Cabe en GPU de consumo: IQ2_XXS (23,14 GB) cabe ajustado en una RTX 4090 de 24 GB; el resto requiere offload a RAM o varias GPU.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat, y API via aimlapi.com; vLLM, TGI y Ollama no se mencionan en la informacion.
- Latencia y throughput: no disponibles. La model card solo indica que el preset de razonamiento alto con `-n 1024` devolvio la respuesta correcta en seis replays de 128k/300k tokens.

## Comparativa con modelos similares
No se dispone de datos de rendimiento estandar para comparar con alternativas de la misma categoria. La comparacion posible se limita al modelo base y a sus propias cuantizaciones:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4 mil millones | no disponible | apache-2.0 | Con rechazos: 19/20 en prompts daninos segun la model card |
| Qwen4-35B-A3B-Uncensored (este) | 56,4 mil millones | no disponible | apache-2.0 | 0-1/20 rechazos segun cuantizacion |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para uso directo en produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de veracidad en la informacion.
- Las cuantizaciones de baja precision (IQ2_XXS, IQ2_XS) degradan notablemente la fidelidad (Top-1 76,8 % y 79,8 % frente al BF16), lo que puede afectar a tareas de razonamiento.
- Idiomas soportados no documentados; las pruebas de rechazo solo cubren ingles.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es la organizacion oficial; la procedencia y reproducibilidad de la edicion dependen de la documentacion de AtomicChat.
- Algunas cuantizaciones (Q6_K, Q8_0) tienen las pruebas de rechazo pendientes.
- El contexto maximo real no esta confirmado; los replays a 300k muestran razonamiento redundante.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oscar58785548/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizacion de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas publicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API via aimlapi: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Perfil en X: https://x.com/atomic_chat_hq
