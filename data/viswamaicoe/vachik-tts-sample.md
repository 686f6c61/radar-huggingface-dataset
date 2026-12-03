# viswamaicoe/vachik-tts-sample

## Resumen

Vachik TTS samples es un repositorio auxiliar que recopila muestras de audio de la serie de modelos de síntesis de voz Vachik, desarrollada por el usuario viswamaicoe. No es un modelo en sí, sino un contenedor de ficheros MP3 de demostración y del conjunto de benchmarks de frases no vistas que se citan en las model cards de cada modelo de la familia. Su función es mantener los repositorios de los modelos limpios, con solo los pesos y ficheros necesarios.

La serie Vachik se organiza en tres familias con arquitecturas y tamaños muy distintos: Bhava (basada en la arquitectura Kokoro-82M, con vectores de estilo aprendidos para la expresión de cada voz, a 24 kHz), Spanda (decodificador en streaming con vocoder source-filter de pulsos de tono, entre 1M y 5M de parámetros, a 16 kHz) y Anu (modelo acústico y vocoder unificados en decenas de kilobytes, a 16 kHz). Los idiomas cubiertos son telugu, kannada, malayalam, tamil, hindi, maratí, bengalí e inglés.

Este repositorio es relevante para quien evalúe la calidad de la serie Vachik antes de descargar los modelos: permite escuchar muestras reales por voz e idioma y consultar los resultados del benchmark de frases no vistas, sin necesidad de ejecutar la inferencia. Al no contener pesos, no sirve para síntesis directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de muestras de audio); los modelos referenciados usan Kokoro-82M, decodificador streaming con vocoder source-filter y modelo acústico+vocoder unificado |
| Parametros totales | No aplica (muestras); los modelos de la serie van de 17K a 82M |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Telugu (te), kannada (kn), malayalam (ml), tamil (ta), hindi (hi), maratí (mr), bengalí (bn), inglés (en) |
| Licencia | Otra, por modelo (per-model), definida en LICENSE.md |
| Formato de pesos | No aplica (ficheros MP3 y JSON/TXT de texto); los modelos de la serie usan pesos propios de cada familia |

## Arquitectura y entrenamiento

Este repositorio no entrena ni ejecuta ningún modelo: agrupa, en carpetas nombradas según cada modelo, los ficheros de audio de muestra (`*.mp3`) y el texto pronunciado (`lines.json` o `lines.txt`), además de un directorio `benchmarks/` con el benchmark completo de frases no vistas, los resultados de todos los sistemas y las frases de test citadas en las model cards.

Las arquitecturas subyacentes sí están descritas en la model card. Bhava emplea la arquitectura Kokoro-82M con un vector de estilo aprendido que transporta la expresión de cada voz, a 24 kHz. Spanda usa un decodificador en streaming que alimenta un vocoder source-filter de pulsos de tono, con variantes de 1M y 5M de parámetros, a 16 kHz, incluidas versiones orientadas a call centre en hindi y telugu. Anu integra voz, modelo acústico y vocoder en un único artefacto de decenas de kilobytes, con variantes de 17K y 26K binaria, a 16 kHz. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en ocho idiomas: telugu, kannada, malayalam, tamil, hindi, maratí, bengalí e inglés.
- Muestras de voz masculinas y femeninas por idioma, con identificadores de voz como `syspin_te_f`, `syspin_te_m`, `te_ccF`, `itts_ml_f`, `hi_alpha_f` o `hi_psi_m`.
- Estilos de voz específicos para atención al cliente (call centre) en las variantes Spanda de hindi y telugu.
- Reproducción directa de muestras desde el propio repositorio mediante ficheros MP3.
- Consulta del benchmark de frases no vistas con resultados de todos los sistemas de la serie.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Evaluación previa a la adopción: escuchar las muestras de cada voz e idioma para decidir qué modelo de la serie Vachik descargar, sin ejecutar inferencia.
- Selección de voz para un producto de atención al cliente: comparar las muestras de estilo call centre (`te_ccF`, variantes Spanda de hindi y telugu) frente a las voces genéricas antes de integrar el modelo en un IVR.
- Validación de cobertura lingüística: comprobar la calidad de pronunciación en tamil, malayalam, kannada, maratí y bengalí antes de comprometerse con un despliegue multilingüe.
- Auditoría de benchmarks: revisar en `benchmarks/` las frases de test y los resultados de todos los sistemas para verificar las cifras citadas en las model cards.
- Documentación interna: incorporar las muestras y los textos de `lines.json` como referencia de calidad acordada entre equipos de producto y de voz.
- Prototipado rápido de demos: usar los MP3 como audio de relleno en maquetas de interfaz mientras se integra el modelo real.
- Comparación de arquitecturas: contrastar la salida a 24 kHz de Bhava con la de 16 kHz de Spanda y Anu para decidir el compromiso entre calidad y tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un directorio `benchmarks/` con el benchmark completo de frases no vistas y los resultados de todos los sistemas, pero las cifras concretas no se detallan en la información proporcionada.

