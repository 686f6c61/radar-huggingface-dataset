# Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix

## Resumen

kanana-2-o-1.3b-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo omnimodal kanana-2-o-1.3b de Kakao, distribuida por Xylolabs y preparada para su ejecucion en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo original acepta texto, imagen y audio y responde en texto, con unos 1,53B parametros totales que incluyen el LLM base (kanana-2-1.3b-instruct, 1,29B) mas encoders diminutos de vision y audio.

El repo no contiene un modelo listo para usar en PyTorch, sino pesos BFP8 y BFP4 empaquetados en tiles nativos de 32x32 mediante tensix-bfp-gptq, que deben desempaquetarse a una rejilla BF16 antes de la inferencia. Se ofrecen tres variantes de cuantizacion (BFP8, BFP4-MLP y BFP4) con distinto tamano y fidelidad numerica respecto al BF16 de referencia.

Es relevante ahora porque el soporte de modelos generativos en hardware de Tenstorrent es todavia escaso, y esta publicacion traslada a ese ecosistema un modelo multimodal compacto coreano-ingles con STT en streaming, diarizacion hasta 7 hablantes y tool calling por voz o texto. El uso esta sujeto a la Kanana Open License y a las directrices de IA responsable de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM kanana-2-1.3b-instruct + encoder de vision kanana-2-vision-encoder-tiny + encoder de audio kanana-2-audio-encoder-tiny); nosotros empaquetados en tiles Tensix de 32x32 |
| Parametros totales | ~1,53B (LLM 1,29B + encoders de vision y audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8, BFP4-MLP (MLP en BFP4), BFP4; embeddings, encoders y norms permanecen en BF16 |
| Idiomas soportados | coreano (ko) y ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas bfp8/, bfp4-mlp/, bfp4/); empaquetado/desempaquetado con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo subyacente es omnimodal: un LLM de 1,29B (kanana-2-1.3b-instruct) al que se conectan un encoder de vision (kanana-2-vision-encoder-tiny) y un encoder de audio (kanana-2-audio-encoder-tiny), ambos de tamano reducido. Acepta una peticion combinada de texto, imagen y audio y genera texto. El pipeline declarado es any-to-any, con salida en texto.

Esta ficha corresponde a una cuantizacion post-entrenamiento para Tenstorrent Tensix, no a un entrenamiento nuevo. Los pesos BF16 del modelo base se convierten a bloques de formato flotante Tenstorrent (BFP8 y BFP4) mediante tensix-bfp-gptq y se empaquetan como tiles nativos de 32x32; embeddings, encoders de vision y audio y capas de normalizacion quedan en BF16. El empaquetado se apoya en la revision `5112669c1f03` de kakaocorp/kanana-2-o-1.3b. No se dispone de informacion sobre el dataset, numero de tokens, ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Entendimiento de imagenes y documentos (pipeline any-to-any con salida en texto).
- Reconocimiento de voz e inferencia sobre audio: transcripcion y preguntas habladas sobre una imagen o documento.
- STT en streaming y traduccion ko-en y en-ko mientras llega el audio, emitiendo texto en bloques cortos para subtitulado y interpretacion en directo.
- ASR multihablante: transcripcion con etiquetas de hablante y marcas de tiempo de hasta 7 hablantes y hasta 20 minutos.
- Tool calling por texto y por voz mediante la interfaz estandar OpenAI `tools`.
- Respuesta multimodal en una sola peticion (texto + imagen + audio).

## Casos de uso

