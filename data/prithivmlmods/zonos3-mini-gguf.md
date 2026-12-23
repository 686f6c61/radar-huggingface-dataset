# prithivMLmods/ZONOS3-Mini-GGUF

## Resumen

ZONOS3-Mini es un modelo de síntesis de voz (text-to-speech) multilingüe de código abierto desarrollado por Zyphra. Esta ficha corresponde a la reedición cuantizada en GGUF publicada por el usuario prithivMLmods, que empaqueta los pesos originales en formatos compatibles con llama.cpp y runtimes nativos (CUDA, MLX, C++/ggml). El modelo cubre 43 idiomas, incluye clonación de voz a partir de un clip de referencia o de un único embedding de hablante y permite diseñar voces controlando edad, acento y textura vocal.

La arquitectura es un híbrido de 11 capas con 9 capas Gated DeltaNet y 2 capas de atención global, sobre un backbone de mezcla de expertos latente con 64 expertos y enrutamiento top-2. Con unos 800M de parámetros totales y aproximadamente 100M activos por token, genera tokens de audio a 15 Hz con 10 codebooks y los renderiza a 44,1 kHz mediante una cabeza iSTFT causal, lo que permite emitir audio de forma incremental mientras se produce. La relevancia práctica está en su eficiencia: la model card reporta ejecución en tiempo real en teléfonos y portátiles, incluido el navegador vía WebGPU, con una mediana de tiempo hasta el primer audio de 80 ms con 8 peticiones concurrentes en una H100 y un pico de 457 segundos de audio por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de 11 capas: 9 Gated DeltaNet + 2 atención global, con mezcla de expertos latente (64 expertos, top-2) |
| Parametros totales | ~800M |
| Parametros activos | ~100M por token |
| Longitud de contexto | No disponible (la model card indica que una generación puede durar hasta 10 minutos de audio) |
| Tipos de cuantizacion | BF16, F16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, Q8_K_XL; mmproj en BF16, F16 y Q8_0 |
| Idiomas soportados | 43: en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml), además de los pesos originales del modelo base Zyphra/ZONOS3-Mini |

## Arquitectura y entrenamiento

El backbone combina 9 capas Gated DeltaNet con 2 capas de atención global, una configuración que reduce el coste de atención frente a un transformer denso estándar y facilita la inferencia de larga duración. Sobre ese backbone se aplica una mezcla de expertos latente con 64 expertos y enrutamiento top-2, lo que explica la relación entre los ~800M de parámetros totales y los ~100M activos por token. La salida de audio se modela como tokens de 15 Hz con 10 codebooks, que una cabeza iSTFT causal convierte a audio de 44,1 kHz de forma incremental, habilitando streaming real.

El texto se normaliza con NeMo para nueve idiomas y se tokeniza con un SuperBPE de 8.192 entradas. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles en la información proporcionada. La cuantización GGUF de esta ficha fue actualizada el 23 de diciembre de 2026.

## Capacidades

