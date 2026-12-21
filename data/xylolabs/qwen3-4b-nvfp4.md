# Xylolabs/Qwen3-4B-NVFP4

## Resumen

Xylolabs/Qwen3-4B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits de punto flotante con escalado por bloques) del modelo denso Qwen/Qwen3-4B, publicada por Xylolabs. El modelo base, desarrollado por Alibaba Qwen, es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

La relevancia de esta variante reside en la compression: el repositorio ocupa 2,8 GB, aproximadamente la mitad de un checkpoint BF16 de 4B, y se ejecuta en vLLM con el backend `modelopt_fp4`. Incluye benchmarks de fidelidad frente al modelo BF16 de referencia, con divergencia KL media de 0,0496 en la variante W4A16 y de 0,1254 en W4A4, y una tasa de acuerdo top-1 del 91,87 % y del 86,34 % respectivamente.

Al estar construida sobre Qwen3-4B, hereda las capacidades del modelo original: modo de razonamiento conmutables (etiquetas think), soporte de agentes y tool calling, y cobertura de mas de 100 idiomas y dialectos, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 cabezas Q, 8 cabezas KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), cuantizacion de 4 bits en punto flotante con escalado por bloques; tags adicionales: 8-bit, modelopt |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun el modelo base Qwen3); lista detallada no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); ejecutable en vLLM con `--quantization modelopt_fp4` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer causal de tipo decoder-only con 36 capas, atencion con consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave/valor, y 4,0B de parametros totales (3,6B excluyendo embeddings). El modelo base fue entrenado por Qwen en dos fases, preentrenamiento y postentrenamiento, y soporta de forma nativa la conmutacion entre modo de razonamiento (etiquetas think) y modo directo dentro de un mismo modelo. El contexto nativo es de 32.768 tokens, extensible a 131.072 con escalado YaRN.

