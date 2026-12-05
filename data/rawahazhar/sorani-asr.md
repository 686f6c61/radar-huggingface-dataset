# RawaHazhar/sorani-asr

## Resumen

Sorani-asr es un modelo de reconocimiento automático del habla (ASR) especializado en kurdo central (sorani, código ISO `ckb`), desarrollado por Rawa Hazhar, de la Universidad de Slemani. Se trata de un ajuste fino del modelo preentrenado `facebook/w2v-bert-2.0` sobre el conjunto de datos FLEURS y otros corpus de habla sorani, y resuelve un problema concreto: la práctica ausencia de sistemas ASR libres, precisos y ligeros para esta lengua, que hasta ahora solo estaba cubierta por modelos multilingües de gran tamaño o por alternativas propietarias.

El modelo tiene 605,7 millones de parámetros y emplea una arquitectura wav2vec2-BERT con una cabeza CTC para la transcripción. Según el autor, es el primer modelo de kurdo central con licencia MIT que alcanza este nivel de precisión y que, además, puede ejecutarse en un portátil convencional sin tarjeta gráfica. Con su modelo de lenguaje de 5-gramas incluido en el repositorio, iguala estadísticamente al modelo Omnilingual ASR de Meta (7.800 millones de parámetros) en FLEURS, con aproximadamente una decimotercera parte de los parámetros.

Su relevancia actual radica en que combina tres factores poco habituales en ASR de lenguas de bajos recursos: licencia permisiva para uso comercial, tamaño contenido para despliegue en CPU y resultados verificados con intervalos de confianza bootstrap sobre varios conjuntos de evaluación (FLEURS, AsoSoft y Common Voice).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-BERT con cabeza CTC (Wav2Vec2BertForCTC) |
| Parametros totales | 605.758.350 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del extractor de características) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | kurdo central (sorani, `ckb`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/w2v-bert-2.0`, un codificador de voz preentrenado con arquitectura wav2vec2-BERT que combina extractores convolucionales de características con un transformer sobre representaciones discretas de audio. Sobre esa base se añade una cabeza de clasificación CTC y se ajusta de forma supervisada con transcripciones de habla sorani. El pipeline de inferencia utiliza `SeamlessM4TFeatureExtractor` para la extracción de características y `Wav2Vec2CTCTokenizer` para la decodificación.

El ajuste fino se realizó sobre FLEURS (kurdo central) y otros corpus de habla sorani, aunque la model card no detalla el número exacto de horas ni la composición completa del conjunto de entrenamiento. El autor menciona que Common Voice v24 se usó con un subconjunto de hablantes excluidos del entrenamiento para la evaluación, lo que permite medir generalización a voces no vistas. El repositorio incluye además un modelo de lenguaje de 5-gramas específico de sorani que puede aplicarse en la decodificación para reducir el WER. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo CTC de ASR.

## Capacidades

- Transcripción de voz a texto en kurdo central (sorani) a partir de audio en formato convencional.
- Decodificación CTC con opción de integrar un modelo de lenguaje de 5-gramas incluido en el repositorio para mejorar la precisión.
- Funcionamiento en CPU sin tarjeta gráfica: aproximadamente 0,9 veces el tiempo real en un Intel Core i5-10210U con 8 GB de RAM en decodificación greedy.
- Generación de subtítulos en formato SRT a través de la demo web del autor.
- Adecuado para audio de voz clara y sin ruido de fondo; no se documentan capacidades de diarización, puntuación automática ni detección de idioma.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agentes, al ser un modelo puramente acústico.
- Capacidad multilingüe limitada al sorani; no se documenta soporte para kurdo kurmanji (`kmr`) ni para otras variedades.

## Casos de uso

- Transcripción de entrevistas y periodismo: el modelo convierte grabaciones de voz sorani en texto editable, lo que permite a redacciones y documentalistas indexar y citar material audiovisual sin depender de servicios propietarios.
- Subtitulado de vídeo: la demo del autor genera archivos SRT directamente, de modo que creadores de contenido y medios pueden producir subtítulos en sorani para vídeos de YouTube o redes sociales con un coste marginal nulo.
- Actas de reuniones y clases: con 605 millones de parámetros y ejecución en CPU, el modelo puede integrarse en aplicaciones de escritorio que transcriban reuniones o lecciones en directo en equipos sin GPU.
- Aplicaciones de voz para atención ciudadana: administraciones y ONG que atienden a población kurdo-parlante pueden construir interfaces de voz o sistemas de transcripción de llamadas con una licencia MIT que no impone restricciones comerciales.
- Investigación lingüística y corpus: el modelo facilita la creación de corpus escritos a partir de grabaciones orales, útil para estudios de dialectología, normalización ortográfica y lexicografía del sorani.
- Accesibilidad: transcripción de notas de voz de WhatsApp y mensajes de audio para personas con discapacidad auditiva o para su lectura en entornos donde no se puede escuchar audio.
- Digitalización de archivos sonoros: bibliotecas y archivos pueden transcribir fondos de audio histórico en sorani y hacerlos buscables, aceptando la revisión humana posterior que el propio autor recomienda.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Los valores entre paréntesis son intervalos de confianza bootstrap del 95 %.

| Configuracion | WER % | CER % |
|---|---|---|
| Este modelo, decodificacion greedy (FLEURS ckb, 348 frases) | 27,5 (25,8-29,4) | 6,9 (5,8-8,2) |
| Este modelo + modelo de lenguaje 5-gramas (FLEURS) | 24,2 (22,4-26,1) | 6,5 (5,4-7,8) |
| Omnilingual ASR `omniASR_LLM_7B` (7.800 M parametros, sin LM) | 24,2 (22,4-26,1) | 6,7 (5,4-8,0) |
| MMS-1b-all + mismo LM | 27,4 | 7,3 |

| Conjunto de prueba | Greedy WER / CER % | Con LM WER / CER % | Omnilingual ASR LLM-7B WER / CER % |
|---|---|---|---|
| AsoSoft (600 grabaciones de estudio, 100 frases) | 19,7 / 2,8 | 17,5 / 2,5 | 18,9 / 2,7 |
| Common Voice v24 test (5.348 grabaciones, 1.151 hablantes excluidos del entrenamiento) | 22,5 / 4,2 | 19,8 / 3,9 | 23,5 / 4,6 |

El autor señala que, con el modelo de lenguaje, la diferencia frente a Omnilingual ASR en FLEURS no es estadísticamente significativa (0,04 puntos de WER, p = 0,96), y que en Common Voice el modelo es mejor con p ≤ 0,001. En AsoSoft las diferencias no son significativas.

## Requisitos de hardware

- VRAM estimada: el modelo en precisión completa (fp32) ocupa aproximadamente 2,4 GB de pesos; en fp16, unos 1,2 GB. Con overhead de activaciones, la inferencia cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o RTX 4090 ofrecen throughput muy superior al tiempo real. En entornos de servidor, A100 o H100 permiten procesar lotes grandes de audio en paralelo.
- CPU: el autor reporta ejecución a aproximadamente 0,9 veces el tiempo real en un Intel Core i5-10210U con 8 GB de RAM, lo que confirma que cabe en portátiles sin GPU.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; el modelo es compatible con endpoints de Hugging Face (`endpoints_compatible`). No se documentan variantes GGUF, ONNX ni soporte explícito para vLLM, llama.cpp u Ollama, que además no son la vía habitual para modelos CTC de audio.
- Latencia y throughput: no se publican cifras de throughput por GPU en la información disponible; solo el dato de CPU mencionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | WER FLEURS ckb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sorani-asr (este modelo) | 605,7 M | audio, ventana del extractor | 24,2 (con LM) | MIT | Hugging Face, demo web |
| Omnilingual ASR `omniASR_LLM_7B` (Meta) | 7.800 M | audio multilingue | 24,2 | no disponible en la informacion | no disponible en la informacion |
| MMS-1b-all (Meta) | 1.000 M | audio multilingue | 27,4 (con LM) | no disponible en la informacion | no disponible en la informacion |
| w2v-bert-2.0 (base, Meta) | 580 M aprox. | audio multilingue | no disponible (no ajustado a sorani) | no disponible en la informacion | Hugging Face |

La comparación relevante es la eficiencia: sorani-asr iguala en FLEURS a un modelo 13 veces mayor y supera a MMS-1b-all con el mismo modelo de lenguaje, con la ventaja adicional de una licencia MIT explícita.

## Limitaciones y advertencias

- El texto generado no incluye puntuación; es necesario postprocesar si se requiere texto publicable.
- Los nombres propios y las palabras extranjeras se transcriben incorrectamente con cierta frecuencia.
- El WER en sorani depende fuertemente de la convención ortográfica: las referencias en ortografía de la Academia Kurda pueden arrojar puntuaciones distintas a las reportadas.
- En un análisis ciego de 160 fragmentos de error, dos hablantes nativos consideraron que solo el 29 % y el 33 % eran errores genuinos de reconocimiento; el resto eran variantes de ortografía o espaciado. Es decir, el WER bruto sobreestima el error real percibido.
- El modelo funciona mejor con habla clara y sin ruido de fondo; no se documenta robustez frente a ruido ambiental, acentos no vistos o solapamiento de hablantes.
- Solo cubre kurdo central; no soporta kurmanji ni otras variedades kurdas.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en segmentos de audio ambiguos o de baja calidad; el autor recomienda revisar siempre el texto antes de publicarlo.
- Sesgos: no se documenta un análisis de sesgos por género, edad o dialecto dentro del sorani; el conjunto de entrenamiento puede sobrerrepresentar determinadas variedades o hablantes.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las licencias de los datos de entrenamiento subyacentes (FLEURS, Common Voice) si se redistribuye el modelo o se usa en productos regulados.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RawaHazhar/sorani-asr
- Demo web del autor: https://140-238-73-72.sslip.io
- Perfil ORCID del autor: https://orcid.org/0009-0003-5134-6626
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Conjunto de datos FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice (Mozilla): https://commonvoice.mozilla.org
