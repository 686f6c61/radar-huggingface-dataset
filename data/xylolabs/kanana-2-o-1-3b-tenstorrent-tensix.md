# Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix

## Resumen

kanana-2-o-1.3b-Tenstorrent-Tensix es una distribucion cuantizada del modelo omnimodal kanana-2-o-1.3b de Kakao Corp, preparada por Xylolabs para su ejecucion nativa sobre aceleradores Tenstorrent Tensix. El modelo base entiende texto, imagen y audio, y responde en texto; esta pensado para coreano e ingles y ronda los 1.530 millones de parametros incluyendo los codificadores de vision y audio. La version que nos ocupa no altera el modelo original: reempaqueta sus proyecciones lineales del decodificador de texto en formatos de coma flotante de bloque (BFP) nativos de Tensix, `bfloat8_b` y `bfloat4_b`.

La relevancia de esta ficha esta en el formato de despliegue. Mientras la mayoria de cuantizaciones para GPU se apoyan en GGUF o GPTQ/AWQ, aqui se emplea una tecnica propia (tensix-bfp-gptq) basada en OBS de Hessiana completa con bloques de 16, busqueda de exponente compartido y descenso de coordenadas espectral-Gram, empaquetando los pesos en tiles nativos de 32x32 de Tenstorrent. Se ofrecen tres carpetas (bfp8, bfp4-mlp y bfp4) con tamanos empaquetados de 2,00 GB, 1,65 GB y 1,44 GB respectivamente.

El resultado es un modelo compacto, multilingue (coreano/ingles) y multimodal, con licencia Kanana Open License, orientado a inferencia en hardware Tenstorrent mas que en GPU convencional. Es una opcion poco habitual pero interesante para quienes trabajan con silicio de Tenstorrent y necesitan un modelo pequeno con vision y audio integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + codificador de vision kanana-2-vision-encoder-tiny + codificador de audio kanana-2-audio-encoder-tiny) |
| Parametros totales | Aproximadamente 1,53 mil millones (incluyendo codificadores de vision y audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8), `bfloat8_b` en atencion + `bfloat4_b` en MLP (bfp4-mlp), `bfloat4_b` completo (bfp4); embeddings, codificadores de vision/audio y normalizaciones en BF16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License (license: other) |
| Formato de pesos | safetensors empaquetados en tiles nativos Tensix 32x32 (desempaquetables a rejilla BF16 con tensix-bfp-gptq) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Kakao: un LLM de 1,3B (kanana-2-1.3b-instruct) al que se acoplan un codificador de vision tiny y un codificador de audio tiny, dando lugar a un pipeline any-to-any (texto, imagen y audio de entrada; texto de salida). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta distribucion reside en la cuantizacion. Xylolabs aplica OBS de Hessiana completa con bloques de 16, busqueda de exponente compartido y descenso de coordenadas espectral-Gram para proyectar las 224 proyecciones lineales del decodificador de texto sobre las rejillas nativas `bfloat8_b`/`bfloat4_b` de Tenstorrent, con idempotencia de rejilla del 100% (224/224) y round-trip de desempaquetado bit-exacto. Las capas sensibles (embeddings atados, `model.visual`, `model.audio_tower` y normalizaciones) se mantienen en BF16 sin perdida. El calibrado se realizo sobre un corpus bilingue coreano/ingles/codigo de 192x1024 tokens.

## Capacidades

- Generacion de texto y conversacion general en coreano e ingles.
- Comprension de imagenes y documentos (OCR implicito en tareas de document understanding).
- Reconocimiento de voz, incluida transcripcion multi-hablante.
- Respuesta a preguntas habladas (spoken question answering) con salida en texto.
- Tool calling / function calling a partir de peticiones escritas o habladas.
- Entrada multimodal combinada (texto + imagen + audio) en un unico pipeline any-to-any.
- Razonamiento multi-turno y uso en agentes (segun la descripcion del modelo base; no se documentan modos de pensamiento explicitos).

## Casos de uso

