# Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix

## Resumen

Kanana-2-o-1.3b es un modelo omnimodal compacto de Kakao (kakaocorp) que entiende texto, imagen y audio y responde siempre en texto. Este repositorio concreto, publicado por Xylolabs, contiene los pesos cuantizados en formatos nativos de Tenstorrent Tensix (BFP8 y BFP4) empaquetados como tiles de 32x32 mediante la herramienta tensix-bfp-gptq, pensados para ejecutarse en aceleradores Blackhole y Wormhole.

El modelo base suma unos 1,53B parametros: un LLM de 1,29B (kanana-2-1.3b-instruct) mas un encoder de vision de 98,7M con un projector MLP de 6,8M y un encoder de audio de 122M con un projector 1-D C-Abstractor de 11M. Esta optimizado para coreano e ingles y cubre chat general, comprension de imagenes y documentos, reconocimiento de voz con multiples hablantes, traduccion en streaming y tool calling desde peticiones escritas o habladas.

Su relevancia actual radica en ser una de las primeras cuantizaciones comunitarias verificadas para el stack Tenstorrent, con metricas de divergencia KL frente a BF16 publicadas para tres niveles de cuantizacion. El pack BFP4 ocupa 1,44 GB, frente a los 2,00 GB del BFP8, lo que abre la puerta a inferencia multimodal en tarjetas compactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Omnimodal transformer: LLM + encoder de vision (2x2 patch merger MLP) + encoder de audio (1-D C-Abstractor) |
| Parametros totales | 1,53B (LLM 1,29B + vision encoder 98,7M + vision projector 6,8M + audio encoder 122M + audio projector 11M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8, BFP4-MLP, BFP4 (embeddings, encoders de vision y audio y norms permanecen en BF16) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (license: other, license_name: kanana-open-license) |
| Formato de pesos | safetensors empaquetados como tiles 32x32 para Tensix (carpetas bfp8/, bfp4-mlp/, bfp4/) |

## Arquitectura y entrenamiento

El modelo sigue un diseno omnimodal modular: el nucleo es kanana-2-1.3b-instruct (1,29B parametros), sobre el que se acoplan kanana-2-vision-encoder-tiny (98,7M) con un merger 2x2 de parches implementado como MLP y kanana-2-audio-encoder-tiny (122M) con un projector 1-D C-Abstractor. No se trata de un MoE: la capa de vision y audio se proyecta al espacio del LLM mediante adaptadores ligeros, y las tres modalidades se procesan en una unica peticion.

No hay informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en este repositorio. La informacion proporcionada tampoco describe innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.). El valor anadido del repo es la cuantizacion Tensix: los pesos se reorganizan en tiles de 32x32 en formato BFP (block floating point) con block scales de 8 y 4 bits, lo que permite ejecutar el modelo sobre la rejilla de computo Tensix de Tenstorrent sin reordenar en tiempo de ejecucion.

## Capacidades

- Generacion de texto y chat general en coreano e ingles.
- Comprension de imagenes y documentos combinada con texto.
- Reconocimiento de voz (ASR) con transcripcion y marcas de tiempo, soportando hasta 7 hablantes y audios de hasta 20 minutos.
- Traduccion y transcripcion en streaming entre coreano e ingles, emitiendo bloques cortos para subtitulos o interpretacion en directo.
- Preguntas habladas sobre imagenes o documentos (spoken QA).
- Tool calling desde peticiones escritas o habladas mediante la interfaz estandar OpenAI `tools`.
- Razonamiento multimodal de multiples pasos (no documentado explicitamente, pero implicito en tool calling).

## Casos de uso

