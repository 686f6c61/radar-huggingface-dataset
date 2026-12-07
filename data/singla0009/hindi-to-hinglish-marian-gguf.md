# Singla0009/Hindi-to-Hinglish-Marian-GGUF

## Resumen

El modelo Hindi-to-Hinglish-Marian-GGUF es un transliterador neuronal entrenado para convertir texto en hindi formal escrito en devanagari a hinglish romanizado coloquial, es decir, hindi hablado transcrito con el alfabeto latino. Lo desarrolla el usuario Singla0009 y se distribuye como un único fichero GGUF v3 con el tokenizador SentencePiece embebido, lo que elimina dependencias de Python en tiempo de inferencia. Está destilado a partir de MarianMT con una arquitectura seq2seq reducida de 6 capas de encoder y 1 capa de decoder, con 148.891.847 parámetros totales.

El problema que resuelve es concreto: los sistemas de ASR que transcriben hindi devanagari producen subtítulos poco legibles para audiencias que consumen contenido en alfabeto latino, y las tablas de transliteración carácter a carácter generan formas sánscritas arcaicas en lugar de la sintaxis conversacional moderna. Este modelo preserva préstamos léxicos del inglés con su ortografía original y mantiene la morfología coloquial del hinglish.

Es relevante por su tamaño reducido (59,55 MB en Q8_0, 287,82 MB en FP16) y por su velocidad: según la model card, procesa 335,4 segundos de audio transcrito en 2,21 segundos, lo que equivale a 152,1 veces el tiempo real. Está pensado para despliegue en el borde, con soporte de CUDA, Vulkan y CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (MarianMT destilado, 6 capas encoder / 1 capa decoder, d_model=512, 8 cabezas, ffn_dim=2048, activación Swish/SiLU) |
| Parámetros totales | 148.891.847 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (8 bits) y FP16 |
| Idiomas soportados | hi (devanagari de entrada), en (préstamos y salida romanizada) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 con tokenizador SentencePiece embebido (61.127 tokens de vocabulario) |

## Arquitectura y entrenamiento

El modelo es una destilación de MarianMT con un encoder de 6 capas y un decoder de una sola capa, ambos con dimensión oculta de 512, 8 cabezas de atención y dimensión de feed-forward de 2048. La reducción del decoder a una capa es la innovación principal: elimina el cuello de botella de la generación autorregresiva y, según el autor, acelera la decodificación aproximadamente 5 veces respecto al modelo original. El tokenizador SentencePiece para origen y destino va embebido en los metadatos del GGUF, de modo que el binario es autocontenido.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible. El autor sí describe el comportamiento diferencial del modelo: frente a las tablas de transliteración carácter a carácter que producen formas formales como «hae», «our» o «cur», este modelo genera las variantes coloquiales «hai», «aur» y «kar raha hai», y conserva términos técnicos, marcas y referencias de cultura pop en su grafía inglesa correcta («machine learning», «Tom Cruise», «database», «notification bell icon»).

## Capacidades

- Transliteración neuronal de devanagari hindi a hinglish romanizado con conciencia de contexto, preservando la sintaxis conversacional moderna.
- Preservación de préstamos léxicos del inglés con ortografía correcta (términos técnicos, marcas comerciales, nombres propios y referencias culturales).
- Generación de texto seq2seq orientada a traducción/transliteración; no es un modelo de chat generalista.
- Integración con motores ASR (Parakeet CTC, Whisper, NeMo Conformer) para producir subtítulos romanizados en vivo.
- Ejecución nativa en CUDA, Vulkan (NVIDIA, AMD, Intel Arc, Apple Silicon) y CPU mediante el binario Sussurro C++.
- Tokenizador embebido, sin dependencias externas de Python ni ficheros auxiliares.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado en vivo de vídeo: combinado con un motor ASR que emita devanagari, el modelo convierte la transcripción a hinglish romanizado en milisegundos; con 152,1 veces el tiempo real medido por el autor, permite generar subtítulos sincronizados para emisiones de YouTube o directos sin acumular latencia.
- Atención al cliente en chat: para usuarios que prefieren leer hindi en alfabeto latino, el modelo romaniza las respuestas generadas por un LLM en devanagari antes de enviarlas, manteniendo la naturalidad coloquial en lugar de una transliteración formal.
- Búsqueda y NLP con código mezclado: convierte consultas en devanagari a una forma fonética latina estandarizada para indexación y coincidencia en motores de búsqueda que no manejan bien el script devanagari.
- Creación de contenido para redes sociales: genera títulos de YouTube, pies de foto y publicaciones de comunidad a partir de transcripciones de audio en hindi, con los términos en inglés correctamente escritos para mejorar el SEO y la legibilidad.
- Accesibilidad para lectores de pantalla y TTS: transforma texto hindi en hinglish para sintetizadores de voz configurados en inglés que pronuncian razonablemente el hindi romanizado, ampliando la cobertura de lectores de pantalla.
- Preprocesamiento en pipelines de NLP: normaliza corpus mixtos hindi/inglés a una representación latina consistente antes de tareas posteriores como clasificación, extracción de entidades o análisis de sentimiento.
- Despliegue en el borde: con 59,55 MB en Q8_0 y unos 62 MB de huella de memoria, cabe en dispositivos de gama baja, Raspberry Pi o navegadores con backend Vulkan/CPU, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son mediciones de latencia y throughput en hardware de consumo (GPU NVIDIA RTX con motor Vulkan), no benchmarks de calidad de traducción:

| Escenario | Duración de entrada | Tiempo de procesamiento | Velocidad efectiva |
|---|---|---|---|
| Frase única | 12 palabras | ~25–40 ms | Tiempo real |
| Párrafo (24 frases) | 416 palabras | 1,86 s | 223,1 palabras/s |
| Vídeo de 5,5 minutos | 335,4 s de audio | 2,21 s total | 152,1x tiempo real |

No se han publicado resultados de benchmarks de calidad (BLEU, chrF, METEOR, exactitud de transliteración) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~62 MB para Q8_0 y ~290 MB para FP16.
- GPU recomendadas: cualquier GPU con soporte Vulkan (NVIDIA, AMD, Intel Arc) o CUDA; no requiere GPUs de datacenter como A100 o H100, que serían sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en iGPU; también funciona íntegramente en CPU.
- Opciones de despliegue: binario Sussurro C++ (Vulkan/CPU nativo), invocación por subprocess desde Python; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de chat generativo estándar.
- Latencia y throughput: 25–40 ms por frase de 12 palabras y 223,1 palabras/s en párrafos, según las mediciones del autor en GPU RTX con Vulkan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-to-Hinglish-Marian-GGUF | 148,9 M | no disponible | Transliteración hi→hinglish destilada, GGUF | MIT | Hugging Face |
| MarianMT estándar (Helsinki-NLP opus-mt-hi-en) | ~74–77 M por dirección | ~512 tokens | Traducción automática hi→en | MIT/Apache-2.0 según variante | Hugging Face |
| IndicTrans2 (AI4Bharat) | 200 M – 1 B según variante | ~512 tokens | Traducción multilingüe indic↔en | MIT | Hugging Face |
| Whisper (como referencia ASR+transliteración) | 39 M – 1,55 B | 30 s de audio | ASR multilingüe con salida devanagari | MIT | OpenAI / Hugging Face |

La comparación es aproximada: este modelo no traduce a inglés sino que romaniza el hindi preservando el código mezclado, una tarea distinta a la traducción de MarianMT o IndicTrans2. No se dispone de métricas de calidad comparables publicadas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al estar entrenado sobre hindi coloquial y contenido de YouTube, puede reproducir sesgos de registro, género o regionalismos presentes en esos datos.
- Riesgo de alucinación y de romanización inconsistente: al ser un modelo generativo seq2seq, puede producir variantes ortográficas no deterministas para la misma palabra (por ejemplo, distintas formas de transcribir una misma vocal).
- La longitud de contexto no está documentada; es probable que esté limitada a secuencias cortas típicas de MarianMT (~512 tokens), lo que restringe el procesamiento de documentos largos en una sola pasada.
- Solo cubre hindi (devanagari) e inglés como lenguas de entrada/salida; no soporta otras lenguas indic ni variantes regionales del hindi.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documenta la procedencia exacta de los datos de entrenamiento, lo que puede suponer un riesgo de compliance en entornos corporativos.
- Requiere el binario Sussurro o una implementación compatible con GGUF seq2seq; no es directamente cargable en frameworks de chat habituales como vLLM u Ollama sin adaptación.
- El modelo tiene 73 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Singla0009/Hindi-to-Hinglish-Marian-GGUF
- Repositorio de Sussurro (motor de inferencia C++/Vulkan mencionado en la model card): no disponible en la información proporcionada
- Paper de MarianMT (Marian: Fast Neural Machine Translation in C++): no disponible en la información proporcionada
- Paper de SentencePiece: no disponible en la información proporcionada
- Documentación de GGUF: no disponible en la información proporcionada
