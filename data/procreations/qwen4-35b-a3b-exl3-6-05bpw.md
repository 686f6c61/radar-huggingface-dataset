# ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-6.05bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Utiliza el framework ExLlamaV3 (EXL3) con un regimen de 6,05 bits por peso, concebido para reducir el espacio en VRAM manteniendo la divergencia KL respecto al modelo BF16 original lo mas baja posible dentro de la familia de cuantizaciones EXL3 del mismo autor. El modelo base es un MoE de Qwen con arquitectura hibrida, que combina capas Gated DeltaNet y Qwen Sparse Attention, 256 expertos enrutados con top-8 y una tabla de embeddings n-gram PLE de 128 dimensiones que se mantiene fuera de la VRAM.

La relevancia de esta ficha es practica: el checkpoint ocupa 29,41 GB de pesos en GPU (27,39 GiB) mas 20,80 GB de tabla n-gram en disco o RAM de sistema, lo que permite servir un modelo de gran tamano en GPUs de 32 GB o en configuraciones multi-GPU consumer, algo imposible con el BF16 de referencia (72,7 GB). El autor documenta una evaluacion con kernel real frente a BF16, FP8 oficial y NVFP4 de RadixArk, lo que permite comparar la perdida de calidad de forma cuantitativa.

La licencia es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors con cuantizacion EXL3, por lo que la inferencia requiere ExLlamaV3 y no es compatible directamente con llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, 4 hyper-connections, tabla PLE n-gram de 128 dimensiones |
| Parametros totales | 14.694.293.120 (segun safetensors del repo cuantizado); el nombre del modelo base indica 35B-A3B |
| Parametros activos | top-8 de 256 expertos enrutados (modelo base tipo A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso configura 65536 tokens de cache) |
| Tipos de cuantizacion | EXL3 a 6,05 bpw; tabla PLE n-gram pre-cuantizada a 8 bits; head_bits = 8 para lm_head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts hibrida: 30 capas Gated DeltaNet (atencion lineal de tipo state space) combinadas con 10 capas de Qwen Sparse Attention, 256 expertos enrutados con activacion top-8, cuatro hyper-connections y una tabla de embeddings n-gram PLE de 128 dimensiones. Esta ultima se almacena en `ngram_embedding.safetensors` y permanece en disco o RAM de sistema, no en VRAM, lo que reduce de forma notable el presupuesto de memoria en GPU.

La cuantizacion EXL3 se genero con ExLlamaV3 `dev`, que incorpora soporte nativo para `Qwen4MoeForConditionalGeneration`. El autor aplica Hessians de Fisher/KL del lado de salida (260 tensores, calculados con `yaqa_hessians.py` con `-s out -r 96 -n 2`) para que la asignacion de bits y la optimizacion de trellis minimicen la divergencia KL de salida en lugar del error cuadratico medio sobre los pesos. La calibracion combina 300 secuencias empaquetadas de 2048 tokens (unas 614.000 tokens), con aproximadamente un 40% de trazas de razonamiento y codigo autodestiladas del propio BF16 y un 60% de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instruction-following. Se protegen con mas bits el lm_head (8 bits), la columna GDN/QSA, los routers, los expertos compartidos y las hyper-connections.

## Capacidades