- Atencion al cliente bilingue coreano/ingles: el modelo gestiona conversaciones multi-turno con entrada de texto y puede recibir imagenes de tickets o capturas para resolver incidencias, aprovechando su pipeline any-to-any.
- Transcripcion de reuniones con multiples hablantes: el codificador de audio y la capacidad de transcripcion multi-hablante permiten generar actas a partir de audio en coreano o ingles.
- Asistente de voz para dispositivos embebidos: al ser un modelo de 1,3B cuantizado a 1,44-2,00 GB, encaja en entornos con memoria limitada y aceleradores Tensix de bajo consumo.
- Procesamiento de documentos escaneados: combinando vision y texto, el modelo puede extraer y resumir informacion de facturas o formularios en coreano.
- Automatizacion de soporte con tool calling: las peticiones habladas o escritas se traducen en llamadas a funciones tipadas, util para integrar en flujos de reservas o consultas de estado.
- Despliegue en hardware Tenstorrent: equipos que ya operan aceleradores Tensix pueden servir este modelo de forma nativa sin depender de GPU NVIDIA, reduciendo costes de infraestructura.
- Prototipado de asistentes multimodales en investigacion: su tamano compacto y su licencia abierta facilitan experimentos con audio e imagen en un solo modelo.

## Benchmarks y rendimiento

Los datos disponibles miden la fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch, no el rendimiento en tareas estandar. Se evalua sobre WikiText-2 (80x512), Chat (40x512) y un conjunto bilingue coreano/ingles/codigo (39x512), con control de auto-KL de 0,000000 y top-1 del 100,00%.

| Variante | Tamano empaquetado | KL WikiText-2 | Top-1 | KL Chat | Top-1 | KL held-out | Top-1 | Chequeo de respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BFP8 (`bfp8/`) | 2,00 GB | 0,001923 | 97,56% | 0,001229 | 98,53% | 0,001600 | 97,81% | 6/7 |
| BFP4-MLP (`bfp4-mlp/`) | 1,65 GB | 0,037748 | 88,93% | 0,046384 | 90,03% | 0,043270 | 89,74% | 6/7 |
| BFP4 (`bfp4/`) | 1,44 GB | 0,048729 | 88,03% | 0,061560 | 88,39% | 0,057453 | 87,79% | 6/7 |

Las tres variantes se mantienen por debajo de 0,75x la KL de un Q4_K_M estandar y no pierden respuestas adicionales respecto a BF16 en el chequeo de 7 items. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 1,44 GB (bfp4) y 2,00 GB (bfp8) de pesos empaquetados, mas overhead de activaciones y codificadores en BF16.
- Hardware objetivo: aceleradores Tenstorrent con nucleos Tensix; los pesos estan empaquetados en tiles nativos de 32x32.
- GPU consumer: no es el destino principal de esta distribucion; para GPU convencional convendria usar el modelo base o cuantizaciones GGUF/AWQ del mismo. No se documenta compatibilidad directa con CUDA.
- Despliegue: descarga con `hf download` y desempaquetado a rejilla BF16 mediante `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`), requiriendo `transformers >= 5.22.0` y `trust_remote_code=True` para la arquitectura `kanana2_o`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Tenstorrent-Tensix (esta ficha) | ~1,53B | No disponible | Texto, imagen, audio -> texto | Kanana Open License | Hugging Face (Xylolabs) |
| kakaocorp/kanana-2-o-1.3b (base) | ~1,53B | No disponible | Texto, imagen, audio -> texto | Kanana Open License | Hugging Face (Kakao) |
| kakaocorp/kanana-2-1.3b-instruct (solo LLM) | ~1,3B | No disponible | Texto -> texto | Kanana Open License | Hugging Face (Kakao) |

Las alternativas de otros fabricantes con modalidad equivalente y tamano similar no estan documentadas en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Solo se declaran coreano e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- La licencia Kanana Open License es de tipo "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- La cuantizacion BFP4 introduce degradacion medible (top-1 en torno al 88% frente a BF16); para tareas sensibles a la fidelidad conviene usar bfp8.
- Los pesos estan empaquetados para Tensix; no son directamente cargables por frameworks de GPU sin desempaquetado previo con tensix-bfp-gptq.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo.
- Riesgo de alucinacion inherente a modelos de 1,3B; no hay evaluaciones de sesgo publicadas en la informacion disponible.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con entradas largas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face (esta distribucion): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Papers citados (arXiv): arxiv:2605.27984, arxiv:2604.19782
