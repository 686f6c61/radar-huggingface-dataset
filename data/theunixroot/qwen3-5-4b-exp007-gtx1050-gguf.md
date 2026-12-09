# Theunixroot/Qwen3.5-4B-Exp007-GTX1050-GGUF

## Resumen

Qwen3.5-4B-Exp007-GTX1050-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen3.5-4B, desarrollada por el usuario Theunixroot (TheUnixRoot) como parte de su coleccion "Edge & MoE Compression Lab". El objetivo del proyecto es conseguir que un modelo de 4.200 millones de parametros quepa y funcione integramente en GPU dentro de un envelope de memoria de 2 GB, concretamente en una NVIDIA GeForce GTX 1050 (Pascal sm_61, GP107, 112 GB/s GDDR5) bajo Windows WDDM y CUDA 12.6 con llama.cpp.

La receta se obtuvo mediante un bucle de optimizacion autonomo auditado (Worker, Auditor, Sealed Dev Oracle y Blind Heldout Validator) con un coste total de 0,9867 EUR en APIs de LLM, minimizando la divergencia KL frente al modelo BF16 sujeto a restricciones fisicas acopladas: pico de VRAM inferior a 1900 MiB, throughput de generacion superior a 18 tok/s, SameTop superior al 60% y cero offload silencioso a CPU. El resultado es una cuantizacion IQ2_XXS base con capas selectivas en Q3_K y Q4_K que mantiene las 32 capas del trunk en GPU a contexto 2048 con cache KV en f16.

