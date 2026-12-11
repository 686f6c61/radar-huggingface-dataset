# ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.5bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations mediante el framework ExLlamaV3 (formato EXL3) a 4.5 bits por peso. El modelo base es un transformer con arquitectura MoE (mezcla de expertos) que combina 30 capas Gated DeltaNet con 10 capas Qwen Sparse Attention, 256 expertos enrutados con top-8, hyper-conexiones de 4 flujos y una tabla de embeddings n-gram PLE de 128 dimensiones. La cuantizacion reduce el peso en VRAM a 23,27 GB, manteniendo la tabla n-gram fuera de la GPU (15,68 GB en disco/RAM).

El interes de esta ficha reside en la receta de cuantizacion: emplea hessianos de Fisher/KL del lado de salida (metodo YAQA) y calibracion multi-dominio con trazas autodestiladas en BF16, lo que segun el autor minimiza la divergencia KL de salida en lugar del error cuadratico medio de los pesos. Los resultados reportados en la model card muestran una divergencia KL media de 0,02174 en cuatro dominios, frente a 0,02188 del checkpoint FP8 oficial, con un tamano en VRAM notablemente inferior (23,3 GB frente a 39,7 GB).

La relevancia practica es que permite ejecutar un modelo MoE de 35B parametros totales (con aproximadamente 3B activos por token, segun la nomenclatura A3B) en GPUs de consumo alto o en una sola GPU profesional, con una calidad de generacion cercana al BF16 en tareas de codigo, matematicas y agentes. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, hyper-conexiones de 4 flujos, tabla PLE n-gram de 128 dimensiones |
| Parametros totales | 35B (nominal del modelo base); 11.624.062.592 parametros reportados en safetensors del repo cuantizado |
| Parametros activos | Aproximadamente 3B por token (nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion incluye pruebas de contexto largo a 8K |
| Tipos de cuantizacion | EXL3 a 4.5 bpw (pesos); tabla PLE n-gram pre-cuantizada a 6 bits; lm_head a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, compatible con ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con una columna vertebral hibrida: 30 capas de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) combinadas con 10 capas de Qwen Sparse Attention. El enrutamiento MoE selecciona 8 de 256 expertos por token, con expertos compartidos y routers protegidos en la cuantizacion. Ademas, incorpora hyper-conexiones de 4 flujos y una tabla de embeddings n-gram PLE (Probabilistic Lookup Embedding) de 128 dimensiones que se mantiene fuera de la VRAM.

La cuantizacion EXL3 de esta ficha se genero con ExLlamaV3 en su rama `dev`, con soporte nativo para `Qwen4MoeForConditionalGeneration`. La receta incluye 260 tensores de hessianos de Fisher/KL del lado de salida (`-s out -r 96 -n 2`) para asignar bits y optimizar la trellis minimizando la divergencia KL downstream. La calibracion combina 300 secuencias empaquetadas de 2048 tokens (unas 614K tokens): aproximadamente 40% trazas de razonamiento y codigo autodestiladas del propio modelo en BF16, y 60% de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones. Se protegen con mas bits el lm_head (8 bits), la columna GDN/QSA, los routers, los expertos compartidos y las hyper-conexiones. El modulo MTP (multi-token prediction) se actualizo el 2026-12-09 con los pesos de Qwen del 2026-12-07, elevando la aceptacion de borradores especulativos del 61,5% al 80,4% con `num_draft_tokens=3`.

## Capacidades

- Generacion de texto y razonamiento general en modo conversacional e instrucciones.
- Razonamiento matematico con respuestas de integridad exacta (la evaluacion incluye 12 problemas de matematicas con enteros exactos).
- Generacion de codigo Python ejecutable (12 prompts en la suite de evaluacion).
- Codigo agentico: resolucion de tareas de ingenieria de software con multiples pasos.
- Soporte de contexto largo: evaluado en ventanas de 8K tokens.
- Decodificacion especulativa mediante modulo MTP integrado, con aceptacion de borradores del 80,4%.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en un servidor ExLlamaV3 con 23,3 GB de pesos en VRAM y generar codigo Python ejecutable, con una precision del 64,58% en la suite verificable de 48 prompts del autor, superior al BF16 de referencia (60,42%) en esa misma suite.
- Agente de ingenieria de software: las tareas de codigo agentico son uno de los dominios evaluados con menor divergencia KL (0,01220), lo que lo hace adecuado para pipelines de resolucion de issues y refactorizacion multi-paso.
- Razonamiento matematico asistido: con KL de 0,01043 en matematicas, es apropiado para tutoria o verificacion de calculos donde se requiere integridad exacta en enteros.
- Despliegue en una sola GPU profesional: con 23,3 GB de pesos, cabe en una RTX 4090 de 24 GB (con margen ajustado) o en una A100/H100 de 40-80 GB, permitiendo servir un MoE de 35B en hardware de gama alta de consumo.
- Atencion al cliente con contexto largo: la evaluacion a 8K tokens muestra KL de 0,00881, el mejor de la comparativa en ese dominio, lo que respalda conversaciones multi-turno extensas.
- Generacion especulativa de bajo coste: el modulo MTP actualizado permite decodificacion especulativa con 80,4% de aceptacion, reduciendo el numero de borradores rechazados en un 58% y mejorando el throughput en produccion.
- Prototipado e investigacion: al estar bajo Apache 2.0 y en formato EXL3, es util para experimentar con tecnicas de cuantizacion y evaluacion de divergencia KL sin restricciones de licencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre conjuntos retenidos de 5 dominios (KL divergence, menor es mejor) y una suite verificable de 48 prompts (precision, mayor es mejor):

