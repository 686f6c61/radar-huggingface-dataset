# Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix

## Resumen

kanana-2-o-1.3b-Tenstorrent-Tensix es una redistribución de pesos cuantizados del modelo multimodal kanana-2-o-1.3b de Kakao, empaquetados en el formato nativo de bloques de punto flotante (BFP8/BFP4) de la arquitectura Tensix de Tenstorrent. El proyecto lo mantiene Xylolabs, que no tiene relación con Tenstorrent Inc., y su objetivo es ofrecer versiones de los pesos listas para ejecutarse en aceleradores Tensix (Wormhole, Blackhole) mediante la herramienta tensix-bfp-gptq.

El modelo base es un modelo omnimodal compacto de unos 1,53B parámetros totales que comprende texto, imagen y audio, y responde en texto. Combina el LLM kanana-2-1.3b-instruct (1,29B) con un codificador de visión tiny (98,7M) y un codificador de audio tiny (122M), lo que lo hace adecuado para despliegues en hardware de borde o aceleradores de bajo consumo.

La relevancia de esta ficha radica en que el repositorio no contiene el modelo original en BF16, sino tres variantes cuantizadas (BFP8 de 2,00 GB, BFP4-MLP de 1,65 GB y BFP4 de 1,44 GB) con métricas de degradación medidas frente a la referencia PyTorch BF16, lo que permite evaluar el compromiso entre tamaño y precisión antes de desplegar en silicio Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (kanana-2-1.3b-instruct) + codificador de visión tiny + codificador de audio tiny; pesos empaquetados en tiles 32x32 BFP |
| Parametros totales | 1,53B (1,29B LLM + 98,7M visión + 6,8M proyector visión + 122M audio + 11M proyector audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8, BFP4-MLP, BFP4 (bloques de coma flotante nativos de Tensix); embeddings, codificadores de visión/audio y normas en BF16 |
| Idiomas soportados | ko, en |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors empaquetados en tiles 32x32 (carpetas bfp8/, bfp4-mlp/, bfp4/) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal de Kakao que integra un LLM transformer de 1,29B parámetros con dos codificadores pequeños: uno de visión (98,7M) con un proyector MLP de fusión de parches 2x2 (6,8M) y uno de audio (122M) con un proyector 1-D C-Abstractor (11M). El resultado es un total de 1,53B parámetros que procesa texto, imagen y audio en una sola petición y genera respuestas en texto. La model card del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La contribución específica de este repositorio es la cuantización a formatos BFP8 y BFP4 mediante la herramienta tensix-bfp-gptq, que empaqueta los pesos en tiles nativos de 32x32 para la arquitectura Tensix. Los embeddings, los codificadores de visión y audio y las capas de normalización permanecen en BF16. El proceso requiere `transformers >= 5.22.0` y `trust_remote_code=True` para cargar la arquitectura `kanana2_o`. No se dispone de información sobre innovaciones de entrenamiento del modelo base más allá de las descritas en su model card.

## Capacidades

- Generación de texto y chat general en coreano e inglés.
- Comprensión de imágenes y documentos (OCR y razonamiento visual).
- Reconocimiento de voz (ASR) con transcripción multi-hablante de hasta 7 hablantes y 20 minutos, con etiquetas de hablante y marcas de tiempo.
- STT en streaming y traducción simultánea entre coreano e inglés, emitiendo texto en bloques cortos para subtítulos y interpretación en vivo.
- Respuesta a preguntas habladas (spoken question answering) y comprensión combinada de audio con imagen o documento.
- Tool calling desde peticiones escritas o habladas mediante la interfaz estándar `tools` de OpenAI.
- Razonamiento multimodal en una sola petición (por ejemplo, preguntar por voz sobre una foto).
- Capacidad de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Subtitulado y traducción en directo: el modelo transcribe y traduce audio en streaming entre coreano e inglés emitiendo bloques cortos, lo que permite generar subtítulos de baja latencia en retransmisiones o reuniones.
- Transcripción de reuniones multi-hablante: con soporte para hasta 7 hablantes y 20 minutos por audio, puede generar actas con etiquetas de hablante y marcas de tiempo para reuniones de equipo o entrevistas.
- Asistente de atención al cliente por voz: al aceptar tool calling desde peticiones habladas, puede invocar funciones (consultar pedidos, abrir incidencias) a partir de una pregunta del usuario.
- Comprensión de documentos y facturas: el codificador de visión permite extraer información de imágenes de documentos y responder preguntas sobre ellos en coreano o inglés.
- Preguntas habladas sobre imágenes: un usuario puede grabar una pregunta sobre una foto y el modelo responde en texto, útil en aplicaciones móviles de asistencia.
- Despliegue en aceleradores Tensix: las variantes BFP4 y BFP8 están empaquetadas en tiles 32x32 para ejecutarse en hardware Wormhole o Blackhole, lo que permite integrar el modelo en dispositivos de borde con presupuesto de memoria reducido (1,44-2,00 GB).
- Prototipado de asistentes multimodales en coreano: al ser un modelo compacto de 1,53B con licencia abierta, sirve para experimentar con pipelines any-to-any en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos disponibles comparan las variantes cuantizadas frente a la referencia PyTorch BF16 en WikiText-2 (80x512), Chat (40x512) y un conjunto held-out EN/KO/código (39x512). Las métricas son divergencia KL y acuerdo top-1.

| Cuantizacion | Tamano empaquetado | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP8 | 2,00 GB | 0,001923 | 97,56% | 0,001229 | 98,53% | 0,001600 | 97,81% | 6/7 |
| Xylolabs BFP4-MLP | 1,65 GB | 0,037748 | 88,93% | 0,046384 | 90,03% | 0,043270 | 89,74% | 6/7 |
| Xylolabs BFP4 | 1,44 GB | 0,048729 | 88,03% | 0,061560 | 88,39% | 0,057453 | 87,79% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,44 GB (BFP4) y 2,00 GB (BFP8) de pesos empaquetados; el modelo requiere además memoria para activaciones y KV cache, no cuantificada en la información disponible.
- GPU recomendadas: no disponible para GPU convencionales; el formato está orientado a aceleradores Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU de consumo: no disponible; los pesos están empaquetados en tiles 32x32 BFP y requieren desempaquetado a la rejilla BF16 mediante tensix-bfp-gptq antes de usarse.
- Opciones de despliegue: tensix-bfp-gptq (desempaquetado y ejecución en Tensix); requiere `transformers >= 5.22.0` y `trust_remote_code=True` para la arquitectura `kanana2_o`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Tenstorrent-Tensix (este) | 1,53B | no disponible | ko, en | kanana-open-license | safetensors BFP8/BFP4 empaquetado Tensix |
| kakaocorp/kanana-2-o-1.3b (base) | 1,53B | no disponible | ko, en | kanana-open-license | safetensors BF16 |
| kakaocorp/kanana-2-o-1.3b-w4a16 | ~1,53B | no disponible | ko, en | kanana-open-license | safetensors cuantizado w4a16 |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo base no publica tasas de alucinación en la información disponible.
- Limitaciones de contexto o idioma: solo coreano e inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: la Kanana Open License Agreement puede imponer condiciones para uso comercial; es necesario revisar LICENSE y NOTICE antes de desplegar en producción.
- Los pesos están empaquetados en tiles 32x32 BFP y requieren desempaquetado con tensix-bfp-gptq antes de la inferencia; no son directamente cargables en frameworks estándar sin ese paso.
- La cuantización BFP4 introduce degradación medible: el acuerdo top-1 cae al 88,03% en WikiText-2 frente al 97,56% de BFP8, y la KL aumenta de 0,0019 a 0,0487.
- El repositorio es un proyecto comunitario independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El modelo base no detalla el número de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar su cobertura y sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Variante w4a16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b-w4a16
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- BENCHMARKS.md: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
