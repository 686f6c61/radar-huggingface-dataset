# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una cuantizacion de Qwen3-8B-Base publicada por Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El modelo empaqueta los pesos del transformer denso de 8,2 mil millones de parametros en formatos de bloque de coma flotante (`bfloat8_b` y `bfloat4_b`) especificos del formato Tensix, pensados para ejecutarse en aceleradores Tenstorrent Blackhole mediante el ecosistema `tt-metal`/`ttnn` y el ejecutor `tensix-runner`.

El objetivo no es mejorar la calidad del modelo base, sino hacer viable su ejecucion en hardware de inferencia de bajo consumo: el modelo original en BF16 ocupa del orden de 16 GB, mientras que las variantes empaquetadas reducen el repositorio a 13,8 GB, con carpetas de 9,877 GB (`bfp8-packed`, atencion y MLP en `bfloat8_b`) y 6,404 GB (`bfp4-packed`, atencion y MLP en `bfloat4_b`). Xylolabs reporta una divergencia media de KL de 0,00161 para la variante BFP8 y 0,04163 para la BFP4, medidas sobre 8.184 posiciones de texto en ingles y coreano.

Es relevante ahora porque las cuantizaciones de bloque de 4 y 8 bits nativas del formato Tensix permiten desplegar un modelo de 8B con contexto de 32.768 tokens en un TT-QuietBox 2 (Blackhole) a 76-118 tokens/s en decodificacion greedy, con coincidencia bit a bit contra Transformers (32/32) y una PCC minima por capa de 0,999956.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA (32 cabezas Q, 8 KV), qk layernorm |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat8_b` (block floating point 8 bits en atencion y MLP, resto BF16), `bfloat4_b` (block floating point 4 bits en atencion y MLP, resto BF16) |
| Idiomas soportados | no disponibles en la ficha; el modelo base Qwen3 se preentreno sobre 119 idiomas |
| Licencia | Apache 2.0 (heredada del modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | safetensors empaquetados por Tensix (`bfp8-packed/`, `bfp4-packed/`); descompresion a BF16 con `tensix_bfp.packed unpack` |

Tamano del repositorio: 13,8 GB (carpetas empaquetadas de 9,877 GB y 6,404 GB). Descargas registradas: 25. Likes: 0. Creado el 2026-11-11, actualizado el 2026-12-22.

## Arquitectura y entrenamiento

El modelo base Qwen3-8B-Base es un transformer causal denso de 36 capas con atencion agrupada (32 cabezas de consulta y 8 de clave/valor), qk layernorm en todas las capas y una ventana de contexto de 32.768 tokens. Qwen lo preentreno sobre 36 billones de tokens en 119 idiomas, con una mezcla que incluye codigo, STEM, razonamiento, libros y datos sinteticos, siguiendo un esquema de preentrenamiento en tres fases: conocimiento general, refuerzo de razonamiento/codigo y extension de contexto hasta 32k tokens. Los hiperparametros se ajustaron mediante estudios de leyes de escala separados para modelos densos y MoE. Al ser la variante *Base* (solo preentrenamiento), no incorpora RLHF ni DPO; las mejoras de alineamiento existen en Qwen3-8B instruct, no en esta version.

La contribucion propia de Xylolabs es la cuantizacion posterior al entrenamiento en bloques de coma flotante compartido (`bfloat4_b`, `bfloat8_b`) aplicada a los pesos de atencion y MLP, dejando el resto en BF16. El proceso se apoya en `tensix-bfp-gptq`, un pipeline GTPQ adaptado a estos formatos, y los pesos se empaquetan para su carga directa en `ttnn`. El despliegue usa `tensix-runner` v0.2.0 o superior, con decodificacion trazada (*traced decode*), batch 1 y sin MTP (multi-token prediction) en las mediciones publicadas.

## Capacidades

- Generacion de texto autoregresiva en modo base: completado, continuacion de documentos y transferencia de estilo sin instrucciones de chat.
- Razonamiento y conocimiento general derivados del corpus de preentrenamiento, con enfasis declarado en STEM, codigo y razonamiento logico.
- Codigo: al existir datos de programacion en el corpus, sirve como base para fine-tuning en tareas de generacion y completado de codigo.
- Capacidades multilingues heredadas de Qwen3 (119 idiomas segun el informe del modelo base), aunque esta ficha no publica una lista propia de idiomas validados.
- Contexto de 32.768 tokens para tareas de comprension de documentos largos.
- No es un modelo de chat: no tiene plantilla de conversacion ni post-entrenamiento de alineamiento, por lo que no soporta de forma nativa *tool calling*, agentes ni modo de razonamiento extendido sin fine-tuning posterior.
- Ejecucion en hardware Tenstorrent Blackhole (`p300c`, 180 W TDP) con paralelismo de tensor TP2 y TP4 usando `FABRIC_1D_RING`.

## Casos de uso

- Completado de codigo o texto dentro de un pipeline local sobre Blackhole: la variante `bfp4-packed` ocupa 6,404 GB dentro del sistema y ofrece 76-118 tokens/s en decodificacion greedy, suficiente para generacion interactiva de una sola secuencia.
- Generacion de texto por lotes con presupuesto energetico: en un chip Blackhole el coste medido es de 1,034 J/token (BFP4) y 1,628 J/token (BFP8), lo que permite estimar el coste energetico por millar de tokens en entornos con restriccion de potencia.
- Fine-tuning de pos-trabajo como base de partida: al estar bajo Apache 2.0 y proceder de un modelo Base sin alineamiento, es adecuado para loRA o SFT en dominios concretos (salud, legal, telemetria industrial) sin obligaciones de atribucion restrictivas.
- Procesamiento de documentos largos de hasta 32.768 tokens, como informes tecnicos, normativas o registros de sistemas, en despliegue *on-premise* sobre hardware Tenstorrent.
- Investigacion comparativa de cuantizacion entre BFP4 y BFP8: la pareja de carpetas permite medir el compromiso calidad/velocidad (KL 0,00161 frente a 0,04163) sobre un mismo modelo y un mismo ejecutor.
- Evaluacion de la madurez del stack `tt-metal`/`ttnn`: sirve como referencia de precision numerica (PCC por capa >= 0,999956 y coincidencia greedy 32/32 con Transformers) para validar portabilidad de modelos Qwen3 a Blackhole.
- Uso como modelo base en demos de inferencia en el borde con baja huella de memoria, al reducir los pesos empaquetados a 6,404 GB en el caso de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican medidas de rendimiento del ejecutor en Tenstorrent Blackhole (TT-QuietBox 2, `p300c`, 180 W TDP, clocks de fabrica, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`), con coincidencia greedy 32/32 frente a Transformers y PCC minima por capa >= 0,999956:

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