- Síntesis de voz multilingüe en 43 idiomas, con normalización de texto NeMo en nueve de ellos.
- Clonación de voz a partir de un clip de referencia o de un único embedding de hablante.
- Diseño de voz configurable: edad, acento y textura vocal.
- Control de prosodia y señal: volumen, ancho de banda y velocidad de habla.
- Generación de audio de hasta 10 minutos en una sola pasada.
- Streaming de audio con baja latencia gracias a la cabeza iSTFT causal.
- Salida en WAV a 44,1 kHz.
- Servicio mediante API compatible con OpenAI (`/v1/audio/speech`) a través de SGLang-Omni.
- Ejecución en navegador vía WebGPU y en dispositivos móviles y portátiles en tiempo real.
- Runtimes nativos: CUDA, MLX para Apple Silicon y C++/ggml sobre CPU, CUDA, Metal o Vulkan.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede generar hasta 10 minutos de audio por pasada con control de velocidad y volumen, lo que permite narrar capítulos completos sin fragmentar el texto en exceso y manteniendo coherencia de voz mediante un embedding de hablante fijo.
- Atención al cliente con voz sintética: la API compatible con OpenAI (`/v1/audio/speech`) permite sustituir un proveedor comercial por un servicio propio con SGLang-Omni, manteniendo la misma interfaz y con latencia de primera audio de 80 ms en H100 con 8 peticiones concurrentes.
- Localización de contenidos a 43 idiomas: un mismo guion puede sintetizarse en español, francés, alemán, hindi, árabe o japonés conservando la voz del hablante original gracias a la clonación por embedding, lo que simplifica doblaje y subtitulado.
- Asistentes de voz en el navegador: al ejecutarse con WebGPU, el modelo permite integrar síntesis de voz en aplicaciones web sin enviar texto a servidores externos, útil en entornos con requisitos de privacidad.
- Accesibilidad y lectura de pantalla en dispositivos móviles: con cuantizaciones de 351-484 MB (Q3_K_S a Q4_K_M), el modelo cabe en memoria de teléfonos y portátiles y puede leer contenido dinámico en tiempo real.
- Generación de voces para prototipado de videojuegos y personajes: el diseño de voz por edad, acento y textura permite crear perfiles de personaje sin grabar locuciones, y la clonación por clip facilita mantener consistencia entre sesiones.
- Sistemas de anuncios y avisos dinámicos: la combinación de baja latencia y control de velocidad y volumen encaja en pipelines que sintetizan mensajes variables en tiempo real, como avisos de transporte o alertas de monitorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de inferencia: mediana de 80 ms hasta el primer audio con 8 peticiones concurrentes en una H100 y un pico de 457 segundos de audio generados por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~350 MB y ~865 MB según la cuantización del modelo principal (Q3_K_S 351 MB, Q4_K_M 484 MB, Q8_0 855 MB, BF16/F16 1,61 GB), más el fichero mmproj de proyección multimodal (453-666 MB) si se requiere.
- GPU recomendadas: H100 para servicio de alta concurrencia (métricas de la model card); cualquier GPU con CUDA para los runtimes nativos; Apple Silicon mediante MLX.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 4 GB o más usando cuantizaciones Q4 o Q5; en Q3_K_S el peso principal ocupa 351 MB.
- Opciones de despliegue: llama.cpp / ggml (CPU, CUDA, Metal, Vulkan), runtimes nativos de Zyphra (CUDA, MLX, C++/ggml), SGLang-Omni con endpoint `/v1/audio/speech` compatible con OpenAI, y WebGPU en navegador.
- Latencia y throughput: 80 ms de mediana hasta el primer audio con 8 peticiones concurrentes en H100; pico de 457 segundos de audio por segundo. No se han publicado cifras para otras GPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (TTS multilingüe con clonación de voz), por lo que la comparativa cuantitativa figura como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZONOS3-Mini (esta ficha, GGUF) | ~800M totales / ~100M activos | No disponible | Apache 2.0 | Hugging Face, GGUF + pesos originales |
| Alternativas de TTS multilingüe | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al tratarse de un sistema de clonación de voz, existe riesgo de uso indebido para suplantación, por lo que conviene aplicar controles de consentimiento en producción.
- No se han publicado evaluaciones de calidad perceptual (MOS u otras) ni benchmarks de inteligibilidad, de modo que la calidad real por idioma y por cuantización debe validarse empíricamente.
- Las cuantizaciones de 3 bits (Q3_K_S, Q3_K_M, Q3_K_L) se describen en la propia ficha como de calidad baja o reducida; para producción se recomienda Q4_K_M o superior.
- La normalización de texto con NeMo solo cubre nueve idiomas, aunque la síntesis admite 43; en los idiomas sin normalización la pronunciación de números, siglas y símbolos puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero la clonación de voces de terceros puede estar sujeta a derechos de imagen y voz según la jurisdicción.
- El tamaño del repositorio (12,7 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario evita consumo innecesario de disco.
- La información de parámetros proviene de la model card y no de un recuento verificado de los pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/ZONOS3-Mini-GGUF
- Modelo base: Zyphra/ZONOS3-Mini (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
