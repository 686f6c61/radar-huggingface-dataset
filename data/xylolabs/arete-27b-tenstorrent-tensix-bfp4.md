# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B realizado por Nous Research, adaptada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El modelo resuelve el problema de desplegar un LLM de 27.356 millones de parametros en hardware Tenstorrent, que utiliza formatos de bloque de coma flotante (block-floating-point) especificos como bfloat4_b y bfloat8_b, en lugar de los formatos convencionales de GPU.

La relevancia de esta ficha radica en que es un ejemplo de cuantizacion orientada a hardware no-GPU: el repositorio incluye dos variantes empaquetadas, BFP4 (17,596 GB empaquetados) y BFP8 (30,963 GB), con pesos en safetensors y scripts de empaquetado y verificacion para tt-metal y ttnn. La cuantizacion se apoya en la tecnica GPTQ adaptada a formatos de bloque, con metricas de divergencia KL frente al modelo en BF16 publicadas por el autor.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 106 GB en total (incluyendo ambas variantes y archivos auxiliares). El modelo esta pensado para text-generation y su uso principal es la inferencia en hardware Tenstorrent, aunque tambien puede cargarse con transformers en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con capas de atencion, DeltaNet y MLP cuantizadas |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion, DeltaNet y MLP; LM head en bfloat8_b; resto bf16) y BFP8 (bfloat8_b en atencion, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json e indice model.safetensors.index.json; scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste fino supervisado (SFT) de Qwen/Qwen3.8-27B, segun la model card. La arquitectura subyacente es un transformer de 27.356 millones de parametros que incluye capas de atencion, capas DeltaNet (una variante de atencion lineal/estado recurrente) y capas MLP. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste fino de Nous Research.

La innovacion tecnica de esta release es la cuantizacion para Tensix: los pesos de atencion, DeltaNet y MLP se almacenan en formato block-floating-point (bfloat4_b o bfloat8_b), que es el formato nativo de las NPUs Tenstorrent a traves de tt-metal y ttnn. El autor publica metricas de divergencia KL frente al modelo en BF16: 0,02909 para BFP4 y 0,00071 para BFP8, calculadas sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El repositorio incluye scripts para empaquetar matrices en formato Tensix y verificar el round-trip de los valores empaquetados.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Razonamiento y respuesta a preguntas en ingles y coreano, segun el conjunto de evaluacion KL publicado.
- Capacidades heredadas del modelo base Qwen3.8-27B y del ajuste de Nous Research, no detalladas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles formalmente; la evaluacion cubre ingles y coreano.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: el caso principal. El modelo se empaqueta en formato bfloat4_b/bfloat8_b y se ejecuta con tt-metal y ttnn, lo que permite desplegar un LLM de 27B en hardware Tensix sin GPU. Es adecuado porque el repositorio incluye scripts de empaquetado y verificacion especificos.
- Despliegue con bajo consumo de memoria: la variante BFP4 ocupa 17,596 GB empaquetados, lo que reduce el espacio en DRAM del acelerador frente a los 30,963 GB de BFP8 o al modelo en BF16.
- Generacion de texto en ingles y coreano: el modelo se evaluo en ambos idiomas, por lo que es adecuado para asistentes conversacionales en esos mercados.
- Prototipado con transformers: la model card incluye un ejemplo de carga con AutoModelForCausalLM y AutoTokenizer en bfloat16 con device_map="auto", util para validar el modelo antes de desplegarlo en Tensix.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan BFP4 frente a BFP8 pueden usar las metricas KL publicadas y los scripts verify_grid.py para reproducir el round-trip.
- Integracion en pipelines de tt-forge: el modelo esta etiquetado para tt-forge, lo que facilita su uso en flujos de compilacion y despliegue de modelos en hardware Tenstorrent.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se publican metricas de divergencia KL frente al modelo en BF16:

| Variante | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| Xylolabs BFP4 | 17,596 | 0,02909 |
| Xylolabs BFP8 | 30,963 | 0,00071 |

Las metricas KL cubren 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano empaquetado es de 17,596 GB (BFP4) y 30,963 GB (BFP8), mas el resto de pesos en bf16.
- GPU recomendadas: el modelo puede cargarse con transformers en GPU convencional usando dtype="bfloat16" y device_map="auto", pero el objetivo principal es hardware Tenstorrent Tensix.
- Cabe en consumer GPU: no disponible; el tamano de 27.356 millones de parametros en bf16 supera la VRAM de GPUs de consumo habituales, aunque la variante BFP4 empaquetada ocupa 17,596 GB.
- Opciones de despliegue: tt-metal v0.81.1 con ttnn y tt-forge (demo models/demos/qwen38_27b_qb2/demo/text_demo.py); tambien transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix-BFP4 (este) | 27.356 M | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 214 descargas |
| NousResearch/Arete-27B | 27.356 M (heredado) | no disponible | BF16 (base) | Apache 2.0 (segun este repo) | Hugging Face |
| Qwen/Qwen3.8-27B | 27.356 M (heredado) | no disponible | BF16 (base) | no disponible en esta informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del ajuste fino.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo habitual de los LLM.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; la evaluacion cubre solo ingles y coreano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso NOTICE lista los cambios realizados; conviene revisarlo antes de redistribuir.
- La cuantizacion BFP4 introduce una divergencia KL de 0,02909 frente a BF16, mayor que la de BFP8 (0,00071); para tareas sensibles a la precision conviene usar BFP8 o BF16.
- El modelo esta optimizado para hardware Tenstorrent; el rendimiento en GPU convencional no esta documentado.
- La model card no detalla el dataset de entrenamiento ni si hubo RLHF o DPO, lo que limita la evaluacion de sesgos y alineacion.
- El repositorio ocupa 106 GB, por lo que la descarga completa es costosa; la model card recomienda descargar solo la carpeta de la variante deseada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE
