# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen

Xylolabs/Qwen3.6-27B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen3.6-27B, desarrollado por Qwen (equipo de Alibaba) y distribuido en cuantizacion por Xylolabs. El modelo base es un modelo de lenguaje causal de 27.000 millones de parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention, disenada para cargas de trabajo agénticas y generacion de codigo en entornos con restricciones de memoria.

El problema que resuelve esta variante concreta es la inferencia del modelo de 27B en hardware Apple Silicon mediante el framework MLX, reduciendo el peso de los pesos de los 29,08 GB de la version 8-bit a 22,357 GB en 6-bit, con un coste de fidelidad minimo: un KL de WikiText-2 de 0,005205 y una concordancia top-1 del 97,56 % frente al BF16, segun los datos publicados por el autor. Incluye ademas soporte para decodificacion especulativa MTP en oMLX a partir de la version 0.8.6rc1.

Es relevante ahora porque Qwen3.6-27B es el primer lanzamiento de pesos abiertos de la serie Qwen3.6, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y esta cuantizacion permite ejecutarlo en ordenadores portatiles y equipos de escritorio con memoria unificada ajustada, manteniendo el 98,03 % de concordancia top-1 en el conjunto de evaluacion held-out respecto al modelo en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 bloques de (3 x (Gated DeltaNet (atencion lineal) -> FFN) -> 1 x (Gated Attention -> FFN)); 64 capas en total |
| Parametros totales | 27B (modelo base); dimension oculta 5120; dimension intermedia del FFN 17408 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | 6 bits afino (grupo de 64) en linear_attn, self_attn y mlp; 8 bits afino (g64) en embed_tokens y lm_head; norms en bfloat16. Existen variantes 8-bit, 4-bit y 3-bit de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria MLX (mlx-lm); repositorio de 22,4 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.6-27B es un transformer causal hibrido con 64 capas organizadas en 16 bloques de cuatro subloques: tres que combinan Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) con una red feed-forward, y uno que combina Gated Attention (24 cabezas para Q, 4 para KV, dimension de cabeza 256, dimension del RoPE 64) con red feed-forward. El vocabulario esta redondeado a 248.320 entradas (token embedding y LM output). El modelo base fue entrenado en fases de preentrenamiento y postentrenamiento, incluye MTP (multi-token prediction) entrenado con multiples pasos, que es lo que habilita la decodificacion especulativa MTP en oMLX.

Segun la ficha de Qwen, el modelo se presenta como un modelo de lenguaje causal con codificador de vision en su version original; esta cuantizacion MLX publica unicamente pesos de texto. Qwen destaca como mejoras de la serie Qwen3.6 el razonamiento agéntico de repositorio y frontend, y una opcion de "Thinking Preservation" para retener el contexto de razonamiento entre mensajes. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La cuantizacion de Xylolabs se evaluo frente a Qwen3.6-27B BF16 con step=1024.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y modo de pensamiento con historial preservado ("Thinking Preservation" en el modelo base).
- Codigo y flujos agénticos: razonamiento a nivel de repositorio y de frontend, segun la ficha de Qwen.
- MTP (multi-token prediction) para decodificacion especulativa en entornos MLX (oMLX >= 0.8.6rc1).
- Ventana de contexto larga: 262.144 tokens nativos, ampliable a 1.010.000.
- Capacidades de vision en el modelo base, aunque no disponibles en esta cuantizacion SOLO-TEXTO.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: cargar el modelo en mlx-lm u oMLX con 22,357 GB de pesos, aprovechando la memoria unificada de MacBooks y Mac Studio para generar codigo sin subir datos a la nube.
- Asistente de codigo en editor: integracion via mlx_lm.generate con prompts de edicion y revision de repositorios, aprovechando el razonamiento agéntico del modelo base.
- Procesamiento de documentos largos: analisis de contratos, informes o bases de codigo completos con la ventana de 262.144 tokens (hasta 1.010.000 en extension), sin necesidad de trocear el contexto.
- Generacion de codigo en pipelines con presupuesto de memoria limitado: elegir la cuantizacion 6-bit (22 GB) o 4-bit (15,995 GB) segun el equipo, manteniendo magnitudes a 97-98 % de concordancia top-1 con el BF16.
- Desarrollo frontend asistido: el modelo base declara mejoras especificas en flujos de frontend, por lo que puede usarse para generar componentes y corrigir errores de UI a partir de descripciones o capturas del codigo.
- Experimentacion academica en investigacion de IA: reutilizar el modelo en estudios de cuantizacion comparando las variantes 8/6/4/3 bits sobre las mismas tareas y corpus de evaluacion.
- Chat interno de bajo coste: servir conversaciones multilingues en local con un modelo de 27B, evitando API de pago para datos sensibles.

