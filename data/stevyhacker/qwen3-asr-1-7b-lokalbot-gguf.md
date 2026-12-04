# stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF

## Resumen

Qwen3-ASR-1.7B-LokalBot-GGUF es un ajuste fino del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B de Alibaba Qwen, publicado por el desarrollador independiente stevyhacker bajo el identificador stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF. El modelo está empaquetado en formato GGUF con cuantización Q8_0 y está diseñado específicamente para su uso dentro de LokalBot, una aplicación de transcripción de reuniones y dictado por voz que se ejecuta en local mediante llama.cpp y llama-server. El objetivo es ofrecer ASR de calidad en dispositivos de consumo, sin depender de servicios en la nube.

El ajuste se centra en tres ejes: mejora del reconocimiento de las lenguas eslavas del sur (serbio, croata y bosnio), robustez frente al cambio de código bilingüe (serbio+inglés, inglés+alemán) y comportamiento fiable en dictado con vocabulario personalizado, incluyendo la capacidad de abstenerse limpiamente ante silencio o ruido ambiental en lugar de alucinar texto. El modelo base tiene 2.031.739.904 parámetros reales según safetensors, aunque se comercializa como "1.7B" por convención del autor original.

La relevancia actual reside en que demuestra que un ajuste fino ligero (LoRA sobre el decodificador y sobre las cuatro capas superiores del codificador de audio) puede reducir drásticamente el WER en dominios específicos manteniendo un tamaño manejable (2,52 GB combinados entre decodificador y proyector multimodal) y un rendimiento de 31,24 veces tiempo real sobre Apple M4 Max con Metal. La licencia Apache 2.0 y la procedencia de entrenamiento exclusivamente con corpus CC0 y CC-BY-4.0 lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para ASR (decodificador de lenguaje + audio tower con proyector), ajustado mediante LoRA |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | en, sr, hr, bs, de, fr, es, ru, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador y mmproj por separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema de reconocimiento del habla compuesto por un codificador de audio (audio tower) y un decodificador de lenguaje, unidos por un proyector multimodal. El ajuste LokalBot v3 aplica LoRA con rango 32 sobre el decodificador y LoRA con rango 16 sobre las cuatro capas superiores del audio tower más el proyector, con una tasa de aprendizaje acústica diferencial de 0,4x y un factor de escala de 1,15. La versión v2, todavía disponible, solo ajusta el decodificador y se empareja con el mmproj original sin modificar.

El entrenamiento se realizó exclusivamente con corpus públicos de licencia CC0 y CC-BY-4.0: google/fleurs (train), classla/ParlaSpeech-RS (train, CC-BY-4.0), facebook/voxpopuli en croata e inglés (train, CC0) y edinburghcstr/ami en configuraciones ihm y sdm (train, CC-BY-4.0), complementados con datos sintéticos libres de licencia de ruido, reverberación, silencio y cambio de código. No se emplearon corpus CC-BY-SA, ni no comerciales, ni grabaciones privadas de usuarios, y los conjuntos de entrenamiento son estrictamente disjuntos de los de desarrollo, holdout y AMI-400 de evaluación.

## Capacidades

- Transcripción de voz a texto en diez idiomas: inglés, serbio, croata, bosnio, alemán, francés, español, ruso, japonés y chino.
- Reconocimiento robusto de lenguas eslavas del sur (sr, hr, bs) con WER de 17,79 % en modo automático sobre el holdout ciego.
- Manejo de cambio de código bilingüe (serbio+inglés, inglés+alemán) con WER de 12,81 % en holdout ciego.
- Dictado con vocabulario personalizado: sesgo hacia términos objetivo con 100 % de recall y WER de 4,00 %.
- Abstención limpia ante silencio y ruido ambiental: 100 % de tasa de abstención limpia, sin ecos de prompt ni palabras alucinadas.
- Transcripción de reuniones en condiciones de micrófono cercano (ihm) y de campo lejano (sdm) sobre el corpus AMI.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo especializado en ASR.
- No se documentan capacidades de visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de reuniones en local: el modelo está entrenado sobre AMI en configuraciones ihm y sdm, con WER de 9,79 % en micrófono cercano y 24,41 % en campo lejano sobre 400 clips, lo que lo hace adecuado para actas automáticas en portátiles sin conexión.
- Dictado por voz en aplicaciones de escritorio: la abstención limpia al 100 % ante silencio y ruido evita que el modelo inserte texto espurio cuando el usuario no habla, algo crítico en herramientas de escritura continua.
- Dictado con vocabulario técnico o de dominio: el sesgo de vocabulario personalizado alcanza 100 % de recall de términos objetivo con 4,00 % de WER y cero inyecciones falsas, útil para jerga médica, legal o de ingeniería.
- Subtitulado y transcripción de contenido en lenguas eslavas del sur: el WER de 17,79 % en sr/hr/bs y de 19,06 % en croata fuera de dominio (VoxPopuli) permite generar subtítulos utilizables en podcasts y vídeos regionales.
- Reuniones bilingües con cambio de código: el WER de 12,81 % en sr+en y en+de cubre escenarios de equipos distribuidos que alternan idiomas dentro de la misma frase.
- Asistentes de voz embebidos en dispositivos de consumo: con 2,52 GB combinados y 31,24 veces tiempo real sobre Apple M4 Max con Metal, cabe en equipos de gama alta sin GPU dedicada.
- Pipeline de transcripción por lotes en servidores modestos: la cuantización Q8_0 y el soporte de llama.cpp permiten desplegar el modelo en CPU o GPU de gama media con throughput suficiente para procesar archivos de audio en diferido.

## Benchmarks y rendimiento

