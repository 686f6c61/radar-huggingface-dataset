# viswamaicoe/vachik-tts-sample

## Resumen

`vachik-tts-sample` es un repositorio de artefactos de audio del proyecto Vachik TTS, una serie de modelos de síntesis de voz (text-to-speech) orientados a lenguas índicas y al inglés, desarrollada por el usuario `viswamaicoe`. No contiene pesos de ningún modelo: es un repositorio auxiliar que almacena las muestras de audio (`*.mp3`) y las transcripciones (`lines.json` / `lines.txt`) de cada modelo de la serie, además de un directorio `benchmarks/` con el conjunto de frases no vistas utilizado en las evaluaciones citadas en las model cards.

La serie Vachik se organiza en tres familias con arquitecturas y escalas muy distintas: **Bhava** (arquitectura Kokoro-82M con un vector de estilo aprendido que transporta la expresión de cada voz, a 24 kHz), **Spanda** (decodificador en streaming que alimenta un vocoder source-filter de pulsos de tono, con variantes de 1M y 5M de parámetros, a 16 kHz) y **Anu** (voz completa —modelo acústico y vocoder— en decenas de kilobytes, con variantes de 17K a 105K parámetros, a 16 kHz). El repositorio cubre ocho idiomas: télugu, canarés, malayo, tamil, hindi, maratí, bengalí e inglés.

Su relevancia radica en que documenta públicamente muestras y resultados de evaluación de una familia de TTS de código abierto orientada a idiomas índicos, un nicho con pocos modelos abiertos de calidad y con modelos de tamaños extremadamente reducidos (desde decenas de KB) que resultan interesantes para despliegue en dispositivos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Serie con tres familias: Bhava (Kokoro-82M con vector de estilo aprendido), Spanda (decodificador streaming + vocoder source-filter de pulsos de tono), Anu (modelo acústico + vocoder integrados) |
| Parámetros totales | Bhava: 82M; Spanda: 1M y 5M; Anu: 17K, 26K, 53K y 105K (según variante) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Télugu (te), canarés (kn), malayo (ml), tamil (ta), hindi (hi), maratí (mr), bengalí (bn), inglés (en) |
| Licencia | `other` / `per-model` (ver `LICENSE.md` del repositorio) |
| Formato de pesos | No disponible en este repositorio (solo contiene muestras `*.mp3` y ficheros de texto; los pesos residen en los repositorios de cada modelo) |

Frecuencias de muestreo por familia: 24 kHz en Bhava, 16 kHz en Spanda y Anu.

## Arquitectura y entrenamiento

Cada familia emplea un enfoque técnico distinto según la model card del repositorio. **Bhava** se basa en la arquitectura Kokoro-82M y añade un vector de estilo aprendido que codifica la expresión de cada voz, lo que permite separar la identidad del hablante del estilo expresivo. **Spanda** usa un decodificador en streaming que alimenta un vocoder source-filter basado en pulsos de tono (pitch-pulse), una aproximación de bajo coste computacional orientada a síntesis incremental. **Anu** integra modelo acústico y vocoder en un único artefacto de decenas de kilobytes, con variantes que van de 17K a 105K parámetros y algunas en formato binario.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF/DPO ni sobre innovaciones adicionales más allá de las descritas. El repositorio incluye un directorio `benchmarks/` con el conjunto de frases no vistas y los resultados por sistema citados en las model cards, pero los valores concretos no están incluidos en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en ocho idiomas: télugu, canarés, malayo, tamil, hindi, maratí, bengalí e inglés.
- Voces diferenciadas por idioma y género (femenino y masculino) en las muestras de Bhava.
- Estilo de voz específico para atención telefónica (`call-centre`) en la familia Spanda, con variantes en hindi y télugu.
- Control de expresión mediante vector de estilo aprendido en la familia Bhava.
- Síntesis en streaming mediante decodificador incremental en la familia Spanda.
- Modelos de huella ultrarreducida (desde 17K parámetros) en la familia Anu, aptos para entornos con memoria muy limitada.
- No se documentan capacidades de clonación de voz, emoción explícita, control de prosodia por marcas, ni soporte de tool calling o razonamiento (no aplica a un modelo TTS).

## Casos de uso

