# strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF

## Resumen

Irodori-TTS-v5-PDD4-w384-48k-GGUF es una cuantización en formato GGUF del modelo de síntesis de voz Irodori-TTS v5 (variante Small PDD 4-step), desarrollado originalmente por dena-ai y empaquetado por el usuario strangelab para su uso con la librería speech.cpp y el runtime irodori-cpu. El modelo realiza conversión de texto a voz (text-to-speech) en japonés, con un decodificador acústico derivado de Semantic-DACVAE-Japanese-32dim-Distilled-Decoder y un pipeline de difusión de 4 pasos (PDD4).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local y ligera (aproximadamente 1.220 millones de parámetros en pesos completos, con variantes cuantizadas Q4_K y Q8_0) optimizada para Apple Silicon (Metal) y CPU, con reducciones de tamaño de descarga de hasta el 27,79 % respecto a la versión original. Está pensada para desarrolladores que necesitan TTS japonés de baja latencia en entornos sin GPU dedicada, con licencia MIT que permite uso comercial.

El modelo se publicó en diciembre de 2026 y acumula 2.637 descargas en Hugging Face, con un tamaño de repositorio de 2,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS por difusión (PDD4, 4 pasos) con decodificador acústico DAC-VAE destilado; empaquetado GGUF para speech.cpp / irodori-cpu |
| Parámetros totales | 1.220.565.460 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K (Metal), Q8_0 int8 (CPU); variantes "compact" con reducción de bytes |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Librería | speech.cpp |
| Pipeline | text-to-speech |
| Modelo base | dena-ai/Irodori-TTS-v5-Small-PDD-4step |
| Repositorio | 2,3 GB |
| Descargas / likes | 2.637 / 0 |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del checkpoint dena-ai/Irodori-TTS-v5-Small-PDD-4step, que a su vez emplea un decodificador Semantic-DACVAE-Japanese-32dim-Distilled-Decoder. La arquitectura combina un modelo de difusión de 4 pasos (PDD4) para la generación de representaciones acústicas con un decodificador VAE destilado de 32 dimensiones semánticas especializado en japonés. El empaquetado GGUF está orientado a los runtimes speech.cpp (versión 0.19.0, con soporte Metal) e irodori-cpu (versión 0.2.0, con cuantización Q8_0 int8).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card documenta únicamente experimentos de verificación del empaquetado (comparación de bytes, tiempos de proceso, uso de memoria y control de prosodia/endings), no detalles del entrenamiento original. La innovación destacable del empaquetado es la variante "compact", que reduce el tamaño de descarga manteniendo salidas WAV idénticas byte a byte en las pruebas realizadas.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Generación de audio con decodificador DAC-VAE de 32 dimensiones semánticas.
- Control de tempo integrado (1,4x y 1,6x) y post-procesado con FFmpeg.
- Soporte de "voice captions" (leyendas de voz) para controlar características de la voz.
- Soporte de cues (señales) en japonés e inglés para controlar la locución; se han observado inserciones de habla inicial no deseadas con cues en japonés (13 de 32 en CPU, 6 de 16 en Metal).
- Ejecución en Apple Silicon vía Metal (speech.cpp) y en CPU vía irodori-cpu con cuantización int8.
- No dispone de capacidades de razonamiento, código, visión, tool calling ni agentes; es un modelo exclusivamente de TTS.

## Casos de uso

- Síntesis de voz para asistentes locales en japonés: el modelo puede generar audio en tiempo real (mediana de 0,33-0,55 s por proceso según configuración) en Apple M4, adecuado para asistentes de escritorio o integraciones en aplicaciones nativas de macOS.
- Audiolibros y narración de contenido en japonés: con control de tempo integrado (1,4x y 1,6x) y una tasa de endings reconocidos del 100 % a 1,4x, es apto para generar narraciones largas con velocidad ajustable.
- Generación de voces para videojuegos o animación con presupuesto de hardware limitado: al ejecutarse en CPU con Q8_0 int8 y un pico de RSS de 1.363 MiB en modo "low", puede integrarse en pipelines de producción sin GPU dedicada.
- Prototipado de interfaces conversacionales en japonés: la latencia de 0,43 s hasta el primer chunk del segundo mensaje (configuración compact default) permite conversaciones multi-turno fluidas.
- Sistemas de accesibilidad y lectura de texto en japonés: la licencia MIT permite integrarlo en aplicaciones comerciales de lectura de pantalla o lectores de documentos.
- Evaluación y benchmarking de runtimes de TTS: el empaquetado incluye métricas reproducibles (bytes, tiempos, RSS, endings) que facilitan comparar speech.cpp frente a irodori-cpu en distintas configuraciones.
- Generación de contenido de audio para marketing o e-learning en japonés: la reducción de descarga del 27,79 % (Q4_K Metal) y del 19,2 % (Q8_0 CPU) respecto a la versión original facilita la distribución en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

