# Xylolabs/Qwen3.5-4B-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-GGUF es una coleccion de conversiones a GGUF y cuantizaciones del modelo Qwen/Qwen3.5-4B, un modelo multimodal causal de 4B de parametros de la familia Qwen3.5 desarrollada por Alibaba. La publicacion llega de la mano de Xylolabs, que conjuga pesos cuantizados con calibracion GPTQ e importance matrix (imatrix) para su uso en llama.cpp y llama-server en CUDA, Metal o CPU. El modelo combina un decodificador de texto de arquitectura hibrida con un tower de vision que se distribuye en ficheros `mmproj` separados, lo que habilita escenarios de image-text-to-text.

Su relevancia practica radica en que permite ejecutar un modelo de 4B con contexto configurable de hasta 32.768 tokens en GPUs de consumo: segun el autor, la cuantizacion Q8_0 cabe en una GPU de 8 GB con 32K de contexto. El repositorio incluye 18 variantes de cuantizacion, desde Q8_0 hasta IQ1_S, con mediciones de divergencia KL frente a BF16 en WikiText-2, chat y texto coreano y codigo, lo que permite elegir el compromiso precision/tamano con datos empiricos.

La licencia es Apache 2.0 y el repo alcanza 42,4 GB, correspondiente al conjunto de todas las cuantizaciones. El pipeline declarado es image-text-to-text y los idiomas listados son ingles y coreano, si bien la model card de Qwen3.5 menciona soporte para 201 idiomas y dialectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder; Gated DeltaNet (atencion lineal) combinada con Gated Attention y sparse Mixture-of-Experts; 32 capas, layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), hidden dimension 2560, embedding de 248.320 tokens (padded) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub); ~4B en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en los ejemplo de ejecucion (`-c 32768`); longitud maxima no especificada en la informacion disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (18 variantes) |
| Idiomas soportados | Ingles y coreano en los metadatos del repo; la model card de Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); vision tower en ficheros `mmproj` separados; pesos originales del modelo base en formato Hugging Face Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un modelo causal de lenguaje con encoder de vision. Su bloque de lenguaje emplea un diseno hibrido: capas de Gated DeltaNet con atencion lineal (32 cabezas para V y 16 para QK, dimension de cabeza 128) intercaladas con capas de Gated Attention con FFN, en un layout de 8 bloques que repiten tres pares Gated DeltaNet -> FFN por cada par Gated Attention -> FFN. La model card del modelo base tambien menciona sparse Mixture-of-Experts. La embeddings tiene 248.320 entradas (padded) y la dimension oculta es 2560 en 32 capas.

En cuanto al entrenamiento, la informacion disponible indica que Qwen3.5 emplea entrenamiento de fusion temprana sobre tokens multimodales, con una eficiencia de entrenamiento multimodal cercana al 100% respecto a solo texto. Tambien se describe un escalado de RL en entornos de millones de agentes con distribuciones de tareas progresivamente complejas, y frameworks de RL asincronos para scaffolds de agentes a gran escala. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO sobre este checkpoint. La parte de Xylolabs es de conversion y cuantizacion: los pesos se convierten a GGUF y se cuantizan, con una reconstruccion de 12 cuantizaciones (de IQ1_S a Q4_K_S) el 17 de diciembre de 2026 usando tipos de tensor revisados y calibracion GPTQ; se incluye una importance matrix `Qwen3.5-4B-Q4_K_M.imatrix.gguf`.

## Capacidades

- Generacion de texto en ingles y coreano, con soporte declarado de Qwen3.5 para 201 idiomas y dialectos.
- Comprension de imagen y texto (pipeline image-text-to-text), mediante el vision tower servido en ficheros `mmproj` separados y ejecutado con `llama-mtmd-cli`.
- Razonamiento, generacion de codigo y matematicas, segun las familias de benchmarks mencionadas en la model card de Qwen3.5 (reasoning, coding, agents y visual understanding).
- Soporte de agentes y razonamiento multi-paso, respaldado por el entrenamiento de RL en entornos de agentes descrito en el modelo base.
- Ejecucion en llama.cpp con CUDA, Metal o CPU, compatible con `llama-server`, `llama-mtmd-cli` y flags `--jinja` y `-ngl`.
- Conversacion multi-turno con plantilla de chat Qwen (tag `conversational` en el repo).
- Modo thinking: no disponible (no se menciona en la informacion proporcionada).
- Tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque la ejecucion via `--jinja` y la orientacion a agentes lo hacen plausible.

