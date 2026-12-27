# Xylolabs/GLM-5.4-GGUF

## Resumen
Xylolabs/GLM-5.4-GGUF es la cuantizacion en formato GGUF para llama.cpp del modelo zai-org/GLM-5.4-BF16, publicado por el proyecto Xylolabs. El modelo subyacente es GLM-5.4, desarrollado por Z.ai, y su cifra de parametros completos en los metadatos del Hub alcanza 743.377.032.194 (unos 743 B), con arquitectura MoE y ademas "looped-model", es decir, un Transformer de bucles.

El modelo resuelve un problema de despliegue del modelo base: el repo cuantizado ocupa 1.443,8 GB en total y ofrece cinco variantes de archivo desde 183,8 GB (IQ1_M) hasta 427,6 GB (Q4_K_M), pensadas para ejecutar el modelo en llama.cpp en vez de en BF16 fuera de rango de memoria. La publicacion es relevante ahora porque el 26 de diciembre de 2026 se reemplazaron varios ficheros (IQ3_S, IQ2_S e IQ1_M) con problemas de divergencia KL corregidos, y porque incluye una rama fijada de llama.cpp con la implementacion de GLM-5.4.

Incluye cada cuantizacion con su divergencia KL frente al modelo BF16 y su tasa de acuerdo top-1, datos que permiten elegir entre precision y tamaño. El modelo esta etiquetado como solo texto, en ingles y chino, y se publico bajo la licencia propietaria GLM-5.4.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y arquitectura de bucles ("looped-model"), tipo "GLM-5.4" segun el modelo base |
| Parametros totales | 743.377.032.194 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el ejemplo de llama-server usa -c 32768 (32 768 tokens) |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ3_S, IQ2_M, IQ2_S e IQ1_M; el metodo de cuantizacion indica imatrix |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | GLM-5.4 License (license_name: glm-5.4, "other"), igual que el modelo original |
| Formato de pesos | GGUF (llama.cpp), cuantizados a partir de zai-org/GLM-5.4-BF16 |

Tamaños de fichero publicados:

| Cuantizacion | Tamano | KL, respuestas A | KL, respuestas B | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 427,6 GB | 0,0203 | 0,0191 | 0,0386 | 0,0354 | 96,3 % |
| IQ3_S | 331,1 GB | 0,0298 | 0,0274 | 0,0575 | 0,0508 | 95,4 % |
| IQ2_M | 268,5 GB | 0,0620 | 0,0545 | 0,1244 | 0,0944 | 93,7 % |
| IQ2_S | 232,9 GB | 0,1124 | 0,0910 | 0,2378 | 0,1535 | 91,4 % |
| IQ1_M | 183,8 GB | 0,2450 | 0,2331 | 0,6502 | 0,4247 | 86,5 % |

## Arquitectura y entrenamiento
La arquitectura del modelo base es un Transformer con mezcla de expertos y un componente de reutilizacion de bloques en bucle (Loop Transformer), segun la model card de Z.ai. La ficha de Z.ai describe GLM-5.4 como su primer modelo insignia construido sobre la arquitectura de bucles, con niveles de calidad que, segun la propia compania, son comparables a modelos de 2T-3T de parametros. La cuantizacion se ha generado con imatrix sobre los pesos BF16 del modelo base; no se detalla en la informacion disponible que datos de calibracion se emplearon.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se describe el mecanismo exacto de bucle en esta ficha; remite al informe tecnico del modelo base. El modelo cuantizado conserva el temperamento del base en lo relativo a modo de razonamiento: el autor indica que el esfuerzo de razonamiento es "alto" por defecto y se reduce con la opcion `--chat-template-kwargs '{"reasoning_effort": "low"}'`, lo que implica que el modelo base usa "thinking" internamente con etiquetas think.

## Capacidades
- Generacion de texto conversacional de un solo turno y mult-turno, con plantilla de chat Jinja (`--jinja` en llama-server).
- Razonamiento y thinking: por defecto se ejecuta con esfuerzo de razonamiento maximo, configurable a nivel bajo mediante `reasoning_effort`.
- Codificacion: la model card de Z.ai destaca "Generalized Coding", es decir, uso del codigo como base para resolver tareas mas amplias y agentes de codificacion.
- Datos comparativos de estas capacidades no se han publicado en el cuantizado; el benchmark propia del proyecto mide solo fidelidad de cuantizacion.
- Capacidades multilingues limitadas a ingles y chino segun la etiqueta del modelo.
- Uso como backend compatible con endpoints (tag `endpoints_compatible`) y llama-server; llama.cpp lo ejecuta con llama-server, sin dependencias de servidores externos.
- Soporte de agentes: la propia model card sugiere usar el modelo con agentes de codificacion, y el repo indica "Quickstart with agents".
- Solo texto: el modelo no incluye vision ni audio.

