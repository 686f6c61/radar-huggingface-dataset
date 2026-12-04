# ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.05bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations bajo licencia Apache 2.0. Se trata de un checkpoint en formato ExLlamaV3 (EXL3) a 3,05 bits por peso que reduce el modelo original de 113,7 GB en BF16 a 33,0 GB en disco, manteniendo una divergencia KL muy contenida frente a la referencia. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura hibrida: 30 capas Gated DeltaNet combinadas con 10 capas Qwen Sparse Attention, 256 expertos enrutados con top-8 y conexiones de hiperconexion de 4 flujos.

La relevancia de esta ficha radica en que demuestra que es posible comprimir un MoE de gran tamano hasta un tercio de su huella en BF16 con una perdida de calidad medible y acotada, lo que abre la puerta a desplegar modelos de esta categoria en hardware mas modesto. El autor emplea una receta de cuantizacion poco habitual: calculo de hessianos Fisher/KL del lado de salida (YAQA) y calibracion multi-dominio con trazas autodestiladas del propio modelo en BF16.

El checkpoint esta pensado para inferencia con ExLlamaV3 y no incluye pesos en safetensors estandar ni GGUF. El repositorio ocupa 33,0 GB e incorpora una tabla de embeddings n-gram PLE de 128 dimensiones pre-cuantizada a 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, hiperconexiones de 4 flujos |
| Parametros totales | 8.616.189.568 (segun safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | A3B (aproximadamente 3 mil millones activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la evaluacion incluye long context de 8K) |
| Tipos de cuantizacion | EXL3 a 3,05 bpw; tabla PLE n-gram a 6 bits; head_bits=8 para lm_head |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3), no compatible con llama.cpp ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos tipos de capas de atencion: 30 capas Gated DeltaNet (un mecanismo de estado recurrente lineal) y 10 capas de Qwen Sparse Attention. La capa MoE cuenta con 256 expertos enrutados con activacion top-8, expertos compartidos y conexiones de hiperconexion de 4 flujos. Incluye ademas una tabla de embeddings n-gram PLE (Positional Language Embedding) de 128 dimensiones. Esta cuantizacion preserva la columna vertebral GDN/QSA, los routers, los expertos compartidos y las hiperconexiones con bits altos de proteccion.

La receta de cuantizacion del autor combina tres tecnicas: (1) hessianos Fisher/KL del lado de salida calculados con `yaqa_hessians.py` (`-s out -r 96 -n 2`), que permiten que la asignacion de bits y la optimizacion de trellis minimicen la divergencia KL de salida en lugar del error cuadratico medio de los pesos; (2) calibracion multi-dominio con 300 secuencias de 2048 tokens (aproximadamente 614K tokens) compuestas en un 40% por trazas autodestiladas del modelo en BF16 sobre razonamiento y codigo, y un 60% por corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones; (3) proteccion de precision con head_bits=8 en lm_head y bits altos en las partes criticas de la arquitectura.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico y resolucion de problemas de enteros exactos, segun la suite de evaluacion del autor.
- Generacion de codigo Python ejecutable, evaluada con 12 prompts de codigo ejecutable en la suite de 48 prompts.
- Codigo agentico y flujos de ingenieria de software, evaluados en el dominio `agentic_coding`.
- Seguimiento de instrucciones de proposito general (`general_if`).
- Manejo de contexto largo, con evaluacion especifica en 8K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamano en una sola GPU de 48 GB: con 33,0 GB en disco, el checkpoint cabe en GPUs como A6000, L40S o RTX 6000 Ada, permitiendo servir un modelo de la categoria 35B-A3B sin infraestructura multi-GPU.
- Generacion de codigo en produccion con ExLlamaV3: la preservacion de bits altos en lm_head y la calibracion sobre corpus de codigo agentico lo hacen adecuado para asistentes de programacion integrados en editores o pipelines de CI/CD mediante la API de ExLlamaV3.
- Razonamiento matematico asistido: la evaluacion sobre 12 prompts de matematicas de enteros exactos sugiere uso en tutoria o verificacion de calculos, con la advertencia de que la precision medida (28/48 en la suite global) exige validacion externa.
- Agentes de codificacion multi-paso: el dominio `agentic_coding` es uno de los evaluados con menor KLD (0,02018), lo que respalda su uso en flujos de agente que editan repositorios y ejecutan pruebas.
- Procesamiento de documentos largos de hasta 8K tokens: la evaluacion de long context a 8K con KLD de 0,01451 permite resumir o extraer informacion de contratos, informes o articulos de esa longitud.
- Experimentacion e investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de la receta YAQA y de la comparativa frente a FP8 oficial y NVFP4, util para estudiar el impacto de la cuantizacion en MoE hibridos.
- Servicio de chat de proposito general con seguimiento de instrucciones: el dominio `general_if` presenta la mayor degradacion (KLD 0,08008), por lo que es el caso menos recomendado sin evaluacion adicional.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre divergencia KL en cinco dominios retenidos y una suite de 48 prompts verificables:

| Checkpoint | Tamano | KLD agentic coding | KLD coding | KLD math | KLD general | KLD 8K long ctx | Media 4 dominios | Precision 48 prompts | Longitud tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 oficial | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3,05bpw (este) | 33,00 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| EXL3 4,5bpw | 39,02 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| EXL3 5,05bpw | 46,25 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| EXL3 6,05bpw | 50,28 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33 GB de pesos mas cache KV y overhead de ExLlamaV3; con contexto de 64K tokens el consumo adicional puede ser significativo.
- GPUs recomendadas: A6000 (48 GB), L40S (48 GB), RTX 6000 Ada (48 GB), A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con contexto muy reducido y posible offload; en RTX 5090 (32 GB) al limite, no garantizado por el tamano de 33 GB. En GPUs de 48 GB cabe con holgura.
- Opciones de despliegue: exclusivamente ExLlamaV3 (API `exllamav3`), con `Config`, `Model`, `Cache`, `Tokenizer` y `Generator`. No hay soporte GGUF, por lo que llama.cpp, Ollama y TGI no son opciones directas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | KLD medio 4 dominios | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.05bpw (este) | 8,6B declarados / 35B-A3B base | no disponible | 33,00 GB | 0,03495 | Apache 2.0 | EXL3 |
| Qwen4-35B-A3B-FP8 oficial | 35B-A3B | no disponible | 60,2 GB | 0,02188 | Apache 2.0 | FP8 |
| RadixArk Qwen4-35B-A3B-NVFP4 | 35B-A3B | no disponible | 46,9 GB | 0,04120 | no disponible | NVFP4 |
| Qwen4-35B-A3B-EXL3-4.5bpw | 35B-A3B | no disponible | 39,02 GB | 0,02174 | Apache 2.0 | EXL3 |

Frente al FP8 oficial, esta cuantizacion ocupa un 45% menos de disco con una KLD media un 60% superior; frente al NVFP4, ocupa un 30% menos y mejora la KLD media. La variante 4,5bpw del mismo autor ofrece mejor fidelidad a cambio de 6 GB adicionales.

## Limitaciones y advertencias

- La KLD en el dominio `general_if` (0,08008) es la mas alta de la tabla y supera la del NVFP4, lo que indica degradacion notable en seguimiento de instrucciones generales.
- La precision en la suite de 48 prompts es identica a FP8 y NVFP4 (28/48), pero inferior a la variante 4,5bpw (31/48) y a BF16 (29/48); no debe asumirse paridad con el modelo original.
- La longitud de tokens generados difiere un 1,0% respecto a BF16, lo que puede afectar a sistemas que dependen de formatos estrictos.
- Solo es compatible con ExLlamaV3; no hay pesos GGUF ni safetensors estandar, lo que limita el ecosistema de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar terminos.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en contextos superiores a 8K tokens.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente de la receta.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante EXL3 4,5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
