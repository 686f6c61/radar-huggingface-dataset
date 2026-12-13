# strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4

## Resumen

Cohere Transcribe 2.0 para audio.cpp en cuantización Q4_K es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario strangelab (Strange Lab) en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización Q4_K del paquete BF16 original de audio.cpp, generada con el conversor `audiocpp_gguf` v0.9.8 y sin entrenamiento adicional. El objetivo es reducir el peso de descarga del modelo completo de 2B parámetros para hacerlo viable en equipos con recursos limitados, en particular Apple Silicon.

El archivo resultante ocupa 1.245.481.824 bytes (aproximadamente 1,16 GiB), lo que supone una reducción del 47,4 % frente al paquete Q8_0 de 2.366 MB. Incluye la configuración y el tokenizer, de modo que basta un único archivo de modelo junto con el ejecutable de audio.cpp para realizar transcripciones offline. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de 2B parámetros en local con una pérdida de precisión prácticamente nula respecto a Q8_0 en la muestra evaluada (6,85 % de WER frente a 6,95 %), con tiempos de inferencia equivalentes (mediana de 1,15 s por clip frente a 1,163 s). Está pensado para transcripción multilingüe offline en 14 idiomas, con especial énfasis en francés, inglés, alemán y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0; la model card no detalla la arquitectura interna) |
| Parámetros totales | 2B (según referencias al "full 2B model" en la model card) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K (esta ficha); el paquete original de audio.cpp incluye Q8_0 y existe una variante Nano Q8_0 de 544 MB |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con audio.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Cohere Transcribe 2.0; únicamente se indica que se trata de un modelo de 2B parámetros para reconocimiento automático del habla. Esta ficha es una cuantización Q4_K del paquete BF16 de audio.cpp, convertida con el conversor `audiocpp_gguf` v0.9.8. El autor declara explícitamente que no se realizó ningún entrenamiento adicional: se trata únicamente de una compresión de pesos.

La conversión conserva los cinco recursos embebidos originales e incluye la configuración y el tokenizer en el mismo archivo GGUF. El paquete de audio.cpp incorpora trabajo de ShugoAI LLC con copyright 2026. El archivo Q4_K tiene SHA-256 `6e1654fbec8e5e76a8667c20db111fb30009f04d5127486499340d0183c40264`, dato útil para verificar la integridad de la descarga. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) y transcripción de audio a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción offline sin conexión a servicios en la nube, ejecutable con el binario `audiocpp_cli`.
- Selección explícita de idioma mediante el parámetro `--language` (probado con `fr`, `en`, `de`, `es`).
- Salida a fichero de texto mediante `--text-out`.
- Ejecución en backend Metal (Apple Silicon) y CPU (probado en el clip francés reportado).
- Conservación de caracteres acentuados en la muestra evaluada (por ejemplo, "l'océan Pacifique s'étend").
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo puede procesar grabaciones de audio sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad. La ventana de contexto no está documentada, por lo que conviene segmentar audios largos.
- Subtitulado y generación de actas multilingües: con soporte para 14 idiomas, permite transcribir contenido en francés, inglés, alemán o español seleccionando el idioma con `--language`, útil para equipos distribuidos.
- Procesamiento por lotes en Apple Silicon: con una mediana de 1,15 s por clip en un M4 con Metal, es viable procesar colecciones de grabaciones cortas de forma secuencial en un portátil.
- Archivado y búsqueda de audio histórico: la transcripción offline permite indexar grabaciones antiguas (por ejemplo, discursos o audiolibros) sin depender de APIs externas.
- Investigación en ASR y evaluación de cuantizaciones: al incluir métricas comparativas Q4_K frente a Q8_0 y frente a Nano, sirve como referencia para estudiar el impacto de la cuantización en la precisión de transcripción.
- Integración en herramientas de escritorio como Handy o CrispASR: la model card indica que esos proyectos proporcionan sus propios ficheros, por lo que esta cuantización puede servir como alternativa de menor tamaño en dichos flujos.
- Transcripción de contenido audiovisual en francés con acentos: la muestra evaluada incluía clips con al menos tres palabras acentuadas, y el modelo preservó los acentos en los casos reportados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 108 clips (24 de MLS francés y 84 de VoxPopuli en francés, inglés, alemán y español), con 3.008 palabras de referencia, ejecutados en audio.cpp 0.9.8 sobre Apple M4 con Metal:

| Métrica | Q4_K | Q8_0 (2B) |
|---|---|---|
| Tamaño del archivo | 1.245.481.824 bytes | 2.366 MB |
| Reducción de descarga frente a Q8_0 | 47,4 % | — |
| Tasa de error de palabra (WER) | 6,85 % | 6,95 % |
| Ediciones de palabra totales | 206 | 209 |
| Clips con palabras normalizadas idénticas | 102 de 108 | — |
| Clips con menos ediciones que Q8_0 | 3 | — |
| Clips con más ediciones que Q8_0 | 1 | — |
| Mediana de segundos por clip (CLI) | 1,15 s | 1,163 s |