Los datos proceden del model-index declarado por el autor (no verificados).

**Verificación del decodificador PDD4 (Apple M4, 5 líneas japonesas cortas, 6 ajustes por app, una ejecución por ajuste):**

| Métrica | speech.cpp 0.19.0 Q4_K Metal | irodori-cpu 0.2.0 Q8_0 int8 |
|---|---|---|
| Bytes origen | 1.215.863.200 | 1.759.757.216 |
| Bytes compactos | 877.980.224 | 1.421.874.240 |
| Bytes ahorrados | 337.882.976 | 337.882.976 |
| Reducción de descarga (%) | 27,79 | 19,2 |
| WAV idénticos byte a byte (de 6) | 6 | 6 |
| Mediana de proceso original (s) | 0,6281 | 0,3767 |
| Mediana de proceso compacto (s) | 0,5481 | 0,3344 |

**Verificación de endings en japonés (12 frases, 2 voice captions, irodori-cpu 0.2.0 int8, Haas-ja v1.5):**

| Configuración | Endings reconocidos (de 24) | Segundos totales de audio |
|---|---|---|
| Normal | 24 | 84,36 |
| Tempo 1,4x integrado | 24 | 60,24 |
| Tempo 1,4x FFmpeg | 24 | 60,31 |
| Tempo 1,6x integrado | 21 | 52,72 |
| Tempo 1,6x FFmpeg | 24 | 52,77 |

**Memoria y latencia por worker (Apple M4, irodori-cpu 0.2.0 int8, 4 workers frescos por condición, 3 mensajes cada uno):**

| Configuración | RSS pico mediano (MiB) | Tiempo hasta primer chunk del 2.º mensaje (s) |
|---|---|---|
| Original default | 2.224 | 0,416 |
| Compact default | 1.897 | 0,43 |
| Original low | 1.360 | 0,542 |
| Compact low | 1.363 | 0,547 |

**Cues (8 guiones japoneses, un oyente modelo):**

| Configuración | Cues japonés (habla inicial extra) | Cues inglés | Sin cues |
|---|---|---|---|
| irodori-cpu Q8_0 INT8 (32 casos) | 13/32 | 0/32 (1 ambiguo) | 0/32 |
| speech.cpp Q4_K Metal (16 casos) | 6/16 | 1/16 | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: el pico de RSS mediano en modo "low" es de 1.360-1.363 MiB en Apple M4 con irodori-cpu int8; en modo "default" sube a 1.897-2.224 MiB. Para speech.cpp Q4_K Metal no se especifica el uso de memoria, pero el tamaño de pesos compactos es de 877,98 MB.
- GPU recomendadas: Apple Silicon (M4 verificado con Metal); no se han documentado pruebas en GPU NVIDIA o AMD.
- Cabe en consumer GPU: sí, por tamaño de pesos (menos de 1 GB en Q4_K compacto), aunque las pruebas publicadas son en Apple M4.
- Opciones de despliegue: speech.cpp 0.19.0 (Metal) e irodori-cpu 0.2.0 (CPU, Q8_0 int8). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,3344-0,6281 s por proceso según runtime y configuración; 0,416-0,547 s hasta el primer chunk del segundo mensaje en conversaciones multi-turno.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los modelos base referenciados (dena-ai/Irodori-TTS-v5-Small-PDD-4step, sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF y dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) son el origen de esta cuantización, no alternativas comparables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Irodori-TTS-v5-PDD4-w384-48k-GGUF (este) | 1.220.565.460 | No disponible | MIT | Hugging Face, GGUF, speech.cpp |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF | No disponible | No disponible | No disponible | Hugging Face (GGUF) |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | No disponible | No disponible | No disponible | Hugging Face (decodificador) |

## Limitaciones y advertencias

- Solo soporta japonés; no se ha documentado soporte multilingüe.
- Riesgo de inserciones de habla inicial no deseadas con cues en japonés: 13 de 32 casos en CPU y 6 de 16 en Metal.
- El tempo integrado a 1,6x reduce los endings reconocidos a 21 de 24, frente a 24 de 24 con FFmpeg a la misma velocidad.
- Los benchmarks del model-index están marcados como no verificados (`verified: false`); deben interpretarse como datos declarados por el autor.
- No se dispone de información sobre sesgos, datos de entrenamiento ni composición del dataset.
- La licencia MIT permite uso comercial, pero el modelo base y el decodificador tienen licencias no especificadas en la información disponible; conviene verificar sus términos antes de producción.
- El empaquetado está orientado a speech.cpp e irodori-cpu; no se documenta compatibilidad con otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- No se han publicado métricas de calidad subjetiva (MOS) ni comparativas con otros sistemas TTS.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Irodori-TTS-v5-PDD4-w384-48k-GGUF
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- GGUF alternativo: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF
- Decodificador: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
