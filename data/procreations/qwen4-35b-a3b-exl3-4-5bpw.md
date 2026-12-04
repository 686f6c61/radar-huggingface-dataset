# ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.5bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations bajo licencia Apache 2.0. Se trata de un checkpoint en formato EXL3 (ExLlamaV3) a 4,5 bits por peso, pensado para ejecutar el modelo original en GPUs con menos VRAM sin degradar de forma significativa la calidad de generacion. El autor emplea una receta de cuantizacion con Hessianos de Fisher/KL calculados en la salida y calibracion multi-dominio con trazas auto-destiladas en BF16.

El modelo base es un MoE de la familia Qwen4 con 30 capas Gated DeltaNet y 10 capas de Qwen Sparse Attention, 256 expertos enrutados con top-8, hyper-conexiones de 4 flujos y una tabla de embeddings n-gram PLE de 128 dimensiones con 20,5B de parametros. El checkpoint cuantizado ocupa 39,02 GB en disco, frente a los 113,7 GB del BF16 de referencia, y esta disenado para su uso con ExLlamaV3.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento y codigo de gran tamano en hardware mas asequible, con una perdida de calidad medida en divergencia KL frente al BF16 que el autor situa en torno a 0,0217 de media en cuatro dominios, y con una precision en un conjunto de 48 prompts verificables del 64,58 %, superior a la del FP8 oficial (58,33 %) segun los datos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, hyper-conexiones de 4 flujos, tabla PLE n-gram de 128 dimensiones |
| Parametros totales | 11.624.062.592 (segun safetensors); la model card cita 20,5B en la tabla PLE y un modelo base de 35B-A3B |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de uso configura cache de 65.536 tokens) |
| Tipos de cuantizacion | EXL3 a 4,5 bpw; tabla PLE a 6 bits; lm_head a 8 bits; proteccion de alta precision en columna GDN/QSA, routers, expertos compartidos y hyper-conexiones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de Qwen Sparse Attention, lo que da lugar a una arquitectura hibrida orientada a contextos largos y a un coste de atencion reducido. Sobre esa columna se dispone un MoE con 256 expertos enrutados y top-8, ademas de expertos compartidos, routers y hyper-conexiones de cuatro flujos que conectan las representaciones entre capas. La tabla PLE n-gram de 128 dimensiones anade una senal de embeddings de n-gramas de gran capacidad.

La cuantizacion EXL3 se realizo con ExLlamaV3 en su rama `dev`, con soporte nativo de `Qwen4MoeForConditionalGeneration`. El autor calculo 260 tensores Hessianos de Fisher/KL en la salida (`yaqa_hessians.py -s out -r 96 -n 2`) para que la asignacion de bits y la optimizacion de trellis minimicen la divergencia KL de salida en lugar del error cuadratico medio de los pesos. La calibracion empleo 300 secuencias empaquetadas de 2048 tokens (unos 614K tokens), con aproximadamente un 40 % de trazas auto-destiladas en BF16 de razonamiento y codigo y un 60 % de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones.

## Capacidades

- Generacion de texto y razonamiento multi-paso en dominios de codigo, matematicas e instrucciones generales.
- Codigo agentico y ejecutable: la evaluacion del autor incluye 16 prompts de codigo agentico y 12 de Python ejecutable.
- Razonamiento matematico con respuestas de entero exacto (12 prompts en la suite de evaluacion).
- Seguimiento de instrucciones generales (8 prompts en la suite de evaluacion).
- Contexto largo: evaluado en la ventana de 8K tokens y con cache configurable hasta 65.536 tokens en el ejemplo de uso.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el checkpoint conserva un KLD bajo en el dominio de codigo (0,01355) y mantiene paridad de longitud de tokens frente a BF16 con un factor de 1,087x, lo que permite integrarlo en pipelines de generacion y revision de codigo con ExLlamaV3.
- Asistentes de codificacion agentica: los 16 prompts de codigo agentico de la suite de evaluacion muestran que el modelo mantiene el comportamiento multi-paso tras la cuantizacion, adecuado para agentes que editan repositorios o ejecutan herramientas.
- Razonamiento matematico verificado: util para resolver problemas con respuesta exacta, como los 12 prompts de entero exacto evaluados, en entornos donde se requiere comprobacion automatica del resultado.
- Despliegue en GPUs de gama alta para consumo: con 39,02 GB en disco, el checkpoint cabe en una unica GPU de 48 GB (A6000, L40S, RTX 6000 Ada) o en configuraciones multi-GPU consumer, permitiendo servir el modelo sin el coste de los 113,7 GB del BF16.
- Sustitucion del FP8 oficial en entornos ExLlamaV3: el autor reporta un KLD medio de cuatro dominios de 0,02174 frente a 0,02188 del FP8 oficial, con mayor precision en la suite de 48 prompts (64,58 % frente a 58,33 %), lo que lo hace competitivo para inferencia de produccion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para investigadores que comparan EXL3, FP8 y NVFP4 en las mismas tareas, gracias a la tabla de KLD por dominio publicada.

