# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct-1M realizada por Xylolabs y optimizada para las NPU Tensix de Tenstorrent. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer decoder-only de 7.610 millones de parametros con una ventana de contexto de hasta 1.000.000 de tokens, disenado para tareas de instruccion con contexto extremadamente largo.

La contribucion de Xylolabs consiste en aplicar cuantizacion de bloque en punto flotante (block floating point, BFP) sobre los pesos del modelo base, empleando los formatos bfloat4_b y bfloat8_b nativos de Tensix. Se ofrecen dos variantes: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16) y BFP8 (atencion y MLP en bfloat8_b, resto en bf16). Ambas se distribuyen en versiones desempaquetadas y empaquetadas como tiles de Tensix.

El interes de esta ficha radica en que es una de las pocas distribuciones publicas que combina un modelo de contexto de 1M tokens con cuantizacion de 4 bits especifica para hardware de inferencia de Tenstorrent, lo que permite desplegar el modelo en aceleradores Tensix con un coste de memoria notablemente reducido (6,26 GB en BFP4 frente a los aproximadamente 15 GB en bf16) manteniendo una divergencia KL moderada respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con atencion por ventanas deslizantes y atencion completa, segun el modelo base |
| Parametros totales | 7.610 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.000.000 de tokens (modelo base); 32.768 tokens nativos en Qwen2.5-7B, extendido a 1M en la variante -1M |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16); versiones empaquetadas como tiles de Tensix |
| Idiomas soportados | Ingles (declarado en la model card); el modelo base Qwen2.5 soporta multilingue (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (desempaquetado) y tiles de Tensix empaquetados; incluye scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer decoder-only con 7.610 millones de parametros, 28 capas, 28 cabezas de atencion para queries y 4 cabezas para key/value (GQA), dimension oculta de 3.584 y dimension de feed-forward de 18.944. La variante -1M introduce mejoras de atencion para manejar contextos de hasta un millon de tokens, descritas en el informe tecnico Qwen2.5-1M (arXiv:2501.15383). El modelo base fue entrenado con datos multilingues y posteriormente ajustado por instrucciones con RLHF/DPO, segun la documentacion publica de Qwen.

La cuantizacion de Xylolabs no reentrena el modelo: aplica un esquema de block floating point sobre los pesos, agrupando valores en bloques que comparten un exponente comun y almacenando mantisas de 4 u 8 bits. En BFP4, las capas MLP usan bfloat4_b y la atencion bfloat8_b; en BFP8, ambas usan bfloat8_b. El resto de tensores (embeddings, normas, cabezas) permanece en bf16. La model card reporta la divergencia KL respecto a bf16 medida sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia coreana): 0,03451 para BFP4 y 0,00154 para BFP8. Las versiones empaquetadas almacenan los mismos valores como tiles de Tensix y requieren tensix-runner 1cd8d64 o posterior.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas, con soporte para lenguajes de programacion habituales.
- Comprension de contextos extremadamente largos (hasta 1M tokens), adecuada para resumir documentos extensos o analizar repositorios completos.
- Soporte de tool calling / function calling, segun las capacidades del modelo base Qwen2.5.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades multilingues del modelo base (aunque la model card solo declara ingles para esta distribucion).
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think; esas capacidades no estan presentes en Qwen2.5-7B-Instruct.

## Casos de uso

- Analisis de documentos legales o contractuales extensos: el contexto de 1M tokens permite introducir un contrato completo o un expediente entero y solicitar resumenes, extraccion de clausulas o deteccion de contradicciones sin trocear el texto.
- Revision de repositorios de codigo: con la ventana extendida se puede cargar un arbol de codigo amplio y pedir refactorizaciones, explicaciones de arquitectura o deteccion de bugs entre modulos.
- Atencion al cliente con historial largo: conversaciones multi-turno con memoria de cientos de miles de tokens, util para soporte tecnico donde el historial completo importa.
- Generacion aumentada por recuperacion (RAG) sobre corpus masivos: al admitir contextos de hasta 1M tokens, se pueden inyectar muchos fragmentos recuperados sin recurrir a compresion agresiva.
- Despliegue en hardware Tenstorrent: la cuantizacion BFP4 (6,26 GB) y BFP8 (9,11 GB) permite ejecutar el modelo en aceleradores Tensix con menor huella de memoria que bf16, adecuado para entornos de inferencia en el borde o con presupuesto de VRAM limitado.
- Investigacion sobre cuantizacion de bajo bit: los scripts pack_tensix.py y verify_grid.py y las metricas KL publicadas sirven como referencia para estudiar el impacto de BFP4/BFP8 en modelos de 7B.
- Procesamiento por lotes de documentacion tecnica: resumen y clasificacion de manuales, papers o informes largos en pipelines automatizados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion. Solo se reporta la divergencia KL respecto a bf16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 6,262 | 0,03451 |
| BFP4 empaquetado | 6,269 | 0,03451 |
| BFP8 | 9,114 | 0,00154 |
| BFP8 empaquetado | 9,121 | 0,00154 |

La KL se calcula sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB en BFP4 y 9,1 GB en BFP8 (pesos empaquetados), mas overhead de activaciones y cache KV, que crece con la longitud de contexto.
- GPU recomendadas: el modelo esta pensado para NPU Tensix de Tenstorrent (por ejemplo, tarjetas Grayskull o Wormhole), no para GPU convencionales. La carga en GPU es posible via transformers (device_map="auto") pero sin las ventajas de la cuantizacion Tensix.
- Cabe en GPU de consumo: los pesos en BFP4 (6,3 GB) caben en GPUs con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070), aunque el contexto largo dispara el consumo de cache KV.
- Opciones de despliegue: tensix-runner (repositorio de Xylolabs), ttnn/tt-metal para empaquetado, transformers para carga en GPU, y potencialmente vLLM o llama.cpp si se convierten los pesos a formatos estandar (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix | 7,61B | 1M | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,61B | 1M | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,61B | 32.768 | bf16 | Apache 2.0 | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8,03B | 128.000 | bf16 / GGUF | Llama 3.1 Community | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma soportado, aunque el modelo base es multilingue; el rendimiento en otros idiomas puede degradarse tras la cuantizacion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,03451 respecto a bf16, notablemente superior a la de BFP8 (0,00154); para tareas sensibles a la precision conviene usar BFP8 o el modelo base.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B-Instruct, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base Qwen2.5 (sesgos de genero, culturales y linguisticos) que persisten en la version cuantizada.
- La ventana de 1M tokens exige una gestion cuidadosa de la cache KV; el consumo de memoria crece linealmente con el contexto y puede exceder la VRAM disponible en GPUs de consumo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE y la licencia del modelo base.
- El modelo esta optimizado para NPU Tensix; fuera de ese hardware, la cuantizacion BFP no aporta ventajas y la carga via transformers puede no aprovechar los formatos empaquetados.
- Las versiones empaquetadas requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlas correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks comparativos: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