## Benchmarks y rendimiento

La ficha de Xylolabs publica evaluacion comparativa de la cuantizacion frente a Qwen3.6-27B BF16 (step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | — | — | 0,001016 | 98,56 |
| Xylolabs MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | — | — | 0,036375 | 94,11 |
| Xylolabs MLX 3-bit | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 |

Los datos de benchmarks generales (MMLU, HumanEval, GSM8K) del modelo base aparecen en la ficha de Qwen como una imagen de resultados y una tabla que incluye modelos como Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B y Claude 4.5 Opus, pero las cifras numericas no estaban incluidas en la informacion proporcionada. No se han publicado en la informacion disponible resultados numericos de benchmarks de razonamiento, codigo o matematicas para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,357 GB solo de pesos en 6 bits; en la practica, prever aproximadamente 26-30 GB con la cache KV para contextos largos (estimacion orientativa; no disponible cifra oficial del autor).
- GPU recomendadas: Apple Silicon con MLX (Mac M-series con memoria unificada de 32 GB o mas); el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion concreta esta pensada para MLX.
- Cabe en GPU de consumo: si en Mac con 32 GB de memoria unificada o superior; en GPU dedicadas, la cuantizacion 6-bit necesita al menos 24 GB de VRAM (p. ej. RTX 4090 con cuantizaciones MLX no aplica). No disponible en la informacion el rendimiento en GPU NVIDIA para esta variante.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3.6-27B-MLX-6bit`), oMLX >= 0.8.6rc1 con MTP habilitado, y el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada. El soporte de decodificacion especulativa MTP se recomienda para reducir coste de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | 262.144 (hasta 1.010.000) | Apache 2.0 | MLX, safetensors |
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B | 262.144 (hasta 1.010.000) | Apache 2.0 | MLX, safetensors; 29,080 GB |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | 262.144 (hasta 1.010.000) | Apache 2.0 | MLX, safetensors; 15,995 GB |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262.144 (hasta 1.010.000) | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

La comparativa de rendimiento entre cuantizaciones se detalla en la tabla de benchmarks (concordancia top-1 de 97,56 % en WikiText-2 para 6-bit frente a 98,00 % para 8-bit y 93,56 % para 4-bit). La ficha de Qwen incluye ademas una comparativa frente a Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B y Claude 4.5 Opus, pero los valores numericos no estaban disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: introduce degradacion frente al BF16 (KL de WikiText-2 de 0,005205; 97,56 % de concordancia top-1). Aceptable para la mayoria de tareas, pero no para evaluaciones de precision de alta exigencia.
- La ficha indica explicitamente que la cuantizacion 3-bit es para entornos con memoria muy limitada; la 6-bit es el punto de equilibrio recomendado.
- Esta variante es solo de texto (text-only): si el modelo base usa un codificador de vision, esa capacidad no esta incluida aqui.
- Idiomas soportados no disponibles: la model card de Xylolabs no declara la lista de idiomas.
- Rendimiento de razonamiento, codigo y matematicas de esta cuantizacion no documentado numericamente; los benchmark del modelo base se presentan en formato imagen y sin cifras accesibles en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y avisos de licencia; no existe restriccion de uso comercial conocida en la informacion disponible.
- Compatibilidad: al ser MLX, no es directamente desplegable en vLLM o SGLang sin trabajos adicionales; para despliegue en GPU NVIDIA habria que recurrir al modelo base o a cuantizaciones en otros formatos.
- Riesgo de alucinacion: no documentado en la ficha; al tratarse de un LLM de 27B, aplicar las salvaguardas habituales en produccion. Sesgos conocidos no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen: https://qwen.ai/blog?id=qwen3.6-27b
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwen.ai
- Benchmark del autor: BENCHMARKS.md (referenciado en la model card, sin URL directa incluida en la informacion proporcionada)