## Benchmarks y rendimiento

Datos de la model card del autor, evaluados con kernels reales frente a BF16:

| Checkpoint | Tamano | KLD agentico | KLD codigo | KLD matematicas | KLD general | KLD contexto 8K | KLD medio 4 dominios | Precision 48 prompts | Longitud de tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 de referencia | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42 % (29/48) | 1,000x |
| FP8 oficial | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33 % (28/48) | 1,048x |
| NVFP4 RadixArk | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33 % (28/48) | 1,042x |
| EXL3 3,05 bpw | 33,00 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33 % (28/48) | 1,010x |
| **EXL3 4,5 bpw** | **39,02 GB** | **0,01220** | **0,01355** | **0,01043** | **0,05079** | **0,00881** | **0,02174** | **64,58 % (31/48)** | **1,087x** |
| EXL3 5,05 bpw | 46,25 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25 % (27/48) | 1,026x |
| EXL3 6,05 bpw | 50,28 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33 % (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 39,02 GB en disco; se necesita al menos esa cantidad de VRAM mas overhead de cache, por lo que una GPU de 48 GB es el minimo practico para una sola tarjeta.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB, RTX 6000 Ada 48 GB, A6000 48 GB. En consumer, requiere configuraciones multi-GPU (por ejemplo, dos RTX 4090 de 24 GB) o cuantizaciones menores del mismo modelo (3,05 bpw, 33 GB).
- Cabe en consumer GPU: no en una unica tarjeta de 24 GB; si en configuraciones de dos o mas GPU consumer sumando 48 GB o mas.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. El ejemplo de uso configura una cache de 65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio 4 dominios | Precision 48 prompts | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EXL3 4,5 bpw (este) | 35B-A3B | no disponible | 0,02174 | 64,58 % | Apache 2.0 | Hugging Face |
| FP8 oficial Qwen | 35B-A3B | no disponible | 0,02188 | 58,33 % | Apache 2.0 | Hugging Face |
| NVFP4 RadixArk | 35B-A3B | no disponible | 0,04120 | 58,33 % | no disponible | Hugging Face |
| EXL3 3,05 bpw | 35B-A3B | no disponible | 0,03495 | 58,33 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint solo es utilizable con ExLlamaV3; no se indica soporte para otros motores de inferencia, lo que limita su portabilidad frente a GGUF o safetensors estandar.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos; al ser una cuantizacion, hereda los del modelo base Qwen4-35B-A3B.
- La longitud de contexto oficial del modelo base no se especifica en la informacion disponible; el ejemplo de uso configura 65.536 tokens de cache, pero no se confirma como contexto nativo.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento multilingue sin evaluacion adicional.
- La evaluacion del autor se basa en una suite propia de 48 prompts y en KLD por dominio, no en benchmarks estandar publicos, por lo que la comparacion con otros modelos no es directa.
- El factor de longitud de tokens frente a BF16 es 1,087x, lo que implica respuestas algo mas largas y un mayor coste de generacion en ese aspecto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados publicados.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion EXL3 3,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Cuantizacion EXL3 5,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantizacion EXL3 6,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVFP4 RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