Evaluación sobre holdout ciego de 466 clips y conjunto AMI-400, con decodificación greedy idéntica (temperature=0, top_k=1, repeat_penalty=1.0) frente al modelo original ggml-org/Qwen3-ASR-1.7B-GGUF, sobre Apple M4 Max con llama-server.

| Prueba | Stock Q8_0 | v2 (s=1.0, enc congelado) | v3 (s=1.15, top-4 enc) | Delta v3 vs stock |
|---|---:|---:|---:|---:|
| Eslavo del sur (sr/hr/bs) auto WER | 24,64 % | 17,96 % | 17,79 % | -6,85 pp |
| Eslavo del sur (sr/hr/bs) pinned hr WER | 24,60 % | 18,00 % | 17,59 % | -7,01 pp |
| Croata fuera de dominio (VoxPopuli hr) auto / hr | 24,95 % / 22,59 % | 18,86 % / 19,65 % | 19,06 % / 18,66 % | -5,89 / -3,93 pp |
| Cambio de código (sr+en, en+de) WER | 37,12 % | 14,39 % | 12,81 % | -24,31 pp |
| Tasa limpia en silencio/ruido de dictado | 8,3 % (16 ecos, 123 palabras) | 100,0 % (0 ecos, 0 palabras) | 100,0 % (0 ecos, 0 palabras) | +91,7 pp |
| Recall de vocabulario / WER en dictado | 86,7 % / 9,00 % | 100,0 % / 5,00 % | 100,0 % / 4,00 % | +13,3 pp / -5,00 pp |
| WER con distractores (0 inyecciones) | 13,83 % | 12,41 % | 11,35 % | -2,48 pp |
| AMI holdout (n=25 cada uno) ihm / sdm | 7,91 % / 24,86 % | 8,54 % / 26,0 (truncado) | no disponible (truncado) | no disponible |
| AMI Meetings expandido (400 clips) ihm | 10,24 % (0/200 vacios) | no disponible | 9,79 % (0/200 vacios) | -0,45 pp |
| AMI Meetings expandido (400 clips) sdm | 26,08 % | 26,04 % | 24,41 % | -1,67 pp |
| Idiomas de guarda (en/de/fr/es/ru) WER | 4,35 % | no disponible | 4,53 % | +0,18 pp |
| Throughput (holdout) | 28,53x tiempo real | no disponible | 31,24x tiempo real | +2,71x |
| Throughput (AMI-400) | 31,34x tiempo real | no disponible | 31,69x tiempo real | +0,35x |

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 2,52 GB combinados (2,165 GB de decodificador más 355,7 MB de mmproj), más overhead de contexto y de llama-server.
- GPU recomendadas: Apple Silicon de gama alta (M4 Max es la referencia medida), GPU NVIDIA con al menos 4-6 GB de VRAM para Q8_0, o CPU con AVX2 para inferencia en diferido.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060 y superiores), así como en Mac con memoria unificada.
- Opciones de despliegue: llama.cpp y llama-server (referencia del autor), y cualquier runtime compatible con GGUF que soporte modelos multimodales con mmproj; no se documenta soporte en vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 31,24 veces tiempo real en holdout y 31,69 veces en AMI-400 sobre Apple M4 Max con Metal, superior al modelo original (28,53x y 31,34x respectivamente).
- El checkpoint v2 permite reutilizar el mmproj original sin volver a descargarlo, reduciendo el coste de actualización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER eslavo del sur (auto) | WER cambio de codigo | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qwen3-ASR-1.7B-LokalBot v3 (este) | 2,03 B | no disponible | 17,79 % | 12,81 % | Apache 2.0 | GGUF Q8_0 |
| Qwen3-ASR-1.7B (stock, ggml-org GGUF) | 2,03 B | no disponible | 24,64 % | 37,12 % | Apache 2.0 | GGUF Q8_0 |
| Qwen3-ASR-1.7B-LokalBot v2 | 2,03 B | no disponible | 17,96 % | 14,39 % | Apache 2.0 | GGUF Q8_0 |

No se dispone en la información proporcionada de comparaciones con otros sistemas ASR de tamaño similar (Whisper large-v3, Parakeet, etc.), por lo que la comparativa se limita a las variantes del propio modelo base y sus ajustes.

## Limitaciones y advertencias

- El modelo está especializado en ASR; no es un modelo de lenguaje general y no debe emplearse para generación de texto libre, razonamiento o código.
- El ajuste está orientado a LokalBot y a sus plantillas de prompt de producción; los resultados pueden degradarse fuera de ese entorno o con prompts distintos.
- El WER en campo lejano (sdm) sigue siendo alto (24,41 % en AMI-400), por lo que la transcripción de reuniones con micrófonos alejados requiere revisión humana.
- Los idiomas de guarda (en, de, fr, es, ru) empeoran ligeramente respecto al stock (+0,18 pp de WER), de modo que para uso exclusivo en esos idiomas el modelo original puede ser preferible.
- No se documentan sesgos específicos, pero al entrenarse con corpus públicos de FLEURS, ParlaSpeech, VoxPopuli y AMI puede heredar sesgos demográficos y acústicos de esas fuentes.
- Riesgo de alucinación mitigado en dictado (100 % de abstención limpia en silencio y ruido), pero no se documenta el comportamiento ante audio musical, ruido extremo o habla superpuesta.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; verificar la procedencia de los corpus de entrenamiento si se requiere cumplimiento estricto de atribución CC-BY-4.0.
- Solo se publica cuantización Q8_0; no hay versiones Q4 o Q5 para entornos con menos memoria.
- El repositorio tiene 0 likes y 2.558 descargas en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stevyhacker/Qwen3-ASR-1.7B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- GGUF original de referencia: https://huggingface.co/ggml-org/Qwen3-ASR-1.7B-GGUF
- Repositorio de LokalBot: https://github.com/stevyhacker/LokalBot
