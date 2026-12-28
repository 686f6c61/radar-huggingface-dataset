# strangecreator/Conductor-2665-MLX-8bit

## Resumen

Conductor-2665-MLX-8bit es una cuantizacion en 8 bits del modelo Conductor-2665, un ajuste fino directo de Qwen4-35B-A3B (arquitectura MoE de tipo qwen4) publicado por el usuario strangecreator. El modelo base se construyo mediante edicion de activaciones basada en preferencias (activation steering) aplicada a las proyecciones de salida de atencion de 14 de las 40 capas, con la correccion fusionada en los pesos. La version MLX-8bit esta empaquetada para ejecutarse en Apple Silicon con la libreria MLX, orientada a flujos de inferencia locales multimodal (pipeline image-text-to-text).

El modelo resuelve la necesidad de ejecutar un MoE de gran tamano con calidad cercana al BF16 en hardware de Apple Silicon, reduciendo el tamano de pesos de 113,65 GB (BF16) a 60,33 GB. Es relevante ahora por su enfoque peculiar de ajuste: en lugar de un entrenamiento completo con RLHF/DPO, aplica una correccion de bajo rango y reescalado por fila sobre matrices de atencion concretas, manteniendo el resto de tensores identicos al checkpoint original de Qwen.

La liberacion incluye variantes BF16, MLX 8-bit, MLX 4-bit, GGUF Q8_0 y GGUF Q4_K_M, lo que permite desplegar el mismo modelo en pipelines con Transformers/vLLM, Apple MLX o llama.cpp. La arquitectura es Mixture-of-Experts con atencion lineal y completa alternadas, segun los tensores modificados descritos por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) con capas de atencion lineal y completa |
| Parametros totales | no disponible (el nombre sugiere 35B en total y 3B activos, pero el recuento no esta verificado) |
| Parametros activos | no disponible (no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (esta build); el autor publica tambien MLX 4-bit, GGUF Q8_0 y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con libreria MLX (repo de 60,4 GB; pesos MLX 8-bit de 60,33 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un Mixture-of-Experts de 40 capas que alterna atencion lineal y atencion completa: las capas 14, 16-18, 20-22 y 24-26 usan `linear_attn.out_proj.weight` y las capas 15, 19, 23 y 27 usan `self_attn.o_proj.weight`. El ajuste modifica 14 de 40 capas, cada una con una proyeccion que mapea 4.096 caracteristicas de atencion a 2.048 canales de salida. La correccion se aplica como `W_new = ((W.float() + (A @ B).T) * scale[:, None]).bfloat16()`, con factores `A` de forma 4.096 x 58, `B` de 58 x 2.048 y un vector de 2.048 escalas por capa.

El entrenamiento parte de una edicion de steering basada en preferencias y ajusta esa edicion para mantener las activaciones derivadas sobre ejemplos de preferencia y permanecer cerca de las activaciones originales de Qwen en ejemplos de programacion, matematicas y conocimiento general. No se menciona RLHF ni DPO convencional; todos los tensores no modificados coinciden con el checkpoint original de Qwen. La build MLX 8-bit cuantiza estos pesos corregidos a 8 bits para Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento en modo directo; el autor reporta resultados con "reasoning off" y con "reasoning effort low" en sus benchmarks.
- Capacidad multimodal imagen-texto (pipeline image-text-to-text); el autor indica que para imagenes en GGUF se empareje con el proyector de vision F16 compartido (`mmproj-Conductor-2665-F16.gguf`, 0,90 GB).
- Codigo: evaluado en CodeMMLU (completado y reparacion de codigo) y LiveCodeBench Lite hard.
- Matematicas: evaluado en AIME 2024 y 2025 y tinyGSM8K.
- Tool calling y agentes: evaluado en BFCL V4 Memory retrieval con sesiones precargadas y 6 rondas de herramienta, y BrowseComp-Plus con busqueda local BM25.
- Recuperacion de contexto largo: evaluado con RULER-style retrieval sintetico a 4K y 8K.
- Ejecucion en Apple Silicon mediante MLX (`mlx-vlm`) y en entornos con llama.cpp o Transformers/vLLM segun la build.

## Casos de uso

- Asistente multimodal local en Mac: con MLX 8-bit y el proyector de vision F16 permitiria conversaciones imagen-texto en Apple Silicon sin salir del dispositivo, aprovechando la cuantizacion 8-bit (60,33 GB) para reducir las necesidades de memoria frente al BF16 de 113,65 GB.
- Generacion y reparacion de codigo en IDE local: el modelo muestra rendimiento alto en CodeMMLU completion (86,59%) y repair (86,59% en MLX 8-bit), adecuado para autocompletado y correccion dentro de extensiones de editor con un backend MLX.
- Agentes con memoria y uso de herramientas: su evaluacion en BFCL V4 Memory retrieval (84,52% en BF16, por encima del base Qwen en 78,71%) lo orienta a tareas con multiples sesiones precargadas y rondas de tool calling.
- Busqueda web o documental asistida: con el protocolo BrowseComp-Plus (BM25 local, 6 rondas) se puede integrar en pipelines RAG que requieran recuperacion iterativa con busqueda local.
- Evaluacion matematica de apoyo en investigacion: los resultados en AIME y tinyGSM8K permiten usarlo como generador de soluciones paso a paso en modo reasoning, aunque con ligeras perdidas respecto a Qwen base en AIME (85,00% frente a 88,33%).
- Banco de pruebas de cuantizacion en Apple: el autor documenta comparativas entre BF16, MLX 8/4 y GGUF Q8/Q4, por lo que sirve como caso de estudio para medir el impacto de la cuantizacion en un MoE multimodal.
- Despliegue offline en flujos con datos sensibles: la build GGUF Q4_K_M (37,11 GB) ejecutable en llama.cpp facilita entornos sin GPU dedicada y sin red.

## Benchmarks y rendimiento

Evaluacion directa (reasoning off), 12.330 preguntas totales, precisión zero-shot al elegir la siguiente letra tras barajar opciones:

| Benchmark | Items | Qwen BF16 | Conductor BF16 | MLX 8-bit |
|---|---:|---:|---:|---:|
| MMLU-Pro (11.590) | 11.590 | 50,47% | 49,96% | 49,67% |
| CodeMMLU completion | 164 | 84,76% | 86,59% | 86,59% |
| CodeMMLU repair | 76 | 59,21% | 65,79% | 59,21% |
| tinyARC | 100 | 97,00% | 98,00% | 96,00% |
| tinyHellaSwag | 100 | 84,00% | 86,00% | 86,00% |
| tinyMMLU | 100 | 74,00% | 78,00% | 77,00% |
| tinyTruthfulQA | 100 | 78,00% | 73,00% | 73,00% |
| tinyWinoGrande | 100 | 83,00% | 78,00% | 77,00% |

Comparativa previa en BF16 (un intento greedy por pregunta en vLLM):

| Benchmark | Effort | Items | Qwen BF16 | Conductor BF16 |
|---|---|---:|---:|---:|
| AIME 2024+2025 | low | 60 | 88,33% | 85,00% |
| LiveCodeBench Lite hard | low | 154 | 30,52% | 24,68% |
| BFCL V4 Memory retrieval | low | 155 | 78,71% | 84,52% |
| BrowseComp-Plus local search | low | 139 | 34,53% | 35,97% |
| tinyGSM8K | off | 100 | 98,00% | 99,00% |
| RULER-style retrieval 4K/8K | off | 48 | 100,00% | 100,00% |

Los resultados de la build MLX 8-bit en los benchmarks de respuesta directa estan en linea con el BF16 y muy proximos a Qwen base (diferencia de 0,8 puntos en MMLU-Pro). No hay datos de benchmarks especificos adicionales para esta build de cuantizacion fuera de la tabla comparativa anterior.

## Requisitos de hardware

- Tamanos publicados por el autor: BF16 113,65 GB, MLX 8-bit 60,33 GB, MLX 4-bit 35,27 GB, GGUF Q8_0 59,51 GB, GGUF Q4_K_M 37,11 GB, proyector de vision F16 0,90 GB.
- VRAM o memoria unificada estimada: alrededor de 60 GB para MLX 8-bit y Q8_0; alrededor de 35-37 GB para MLX 4-bit y Q4_K_M. El autor indica que en oMLX se puede activar el offload a disco de la tabla PLE (PLE SSD offload) para reducir el uso de memoria.
- Hardware recomendado: Apple Silicon para la build MLX; en llama.cpp, GPU con al menos ~60 GB de VRAM para Q8_0 o ~37 GB para Q4_K_M. No hay datos especificos para A100, H100 o RTX 4090 en la informacion disponible.
- Encaje en consumer GPU: la build Q4_K_M (~37 GB) puede ejecutarse en GPU consumer de 48 GB o en configuraciones con offload parcial; no cabe entera en una RTX 4090 de 24 GB sin offload. La build MLX se apoya en memoria unificada de Apple Silicon.
- Opciones de despliegue: MLX a traves de `mlx-vlm` (con `tiktoken` y `xgrammar`) y oMLX en Apple Silicon; llama.cpp con los GGUF (mas proyector de vision F16 para imagenes); Transformers y vLLM para BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor incluye un archivo `benchmarks.json` con conteos exactos y huellas de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-Pro / CodeMMLU completion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conductor-2665-MLX-8bit | no disponible verificado; nombre sugiere 35B-A3B | no disponible | 49,67% / 86,59% | Apache 2.0 | Hugging Face (repo MLX 8-bit) |
| Conductor-2665 BF16 | idem base | no disponible | 49,96% / 86,59% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | no disponible verificado | no disponible | 50,47% / 84,76% | Apache 2.0 (segun repo de referencia) | Hugging Face |
| Conductor-2665-GGUF Q4_K_M | idem base | no disponible | 50,22% / 88,41% | Apache 2.0 | Hugging Face |

La comparativa directa mas proxima es frente al propio Qwen4-35B-A3B: Conductor mejora en CodeMMLU completion y BFCL V4 Memory retrieval (86,59% y 84,52% en BF16), empeora en AIME (85,00% frente a 88,33%) y LiveCodeBench Lite hard (24,68% frente a 30,52%) y queda ligeramente por debajo en MMLU-Pro (49,96% frente a 50,47%). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo en la documentacion disponible.
- Riesgo de alucinacion: el rendimiento baja en tinyTruthfulQA (73,00% en BF16 y MLX 8-bit frente a 78,00% de Qwen base), lo que indica una posible regresion en veracidad.
- Limitaciones de contexto o idioma: no se han publicado datos sobre longitud de contexto maxima ni sobre idiomas soportados.
- Cuantizacion: la build MLX 8-bit pierde ligeramente frente al BF16 en varios benchmarks (por ejemplo, CodeMMLU repair baja de 65,79% a 59,21%), por lo que conviene validar calidad antes de usar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no aporta avisos adicionales sobre terminos de uso derivados del modelo base; conviene revisar la licencia de Qwen4-35B-A3B.
- Requiere `trust_remote_code` y el directorio `tokenizer-compat/` intacto; en oMLX es obligatorio habilitar "Trust Remote Code" para el tokenizador Qwen4.
- El alcance del recuento de parametros esta sin verificar; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir del nombre "35B-A3B".
- El repo tiene 0 descargas y 0 likes; no hay validacion comunitaria ni informes independientes.
- La build depende de un fork de `mlx-vlm` con soporte Qwen4; la compatibilidad con versiones oficiales no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- Modelo base (BF16): https://huggingface.co/strangecreator/Conductor-2665
- Build MLX 4-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Build GGUF: https://huggingface.co/strangecreator/Conductor-2665-GGUF
- Proyector de vision F16: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint original de Qwen referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d75
- mlx-vlm (fork con soporte Qwen4): https://github.com/Neywa-Labs/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- CodeMMLU: https://huggingface.co/datasets/Fsoft-AIC/CodeMMLU/tree/main/code_completion
- tinyBenchmarks (ARC, HellaSwag, MMLU, TruthfulQA, WinoGrande, GSM8K): https://huggingface.co/datasets/tinyBenchmarks
- AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024
- AIME 2025: https://huggingface.co/datasets/math-ai/aime25
- LiveCodeBench Lite: https://huggingface.co/datasets/livecodebench/code_generation_lite
- BFCL V4 Memory: https://gorilla.cs.berkeley.edu/blogs/16_bfcl_v4_memory.html
- BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus
- RULER: https://github.com/NVIDIA/RULER