- Subtitulado en directo: el modelo transcribe y traduce en streaming conforme llega el audio, lo que permite generar subtitulos de baja latencia en videollamadas o eventos en directo entre coreano e ingles.
- Actas de reunion con diarizacion: con hasta 7 hablantes y 20 minutos por segmento, puede producir transcripciones etiquetadas por hablante con timestamps para reuniones o entrevistas.
- Asistente por voz con llamadas a funciones: acepta ordenes habladas y ejecuta tools (por ejemplo, consultar un calendario o un estado de pedido) usando el esquema `tools` de OpenAI.
- Atencion al cliente con imagenes: el usuario envia una foto de un ticket o documento y pregunta en voz o por texto; el modelo responde en texto combinando el contenido de la imagen y la transcripcion del audio.
- Interpretacion en vivo ko-en: para llamadas o sesiones entre personas que solo hablan coreano o ingles, traduciendo el audio entrante a texto en el otro idioma.
- Despliegue en borde con Tenstorrent: al empaquetar los pesos para Tensix y reducir el tamano a 1,44-2,00 GB segun la cuantizacion, es util para aplicaciones locales en aceleradores Blackhole/Wormhole sin GPU convencional.
- Preguntas sobre documentos escaneados con entrada hablada: el usuario pregunta en voz sobre una factura o contrato en imagen y el modelo responde en texto, util en aplicaciones de campo o accesibilidad.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a PyTorch BF16 (comprobacion 6/7 chat), medidas en WikiText-2 (80x512), Chat (40x512) y un conjunto Held-out EN/KO/codigo (39x512):

| Cuantizacion | Tamano empaquetado | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 | 2,00 GB | 0,001923 | 97,56 % | 0,001229 | 98,53 % | 0,001600 | 97,81 % |
| Xylolabs BFP4-MLP | 1,65 GB | 0,037748 | 88,93 % | 0,046384 | 90,03 % | 0,043270 | 89,74 % |
| Xylolabs BFP4 | 1,44 GB | 0,048729 | 88,03 % | 0,061560 | 88,39 % | 0,057453 | 87,79 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, WER de ASR, etc.) en la informacion disponible.

## Requisitos de hardware

- Inferencia orientada a aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante tensix-runner; no es un repo de PyTorch directamente ejecutable.
- Tamano en disco de los pesos empaquetados por variante: 2,00 GB (BFP8), 1,65 GB (BFP4-MLP) y 1,44 GB (BFP4); el repo completo ocupa 5,1 GB.
- Empaquetado y desempaquetado a rejilla BF16 con tensix-bfp-gptq; requiere `transformers >= 5.22.0` y `trust_remote_code=True` para la arquitectura kanana2_o.
- VRAM estimada en GPU convencional: no disponible (el repo principal no esta pensado para GPU; una ejecucion en BF16 requeriria aproximadamente 3,1 GB solo de pesos mas activaciones y cache KV, pero no esta documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Modalidades | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| kanana-2-o-1.3b-Tenstorrent-Tensix | ~1,53B | ko, en | texto, imagen, audio -> texto | kanana-open-license | HF (cuantizado para Tensix) |
| kakaocorp/kanana-2-o-1.3b | ~1,53B | ko, en | texto, imagen, audio -> texto | kanana-open-license | HF (pesos base BF16) |
| kakaocorp/kanana-2-1.3b-instruct | 1,29B | ko, en | solo texto | no disponible | HF |
| Otras alternativas multimodales de ~1-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: BFP4 y BFP4-MLP degradan la fidelidad (top-1 ~88-90 % frente a ~98 % de BFP8); para tareas sensibles conviene BFP8.
- No es un checkpoint ejecutable directamente en PyTorch: hay que desempaquetar los tiles para obtener la rejilla BF16, y el proceso depende de tensix-bfp-gptq y de una version concreta de transformers.
- Cobertura linguistica limitada a coreano e ingles; no hay evidencia de rendimiento en castellano.
- Modelo pequeno (~1,5B): riesgo de alucinacion en preguntas factuales, OCR de documentos complejos y transcripciones con ruido o acentos fuera de ko/en.
- La licencia kanana-open-license impone condiciones y la adhesion a las directrices de IA responsable de Kakao, aplicables tambien a terceros que reciban los archivos; revisar LICENSE y NOTICE antes de uso comercial.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- No hay informacion publica sobre longitud de contexto maxima, sesgos especificos, ni latencias en produccion.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-tenstorrent-tensix/
- Repo tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Articulos referenciados en los tags: arxiv:2605.27984 y arxiv:2604.19782
