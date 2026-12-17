# zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ3_S-NInfer

## Resumen

Qwen4-35B-A3B-Uncensored-AD-IQ3_S-NInfer es un artefacto de inferencia en formato `.ninfer` (contenedor propietario de NInfer v3) que empaqueta en un unico archivo los pesos cuantizados del modelo Qwen4-35B-A3B Uncensored de AtomicChat, una variante "abliterated" (sin alineamiento de rechazo) del Qwen4-35B-A3B base de Qwen. El modelo es un transformer híbrido de tipo MoE con 40 capas, 256 expertos enrutados con top-8 y atencion hibrida (GDN, QSA), disenado para inferencia multimodal texto-imagen.

El repositorio no entrena ni modifica pesos: solo reempaqueta el shard `AD-IQ3_S` del GGUF original junto con la tabla PLE en Q8_0 (extraida de un segundo shard), la cabeza MTP de decodificacion especulativa y la torre de vision BF16 de 27 capas. El resultado es un unico contenedor de 42,18 GB que solo puede leer el motor NInfer (`ninfer.exe` / `ninfer-serve.exe`), con soporte de contexto de hasta 262.144 tokens, decodificacion especulativa MTP y vision.

Su relevancia es limitada pero concreta: es un ejemplo de distribucion de modelos open source en un formato de inferencia alternativo a GGUF/safetensors, orientado a Windows + CUDA, con metricas de validacion publicadas sobre una MIG slice de H20. El modelo base Qwen4-35B-A3B es Apache-2.0, y la variante uncensored conserva esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForCausalLM` (familia Flash-Next), transformer MoE hibrido con atencion GDN/QSA, hyper-connections y MTP |
| Parametros totales | 35B (designacion del modelo); tamano del artefacto 42,18 GB |
| Parametros activos | ~3B (A3B), top-8 de 256 expertos enrutados, ancho 512 (compartido 512) |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context 262144`) |
| Tipos de cuantizacion | Mezcla de bloques ggml: IQ3_S (60 tensores), IQ4_XS (50), Q4_K (10), Q8_0 (433), BF16 (23), F32 (335); tabla PLE en Q8_0; vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor NInfer v3, un unico archivo); no compatible con GGUF, safetensors, transformers, vLLM, sglang ni llama.cpp |
| Capas | 40 capas (41 bloques incluyendo el bloque MTP) |
| Dimension oculta | 2048 |
| Cabezas de atencion | 16 cabezas / 2 KV; GDN 16x128 / 32x128; HC 4 streams lowrank 256; indexer 4x128 budget 2048 |
| Torre de vision | 27 capas x 1152, patch 16, merge 2 (`qwen3vl_merger`), BF16 |
| Tabla PLE | 160.003.584 filas x 128, Q8_0 |
| Cabeza MTP | `blk.40.nextn.*` (6 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen4ExpForCausalLM` de la familia Flash-Next: un transformer MoE con 40 capas, dimension oculta 2048, 256 expertos enrutados con top-8 y ancho 512, mas un experto compartido de ancho 512. Incorpora atencion hibrida con Gated DeltaNet (GDN) y QSA, hyper-connections con 4 streams de bajo rango (256), un indexer de atencion dispersa (4 cabezas x 128, presupuesto 2048) y una tabla PLE (n-gram) de 160 millones de filas por 128 dimensiones. Dispone de cabeza MTP (Multi-Token Prediction) para decodificacion especulativa y de una torre de vision de 27 capas para entrada imagen-texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO en la informacion proporcionada. La variante "Uncensored" procede de una abliteration aplicada al modelo base Qwen4-35B-A3B por AtomicChat; este repositorio solo reempaqueta el shard cuantizado AD-IQ3_S en un contenedor NInfer, sustituyendo la tabla PLE Q4_0 original (no soportada por el conversor) por la tabla Q8_0 del mismo modelo en mayor precision.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 262.144 tokens.
- Razonamiento multimodal texto-imagen: la torre de vision BF16 procesa imagenes y las integra en la secuencia (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante MTP (`--spec mtp --draft-tokens 3`), con 44,7 % de aceptacion y 2,34 tokens por ronda medidos en H20.
- Inferencia con cuantizacion mixta IQ3_S/IQ4_XS/Q4_K/Q8_0/BF16/F32 por bloques.
- Soporte de contexto largo mediante indexer de atencion dispersa (budget 2048) y GDN.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.
- Sin restricciones de rechazo por alineamiento (variante uncensored/abliterated).

## Casos de uso

- Inferencia local en Windows con CUDA: el artefacto esta pensado para `ninfer-serve.exe` en Windows con GPU NVIDIA; permite servir el modelo con `--max-context 262144 --kv-capacity auto --max-concurrency 2` sin depender de vLLM ni llama.cpp.
- Analisis de imagenes con descripcion textual: la torre de vision BF16 permite tareas de image captioning y VQA (validado con una imagen de circulo rojo que devolvio "Red circle" con 34,9 ms de etapa de vision).
- Generacion de texto de alta velocidad en una sola GPU: con decodificacion especulativa MTP se alcanzan 264,1 tok/s en H20 MIG (78 SMs), adecuado para servir chat interactivo con baja latencia.
- Experimentacion con modelos sin alineamiento de rechazo: util para investigacion sobre comportamiento de modelos abliterated, evaluacion de sesgos y estudio de mecanismos de refusal, siempre con las cautelas de licencia y contenido.
- Procesamiento de documentos largos: el contexto de 262.144 tokens permite resumir o extraer informacion de documentos extensos en una sola pasada, sin troceado.
- Prototipado de pipelines multimodales en entornos con GPU de datacenter: la validacion sobre MIG slice de H20 (78 SMs) indica que el modelo cabe en particiones de GPU de 78 SMs, lo que facilita el despliegue en infraestructura compartida.
- Evaluacion de formatos de inferencia alternativos: como caso de estudio de conversion GGUF -> `.ninfer` y de comparacion de rendimiento entre motores (159,1 tok/s sin especulacion vs 264,1 tok/s con MTP).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son de validacion del motor NInfer sobre una MIG slice de H20 (78 SMs), con decodificacion greedy:

| Prueba | Resultado |
|---|---|
| Carga | `weights ready 17.3 GiB`, motor listo en 55,4 s (25,2 s en caliente) |
| Texto, `--spec none` | "The capital of France is" -> "Paris."; 159,1 tok/s |
| MTP, `--spec mtp --draft-tokens 3` | 114 borradores / 51 aceptados, 44,7 % de aceptacion, 2,34 tok/ronda; 264,1 tok/s |
| Vision, `--vision` | imagen de circulo rojo -> "Red circle" (etapa de vision 34,9 ms); 156,0 tok/s |

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 42,18 GB en disco; en carga el motor reporta `weights ready 17.3 GiB` (pesos en VRAM tras la carga). Con KV cache para 262.144 tokens y concurrencia 2, la VRAM efectiva sera considerablemente mayor; no se proporciona una cifra exacta.
- GPU recomendadas: validado en H20 MIG slice (78 SMs, arquitectura sm_90). Los builds publicados de NInfer cubren sm86, sm89 y sm120a, lo que incluye RTX 30/40 y Blackwell.
- Cabe en GPU consumer: si, en GPUs con al menos ~24 GB de VRAM para la carga base de pesos (17,3 GiB) mas KV cache; con contexto maximo de 262.144 tokens y concurrencia 2 no cabe en GPUs de 24 GB.
- Opciones de despliegue: exclusivamente NInfer (`ninfer.exe` / `ninfer-serve.exe`) en Windows con CUDA. No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- Latencia y throughput: 159,1 tok/s sin especulacion y 264,1 tok/s con MTP en H20 MIG (78 SMs); etapa de vision 34,9 ms; carga en frio 55,4 s, en caliente 25,2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-AD-IQ3_S-NInfer (este) | 35B totales / ~3B activos, MoE | 262.144 | `.ninfer` (solo NInfer) | Apache-2.0 | Windows + CUDA, motor NInfer |
| Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer | 35B totales / ~3B activos, MoE | 262.144 | `.ninfer` | Apache-2.0 | Windows + CUDA, motor NInfer (artefacto hermano) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos, MoE | No disponible | GGUF (shards) | Apache-2.0 | Multiplataforma con llama.cpp y motores compatibles GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos, MoE | No disponible | safetensors | Apache-2.0 | Multiplataforma con transformers, vLLM, sglang |

## Limitaciones y advertencias

- La variante "Uncensored" ha sido sometida a abliteration: elimina o reduce los mecanismos de rechazo, por lo que puede generar contenido inapropiado, danino o ilegal sin filtros. Es responsabilidad del desplegador aplicar moderacion externa.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- El formato `.ninfer` es propietario y solo lo lee NInfer: no hay portabilidad a vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- La tabla PLE del artefacto no es la del shard AD-IQ3_S original (que usaba Q4_0, no soportado): se sustituyo por la tabla Q8_0 del mismo modelo. Esto implica una mezcla de shards de distinta cuantizacion, aunque a mayor precision en la tabla.
- No hay cabeza de propuesta indexada: `--lm-head-draft` no esta disponible; la decodificacion especulativa solo funciona con MTP.
- El modelo esta etiquetado como `inference: false` en la model card, aunque el artefacto se ha validado con NInfer; la inferencia solo es posible con ese motor.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue.
- La licencia Apache-2.0 se hereda del modelo base Qwen4-35B-A3B; el uso comercial esta permitido por licencia, pero el contenido generado por un modelo abliterated puede tener implicaciones legales y de politica de contenido que deben revisarse.
- El artefacto tiene 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La validacion se realizo sobre una MIG slice de H20 (78 SMs); el rendimiento en GPUs consumer (RTX 4090, etc.) no esta medido en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ3_S-NInfer
- Modelo base GGUF (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto hermano (AD-IQ4_XS): https://huggingface.co/zjwan461/Qwen4-35B-A3B-Uncensored-AD-IQ4_XS-NInfer
- Motor NInfer para Windows: https://github.com/zjwan461/ninfer-windows
