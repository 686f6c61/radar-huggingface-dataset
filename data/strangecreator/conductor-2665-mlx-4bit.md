# strangecreator/Conductor-2665-MLX-4bit

## Resumen

Conductor-2665-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo Conductor-2665, un ajuste fino directo de Qwen4-35B-A3B realizado por el usuario strangecreator mediante tecnicas de activation steering basado en preferencias. El modelo original es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision y lenguaje (image-text-to-text), disenado para ejecutarse en Apple silicon a traves de la libreria MLX.

La relevancia de esta version 4-bit radica en que reduce el peso de 113,65 GB (BF16) a 35,27 GB, permitiendo ejecutar un modelo MoE de gran tamano en equipos con memoria unificada limitada, como Macs con Apple silicon. El modelo conserva la arquitectura Qwen4, el pipeline image-text-to-text y la licencia Apache 2.0.

El modelo aplica steering sobre las capas 14 a 27 del modelo base y esta pensado para tareas de razonamiento matematico, programacion en Python, busqueda y memoria, con modos de esfuerzo de razonamiento configurables (off, low, high, xhigh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), qwen4_moe, con activation steering en capas 14-27 |
| Parametros totales | no disponible (el recuento no esta verificado; el modelo base se denomina Qwen4-35B-A3B, pero no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor ofrece tambien BF16, MLX 8-bit, GGUF Q8_0 y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,27 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino directo de Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con capacidad de procesamiento de imagen y texto. La innovacion principal es el uso de activation steering basado en preferencias para modificar el comportamiento del modelo en las capas 14 a 27, sin necesidad de un entrenamiento completo desde cero. Esta tecnica permite orientar las respuestas del modelo hacia preferencias especificas manteniendo la arquitectura y los pesos base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste. El modelo soporta un parametro de esfuerzo de razonamiento (`--reasoning-effort`) con valores off, low, high y xhigh, lo que sugiere un modo de razonamiento configurable en el que el modelo puede generar cadenas de pensamiento internas antes de responder. La version MLX-4bit es una cuantizacion del modelo Conductor-2665 original, no un reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en dominios de matematicas y programacion.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte para un proyector de vision compartido en los builds GGUF.
- Generacion de codigo en Python, evaluado con LiveCodeBench Lite.
- Razonamiento matematico de competicion, evaluado con AIME 2024 y 2025.
- Busqueda y memoria multiturno, evaluado con BrowseComp-Plus (6 rondas) y BFCL retrieval check.
- Modos de esfuerzo de razonamiento configurables (off, low, high, xhigh).
- Soporte de tool calling y function calling segun la evaluacion BFCL mencionada.
- Ejecucion en Apple silicon mediante MLX, con opcion de PLE SSD offload para reducir el uso de memoria.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico avanzado: el modelo alcanza un 90,00% en AIME 2024+2025 con esfuerzo high, por lo que es adecuado para asistencia en problemas de competicion y verificacion de soluciones matematicas.
- Generacion de codigo Python: con un 28,12% pass@1 en LiveCodeBench Lite hard con esfuerzo low, puede integrarse en pipelines de revision de codigo o generacion de tests unitarios donde se requiera una primera propuesta.
- Busqueda y memoria multiturno: el modelo soporta conversaciones de 6 rondas con recuperacion de documentos (BrowseComp-Plus), util para asistentes de investigacion que consultan indices locales.
- Ejecucion local en Mac: al ocupar 35,27 GB en 4-bit, permite desplegar un MoE de gran tamano en equipos Apple silicon con memoria unificada suficiente, sin depender de GPUs CUDA.
- Evaluacion de tecnicas de activation steering: el modelo sirve como caso de estudio para investigadores que quieran comparar el efecto del steering en capas 14-27 frente al modelo base Qwen4.
- Prototipado de agentes con tool calling: la evaluacion BFCL retrieval check sugiere soporte para llamadas a funciones, util en prototipos de agentes que combinan razonamiento y acceso a herramientas.
- Ajuste de esfuerzo de razonamiento: el parametro `--reasoning-effort` permite equilibrar latencia y precision, util en entornos donde se necesita controlar el coste computacional (por ejemplo, effort off para respuestas rapidas).

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo BF16 original (Conductor) con Qwen4 base. No se han publicado resultados especificos para la version MLX-4bit en la informacion disponible; los datos siguientes corresponden al modelo BF16 y a Qwen4.

| Benchmark | Protocolo | Items | Esfuerzo | max_tokens | Qwen4 | Conductor BF16 |
|---|---|---|---:|---:|---:|---:|
| AIME 2024+2025 | Integer, 30/año | 60 | off | 32.768 | 55,00% | 63,33% |
| AIME 2024+2025 | Integer, 30/año | 60 | low | 32.768 | 83,33% | 88,33% |
| AIME 2024+2025 | Integer, 30/año | 60 | high | 32.768 | 88,33% | 90,00% |
| AIME 2024+2025 | Integer, 30/año | 60 | xhigh | 32.768 | 88,33% | 83,33% |
| LiveCodeBench Lite | Hard sample, pass@1 | 32 | off | 32.768 | 9,38% | 12,50% |
| LiveCodeBench Lite | Hard sample, pass@1 | 32 | low | 32.768 | 25,00% | 28,12% |
| LiveCodeBench Lite | Hard sample, pass@1 | 32 | high | 32.768 | 21,88% | 25,00% |
| LiveCodeBench Lite | Hard sample, pass@1 | 32 | xhigh | 32.768 | 18,75% | 25,00% |
| LiveCodeBench Lite | All hard test5-6, pass@1 | 154 | low | 32.768 | 30,52% | 24,68% |
| BrowseComp-Plus | Shard 1, BM25, 6 rondas | 139 | off | 6.144 | 31,65% | 34,53% |
| BrowseComp-Plus | Shard 1, BM25, 6 rondas | 139 | low | 6.144 | 33,09% | 35,25% |

Nota: en `xhigh`, Qwen4 alcanzo el limite de tokens en 23 de 32 problemas de programacion y Conductor en 21. En BrowseComp-Plus con `xhigh`, Qwen4 completo 59 de 139 respuestas y Conductor 68; los intentos incompletos cuentan como fallo. La tabla de seis modelos usa vLLM ejecutando los pesos cuantizados decodificados en BF16 sobre CUDA.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 35,27 GB de pesos en 4-bit; se necesita memoria adicional para el contexto y activaciones, por lo que se recomienda al menos 40-48 GB de memoria unificada.
- GPU recomendadas: Apple silicon con memoria unificada suficiente (Mac Studio, MacBook Pro con configuraciones de 64 GB o mas). No esta pensado para GPUs CUDA en formato MLX; para CUDA se ofrecen los builds GGUF y BF16.
- Cabe en consumer GPU: en el ecosistema Apple silicon, si se dispone de 48 GB o mas de memoria unificada. En GPUs CUDA consumer (por ejemplo, RTX 4090 con 24 GB) no cabe en 4-bit MLX; habria que usar builds GGUF Q4_K_M (37,11 GB), que tampoco caben en 24 GB.
- Opciones de despliegue: MLX con mlx-vlm (build Qwen4 con tiktoken y xgrammar), oMLX con Trust Remote Code y PLE SSD offload; llama.cpp para los builds GGUF (Q8_0 y Q4_K_M); Transformers y vLLM para el build BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Conductor-2665-MLX-4bit | no disponible (base Qwen4-35B-A3B) | no disponible | Apache 2.0 | Hugging Face, MLX | 35,27 GB, Apple silicon |
| Conductor-2665 (BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face, Transformers/vLLM | 113,65 GB |
| Conductor-2665-MLX-8bit | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX | 60,33 GB |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face | Modelo base original |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; los benchmarks de busqueda (BrowseComp-Plus) muestran tasas de exito del 31-35%, lo que indica margen de error en tareas de recuperacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan disponibles; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B.
- Caveats para produccion: el modelo esta disenado para Apple silicon con MLX; no es directamente portable a CUDA sin usar los builds GGUF o BF16. La cuantizacion 4-bit puede degradar la precision frente al BF16; los benchmarks publicados corresponden al BF16, no al 4-bit. El modelo base emplea tokenizador Qwen4, que requiere Trust Remote Code. La evaluacion con `xhigh` muestra un numero elevado de intentos que agotan el limite de tokens (23/32 en Qwen4, 21/32 en Conductor), lo que puede afectar a tareas de razonamiento extenso.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Modelo base BF16: https://huggingface.co/strangecreator/Conductor-2665
- Build MLX 8-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- Build GGUF: https://huggingface.co/strangecreator/Conductor-2665-GGUF
- GGUF Q8_0: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q8_0.gguf
- GGUF Q4_K_M: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/Conductor-2665-Q4_K_M.gguf
- Proyector de vision F16: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Benchmarks detallados: https://huggingface.co/strangecreator/Conductor-2665/blob/main/benchmarks.json