Desglose por muestra:

| Muestra | Clips | Palabras | Ediciones Q8 | Ediciones Q4 | Clips coincidentes |
|---|---:|---:|---:|---:|---:|
| Audiolibros franceses | 24 | 972 | 34 | 34 | 20 |
| Discursos franceses | 24 | 1.186 | 108 | 105 | 22 |
| Discursos alemanes | 20 | 257 | 17 | 17 | 20 |
| Discursos ingleses | 20 | 301 | 27 | 27 | 20 |
| Discursos españoles | 20 | 292 | 23 | 23 | 20 |

Comparativa adicional aportada por el autor sobre 48 clips franceses:

| Modelo | Descarga | Ediciones de palabra en 48 clips | Errores en el clip reportado |
|---|---:|---:|---:|
| Nano Q8_0 | 544 MB | 174 | 7 |
| Full 2B Q8_0 | 2.366 MB | 142 | 0 |
| Full 2B Q4_K | 1.245 MB | 139 | 0 |

El autor advierte que estas muestras seleccionadas no permiten establecer una equivalencia de precisión general.

## Requisitos de hardware

- Tamaño del archivo Q4_K: 1,16 GiB aproximadamente, lo que permite mantener el modelo en memoria en equipos con 2 GB o más de RAM/VRAM disponibles.
- GPU recomendadas: no se especifican modelos concretos; las pruebas se realizaron en Apple Silicon (M4) con backend Metal.
- Compatibilidad con GPU de consumo: por tamaño, es plausible en GPUs consumer con 4 GB o más de VRAM, aunque no se documenta dicha configuración.
- Despliegue: exclusivamente mediante audio.cpp v0.9.8 (`audiocpp_cli`) con `--task asr --family cohere_asr2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Backends probados: Metal (Apple Silicon) y CPU (solo en el clip francés reportado).
- Latencia: mediana de 1,15 s por clip incluyendo la carga del modelo, con seis hilos solicitados en un M4 con Metal. El autor advierte que el estado de caché y el orden de ejecución pueden afectar a los tiempos.
- Otras plataformas y la alineación temporal (timestamps) no han sido probadas según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|---|
| Cohere Transcribe 2.0 Q4_K (esta ficha) | 2B | 1.245 MB | 14 | Apache 2.0 | GGUF | Hugging Face (strangelab) |
| Cohere Transcribe 2.0 Q8_0 | 2B | 2.366 MB | 14 | Apache 2.0 | GGUF | Hugging Face (audio-cpp) |
| Cohere Transcribe 2.0 Nano Q8_0 | no disponible | 544 MB | no disponible | Apache 2.0 | GGUF | Hugging Face (audio-cpp) |
| Cohere Transcribe 2.0 BF16 (base) | 2B | no disponible | 14 | Apache 2.0 | no disponible | Hugging Face (CohereLabs) |

No se dispone de información en la documentación proporcionada sobre otros modelos ASR comparables de otros desarrolladores.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base.
- Riesgo de alucinación no evaluado; el autor no aporta datos sobre este aspecto.
- La evaluación se limita a 108 clips en cuatro idiomas (francés, inglés, alemán y español); el resto de los 14 idiomas declarados no se ha probado.
- Otras plataformas distintas de Apple Silicon con Metal y el backend CPU solo se probaron en un clip concreto.
- La alineación temporal (timestamps) no está probada.
- El autor advierte explícitamente que las muestras seleccionadas no permiten establecer una equivalencia de precisión general frente a Q8_0.
- Los tiempos de inferencia pueden variar según el estado de caché y el orden de ejecución.
- Licencia Apache 2.0, que permite uso comercial, pero el paquete de audio.cpp incorpora trabajo de ShugoAI LLC con copyright 2026, por lo que conviene revisar los términos de audio.cpp antes de redistribuir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.
- Para usar con Handy o CrispASR, la model card indica que deben utilizarse los ficheros proporcionados por esos proyectos, no necesariamente este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-audio.cpp-GGUF-Q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Paquete GGUF de audio.cpp (Q8_0 y Nano): https://huggingface.co/audio-cpp/audio.cpp-gguf/tree/main/Cohere-Transcribe-2-GGUF
- Paquete BF16 de referencia: https://huggingface.co/audio-cpp/audio.cpp-gguf/tree/d10b30545a7488e023baf7e34833c26a431734d7/Cohere-Transcribe-2-GGUF
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Release audio.cpp v0.9.8: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8
- Issue del clip reportado: https://github.com/0xShug0/audio.cpp/issues/1642
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