## Requisitos de hardware

- Este repositorio no requiere GPU: solo necesita un reproductor de audio para los MP3 y un visor de texto para los ficheros JSON/TXT.
- Para ejecutar los modelos de la serie, los requisitos dependen de cada familia: Bhava, con 82M de parámetros, es el más exigente; Spanda (1M-5M) y Anu (17K-26K) son órdenes de magnitud más ligeros.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible para los modelos de la serie.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vachik Bhava (Kokoro-82M) | 82M | No disponible | Indic + inglés | Por modelo | Hugging Face |
| Vachik Spanda | 1M-5M | No disponible | Hindi, telugu, inglés | Por modelo | Hugging Face |
| Vachik Anu | 17K-26K | No disponible | Hindi, telugu | Por modelo | Hugging Face |
| Kokoro-82M (referencia arquitectónica) | 82M | No disponible | Múltiples | No disponible en la información | No disponible en la información |

No se dispone de datos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente muestras de audio y ficheros de benchmark; no incluye pesos ni código de inferencia, por lo que no puede usarse para sintetizar voz.
- La licencia es "other" con condiciones por modelo (`per-model`) definidas en LICENSE.md; es imprescindible revisar ese fichero antes de cualquier uso comercial de los modelos de la serie.
- Las muestras son un subconjunto seleccionado y no representan necesariamente el comportamiento del modelo ante entradas arbitrarias, ruidosas o fuera de dominio.
- No se documentan sesgos conocidos, tasas de alucinación (en TTS, errores de pronunciación o prosodia) ni limitaciones de contexto en la información disponible.
- La cobertura lingüística real por modelo varía: Anu solo ofrece hindi y telugu, y Spanda se limita a hindi, telugu e inglés; no debe asumirse que todos los modelos cubren los ocho idiomas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación externa.
- Las fechas de creación y actualización indicadas (noviembre y diciembre de 2026) deben tratarse con cautela.

## Enlaces

- Repositorio de muestras: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Modelo Bhava 82M: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Modelo Bhava 82M full: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M-full
- Spanda hindi call centre 5M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Spanda hindi call centre 1M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-1M
- Spanda telugu call centre 5M: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M
- Spanda telugu call centre 1M: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-1M
- Spanda hindi 5M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-5M
- Spanda hindi 1M: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-1M
- Spanda english 5M: https://huggingface.co/viswamaicoe/vachik-spanda-english-5M
- Spanda english 1M: https://huggingface.co/viswamaicoe/vachik-spanda-english-1M
- Anu hindi 17K: https://huggingface.co/viswamaicoe/vachik-anu-hindi-17K
- Anu telugu 17K: https://huggingface.co/viswamaicoe/vachik-anu-telugu-17K
- Anu hindi 26K binary: https://huggingface.co/viswamaicoe/vachik-anu-hindi-26K-binary