El repositorio incluye dos variantes: una estandar de 1447,70 MiB y otra con el bloque nativo de Multi-Token Prediction (MTP) de 1491,35 MiB que permite decodificacion especulativa nativa. El modelo base Qwen3.5-4B es un hibrido de 24 capas Gated DeltaNet y 8 capas GQA con embeddings atados, y esta disponible bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas Gated DeltaNet + 8 capas GQA (32 capas de trunk), transformer con estado recurrente, embeddings atados |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuracion medida (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | IQ2_XXS base con imatrix; Q3_K para token embedding/lm_head; Q4_K en atencion V, output y DeltaNet output; IQ3_XXS en ffn_down de capas extremas; variante MTP con Q4_K y Q2_K en blk.32 |
| Idiomas soportados | Ingles, castellano, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 3,1 GB |
| Tensores | 426 (variante estandar) / 441 (variante MTP, +15 en blk.32) |
| Tamano de archivo | 1447,70 MiB (estandar) / 1491,35 MiB (MTP) |
| Pico de VRAM medido | 1860-1877 MiB (estandar) / 1938-1946 MiB (MTP) a -c 2048 |
| Throughput medido | 18,58 tok/s (estandar) / 21,7-21,9 tok/s (MTP) en GTX 1050 2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina 24 capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con 8 capas de Grouped Query Attention (GQA) tradicionales, sumando 32 capas de trunk. Los embeddings estan atados, es decir, token_embd.weight se comparte con lm_head. Esta ficha no dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos corresponden a la model card original de Qwen y no se incluyen en la informacion proporcionada.

La innovacion principal de esta publicacion no reside en el entrenamiento sino en el proceso de cuantizacion. Se aplico una matriz de importancia (imatrix_qwen35_4b.dat, calculada a partir de BF16 con 96 fragmentos de 512 tokens mezclando prosa WikiText, codigo C++/CUDA/Python y chat/JSON con tokens de plantilla) y una asignacion de precision por tensor descubierta mediante busqueda automatizada. La receta protege las proyecciones de salida recurrentes y las capas ffn_down extremas (patron de sensibilidad en forma de U), que segun el autor capturan aproximadamente el 80% de la precision recuperable dentro del limite de 2 GB. La variante MTP anade el bloque blk.32 con proyecciones de fusion y atencion en Q4_K y el resto en Q2_K, habilitando decodificacion especulativa nativa mediante --spec-type draft-mtp.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte para plantillas de chat (--jinja) y modo de razonamiento desactivable (--reasoning off).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-4B.
- Generacion de codigo en varios lenguajes (la imatrix incluye C++, CUDA y Python, lo que sugiere cobertura en estos dominios).
- Capacidades multilingues en ingles, castellano y chino.
- Soporte de decodificacion especulativa nativa mediante el bloque MTP en la variante correspondiente.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servidores compatibles con la API de llama.cpp.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware legacy con 2 GB de VRAM: el caso de uso central es ejecutar un modelo de 4,2 mil millones de parametros integramente en GPU en tarjetas como la GTX 1050, sin offload a CPU, manteniendo 18,58 tok/s. Adecuado para estaciones de trabajo antiguas o entornos educativos con hardware limitado.
- Asistentes conversacionales locales sin conexion: con contexto de 2048 tokens y soporte de plantilla de chat via --jinja, el modelo puede gestionar dialogos multi-turno en ingles, castellano o chino en un servidor llama-server local, sin dependencia de APIs externas.
- Prototipado de bajo coste en investigación: investigadores que necesiten validar pipelines de generacion de texto o de evaluacion de calidad (perplejidad, KL divergence) pueden desplegar el modelo en hardware asequible, con la ventaja de que el autor publica los artefactos de medicion y el codigo de evaluacion.
- Generacion de codigo en entornos con recursos restringidos: la inclusion de fragmentos de codigo en la imatrix y el soporte de llama.cpp permiten usar el modelo como autocompletado o generador de fragmentos en IDE o scripts de CI, aunque con las limitaciones de un modelo de 2 bits.
- Despliegue en entornos embebidos o de borde: el tamano de archivo de 1447,70 MiB y el pico de VRAM de 1860 MiB lo hacen viable en sistemas con 2 GB de GDDR5, como mini-PCs o portatiles con GPU Pascal.
- Experimentacion con decodificacion especulativa: la variante MTP permite probar el mecanismo draft-mtp nativo de llama.cpp en hardware de gama baja, comparando throughput (21,7-21,9 tok/s frente a 18,58 tok/s) y consumo de VRAM (1938-1946 MiB frente a 1860-1877 MiB).
- Benchmarking de tecnicas de cuantizacion: el repositorio incluye la receta exacta (recipe_exp007.json), los checksums SHA-256 y los resultados de perplejidad y KL divergence, lo que lo convierte en un caso de referencia para estudiar cuantizacion de precision mixta en modelos hibridos.

## Benchmarks y rendimiento

Los datos proceden de mediciones del autor en una GTX 1050 2 GB (Pascal sm_61) con -ngl 99 -c 2048 -fa on, cache KV en f16, split dev y referencia BF16, con el mismo harness para las tres filas.

| Modelo | Archivo (MiB) | PPL dev | KLD dev | Same top-1 | tg128 tok/s | Pico VRAM | Coste |
|---|---|---|---|---|---|---|---|
| IQ2_XXS uniforme + embedding Q3_K (baseline) | 1310,83 | no disponible | 0,6493 | 65,52 % | 18,76 | 1752 MiB | no disponible |
| Exp 007, PTQ mixta (este repo) | 1447,70 | 15,7895 | 0,4382 (-32,5 %) | 69,64 % | 18,58 | 1860 MiB | 0 EUR GPU; 0,99 EUR API |
| Ternary-Bonsai-2-4B (PrismML, referencia) | 1215,59 | 20,0573 | 0,4697 | 70,16 % | 32,10 | 1897 MiB | no disponible |

El autor senala que Exp 007 obtiene menor perplejidad y menor KLD que Ternary-Bonsai-2-4B en el split dev, pero es mas grande y aproximadamente 1,7 veces mas lento en decodificacion. La variante MTP alcanza 21,7-21,9 tok/s con un pico de 1938-1946 MiB a -c 2048. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1860-1877 MiB en la variante estandar y 1938-1946 MiB en la variante MTP, ambas a contexto 2048 con cache KV en f16 y todas las capas en GPU (-ngl 99).
- GPU recomendadas: el modelo esta optimizado y verificado para NVIDIA GeForce GTX 1050 2 GB (Pascal sm_61, GP107). Cualquier GPU con al menos 2 GB de VRAM y soporte CUDA deberia poder ejecutarlo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM. El autor lo valida especificamente en GTX 1050 2 GB bajo Windows WDDM + CUDA 12.6.
- Opciones de despliegue: llama.cpp (llama-server y llama-quantize), con soporte de --jinja, --reasoning off, -fa on y --spec-type draft-mtp para la variante MTP. El tag endpoints_compatible sugiere compatibilidad con servidores de API de llama.cpp. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 18,58 tok/s en la variante estandar y 21,7-21,9 tok/s en la variante MTP, medidos como tg128 en GTX 1050 2 GB. El baseline uniforme alcanza 18,76 tok/s.
- El autor advierte que la variante MTP a -c 2048 f16 se mantiene dentro de los 2 GB fisicos de GDDR5 bajo WDDM, pero con muy poco margen (1938-1946 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL dev | KLD dev | Same top-1 | tg128 tok/s | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-4B-Exp007 (este repo) | 4,2 B | 2048 (medido) | 15,7895 | 0,4382 | 69,64 % | 18,58 | 1860 MiB | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-2-4B (PrismML) | no disponible | no disponible | 20,0573 | 0,4697 | 70,16 % | 32,10 | 1897 MiB | no disponible | no disponible |
| IQ2_XXS uniforme + Q3_K embedding (baseline del autor) | 4,2 B | 2048 (medido) | no disponible | 0,6493 | 65,52 % | 18,76 | 1752 MiB | Apache 2.0 | Incluido como referencia en el estudio |

La comparativa se limita a los datos publicados por el autor. Ternary-Bonsai-2-4B es mas rapido (32,10 tok/s frente a 18,58 tok/s) y algo mas pequeno (1215,59 MiB frente a 1447,70 MiB), pero obtiene peor perplejidad y KLD en el split dev. El baseline uniforme del propio autor ocupa menos VRAM (1752 MiB) pero tiene peor KLD (0,6493 frente a 0,4382) y peor SameTop (65,52 % frente a 69,64 %). No se dispone de datos de benchmarks estandar para ninguno de los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2 bits: la mayor parte de los pesos usa IQ2_XXS, lo que degrada la calidad frente al modelo BF16 original. El autor reporta una divergencia KL de 0,4382 y un SameTop del 69,64 %, lo que implica que aproximadamente un 30% de las predicciones top-1 difieren del modelo de referencia.
- Riesgo de alucinacion: inherente a un modelo de 4,2 B parametros cuantizado a 2 bits; la perdida de precision puede amplificar errores en tareas de razonamiento o generacion factual.
- Contexto limitado en la configuracion medida: 2048 tokens. No se dispone de informacion sobre el contexto nativo del modelo base ni sobre el rendimiento a contextos mayores en esta cuantizacion.
- Cobertura idiomatica limitada a ingles, castellano y chino; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-4B (enlazada en la model card) por si impone condiciones adicionales.
- Dependencia de hardware especifico: las mediciones y la receta estan optimizadas para GTX 1050 2 GB (Pascal sm_61) bajo Windows WDDM. El comportamiento en otras GPU, sistemas operativos o versiones de CUDA no esta validado.
- Margen de VRAM muy ajustado en la variante MTP: 1938-1946 MiB sobre un limite fisico de 2 GB, lo que puede provocar desbordamiento a PCIe o fallos si el entorno anade overhead (por ejemplo, otros procesos graficos bajo WDDM).
- Proyecto experimental: el nombre "Exp 007" y el contexto de un bucle de optimizacion autonomo indican que se trata de un artefacto de investigacion, no de un modelo con soporte o mantenimiento garantizado.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8G) que permitan comparar su calidad con modelos de referencia de la misma categoria.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3.5-4B-Exp007-GTX1050-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo base con MTP (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Repositorio del estudio en GitHub: https://github.com/TheUnixRoot/AI-infra-study
- Directorio del experimento: https://github.com/TheUnixRoot/AI-infra-study/tree/main/b3_3_qwen35_4b_mix
- Informe tecnico en Typst (web y PDF): https://theunixroot.github.io/AI-infra-study/docs/campus/curso3/b3-1d-qwen35-4b-mix-mtp-informe/
- Coleccion "Edge & MoE Compression Lab": https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
