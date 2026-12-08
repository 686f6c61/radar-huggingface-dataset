# SanookAi/drama-3-thai

## Resumen

Drama-3 Thai es una familia de modelos de síntesis de voz (text-to-speech) derivados de `fishaudio/drama-3`, un modelo MoE disperso de 35.9B parámetros, adaptados y cuantizados por SanookAi para narración dramática en tailandés. El autor comprime el modelo original (23 GB) hasta 5.9-6.1 GB mediante una cuantización propia denominada Q2_LF (W2A16, 2.50 bpw, sin tabla de búsqueda) y poda de expertos, con el objetivo de ejecutarlo en GPUs de consumo de 8 GB como la RTX 3070 Ti.

El modelo resuelve la generación de voz con clonación, control emocional y narración multi-hablante de 1 a 16 personajes en tailandés, con soporte secundario de inglés. Se distribuye en tres ediciones (Pro, Turbo y Max) con distintos equilibrios entre calidad, velocidad y requisitos de VRAM. La relevancia actual reside en que demuestra que un modelo TTS de escala 35.9B puede desplegarse localmente en hardware asequible manteniendo una precisión de pronunciación en tailandés competitiva con servicios en la nube.

La arquitectura subyacente es un transformer MoE disperso con 10.240 expertos, de los que se conservan 2.934 tras la poda, y un decodificador de audio DAC con streaming causal de 4 frames. La ventana de contexto y el número de tokens de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (base fishaudio/drama-3) con decodificador de audio DAC causal |
| Parametros totales | 35.9B (modelo base) |
| Parametros activos | top_k=6 (edicion Pro), top_k=8 (edicion Turbo); numero exacto de parametros activos no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_LF (W2A16, 2.50 bpw, sin LUT) en Pro; IQ2_XS (2.31 bpw) en Turbo; Audio Tower en Q6_K; edicion Max en formato de mayor precision (detalle no disponible) |
| Idiomas soportados | Tailandes (principal), ingles |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `fishaudio/drama-3`, un transformer con mezcla de expertos dispersa de 35.9B parametros. SanookAi aplica una poda de expertos que reduce de 10.240 a 2.934 expertos, seguida de un proceso de "Sequential 3-Matrix Refit" que alcanza una similitud coseno de 0.99811 frente al modelo completo de 256 expertos. La cuantizacion Q2_LF propia (tipo GGML 45) elimina la tabla de busqueda y reduce el error de cuantizacion (hMSE) un 23,2% y el error de SwiGLU un 31,3% respecto a IQ2_XS.

El decodificador de audio emplea un DAC con streaming causal de 4 frames en GPU, y el motor audio.cpp incorpora micro-batching real en C++ (B=2 a B=8) y auto-adaptacion a la GPU disponible. La calibracion se realizo con datasets de voz tailandesa de licencia abierta (Common Voice 22.0, FLEURS, yodas2_sidon_th_tts, thai-dialect-isan-dataset), sin datos privados ni de ElevenLabs segun el autor. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz en tailandes con front-end de pronunciacion completo (tonos, silabas, numeros, fechas, unidades monetarias).
- Clonacion de voz a partir de audio de referencia.
- Control emocional y narracion dramatica.
- Narracion multi-hablante de 1 a 16 personajes con diferenciacion de voces (narrador, personajes femeninos y masculinos).
- Soporte de dialecto isan y vocabulario especializado (real, pali-sanscrito, literatura).
- Generacion de voz en ingles como idioma secundario.
- Modo de verificacion y correccion de pronunciacion (hibrido) en la edicion Turbo.
- Streaming de audio causal por frames en GPU.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible (modelo TTS, no orientado a agentes).

## Casos de uso

- Narracion de audiolibros y cuentos: el modelo mantiene voces diferenciadas para narrador y personajes durante sesiones largas, lo que permite producir capitulos completos con una sola pasada y coherencia de timbre.
- Produccion de contenido para YouTube y TikTok: la edicion Turbo genera un minuto de audio en unos 13-16 segundos con B=4, lo que permite procesar lotes de guiones en una sola GPU de 8 GB.
- Doblaje de documentales y clips educativos: el front-end de pronunciacion tailandes resuelve terminos tecnicos, cifras y fechas con una tasa de error de caracteres (CER) de 0,27% en la edicion Pro.
- Clonacion de voz para podcasts: a partir de una muestra de referencia se replica el timbre del locutor y se genera contenido nuevo sin regrabar, util para produccion seriada.
- Localizacion de contenido al tailandes: traduccion y sintesis de guiones en ingles al tailandes manteniendo la entonacion dramatica, con soporte de ambos idiomas.
- Narracion de literatura clasica y textos con vocabulario pali-sanscrito: la edicion Max, con mayor precision, esta pensada para textos con raices etimologicas complejas y dialecto isan.
- Prototipado de asistentes de voz en tailandes: despliegue local en GPU de consumo para pruebas de UX sin depender de APIs en la nube ni costes por caracter.