- Atención al cliente telefónica en hindi y télugu: las variantes Spanda `call-centre` están entrenadas específicamente para ese registro y su decodificador en streaming permite generar audio de forma incremental, reduciendo la latencia percibida en una locución.
- Sistemas de megafonía y avisos en lenguas índicas: la familia Bhava cubre télugu, canarés, malayo, tamil e hindi con voces masculinas y femeninas, adecuada para mensajes pregrabados o generados dinámicamente en transporte, sanidad o administración.
- Asistentes de voz embebidos en dispositivos con poca memoria: las variantes Anu de 17K a 105K parámetros ocupan decenas de kilobytes, lo que permite integrar una voz completa (acústica más vocoder) en microcontroladores o sistemas con RAM muy limitada.
- Audiolibros y contenido educativo multilingüe: Bhava a 24 kHz ofrece mayor calidad de muestreo y control de expresión mediante vector de estilo, útil para narración de textos largos en varios idiomas índicos.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en lenguas índicas con voces diferenciadas por género e idioma, usando los modelos de menor tamaño cuando el dispositivo no tiene GPU.
- Generación de avisos y notificaciones en aplicaciones móviles: los modelos Spanda de 1M y 5M parámetros a 16 kHz permiten síntesis en el propio dispositivo sin depender de servicios en la nube.
- Evaluación comparativa de sistemas TTS: el directorio `benchmarks/` del repositorio proporciona frases no vistas y resultados por sistema, útil para reproducir comparativas entre las tres familias y frente a otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia un directorio `benchmarks/` con el conjunto de frases no vistas y los resultados por sistema citados en las model cards, pero los valores numéricos no se incluyen en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por escala de parámetros, Bhava (82M) requiere del orden de cientos de MB en precisión completa y menos de 100 MB en cuantización de 8 bits; Spanda (1M–5M) y Anu (17K–105K) caben en unos pocos MB o decenas de KB.
- GPU recomendadas: no se especifican. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada para Bhava; Spanda y Anu están diseñados para ejecutarse en CPU.
- Cabe en GPU consumer: sí, todas las variantes; Anu y Spanda caben incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; son modelos TTS, no LLM).
- Latencia y throughput: no disponibles. La familia Spanda emplea decodificación en streaming, lo que sugiere baja latencia por fragmento, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vachik Bhava | 82M | No disponible | 8 (índicos + inglés) | `other` / `per-model` | Hugging Face |
| Vachik Spanda | 1M–5M | No disponible | Hindi, télugu, inglés | `other` / `per-model` | Hugging Face |
| Vachik Anu | 17K–105K | No disponible | Hindi, télugu | `other` / `per-model` | Hugging Face |
| Kokoro-82M | 82M | No disponible | Inglés y otros | Apache 2.0 (según el proyecto original) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparación con Kokoro-82M se basa únicamente en que Bhava declara emplear su arquitectura; no se han facilitado métricas que permitan contrastar calidad o velocidad.

## Limitaciones y advertencias

- Este repositorio no contiene pesos de modelo, solo muestras de audio y transcripciones; para inferencia hay que acudir a los repositorios de cada modelo de la serie.
- La licencia es `other` con nombre `per-model` y enlace a `LICENSE.md`: las condiciones de uso comercial deben consultarse modelo por modelo, ya que pueden variar entre familias y variantes.
- No se documentan sesgos conocidos, tasas de alucinación ni métricas de calidad objetivas en la información disponible.
- La cobertura de idiomas varía por familia: Bhava cubre los ocho idiomas, mientras que Spanda y Anu se limitan a hindi, télugu e inglés (Spanda) o hindi y télugu (Anu).
- No se especifican limitaciones de longitud de texto de entrada ni de contexto; en TTS esto suele traducirse en fragmentación manual de textos largos.
- Las variantes Anu de 17K–105K parámetros, aunque muy ligeras, implican una calidad de voz presumiblemente inferior a la de Bhava; no se aportan métricas para cuantificar la diferencia.
- No hay información sobre latencia, throughput ni requisitos de hardware verificados, por lo que cualquier estimación de despliegue en producción debe validarse empíricamente.

## Enlaces

- Repositorio principal: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Bhava: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Bhava full: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M-full
- Spanda hindi call-centre 5M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Spanda hindi call-centre 1M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-1M
- Spanda télugu call-centre 5M: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M
- Spanda télugu call-centre 1M: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-1M
- Spanda hindi 5M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-5M
- Spanda hindi 1M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-1M
- Spanda english 5M: https://huggingface.co/viswamaicoe/vachik-spanda-english-5M
- Spanda english 1M: https://huggingface.co/viswamaicoe/vachik-spanda-english-1M
- Anu hindi 17K: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K
- Anu télugu 17K: https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K
- Anu hindi 26K binary: https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary
- Anu hindi 53K: https://huggingface.co/viswamaicoe/vachik-anu-hindi-53K
- Anu télugu 53K: https://huggingface.co/viswamaicoe/vachik-anu-telugu-53K
- Anu hindi 105K binary: https://huggingface.co/viswamaicoe/vachik-anu-hindi-105K-binary