- Generacion de texto y razonamiento general, con soporte para trazas de razonamiento autodestiladas del modelo BF16.
- Generacion de codigo, incluido codigo Python ejecutable y tareas de codificacion agentica.
- Razonamiento matematico con respuestas de entero exacto en la suite de evaluacion del autor.
- Capacidades de agente y razonamiento multi-paso, evaluadas en el dominio `agentic_coding`.
- Seguimiento de instrucciones generales, evaluado en el dominio `general_if`.
- Contexto largo, con evaluacion especifica en la ventana `8K long_context` y ejemplo de uso con cache de 65.536 tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el checkpoint mantiene una KLD de 0,01050 en el dominio de codigo frente a BF16 y un 58,33% de acierto en la suite verificable de 48 prompts, por lo que es adecuado para autocompletado y generacion de funciones en pipelines internos donde se prioriza el coste de VRAM sobre la fidelidad absoluta.
- Codificacion agentica: con KLD de 0,01018 en `agentic_coding`, el modelo puede sostener bucles de agente con multiples pasos y llamadas a herramientas en entornos de desarrollo, ejecutando y corrigiendo codigo de forma iterativa.
- Razonamiento matematico asistido: la KLD de 0,00892 en `math_reasoning` y la evaluacion con problemas de entero exacto lo hacen util para tutoria o verificacion de calculos en entornos educativos o de analisis.
- Asistentes con contexto largo: la evaluacion en `8K long_context` (KLD 0,00719) y la posibilidad de configurar una cache de 65.536 tokens permiten resumir documentos extensos o mantener conversaciones multi-turno con historial amplio.
- Despliegue en estaciones de trabajo con GPU de 32 GB: los 29,41 GB de pesos en VRAM mas la tabla n-gram en RAM del sistema permiten servir el modelo en una unica GPU de 32 GB, algo inviable con el BF16 de 72,7 GB.
- Evaluacion comparativa de cuantizaciones: al publicar el autor variantes a 3,05, 4,5, 5,05 y 6,05 bpw con las mismas metricas, este checkpoint sirve como referencia para decidir el punto de equilibrio entre VRAM y calidad en un despliegue concreto.
- Sustitucion de FP8 oficial en inferencia ExLlamaV3: con una media KLD de 0,01766 frente a 0,02188 del FP8 oficial y menor huella de pesos (29,4 GB frente a 39,7 GB), es una alternativa razonable cuando el stack ya usa ExLlamaV3.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, medidos con kernel real sobre dominios estrictamente reservados y una suite de 48 prompts verificables:

| Checkpoint | Pesos (VRAM) | PLE n-gram (RAM/Disco) | KLD agentic | KLD coding | KLD math | KLD general | KLD 8K | Media KLD 4 dom. | Acierto 48 prompts | Longitud vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 (oficial) | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3,05bpw | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| EXL3 4,5bpw | 23,3 GB | 15,7 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| EXL3 5,05bpw | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| EXL3 6,05bpw (este) | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

## Requisitos de hardware

- VRAM para pesos: 29,41 GB (27,39 GiB) en GPU. Adicionalmente, la tabla PLE n-gram de 20,80 GB (19,37 GiB) debe residir en disco o RAM de sistema.
- Tamano total en disco: 50,21 GB.
- GPU recomendadas: una GPU de 32 GB (A100 40 GB, RTX 5090 de 32 GB o similar) con margen ajustado para cache KV; el modelo no cabe en GPUs consumer de 24 GB con esta cuantizacion.
- Configuraciones multi-GPU: dos RTX 4090 de 24 GB o dos RTX 3090 permiten repartir los pesos con holgura para cache y contexto.
- Despliegue: exclusivamente ExLlamaV3 (clase `Config`, `Model`, `Cache`, `Tokenizer`, `Generator`). No hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI en la informacion proporcionada.
- Cache: el ejemplo del autor configura `max_num_tokens=65536`; el consumo de KV depende de la longitud efectiva de contexto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD medio) | Pesos en VRAM | Licencia | Formato |
|---|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-EXL3-6.05bpw (este) | 14,69B (safetensors) | no disponible | 0,01766 | 29,4 GB | Apache 2.0 | safetensors EXL3 |
| Qwen4-35B-A3B-FP8 (oficial) | mismo base | no disponible | 0,02188 | 39,7 GB | Apache 2.0 | FP8 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo base | no disponible | 0,04120 | 26,4 GB | no disponible | NVFP4 |
| ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw | mismo base | no disponible | 0,02174 | 23,3 GB | Apache 2.0 | safetensors EXL3 |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: la media KLD de 0,01766 frente a BF16 implica divergencias en la distribucion de salida, especialmente en el dominio general (KLD 0,04103), el mas afectado.
- El acierto en la suite de 48 prompts (58,33%) es inferior al BF16 (60,42%) y la longitud media de generacion es un 5,1% superior, lo que puede afectar a costes de inferencia y a formatos estrictos.
- Las variantes de menor bpw del mismo autor muestran que el acierto no es monotono con la precision (4,5bpw alcanza 64,58%), por lo que la eleccion de cuantizacion debe validarse sobre el caso de uso concreto.
- La tabla PLE n-gram debe residir en disco o RAM; si el host no dispone de 20,8 GB libres, el modelo no puede cargarse correctamente.
- Requiere ExLlamaV3; no es compatible con llama.cpp, Ollama, vLLM ni TGI, lo que limita las opciones de despliegue y el ecosistema de herramientas.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los corpus de calibracion autodestilados.
- Modelo con 99 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante 4,5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante 5,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantizacion NVFP4 de referencia: RadixArk/Qwen4-35B-A3B-NVFP4 (sin URL completa en la informacion proporcionada)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