## Benchmarks y rendimiento

Los datos publicados por el autor se centran en CER (tasa de error de caracteres) sobre un conjunto de prueba de 7 "beats" y en velocidad (RTF, factor de tiempo real) sobre una RTX 3070 Ti de 8 GB.

| Metrica | Drama-3 Pro | Drama-3 Turbo | Drama-3 Max | Drama-3 completo | ElevenLabs (referencia) |
|---|---|---|---|---|---|
| Tamano | 6.10 GiB | 5.92 GiB | 11.87 GiB | 22.97 GiB | n/a |
| CER (7-beat) | 0.27% | 0.75% (0.94% con correccion) | 0.90% raw (0.34% IPA PER) | 1.01% | 0.53% |
| Velocidad B=1 (1 min audio) | ~20 s | ~24 s | ~52 s (en 8 GB) | ~4 min 17 s | n/a |
| Velocidad B=4 (1 min audio) | ~16.5 s | ~13.3 s (4.50x RT) | no disponible | no disponible | n/a |
| RAM requerida | no disponible | no disponible | no disponible | 39.4 GB | n/a |
| VRAM recomendada | 8 GB+ | 8 GB+ | 12 GB+ | no disponible | n/a |

El autor reporta que la edicion Pro supera a ElevenLabs en precision (0.27% frente a 0.53% CER) y que Turbo alcanza 4.50x RT con B=4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: 6 GB para Pro y Turbo en 8 GB (con ~760-1.250 MiB libres tras cargar los 40/40 capas y el decodificador DAC de 856 MiB); 12 GB o mas para Max.
- GPU recomendadas: RTX 3070 Ti (8 GB) como minimo validado; RTX 20/30/40/50 series con CUDA; se mencionan builds para Linux CUDA, macOS Metal y Vulkan/CPU.
- Cabe en GPU de consumo: si, en RTX 3070 Ti y superiores de 8 GB (Pro y Turbo); Max requiere 12 GB para rendimiento optimo aunque puede ejecutarse en 8 GB.
- Opciones de despliegue: audio.cpp V3 (parche y binarios incluidos en el repo, necesarios para Pro por el formato Q2_LF tipo 45); audio.cpp v0.9.7 estandar para Turbo y Max; builds para Windows x64 (sm86), Linux CUDA, macOS Metal y Vulkan/CPU.
- Latencia y throughput: Pro ~20 s por minuto de audio a B=1 y ~16.5 s a B=4; Turbo ~24 s a B=1 y ~13.3 s a B=4 (4.50x RT); Max ~52 s a B=1 en 8 GB (1.15x RT), mas rapido en 12-24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER tailandes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3 Thai (Pro/Turbo/Max) | 35.9B MoE (podado a 2.934 expertos) | no disponible | 0.27% / 0.75% / 0.90% | fish-audio-community-license-1.0 | GGUF en Hugging Face |
| fishaudio/drama-3 (base) | 35.9B MoE | no disponible | 1.01% | fish-audio-community-license-1.0 | Hugging Face |
| ElevenLabs (servicio propietario) | no disponible | no disponible | 0.53% | propietaria | API en la nube |

No se dispone de datos de otros modelos TTS tailandeses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia fish-audio-community-license-1.0 impone restricciones que deben revisarse antes de uso comercial; el autor la etiqueta como "other".
- La edicion Pro utiliza un formato de cuantizacion propietario (Q2_LF, tipo 45) que requiere el binario audio.cpp V3 incluido en el repo; no funciona con versiones estandar.
- El modelo esta optimizado para tailandes; el rendimiento en ingles es secundario y no se han publicado metricas para ese idioma.
- Riesgo de alucinacion y errores de pronunciacion en vocabulario muy especializado, aunque el autor reporta mitigacion mediante el modo de correccion hibrido en Turbo.
- La calibracion se basa en datasets de voz abiertos; pueden existir sesgos de dominio, acento o genero no documentados.
- El rendimiento medido se limita a una RTX 3070 Ti de 8 GB; el comportamiento en otras GPUs puede variar.
- El modelo base tiene 35.9B parametros y fue entrenado por Fish Audio; las condiciones de entrenamiento originales no se detallan en esta ficha.
- No se han publicado datos sobre contexto maximo, por lo que la longitud de los guiones procesables en una sola pasada no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/SanookAi/drama-3-thai
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Paper referenciado (arxiv:2509.17052): https://arxiv.org/abs/2509.17052
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset yodas2_sidon_th_tts: https://huggingface.co/datasets/Chalermdej/yodas2_sidon_th_tts
- Dataset dialecto isan: https://huggingface.co/datasets/typhoon-ai/thai-dialect-isan-dataset
