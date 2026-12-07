# Zual/Triolet-35B-A3B

## Resumen

Triolet-35B-A3B es un modelo de mezcla de expertos (MoE) multimodal derivado de Qwen4-35B-A3B mediante un proceso de ternarización y destilación realizado en el LISN (Laboratoire Interdisciplinaire des Sciences du Numérique) de la Université Paris-Saclay. El objetivo es reducir la huella de memoria del modelo original sustituyendo las proyecciones lineales elegibles por pesos ternarios (trits: -1, 0, +1), manteniendo el resto de componentes en coma flotante. El checkpoint denso exportado conserva la arquitectura original de Qwen y se distribuye en BF16 efectivo, mientras que el GGUF empaqueta los pesos ternarios para inferencia en CPU.

El modelo conserva la torre de visión, la tabla n-gram congelada del mecanismo PLE y la cabeza MTP del modelo base, por lo que mantiene capacidades image-text-to-text. El repositorio ocupa 140,2 GB e incluye 33 shards safetensors (113,65 GB decimales) y dos ficheros GGUF: uno de texto con pesos ternarios empaquetados (25,59 GB) y otro con la torre de visión en BF16 (0,903 GB). La relevancia actual reside en que demuestra una ruta viable para comprimir MoE multimodales de gran tamano manteniendo buena parte del rendimiento en tareas de razonamiento matemático basico y generacion, aunque con perdidas notables en benchmarks de razonamiento complejo y codigo.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial. El modelo se publico el 7 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-MoE) con proyecciones ternarias destiladas; clase `Qwen4MoeForConditionalGeneration` |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 4096` y la evaluacion genera hasta 32.768 tokens de salida |
| Tipos de cuantizacion | Ternaria (trits -1/0/+1) en proyecciones elegibles; BF16 para embeddings, cabeza de salida, routers, norms, convoluciones, hyper-connections, indexer, PLE, vision y MTP; GGUF Q2_0 para texto |
| Idiomas soportados | no disponible (la evaluacion menciona pasajes en frances e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, BF16 efectivo), GGUF (Q2_0 texto + mmproj BF16 vision) |

## Arquitectura y entrenamiento

Triolet parte de Qwen4-35B-A3B, un MoE multimodal con torre de vision, mecanismo PLE (con tabla n-gram congelada de 160.003.584 filas de 128 valores BF16, 40,96 GB en el export denso) y cabeza MTP. La destilacion ternaria sustituye cada proyeccion lineal elegible por un peso efectivo `W = Q(L) · Hb · diag(S)`, donde dentro de cada grupo de 128 valores del peso latente los dos tercios de mayor magnitud toman su signo y comparten la magnitud media retenida, mientras el resto se anula. El peso efectivo rota mediante una transformada de Walsh-Hadamard normalizada de 128 anchos y signos fijos sembrados por la anchura de entrada.

Este esquema se aplica a proyecciones lineales elegibles de las capas de lenguaje y a los pesos 3D de los expertos. Quedan en coma flotante embeddings, cabeza de salida, routers, norms, convoluciones, hyper-connections, indexer, PLE (incluida su tabla n-gram congelada), vision y cabeza MTP. El GGUF recupera los trits desde `(W · diag(S)) · Hb` y almacena signos explicitos para la rotacion de entrada. El entrenamiento se realizo con acceso a recursos HPC de IDRIS en Jean Zay (asignacion 2026-A0201017402 de GENCI); no se detalla en la model card el numero de tokens de destilacion ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen y control de `reasoning_effort` (activado/desactivado).
- Razonamiento matematico basico: GSM8K 96,5 % y MATH 90,0 % en la evaluacion del autor.
- Razonamiento complejo degradado: AIME 2025 46,7 %, GPQA-Diamond 58,6 %, con perdidas frente al profesor.
- Generacion de codigo con rendimiento reducido: LiveCodeBench v6 28,0 %.
- Seguimiento de instrucciones: IFBench 33,3 % (prompt-level strict).
- Capacidades multimodales image-text-to-text mediante la torre de vision y el proyector incluidos en el repo.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card.
- Soporte de agentes y multi-step reasoning: no documentado; el modo de razonamiento se controla con `reasoning_effort`.
- Capacidades multilingues: no documentadas; la verificacion numerica usa pasajes en frances e ingles.
- Inferencia en CPU via GGUF con llama.cpp parcheado, y en GPU via Transformers y vLLM.

## Casos de uso

- Despliegue en CPU con recursos limitados: el GGUF Q2_0 de 25,59 GB permite ejecutar el modelo de texto en servidores sin GPU, usando llama.cpp parcheado con el binario incluido en el repositorio.
- Prototipado de asistentes conversacionales con contexto moderado: el ejemplo de vLLM con `--max-model-len 4096` y la plantilla de chat de Qwen permiten montar un endpoint compatible con OpenAI para pruebas internas.
- Tareas de matematicas de nivel escolar y competicion basica: con GSM8K 96,5 % y MATH 90,0 %, es adecuado para tutoria automatizada o generacion de problemas resueltos donde no se requiera razonamiento de alto nivel.
- Investigacion sobre cuantizacion ternaria: sirve como referencia reproducible para estudiar el impacto de la ternarizacion en MoE multimodales, comparando las distribuciones del modelo con el profesor mediante el protocolo KL documentado.
- Procesamiento image-text-to-text en entornos con VRAM ajustada: el proyector BF16 de 0,903 GB junto con el GGUF de texto permite montar un pipeline multimodal en CPU o GPU de gama media.
- Clasificacion y extraccion de informacion con instrucciones estrictas: aunque IFBench es bajo (33,3 %), el modelo puede usarse en tareas de formato simple donde el prompt sea muy restrictivo y se valide la salida con xgrammar.
- Evaluacion comparativa de destilaciones: util como baseline en estudios de compresion de modelos frente a Qwen4-35B-A3B y otras variantes cuantizadas.

## Benchmarks y rendimiento

Resultados publicados por el autor, protocolo vLLM con reasoning effort high, temperatura 0,6, top-p 0,95, una muestra por pregunta y hasta 32.768 tokens de salida (GSM8K y MATH: temperatura 0,7, hasta 8.192 tokens). Precisión en % (pass@1 en LiveCodeBench v6, prompt-level strict en IFBench; GSM8K y MATH sobre los primeros 200 items del test, subconjunto MATH-500).

| Benchmark | Triolet 35B-A3B | Qwen4-35B-A3B |
|---|---:|---:|
| AIME 2025 | 46,7 | 76,7 |
| AIME 2026 | 53,3 | 86,7 |
| HMMT 2025 | 50,0 | 70,0 |
| HMMT 2026 | 33,3 | 75,8 |
| GPQA-Diamond | 58,6 | 84,3 |
| LiveCodeBench v6 | 28,0 | 60,0 |
| IFBench | 33,3 | 44,0 |
| GSM8K | 96,5 | 97,5 |
| MATH | 90,0 | 97,5 |

Verificacion numerica del export: KL media entre Transformers BF16 y el GGUF de texto de 0,00991 nats sobre 119 posiciones en cuatro pasajes fijos en frances e ingles, con el mismo token top en 114/119 posiciones. La comparacion del modelo original en BF16 dio 0,03935 nats.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint denso en BF16 efectivo ocupa 113,65 GB decimales, por lo que requiere al menos ~114 GB de memoria de acelerador o reparto con host memory; el GGUF Q2_0 de texto ocupa 25,59 GB y puede ejecutarse en CPU.
- GPU recomendadas: para el checkpoint denso, configuraciones multi-GPU tipo A100 80 GB o H100 80 GB con tensor parallelism; el ejemplo de vLLM permite offload de la tabla n-gram a memoria host.
- GPU de consumo: el GGUF de texto de 25,59 GB puede caber en una RTX 4090 (24 GB) solo con offload parcial a CPU o reduciendo contexto; el checkpoint denso no cabe en GPU de consumo.
- Opciones de despliegue: Transformers 5.26.0 con Accelerate, tiktoken y xgrammar; vLLM con build compatible con Qwen4-MoE (revision `b338d208`); llama.cpp parcheado con los parches incluidos en `GGUF/`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de llama.cpp usa `-ngl 0 -t 8 -tb 8 -c 1024 -n 48`, lo que sugiere inferencia en CPU con contexto reducido en ese caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triolet-35B-A3B | 56,8 B (MoE, ternario parcial) | no disponible | GSM8K 96,5, MATH 90,0, AIME 2025 46,7 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen4-35B-A3B (profesor) | 35B-A3B (MoE) | no disponible | GSM8K 97,5, MATH 97,5, AIME 2025 76,7 | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de Qwen4-35B-A3B | segun cuantizacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks de alternativas ternarias o GGUF equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Las proyecciones ternarias reducen la precision de los pesos: el modelo puede dar respuestas largas, repetir pasos o entrar en bucle hasta alcanzar el limite de tokens en problemas dificiles.
- Perdida sustancial frente al profesor en razonamiento complejo (AIME 2025: 46,7 vs 76,7; GPQA-Diamond: 58,6 vs 84,3) y en codigo (LiveCodeBench v6: 28,0 vs 60,0).
- El autor advierte que una prueba de decodificacion corta no mide precision matematica, calidad de codigo ni rendimiento en vision.
- Sesgos conocidos: no documentados en la model card; al heredar el modelo base, pueden persistir sesgos de Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado; el modo de razonamiento con `reasoning_effort` puede aumentar la verbosidad y los bucles.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; la evaluacion solo cubre pasajes en frances e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y atribucion del modelo base Qwen y del LISN.
- Requiere builds parcheados (vLLM revision `b338d208`, llama.cpp con parches de `GGUF/`), lo que complica el despliegue en produccion y la actualizacion de dependencias.
- El repositorio incluye una tabla n-gram congelada de 40,96 GB en el export denso, lo que encarece el almacenamiento y la memoria host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zual/Triolet-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Registro de vLLM (revision b338d208): https://github.com/vllm-project/vllm/blob/b338d2085f78c39e0085b80daf79ba70f7021fc0/vllm/model_executor/models/registry.py
- Receta de despliegue vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Instrucciones de build y vision del GGUF: incluido en el repositorio como `GGUF/README.md`
- Checksums: incluido en el repositorio como `SHA256SUMS`
- Licencia: incluido en el repositorio como `LICENSE`
- Aviso de atribucion: incluido en el repositorio como `NOTICE`