Sobre ese modelo, Xylolabs aplica una cuantizacion NVFP4 (formato de 4 bits en punto flotante con escalado por bloques, orientado a las unidades tensor de las GPU Blackwell y compatibles). Se publican dos variantes: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). No se dispone de informacion sobre el proceso de calibracion, el dataset de calibracion ni el numero de tokens empleados en el entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general, con soporte de plantilla de chat.
- Razonamiento en modo con etiquetas think, conmutable a modo directo sin cambiar de modelo.
- Razonamiento matematico y logico, y generacion de codigo (capacidades heredadas de Qwen3-4B).
- Soporte de tool calling y function calling, en modo de razonamiento y en modo directo.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Alineacion con preferencias humanas para escritura creativa, role-playing y dialogos multi-turno.
- Contexto largo: hasta 32.768 tokens nativos y 131.072 con YaRN.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN), suficiente para historiales largos e integracion de base de conocimiento en el prompt, con un coste de memoria de aproximadamente 2,8 GB de pesos.
- Asistentes de codigo en produccion: el soporte de tool calling y function calling permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o consultas a herramientas externas, con el modo de razonamiento activado para tareas complejas.
- Agentes autonomos de varios pasos: las capacidades de agente y el razonamiento multi-paso permiten orquestar llamadas a APIs externas, con la opcion de desactivar el modo de razonamiento para reducir latencia en pasos simples.
- Despliegue en GPU de gama alta con vLLM: al ejecutarse con `--quantization modelopt_fp4`, encaja en entornos con GPU NVIDIA compatibles con NVFP4, reduciendo la huella de memoria a la mitad respecto a BF16 y permitiendo mayor concurrencia por GPU.
- Traduccion y procesamiento multilingue: la cobertura de mas de 100 idiomas y dialectos lo hace adecuado para traduccion automatica y atencion multilingue en productos con usuarios internacionales.
- Generacion de contenido y role-playing: la alineacion de preferencias del modelo base permite usarlo en escenarios de escritura creativa y personajes conversacionales, con control de repeticion mediante `presence_penalty` (1,5 recomendado por Qwen).
- Evaluacion rapida de modelos en investigacion: la variante cuantizada con benchmarks de fidelidad publicados (KL y top-1 frente a BF16) sirve para estudiar el impacto de la cuantizacion NVFP4 en tareas de generacion.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs miden la fidelidad de la cuantizacion frente a Qwen/Qwen3-4B en BF16, en una GPU NVIDIA H200, sobre 80 fragmentos de WikiText-2, 39 fragmentos sinteticos de chat y 40 fragmentos de prosa reservados, a 512 tokens.

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,82 GB | 0,04685 | 0,05406 | 0,04799 | 0,04963 | 91,87 % | 6/7 |
| Xylolabs NVFP4 (W4A4) | 2,82 GB | 0,12240 | 0,12465 | 0,12899 | 0,12535 | 86,34 % | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada. El modelo base Qwen3-4B remite a su blog y documentacion para evaluaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB de pesos en NVFP4, mas la memoria de activaciones y KV cache; con contexto completo de 32.768 tokens la KV cache anade varios GB, por lo que se recomienda al menos 8-12 GB de VRAM en funcion de la longitud de contexto y el batch.
- GPU recomendadas: NVIDIA H200 (usada por el autor para los benchmarks) y GPU con soporte de NVFP4 (arquitectura Blackwell y compatibles). El backend `modelopt_fp4` de vLLM requiere hardware con soporte para ese formato.
- Cabe en GPU de consumo: el tamano de pesos (2,82 GB) es compatible con GPU de consumo con suficiente VRAM, pero la ejecucion NVFP4 depende de que la GPU y el runtime soporten el formato; no se dispone de confirmacion de compatibilidad con RTX 4090 u otras GPU consumer en la informacion proporcionada.
- Opciones de despliegue: vLLM con `vllm serve Xylolabs/Qwen3-4B-NVFP4 --quantization modelopt_fp4`; compatible con transformers y text-generation-inference segun los tags del repositorio. No se mencionan conversiones GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-NVFP4 | 4,0B | 32.768 (131.072 con YaRN) | NVFP4 (W4A16 / W4A4) | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B | 4,0B | 32.768 (131.072 con YaRN) | BF16 (referencia) | Apache-2.0 | Hugging Face, transformers, vLLM |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4,0B | 32.768 (131.072 con YaRN) | 4-8 bits enteros | Apache-2.0 (heredada) | Hugging Face, llama.cpp, Ollama |

La ventaja de esta variante frente al modelo BF16 es el tamano (2,82 GB frente a aproximadamente 8 GB) con una divergencia KL media inferior a 0,05 en W4A16; frente a cuantizaciones enteras de 4 bits, su diferencial es el uso de punto flotante con escalado por bloques y el soporte nativo en vLLM mediante modelopt. No se dispone de datos comparativos de rendimiento frente a esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la variante W4A4 presenta una KL media de 0,1254 y un acuerdo top-1 del 86,34 %, claramente peor que W4A16 (KL 0,0496, top-1 91,87 %). Para tareas sensibles a la precision conviene W4A16.
- El modelo base puede entrar en repeticiones sin fin; Qwen recomienda ajustar los parametros de muestreo y fijar `presence_penalty` a 1,5.
- Riesgo de alucinacion inherente a un modelo de 4B parametros; no se han publicado evaluaciones de veracidad para esta variante.
- La ejecucion NVFP4 depende de soporte de hardware y runtime (vLLM con `modelopt_fp4`); no hay confirmacion de compatibilidad con llama.cpp, Ollama u otras GPU consumer.
- La lista de idiomas no esta detallada en la ficha; la cobertura de mas de 100 idiomas procede de la documentacion del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3-4B.
- El recuento de parametros del repositorio no esta verificado; el tamano del repo (2,8 GB) es el dato fiable de huella en disco.
- No se dispone de informacion sobre el dataset de calibracion ni sobre sesgos especificos de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-NVFP4/blob/main/accuracy-by-size.csv
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