## Casos de uso

- Atencion al cliente automatizada: con contexto configurado a 32.768 tokens y una cuantizacion Q5_K_M o Q6_K, el modelo puede mantener conversaciones multi-turno extensas con historial largo en una sola GPU de gama media, reduciendo coste frente a modelos de mayor tamano.
- Generacion y revision de codigo en local: el modelo puntua en tareas de coding y el repositorio ofrece cuantizaciones Q4_K_M y Q5_K_M que caben en GPUs de consumo; se puede integrar en el flujo de desarrollo mediante `llama-server` con API compatible con OpenAI.
- Asistentes de vision para imagenes: usando `llama-mtmd-cli` con los ficheros `mmproj`, se pueden construir herramientas de descripcion de imagenes, extraccion de texto o pregunta-respuesta visual en entornos sin conexion a la nube.
- Razonamiento matematico y resolucion de problemas con modo conversacional: las variantes Q6_K y Q8_0 conservan una divergencia KL muy baja frente a BF16 (0,0047 y 0,0017 en WikiText-2), lo que las hace adecuadas para tareas donde la fidelidad numerica es importante.
- Agentes que operan sobre entornos controlados: el entrenamiento RL sobre entornos de agentes del modelo base y su baja latencia por el diseno hibrido permiten desplegar agentes de varios pasos en un portatil o workstation con GPU de 8 GB.
- Traduccion y atencion a usuarios coreanos: aunque los metadatos del repo listan `en` y `ko`, el modelo base declara 201 idiomas; la cuantizacion permite servir traduccion y atencion localizada sin enviar datos a terceros.
- Procesamiento de documentos con contexto largo: 32K tokens permiten ingerir informes o expedientes extensos en una sola pasada con un coste de memoria reducido mediante Q4_K_M (2,910 GB).

## Benchmarks y rendimiento

La informacion disponible incluye divergencia KL frente a BF16 (medida sobre NVIDIA H200 con llama.cpp `e4b620af` y `-ngl 99`) en WikiText-2, chat con plantilla Qwen held-out, y texto coreano y codigo held-out. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada. La model card referencia imagenes de benchmarks del modelo base, pero sin valores numericos en el texto.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 4,477 GB | 0,0017 | 0,0011 | 0,0010 |
| Q6_K | 3,461 GB | 0,0047 | 0,0032 | 0,0034 |
| Q5_K_M | 3,072 GB | 0,0077 | 0,0084 | 0,0071 |
| Q4_K_M | 2,910 GB | 0,0094 | 0,0090 | 0,0108 |
| IQ4_NL | 2,580 GB | 0,0219 | 0,0215 | 0,0235 |
| Q4_K_S | 2,567 GB | 0,0204 | 0,0207 | 0,0218 |
| IQ4_XS | 2,477 GB | 0,0230 | 0,0227 | 0,0237 |
| Q3_K_M | 2,293 GB | 0,0511 | 0,0673 | 0,0568 |
| IQ3_M | 2,169 GB | 0,0872 | 0,0948 | 0,0960 |
| IQ3_S | 2,146 GB | 0,0910 | 0,0962 | 0,0991 |
| IQ3_XXS | 1,949 GB | 0,1132 | 0,1449 | 0,1210 |
| Q2_K | 1,909 GB | 0,1472 | 0,1585 | 0,1628 |
| IQ2_M | 1,760 GB | 0,1786 | 0,1966 | 0,1968 |
| IQ2_S | 1,659 GB | 0,2798 | 0,3209 | 0,3159 |
| IQ2_XS | 1,637 GB | 0,2857 | 0,3970 | 0,3279 |
| IQ2_XXS | 1,520 GB | 0,3807 | 0,4882 | 0,4649 |
| IQ1_M | 1,430 GB | 1,1515 | 1,3484 | 1,6195 |
| IQ1_S | 1,363 GB | 1,7493 | 1,9556 | 2,4277 |

Las variantes marcadas en la model card como por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada; a partir de Q2_K la KL crece de forma notable, y en IQ1_M/IQ1_S la divergencia supera 1,0, lo que indica degradacion severa.