Fidelidad de cuantizacion frente al BF16 del modelo base (KL media sobre 8.184 posiciones de texto en ingles y coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`, resto BF16 | 6,404 | 0,04163 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto BF16 | 9,877 | 0,00161 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole, en concreto `p300c` con 180 W TDP en configuracion TT-QuietBox 2. No hay soporte documentado en esta ficha para GPU NVIDIA o AMD.
- Memoria: los pesos empaquetados ocupan 9,877 GB (`bfp8-packed`) y 6,404 GB (`bfp4-packed`). El modelo original en BF16 ronda los 16 GB y debe descomprimirse a BF16 antes de su uso alternativo, por lo que el requisito de memoria efectivo depende del ejecutor.
- Consumo medido: 83,9 W a 1 chip (BFP4) y 87,4 W a 1 chip (BFP8); hasta 226,4 W y 246,0 W con 4 chips.
- Escalado multi-chip: TP2 y TP4 sobre Blackhole con `FABRIC_1D_RING`. El rendimiento de decodificacion apenas mejora de TP2 a TP4 (116,89 frente a 117,57 tok/s en steady BFP4), lo que indica que TP2 es el punto dulce.
- No cabe en GPU de consumo en el sentido habitual: no se distribuyen pesos GGUF ni existe soporte en llama.cpp, Ollama, vLLM o TGI documentado en la informacion disponible.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior, dentro del stack `tt-metal`/`ttnn`/`tt-forge`. La descarga se realiza con `hf download Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Latencia y throughput: consultar la tabla de benchmarks (pp512 entre 3.303 y 5.619,20; tg128 d0 entre 50,73 y 106,51 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Base Tensix BFP8 (este) | 8,2B (6,95B sin embeddings) | 32.768 | `bfloat8_b` empaquetado, Blackhole | Apache 2.0 | Hugging Face, 25 descargas |
| Xylolabs Qwen3-8B-Base Tensix BFP4 (misma familia) | 8,2B | 32.768 | `bfloat4_b`, 6,404 GB, Blackhole | Apache 2.0 | Misma ficha |
| Qwen/Qwen3-8B-Base (original) | 8,2B | 32.768 | BF16 safetensors, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8,2B | 32.768 | BF16, post-entrenado instruct | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de modelos Qwen3 cuantizados en GPU (por ejemplo con AWQ o GPTQ) en la informacion proporcionada para establecer una comparacion numerica, por lo que esta tabla se limita a caracteristicas.

## Limitaciones y advertencias

- Es un modelo *base* sin alineamiento: no sigue instrucciones de forma fiable ni tiene plantilla de chat. Para uso conversacional hay que aplicar fine-tuning o usar la variante instruct de Qwen.
- Alucinacion: no se han publicado evaluaciones de veracidad ni mapas de alucinacion para esta variante; la cuantizacion BFP4 introduce una divergencia de KL notablemente mayor que BFP8 (0,04163 frente a 0,00161).
- La cuantizacion se aplica a atencion y MLP, dejando el resto en BF16; esto implica un requisito de memoria mayor que la cifra bruta de los pesos empaquetados.
- Soporte exclusivo, segun la documentacion, de hardware Tenstorrent Blackhole y del stack `tensix-runner` + `ttnn`. No hay indicios de interoperabilidad con vLLM, llama.cpp, Ollama o TGI.
- Idiomas: la ficha no declara una lista verificada; las medidas de KL se hicieron sobre texto en ingles y coreano, por lo que el comportamiento en castellano no esta documentado.
- Licencia Apache 2.0 heredada del modelo base, con cambios registrados en `NOTICE`: uso comercial permitido, pero implica cumplir las condiciones de Apache 2.0 (atribucion, inclusion de la licencia y del NOTICE).
- Marca: proyecto comunitario independiente; no esta afiliado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Volumen de adopcion minimo (25 descargas, 0 likes) y actualizacion reciente del repositorio: no existe validacion externa de produccion.
- No se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar de la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Ejecutor `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/empaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Detalles de la evaluacion (BENCHMARKS.md): https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico de referencia (arxiv): https://arxiv.org/abs/2505.09388
