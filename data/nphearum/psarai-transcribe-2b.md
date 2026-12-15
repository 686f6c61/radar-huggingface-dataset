# nphearum/PsarAI-Transcribe-2B

## Resumen

PsarAI-Transcribe-2B es un modelo de reconocimiento automático del habla (ASR) de 2.147 millones de parámetros desarrollado por el usuario nphearum como un fine-tune independiente de CohereLabs/cohere-transcribe-2.0. Su principal aportación es incorporar el jemer (khmer) a un modelo base que ya cubría 14 idiomas pero que carecía por completo de soporte para esta lengua, incluyendo el reconocimiento de habla con cambio de código (code-switching) entre jemer e inglés o francés dentro de una misma frase.

La relevancia del modelo radica en dos innovaciones técnicas concretas: la ampliación del vocabulario BPE con los 78 caracteres jemer (reduciendo de 3 tokens por carácter UTF-8 a 1 token por carácter) y la activación del token de idioma `<|km|>`, que existía en el modelo base pero no estaba entrenado. El fine-tune afecta al decodificador y a las 12 capas superiores de las 48 del codificador (643 millones de parámetros entrenados), manteniendo el resto congelado.

El modelo se distribuye bajo licencia Apache 2.0, con versiones cuantizadas en 4 bits (bitsandbytes NF4) y en formato GGUF (bf16, q8_0, q6_k, q4_k) para su uso con audio.cpp. Su tamaño de repositorio es de 8,7 GB y está pensado para despliegues de transcripción multilingüe con especial énfasis en el sudeste asiático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (cohere_asr_v2): 48 capas de encoder, decodificador tipo transformer |
| Parametros totales | 2.147.348.855 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 35 s por segmento; audio más largo se divide y recompone automáticamente |
| Tipos de cuantizacion | bf16 (original), NF4 4-bit (bitsandbytes), GGUF q8_0, q6_k, q4_k |
| Idiomas soportados | km, en, fr, de, es, it, pt, nl, pl, el, vi, ar, ko, ja, zh (15 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF para audio.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura cohere_asr_v2 del modelo base CohereLabs/cohere-transcribe-2.0, un sistema encoder-decoder para reconocimiento automático del habla. El fine-tune entrena el decodificador completo y las 12 capas superiores de las 48 del codificador, lo que supone 643 millones de parámetros entrenados; las 36 capas inferiores del codificador permanecen congeladas respecto al modelo base.

Los cambios técnicos principales son tres. Primero, se añadieron los 78 caracteres jemer al vocabulario BPE del tokenizador, de modo que el jemer pasa a tokenizarse a razón de 1 token por carácter en lugar de 3 tokens por carácter (codificación UTF-8 por bytes); cada embedding nuevo se inicializó con la media de los embeddings de los tokens de bytes de su carácter. Segundo, se entrenó el token de idioma `<|km|>`, presente pero sin uso en el modelo base, y se añadió `km` a la plantilla de chat. Tercero, el resto de idiomas conserva exactamente la misma tokenización que en el modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que antes del fine-tune el modelo base transcribía el habla jemer como sonidos romanizados o palabras inglesas de aspecto similar.

## Capacidades

- Reconocimiento automático del habla en 15 idiomas: jemer, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, árabe, coreano, japonés y chino.
- Transcripción de habla con cambio de código (code-switching) entre jemer e inglés o entre jemer y francés dentro de una misma frase.
- Detección automática del idioma cuando se pasa `language=None`; el modelo selecciona jemer para habla jemer.
- Procesamiento de audio de más de 35 segundos mediante división automática y recomposición de segmentos.
- Selección explícita de idioma mediante el parámetro `language` (`km`, `en`, `fr`, `de`, `zh`, etc.).
- Integración con la librería transformers mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Ejecución en CPU, CUDA y Vulkan a través de las versiones GGUF con audio.cpp, sin dependencia de Python.
- No se menciona soporte de tool calling, agentes, visión ni audio generativo; el modelo es exclusivamente de transcripción de voz a texto.

## Casos de uso

- Transcripción de noticias y boletines en jemer: el modelo está evaluado específicamente sobre habla de noticias jemer (conjunto grkpp, 348 clips de hasta 30 s) con un CER del 16,36%, lo que lo hace adecuado para digitalizar archivos audiovisuales de medios camboyanos.
- Atención al cliente en Camboya con clientes bilingües: el modelo reconoce frases que mezclan jemer con inglés o francés (CER del 0,45% en el conjunto mixto de 300 clips), un escenario habitual en comercio, banca y turismo en el país.
- Subtitulado y transcripción de vídeo para plataformas locales: con soporte de 15 idiomas y segmentación automática de audio largo, puede alimentar pipelines de generación de subtítulos para contenido en jemer y en los idiomas del modelo base.
- Digitalización de entrevistas y testimonios orales: la capacidad de code-switching permite transcribir entrevistas donde el hablante alterna jemer con préstamos en inglés o francés sin necesidad de cambiar de modelo o de idioma manualmente.
- Despliegue en dispositivos sin GPU: las versiones GGUF (q4_k de 1,3 GB a bf16 de 4,3 GB) con audio.cpp permiten ejecutar la transcripción en CPU o con aceleración Vulkan, útil para aplicaciones de campo o entornos con hardware limitado.
- Procesamiento por lotes en servidores con GPU: la versión NF4 de 1,5 GB para transformers con bitsandbytes permite servir transcripciones en NVIDIA GPU con una precisión casi idéntica a la del modelo completo.
- Investigación lingüística sobre el jemer: la tokenización a 1 token por carácter y el conjunto de evaluación FLEURS Khmer (CER del 11,93%) lo convierten en una herramienta para estudios de fonética y corpus orales en jemer.

## Benchmarks y rendimiento

Resultados de CER de contenido (solo letras y marcas; se ignoran espacios, puntuación y mayúsculas), decodificación greedy, datos reservados:

| Conjunto de prueba | Este modelo (2B) | Modelo base | MMS-1B + adaptador jemer (965M) | PsarAI-ASR-mHuBERT-V2 (95M) |
|---|---:|---:|---:|---:|
| Mixto jemer+inglés / jemer+francés (300 clips) | **0,45%** | – | 1,97% | 1,63% |
| khmer10, jemer leído (10 clips) | **0,65%** | – | 3,88% | 2,37% |
| FLEURS Khmer test (100 clips) | 11,93% | ~100% (sin jemer) | 11,41% | **10,95%** |
| Habla de noticias jemer, grkpp (348 clips, hasta 30 s) | 16,36% | – | 16,64% | **13,24%** |
| FLEURS English test (100 clips) | 3,32% | **1,27%** | 4,85% | 7,89% |
| FLEURS French test (100 clips) | 1,91% | **0,92%** | 4,78% | 9,05% |

El modelo supera claramente a las alternativas en habla mixta y en jemer leído, pero en los conjuntos FLEURS de jemer y en noticias jemer el modelo más pequeño PsarAI-ASR-mHuBERT-V2 obtiene un CER ligeramente mejor. En inglés y francés el modelo base es más preciso que este fine-tune, como advierte la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,3 GB de pesos más overhead de activaciones; se recomienda al menos 6-8 GB de VRAM.
- Versión NF4 4-bit: 1,5 GB de pesos, apta para GPU NVIDIA con 4 GB o más de VRAM.
- Versiones GGUF: de 1,3 GB (q4_k) a 4,3 GB (bf16), ejecutables en CPU, CUDA y Vulkan mediante audio.cpp.
- GPU recomendadas: cualquier NVIDIA con soporte de bfloat16 o cuantización bitsandbytes (RTX 3060 en adelante, A100, H100); en CPU funciona con las versiones GGUF.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM usando cuantización NF4 o GGUF q4_k/q6_k.
- Opciones de despliegue: transformers (rama main, Python 3.11+), bitsandbytes para NF4, audio.cpp para GGUF; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | CER mixto km+en/fr | CER FLEURS Khmer | Licencia |
|---|---:|---|---:|---:|---|
| PsarAI-Transcribe-2B | 2.147M | 15 (incluye km) | **0,45%** | 11,93% | Apache 2.0 |
| CohereLabs/cohere-transcribe-2.0 | 2.147M | 14 (sin km) | – | ~100% | No disponible en la información |
| MMS-1B + adaptador jemer | 965M | Múltiples + km | 1,97% | 11,41% | No disponible en la información |
| PsarAI-ASR-mHuBERT-V2 | 95M | km (principalmente) | 1,63% | **10,95%** | No disponible en la información |

El modelo base CohereLabs/cohere-transcribe-2.0 no soporta jemer (CER ~100%, es decir, falla por completo), por lo que este fine-tune es la única opción de la familia con cobertura de esa lengua. Frente a MMS-1B con adaptador jemer, PsarAI-Transcribe-2B reduce el CER en habla mixta de 1,97% a 0,45% y en jemer leído de 3,88% a 0,65%, a costa de un mayor tamaño (2,1B frente a 965M). Frente a PsarAI-ASR-mHuBERT-V2 (95M), el modelo de 2B es mejor en habla mixta y jemer leído, pero el modelo pequeño obtiene mejor CER en FLEURS Khmer y noticias jemer.

## Limitaciones y advertencias

- Es un fine-tune independiente, no un modelo oficial de Cohere, y no está afiliado ni respaldado por Cohere.
- Los 14 idiomas del modelo base funcionan con un error algo mayor que en el modelo base: en FLEURS English el CER sube de 1,27% a 3,32% y en FLEURS French de 0,92% a 1,91%. Si no se necesita jemer, el modelo base es más preciso.
- En FLEURS Khmer (11,93%) y en noticias jemer (16,36%) el CER es notablemente más alto que en habla mixta o jemer leído, lo que indica mayor dificultad en habla espontánea y de dominio abierto.
- Requiere transformers de la rama main (Python 3.11+) y añadir manualmente `km` al conjunto de idiomas del procesador (`processing_cohere_asr_v2.LANGUAGES.add("km")`), ya que transformers solo lista los 14 idiomas base.
- Si la carga falla con el error de kernels no disponibles, hay que instalar `kernels>=0.19.1,<0.20` o pasar `use_kernels=False`.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni restricciones adicionales de licencia más allá de Apache 2.0.
- El modelo está orientado exclusivamente a transcripción de voz a texto; no soporta generación de texto, razonamiento ni otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nphearum/PsarAI-Transcribe-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión 4-bit: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-4bit
- Versión GGUF: https://huggingface.co/nphearum/PsarAI-Transcribe-2B-GGUF
- PsarAI-ASR-mHuBERT-V2: https://huggingface.co/nphearum/PsarAI-ASR-mHuBERT-V2
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Repositorio de transformers: https://github.com/huggingface/transformers
