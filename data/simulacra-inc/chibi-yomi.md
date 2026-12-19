# simulacra-inc/chibi-yomi

## Resumen

chibi-yomi es un modelo de etiquetado de tokens (token-classification) desarrollado por simulacra-inc que convierte texto japonés en sus lecturas en kana y en acentos tonales (pitch accent). Con 10,3 millones de parámetros, actúa como la capa de front-end fonético del sistema chibi-tts: genera los fonemas y los valores de tono (0 a 3) que el motor de síntesis de voz necesita para hablar.

El modelo resuelve un problema clásico del procesamiento del japonés: la conversión grafema-fonema (g2p) con acento tonal, que requiere desambiguar lecturas de kanji, números y palabras en inglés dentro de texto japonés. Frente a aproximaciones basadas en diccionario y reglas como Haqumei, chibi-yomi obtiene mejoras notables en números (85,4% frente a 57,0%) y palabras en inglés (83,5% frente a 57,3%), con un rendimiento ligeramente inferior en lecturas de kanji y frases.

Su relevancia actual radica en su tamaño reducido (11,2 MB en int8 y 6,8 MB en int4 en formato GGUF) y su orientación a ejecución en navegador mediante chibi-runtime, lo que permite síntesis de voz japonesa completamente local en el cliente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (token-classification) |
| Parametros totales | 10.276.003 (10,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float32 (safetensors), int8 (GGUF), int4 (GGUF) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (solo para chibi-runtime) |

## Arquitectura y entrenamiento

El modelo es un transformer pequeño con cabeza de clasificación CTC (Connectionist Temporal Classification) para etiquetado de tokens, entrenado para producir lecturas en kana con marcas de acento tonal y separadores de frases acentuales. A partir de esas lecturas genera la capa 1 de chibi-tts: una secuencia de fonemas con un valor de tono de 0 a 3 por símbolo.

El preentrenamiento se realizó sobre frases de Wikipedia en japonés (wikimedia/wikipedia, versión 20231101.ja, CC BY-SA 4.0), con lecturas y acentos generados por Haqumei 0.12.4 (Apache 2.0). El ajuste fino empleó datos sintéticos generados por un LLM (frases y sus lecturas, no públicas), mezclados con frases de Wikipedia y acentos de Haqumei. El diccionario `words.tsv` contiene 8.834 palabras en inglés y 64 frases con sus lecturas en kana, corregidas manualmente donde era necesario.

## Capacidades

- Conversión grafema-fonema (g2p) de texto japonés a lecturas en kana.
- Predicción de acento tonal (pitch accent) con valores de 0 a 3 por fonema.
- Segmentación en frases acentuales (marcas de corte entre grupos).
- Lectura de kanji, números y palabras en inglés incrustadas en texto japonés mediante diccionario externo (`words.tsv`).
- Generación de la capa de fonemas y tonos requerida por chibi-tts.
- Ejecución en navegador mediante chibi-runtime (GGUF int8/int4) y en Python mediante el paquete `chibi_yomi`.
- No soporta tool calling, agentes, visión ni razonamiento multi-paso: es un modelo especializado de etiquetado de tokens.

## Casos de uso

- Síntesis de voz japonesa en navegador: el modelo genera fonemas y tonos que chibi-tts convierte en audio, ejecutándose íntegramente en el cliente con los GGUF int4 (6,8 MB) o int8 (11,2 MB) y caché del navegador.
- Lectores de texto japonés con furigana y acento: aplicaciones de aprendizaje de japonés que muestran la lectura en kana y la posición de la caída tonal de cada frase.
- Subtitulado o doblaje automático de contenido japonés: generación de lecturas correctas para TTS en pipelines de vídeo o audiolibros.
- Asistentes de voz locales sin servidor: integración en extensiones de navegador o aplicaciones web que necesitan pronunciar texto japonés sin enviar datos a la nube.
- Normalización de texto para TTS en producción: tratamiento de números (85,4% de acierto) y palabras en inglés (83,5%) que los sistemas basados en reglas fallan con frecuencia.
- Herramientas de accesibilidad: lectura en voz alta de páginas web japonesas con acento tonal natural para usuarios con discapacidad visual.
- Investigación en g2p japonés: modelo pequeño y reproducible (Apache 2.0) como línea base para experimentos de conversión grafema-fonema con acento.

## Benchmarks y rendimiento

Evaluación con el diccionario de palabras en inglés frente a Haqumei 0.12.4 (front-end basado en diccionario y reglas). Los conjuntos JSUT (lecturas y acentos humanos) y JKYB (lecturas aceptadas de kanji) son frases held-out del ajuste fino, lo que favorece a chibi-yomi.

| Conjunto de evaluación | chibi-yomi | Haqumei 0.12.4 |
|---|---:|---:|
| Lecturas de frases, JSUT (1.000 frases) | 83,5% | 85,3% |
| Tipos de acento, frases JSUT | 85,6% | 85,7% |
| Lecturas de kanji, JKYB (13.536 frases) | 97,4% | 99,3% |
| Números (335 frases) | 85,4% | 57,0% |
| Palabras en inglés (316 frases) | 83,5% | 57,3% |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en float32 (41,1 MB de checkpoint); 11,2 MB en int8 y 6,8 MB en int4.
- GPU recomendadas: no requiere GPU; el modelo cabe en CPU y en cualquier GPU consumer.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos móviles.
- Opciones de despliegue: paquete Python `chibi_yomi` (safetensors), chibi-runtime en navegador (GGUF int8/int4 vía npm). Los GGUF solo funcionan con chibi-runtime, no con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio de GitHub incluye mediciones de velocidad en navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibi-yomi | 10,3 M | No disponible | Transformer CTC, g2p + acento | Apache 2.0 | HF + npm + Python |
| Haqumei 0.12.4 | No disponible (basado en reglas) | No aplica | Diccionario y reglas | Apache 2.0 | GitHub |
| Modelos g2p japoneses genéricos | No disponible | No disponible | Variable | Variable | No disponible |

Frente a Haqumei, chibi-yomi gana en números (+28,4 puntos) y palabras en inglés (+26,2 puntos), pero pierde en lecturas de kanji (-1,9 puntos) y frases (-1,8 puntos). La ventaja principal de chibi-yomi es su tamaño mínimo y su ejecución en navegador.

## Limitaciones y advertencias

- Sesgos: entrenado con Wikipedia en japonés y datos sintéticos de un LLM; puede fallar en dominios especializados (técnico, coloquial, dialectos).
- Riesgo de alucinación: al ser un modelo de etiquetado, puede producir lecturas incorrectas de kanji poco frecuentes o nombres propios; el 97,4% en JKYB implica un 2,6% de error en lecturas de kanji.
- Limitaciones de idioma: solo japonés; no procesa otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los datos de entrenamiento incluyen Wikipedia (CC BY-SA 4.0), lo que puede requerir atribución en algunos contextos.
- Caveat de producción: los GGUF solo son compatibles con chibi-runtime, no con llama.cpp ni Ollama; la longitud de contexto no está documentada, lo que limita el procesamiento de textos largos sin segmentación previa.
- Los benchmarks están sesgados a favor de chibi-yomi porque los conjuntos de evaluación son frases held-out del ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/simulacra-inc/chibi-yomi
- Repositorio GitHub: https://github.com/simulacra-inc/chibi-yomi
- chibi-runtime: https://github.com/simulacra-inc/chibi-runtime
- Paquete npm chibi-runtime: https://www.npmjs.com/package/chibi-runtime
- Haqumei: https://github.com/o24s/haqumei
- JSUT: https://github.com/sarulab-speech/jsut-label
- JKYB: https://github.com/Parakeet-Inc/Joyo-Kanji-Yomi-Benchmark-Parakeet-Edition
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