## Requisitos de hardware

- VRAM estimada: el tamano de fichero de cada cuantizacion es orientativo del espacio de pesos (de 1,363 GB en IQ1_S a 4,477 GB en Q8_0); hay que anadir la cache KV, el vision tower si se usa, y la memoria de trabajo de llama.cpp. Segun el autor, `Q8_0` cabe en una GPU de 8 GB con 32K de contexto.
- GPU recomendadas: la medicion de calidad se hizo en NVIDIA H200; para inferencia practica, las cuantizaciones Q4_K_M (2,910 GB) y Q5_K_M (3,072 GB) caben holgadamente en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y las variantes Q6_K y Q8_0 en GPUs de 8-12 GB. Los modelos de gran formato (A100, H100) no son necesarios para este modelo.
- Cabe en consumer GPU: si, en modelos con 8 GB o mas de VRAM para Q6_K/Q8_0 y con 4-6 GB para cuantizaciones Q4 y menores; tambien en Apple Silicon con Metal mediante llama.cpp.
- Opciones de despliegue: llama.cpp (probado con commit `cd959ba` o posterior), `llama-server` con `-hf Xylolabs/Qwen3.5-4B-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`, `llama-mtmd-cli` para entrada de imagen; los pesos originales en formato Transformers son compatibles con vLLM, SGLang y KTransformers segun la model card de Qwen3.5.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Matriz de importancia: `Qwen3.5-4B-Q4_K_M.imatrix.gguf` incluida para cuantizaciones con imatrix.

## Comparativa con modelos similares

La informacion disponible no proporciona benchmarks comparativos frente a otros modelos de 4B de la misma categoria (como Gemma o Llama de tamano equivalente). Se comparan a continuacion datos objetivos derivados del propio repositorio.

| Criterio | Xylolabs Qwen3.5-4B-GGUF | Qwen/Qwen3.5-4B original | no disponible |
|---|---|---|---|
| Parametros | 4,205 M | 4B (~4B, hidden 2560, 32 capas) | no disponible |
| Formato | GGUF (18 cuantizaciones) | Transformers (BF16) | no disponible |
| Contexto | hasta 32K declarado en ejecucion | no disponible en la info | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (heredada) | no disponible |
| Disponibilidad | llama.cpp, CUDA/Metal/CPU | Transformers, vLLM, SGLang, KTransformers | no disponible |
| Rendimiento | KL medida frente a BF16 | referencia BF16 | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits (IQ1_M, IQ1_S, IQ2_XXS) muestran divergencias KL superiores a 0,3 y hasta 2,4, con perdidas de calidad severas; no son recomendables para tareas de razonamiento o codigo.
- Los metadatos del repo listan solo ingles y coreano; aunque la model card del base declara 201 idiomas, no hay mediciones publicadas de calidad en espanol u otros idiomas en la informacion disponible.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada, lo que dificulta la evaluacion comparativa con modelos de 4B de otras familias.
- Riesgo de alucinacion: inherente a un modelo de 4B; no se han publicado mediciones de fidelidad bajo cuantizacion especifica.
- Sesgos: no se detalla en la informacion disponible una evaluacion de sesgos; la model card del base no incluye advertencias al respecto.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar las atribuciones y la copia de la licencia incluida en el repo.
- La model card de Qwen3.5 menciona soporte para modo thinking y etiquetas think, pero no se especifica su comportamiento en estas cuantizaciones.
- Este repositorio es anonimo en practica (0 likes al 28 de diciembre de 2026) pese a tener 46.626 descargas; conviene validar las cuantizaciones en produccion antes de adoptarlas.
- Para usar entrada de imagen hay que obtener los ficheros `mmproj` por separado; el repo no los incluye en el listado de artefactos descrito.
- La actualizacion del 17 de diciembre de 2026 reconstruyo 12 cuantizaciones con calibracion GPTQ; versiones anteriores pueden mostrar metricas distintas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/qwen3.5-4b-gguf/
- llama.cpp (commit recomendado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de agreement top-1: https://huggingface.co/Xylolabs/Qwen3.5-4B-GGUF/resolve/main/accuracy-top1-dark.png
- Repositorio del autor sobre GPTQ y BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