- Subtitulado y transcripcion en directo: usando la modalidad streaming, el modelo emite bloques de texto mientras llega el audio, lo que permite generar subtitulos con latencia baja en llamadas VoIP o retransmisiones.
- Interpretacion simultanea coreano-ingles: el modelo traduce en streaming sin esperar al final del audio, util en videoconferencias y soporte multilingue.
- Analisis de documentos con voz: un usuario hace una pregunta hablada sobre un PDF escaneado y el modelo responde en texto, gracias a la combinacion de encoder de vision y encoder de audio en la misma peticion.
- Atencion al cliente en movil con tool calling: la peticion puede ser hablada y disparar funciones del backend (consultas de pedido, reservas) a traves de la interfaz `tools` de OpenAI.
- Transcripcion de reuniones con identificacion de hablantes: hasta 7 hablantes y 20 minutos en una sola pasada, con marcas de tiempo, apto para actas automaticas.
- Asistentes para discapacidad visual: el modelo describe una imagen capturada por la camara y responde a preguntas habladas del usuario sin necesidad de red ni GPU de gran tamano.
- Despliegue en aceleradores Tenstorrent: el empaquetado en tiles 32x32 y la cuantizacion BFP4 (1,44 GB) permiten integrar el modelo en placas Wormhole/Blackhole para prototipos de borde.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a PyTorch BF16 sobre WikiText-2 (80x512), Chat (40x512) y un conjunto held-out EN/KO/code (39x512). No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano empaquetado | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (`bfp8/`) | 2,00 GB | 0,001923 | 97,56% | 0,001229 | 98,53% | 0,001600 | 97,81% | 6/7 |
| Xylolabs BFP4-MLP (`bfp4-mlp/`) | 1,65 GB | 0,037748 | 88,93% | 0,046384 | 90,03% | 0,043270 | 89,74% | 6/7 |
| Xylolabs BFP4 (`bfp4/`) | 1,44 GB | 0,048729 | 88,03% | 0,061560 | 88,39% | 0,057453 | 87,79% | 6/7 |

La divergencia KL crece un orden de magnitud al pasar de BFP8 a BFP4 (de ~0,0016 a ~0,05 en WikiText-2), mientras que el top-1 agreement cae de ~97% a ~88%. El check cualitativo 6/7 se mantiene igual en los tres niveles, lo que sugiere que BFP4 es viable para tareas de chat aunque con perdida medible en precision de logits.

## Requisitos de hardware

- VRAM estimada: 1,44 GB (BFP4), 1,65 GB (BFP4-MLP) o 2,00 GB (BFP8) para los pesos empaquetados; hay que sumar KV cache y activaciones, no cuantificados.
- El modelo no se puede ejecutar en GPU estandar sin desempaquetar a BF16: el flujo oficial usa el conversor tensix-bfp-gptq para reconstruir la rejilla BF16 y despues ejecutar con transformers >= 5.22.0 y `trust_remote_code=True`.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole, Wormhole). Alternativa en GPU: 1,53B en BF16 ocupa ~3 GB, por lo que cabe en cualquier GPU consumer con >=8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, L4, A10, etc.), aunque sin el formato Tensix nativo.
- Opciones de despliegue: `tensix-bfp-gptq` (unpack + ejecucion en Tenstorrent), `transformers` con `kanana2_o` y `trust_remote_code=True`. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las metricas publicadas son de calidad numerica, no de velocidad.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos de la misma categoria en la informacion disponible. Como referencia interna, los tres pack de cuantizacion del propio repositorio se comparan entre si en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| kanana-2-o-1.3b (base BF16) | 1,53B | no disponible | Kanana Open License | HuggingFace |
| kanana-2-o-1.3b-w4a16 | 1,53B | no disponible | Kanana Open License | HuggingFace (rama `w4a16`) |
| kanana-2-o-1.3b-Tenstorrent-Tensix (BFP8/BFP4) | 1,53B | no disponible | Kanana Open License | Este repositorio |

## Limitaciones y advertencias

- Sesgos: no se han publicado auditorias; al entrenarse principalmente en coreano e ingles puede rendir peor en otros idiomas.
- Riesgo de alucinacion: presente como en cualquier LLM de 1,3B, agravado por la cuantizacion BFP4 (KL ~0,05 en WikiText-2).
- Solo responde en texto: no genera imagen ni audio; los modos de entrada son textuales, visuales y de audio.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas sin verificacion.
- La licencia Kanana Open License (license: other) puede imponer restricciones al uso comercial; hay que revisar `LICENSE` y `NOTICE` antes de produccion.
- El repo no es oficial de Tenstorrent Inc.: es un proyecto comunitario de Xylolabs, y las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Requiere `transformers >= 5.22.0` y `trust_remote_code=True`; este ultimo implica ejecutar codigo remoto y debe auditarse en entornos controlados.
- Los modelos empaquetados no son directamente cargables con `AutoModelForCausalLM`: hay que desempaquetar con `python -m tensix_bfp.packed unpack` antes de usar.
- El soporte de `pipeline_tag: any-to-any` no implica generacion de audio o imagen por parte del modelo; el audio y la imagen solo son modalidades de entrada.

## Enlaces

- Página de Hugging Face del modelo: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b (revision `5112669c1f03`)
- Revision w4a16 del modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- LLM componente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre kanana-2-o: https://tech.kakao.com/posts/853
- Articulos referenciados (arxiv): 2605.27984 y 2604.19782