| Checkpoint | Pesos (VRAM) | PLE n-gram (RAM/Disco) | KL agentico | KL codigo | KL matematicas | KL general | KL contexto 8K | KL medio 4 dominios | Precision 48 prompts | Longitud tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 (ref) | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 oficial | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3.05bpw | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| EXL3 4.5bpw (esta ficha) | 23,3 GB | 15,7 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| EXL3 5.05bpw | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| EXL3 6.05bpw | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son mediciones de divergencia KL y una suite propia del autor.

## Requisitos de hardware

- VRAM para inferencia: 23,27 GB (21,67 GiB) para los pesos en GPU a 4.5 bpw, mas la cache de contexto segun la longitud de secuencia.
- RAM/disco adicional: 15,68 GB (14,60 GiB) para la tabla PLE n-gram de 128 dimensiones (`ngram_embedding.safetensors`), que se mantiene fuera de la VRAM.
- Tamano total en disco: 38,95 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumo, RTX 4090 (24 GB) con margen muy ajustado para los pesos, por lo que conviene reducir la cache o usar cuantizaciones menores (3.05bpw) si se necesita contexto amplio.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB para pesos; en GPUs de 16 GB no cabe esta cuantizacion.
- Despliegue: ExLlamaV3 (framework nativo del formato EXL3). No compatible directamente con vLLM, llama.cpp, Ollama ni TGI al ser formato EXL3.
- Latencia y throughput: no disponibles de forma absoluta; el modulo MTP con 80,4% de aceptacion de borradores a `num_draft_tokens=3` mejora el throughput en decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Pesos VRAM | Precision 48 prompts (autor) |
|---|---|---|---|---|---|---|
| EXL3 4.5bpw (esta ficha) | 35B MoE (A3B) | no disponible | Apache 2.0 | EXL3 / safetensors | 23,3 GB | 64,58% |
| Qwen4-35B-A3B BF16 | 35B MoE (A3B) | no disponible | Apache 2.0 | safetensors | 72,7 GB | 60,42% |
| Qwen4-35B-A3B-FP8 oficial | 35B MoE (A3B) | no disponible | Apache 2.0 | safetensors | 39,7 GB | 58,33% |
| RadixArk NVFP4 | 35B MoE (A3B) | no disponible | Apache 2.0 | NVFP4 | 26,4 GB | 58,33% |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks estandar que permitan contrastar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4.5 bpw introduce una divergencia KL no nula respecto al BF16 (0,02174 de media en 4 dominios), con mayor degradacion en el dominio general/instrucciones (0,05079) que en codigo o matematicas.
- La longitud de tokens generada es un 8,7% mayor que en BF16 (1,087x), lo que puede afectar a costes de inferencia y a la paridad de formato en produccion.
- El formato EXL3 solo es compatible con ExLlamaV3; no funciona con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- La tabla PLE n-gram debe residir en RAM o disco, anadiendo 15,68 GB de requisitos fuera de la GPU.
- Los resultados de precision proceden de una suite propia de 48 prompts del autor, no de benchmarks estandar, por lo que no son directamente comparables con MMLU, HumanEval o GSM8K.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion; deben asumirse los del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B en su repositorio original.
- El modulo MTP se actualizo el 2026-12-09; versiones anteriores del repo pueden tener menor aceptacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion EXL3 3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Cuantizacion EXL3 5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Cuantizacion EXL3 6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Framework ExLlamaV3: no disponible en la informacion proporcionada