## Casos de uso
- Servidores de inferencia locales sin GPU de clase H100/B200: el cuantizado IQ1_M (183,8 GB) o IQ2_S (232,9 GB) permiten cargar un modelo de ~743 B en configuraciones de memoria mas modestas que BF16.
- Despliegue en llama-server como API compatible: el repo ofrece comandos concretos (`-hf Xylolabs/GLM-5.4-GGUF:Q4_K_M -c 32768 -fitt 4096`) y un endpoint local en `localhost:8080`, util para integrar con clientes compatibles con OpenAI.
- Evaluacion y seleccion de cuantizacion: gracias a las tablas de KL y Top-1, se puede decidir cuantizacion segun presupuesto de memoria, tolerando un degradado de 0,02 a 0,25 de KL en funcion de la variante.
- Codificacion asistida y agentes multi-turno: el modo `reasoning_effort` permite modular el presupuesto de pensamiento, por ejemplo con nivel bajo en tareas simples y alto en tareas de razonamiento complejo.
- Chat con contexto extenso en aplicaciones de conversacion multi-turno: el ejemplo oficial usa 32 768 tokens de contexto y la ficha indica que solo se añaden unos 6 GB por encima del tamano del archivo para ese contexto.
- Investigacion sobre cuantizacion y metodos de imatrix: el repo incluye metodologia en `BENCHMARKS.md` y permite reproducir las mediciones de divergencia KL.
- Ejecucion en entornos multi-GPU con llama.cpp: la configuracion recomendada mantiene `-fitt 4096` para evitar agotamiento de memoria, lo que la hace apta para nodos mult-GPU con memoria repartida entre GPU y RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (por ejemplo MMLU, HumanEval, GSM8K) en la informacion disponible. Lo que si se publican son metricas de fidelidad de la cuantizacion frente al modelo BF16, recogidas en la tabla de la seccion de especificaciones (KL y top-1). El autor indica que el Q4_K_M de Xylolabs es 17,2 GB mas pequeño que el otro archivo publico comparable y presenta una divergencia KL entre un 41 % y un 53 % menor en los cuatro textos evaluados. Tambien menciona que su IQ2_M tiene una KL entre un 35 % y un 54 % menor que el otro archivo publico de ese tamaño.

## Requisitos de hardware
- VRAM: para 32 768 tokens de contexto, el autor estima el tamano del fichero mas aproximadamente 6 GB repartidos entre GPU y RAM. Con Q4_K_M (427,6 GB) implica un nodo con al menos ~434 GB de memoria total; con IQ2_S (232,9 GB), ~239 GB.
- GPUs recomendadas: no hay una lista cerrada en la informacion disponible; el repo indica que la configuracion puede fallar en memoria en multi-GPU si se deja el valor por defecto de `-fitt 1 GB`, por lo que recomienda `-fitt 4096`. Por tamano, el modelo de ~743 B no cabe en GPUs de consumo.
- Cabe en GPU de consumo: no; ninguna de las variantes (minimo 183,8 GB) cabe en una GPU de consumo individual; solo con reparto entre varias GPUs o con memoria del sistema.
- Opciones de despliegue: llama.cpp (rama fijada `glm-5.4` del repo de Xylolabs, commit `67ce250e9d576a90185001e307ecc5f0ef1655c0`) para este GGUF; para el modelo base, la model card original menciona SGLang, vLLM, TokenSpeed y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No hay datos suficientes para una comparativa con otros modelos de 743 B. La unica comparacion que aporta el propio autor es con los otros archivos publicos del mismo modelo: el Q4_K_M de Xylolabs es 17,2 GB mas pequeno que el otro publico comparable y con KL un 41-53 % menor; el IQ2_M tiene KL un 35-54 % menor que el otro archivo de su tamaño.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-5.4-GGUF (Q4_K_M) | 743 B (metadatos) | 32 768 tokens en el ejemplo oficial | KL 0,0203 / 0,0191; Top-1 96,3 % | GLM-5.4 | Hugging Face, 1.443,8 GB de repo |
| zai-org/GLM-5.4-BF16 (base) | 743 B | no disponible | modelo de referencia BF16 | GLM-5.4 | Hugging Face |
| Xylolabs/GLM-5.4-EXL3-2.25bpw | 743 B | no disponible | 212,7 GB; mas cercano al original que IQ2_S en cinco textos | GLM-5.4 | Hugging Face |

## Limitaciones y advertencias
- Requisitos de memoria muy por encima de cualquier estacion de trabajo; el uso en produccion exige nodos multi-GPU con al menos ~184 GB solo para el archivo mas pequeno.
- Riesgo de alucinacion: no se han publicado metricas de evaluacion de calidad en la informacion disponible; la ficha solo valida fidelidad frente a BF16, no exactitud factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo solo soporta ingles y chino de forma declarada; no se indica capacidad de otros idiomas.
- Licencia propietaria (GLM-5.4 License); no es una licencia abierta estandar y hay que revisar sus terminos antes de un uso comercial.
- Las cuantizaciones de 2 bits (IQ2_S, IQ1_M) tienen degradacion notable: KL de 0,1124 y 0,2450 en respuestas A y Top-1 del 91,4 % y 86,5 %; ademas el autor advierte de que se reemplazaron ficheros el 25 y 26 de diciembre de 2026, por lo que conviene asegurarse de descargar la version actualizada.
- `-fitt 4096` es obligatorio en la configuracion recomendada: el valor por defecto de 1 GB puede agotar la memoria en configuraciones multi-GPU.
- Requiere una rama especifica de llama.cpp; el merge upstream esta en la PR 35707, por lo que versiones anteriores del binario no soportan GLM-5.4.
- Es un cuantizado solo de texto; no incluye vision ni audio.
- El repo tiene un tamaño de 1.443,8 GB, lo que implica un coste de descarga y almacenamiento considerable.

## Enlaces
- Hugging Face del cuantizado: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Variante EXL3 2,25 bpw: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe tecnico: https://arxiv.org/abs/2602.15763
- Documentacion de la API de Z.ai para GLM-5.4: https://docs.z.ai/guides/llm/GLM-5.4
- Repositorio de llama.cpp con la rama glm-5.4: https://github.com/XylolabsInc/llama.cpp
- PR de llama.cpp 35707: https://github.com/ggml-org/llama.cpp/pull/35707
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia y benchmarks de cuantizacion: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/GLM-5.4-GGUF/blob/main/NOTICE
- Receta de SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Recetas de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Documentacion de Transformers para GLM-5.4: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
