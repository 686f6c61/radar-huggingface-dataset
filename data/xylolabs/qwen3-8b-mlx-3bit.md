# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen

Xylolabs/Qwen3-8B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo Qwen/Qwen3-8B, desarrollada por Xylolabs y publicada bajo licencia Apache 2.0. El modelo base Qwen3-8B es un transformer causal denso de 8.2B parametros (6.95B sin embeddings) con 36 capas, atencion GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 32.768 tokens, ampliable a 131.072 mediante YaRN. La version cuantizada ocupa 4.419 GB en disco (4.32 bits por peso) y esta pensada para entornos con memoria limitada sobre Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en equipos Mac con memoria unificada reducida, manteniendo una fidelidad razonable respecto al modelo BF16 original (86,42 % de acuerdo top-1 en WikiText-2 y 87,94 % en held-out). La cuantizacion se realizo con OBS/GPTQ y una asignacion de precision mixta: atencion y capas sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, y RMSNorms en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 8.2B (6.95B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 3-bit MLX affine con precision mixta (4/3 bits en atencion, 3 bits en MLP, 6 bits en embeddings/LM head, BF16 en RMSNorms), group size 64, OBS/GPTQ |
| Idiomas soportados | 100+ idiomas y dialectos (segun model card de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repositorio de 4.4 GB |
| Capas / cabezas | 36 capas; GQA con 32 cabezas Q y 8 KV |
| Tamano en disco | 4.419 GB (4.32 bpw) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de la familia Qwen3 con 36 capas, atencion por query agrupada (GQA) y 8.2B parametros totales. La cuantizacion de Xylolabs aplica un esquema de precision mixta sobre los pesos originales en BF16: las proyecciones MLP (gate/up/down_proj) se cuantizan a 3 bits affine con group size 64, las capas de atencion y las capas tempranas/tardias sensibles usan 4 o 3 bits, los embeddings y el LM head se mantienen en 6 bits, y las RMSNorms permanecen en BF16. El proceso de cuantizacion emplea OBS/GPTQ (Optimal Brain Surgeon con GPTQ), una tecnica de cuantizacion post-entrenamiento que compensa el error introducido por la reduccion de precision.

El entrenamiento del modelo base Qwen3-8B incluye preentrenamiento y postentrenamiento (instruction tuning y alineacion de preferencias), segun la model card original. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica mas destacable del modelo base es el soporte de conmutacion entre modo thinking y modo non-thinking dentro de un mismo modelo, asi como las capacidades de agente y tool calling.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones.
- Razonamiento logico, matematico y de codigo, con modo thinking opcional (etiquetas think) para tareas complejas.
- Conmutacion entre modo thinking y modo non-thinking dentro del mismo modelo.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso para tareas complejas.
- Multilingue: 100+ idiomas y dialectos con instrucciones y traduccion.
- Generacion de codigo y asistencia de programacion.
- Capacidad de ampliacion de contexto a 131.072 tokens mediante YaRN.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con mlx-lm en equipos Apple Silicon con memoria unificada de 8-16 GB gracias a sus 4.419 GB de pesos, gestionando conversaciones multi-turno con la ventana de 32.768 tokens.
- Generacion de codigo en local: el modelo soporta tool calling y puede integrarse en flujos de desarrollo para autocompletado, explicacion de codigo o generacion de tests, ejecutandose en portatiles Mac sin GPU dedicada.
- Razonamiento matematico asistido: el modo thinking permite resolver problemas paso a paso, adecuado para entornos educativos o de analisis donde no se quiere enviar datos a la nube.
- Agentes autonomos con herramientas: la combinacion de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs externas, ejecutan calculos o recuperan informacion de bases de datos.
- Traduccion y procesamiento multilingue: con soporte de 100+ idiomas, el modelo puede usarse para traduccion automatica, resumen de documentos o atencion al cliente en varios idiomas.
- Prototipado de aplicaciones NLP en Apple Silicon: desarrolladores que necesitan validar prompts, cadenas de razonamiento o flujos de agente antes de desplegar en servidores pueden usar esta version cuantizada como banco de pruebas local.
- Procesamiento de documentos largos: con la extension YaRN a 131.072 tokens, es posible analizar contratos, informes o articulos extensos en una sola pasada.

## Benchmarks y rendimiento

Los datos disponibles corresponden a metricas de fidelidad de la cuantizacion frente al modelo BF16 original (KL divergence y acuerdo top-1, step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada ni para el modelo base en la model card proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 4.5-5 GB para los pesos en 3 bits, mas overhead de KV cache y activaciones; se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente. No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; no en GPUs NVIDIA/AMD sin conversion previa del formato.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX para inferencia), con el comando `mlx_lm.generate`. No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8.2B (cuantizado 3-bit) | 32.768 (131.072 YaRN) | MLX safetensors | Apache 2.0 | 4.419 GB, OBS/GPTQ, precision mixta |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B (cuantizado 4-bit) | 32.768 (131.072 YaRN) | MLX safetensors | Apache 2.0 | 4.717 GB, mayor fidelidad (89.49 % top-1) |
| Qwen/Qwen3-8B (BF16) | 8.2B | 32.768 (131.072 YaRN) | safetensors | Apache 2.0 | Modelo original sin cuantizar, referencia de calidad |
| Xylolabs/Qwen3-8B-MLX-6bit | 8.2B (cuantizado 6-bit) | 32.768 (131.072 YaRN) | MLX safetensors | Apache 2.0 | 6.655 GB, fidelidad 97.91 % top-1 |

La comparativa se limita a las variantes del mismo modelo publicadas por Xylolabs y al modelo base, ya que no se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de fidelidad: el acuerdo top-1 frente al BF16 baja al 86,42 % en WikiText-2 y al 87,94 % en held-out, con un KL de 0,115225, considerablemente mayor que en las versiones de 4, 6 y 8 bits.
- El modelo esta disenado para entornos con memoria limitada; para aplicaciones donde la precision sea critica se recomienda usar las variantes de 4, 6 u 8 bits.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente acentuado por la cuantizacion agresiva.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propios terminos que deben verificarse.
- Compatibilidad limitada a Apple Silicon y a la libreria MLX; no es directamente desplegable en infraestructura CUDA sin conversion.
- No se dispone de informacion sobre sesgos especificos ni sobre el rendimiento en idiomas distintos del ingles para esta version cuantizada.
- El contexto maximo de 131.072 tokens requiere configuracion adicional de YaRN y puede degradar el rendimiento si no se ajusta correctamente.
- La model card no detalla el proceso de evaluacion de sesgos ni las limitaciones de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
