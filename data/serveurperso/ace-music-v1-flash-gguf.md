# Serveurperso/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music V1 Flash GGUF es la conversión a formato GGUF del modelo ACE Music V1 Flash, un sistema de generación de música a partir de texto desarrollado por ACE Music (TimeDomain, Inc.) y empaquetado por Serveurperso para su uso con acemusic.cpp, una implementación portable en C++17 basada en GGML. El modelo recibe un caption descriptivo y una letra y produce canciones completas en estéreo a 48 kHz, además de exponer el plan de composición y la partitura simbólica en notación ABC que el propio modelo genera como paso intermedio.

La arquitectura es un pipeline de tres etapas: un modelo de lenguaje looped derivado de Qwen3.5 2B que escribe el plan (YAML con bpm, tonalidad, duración, compás e idioma), la partitura ABC cuando se solicita y los códigos musicales a 25 por segundo; un DiT de 2,9B con flow matching que renderiza esos códigos en latentes; y un decodificador de audio que aplica predicción de espectro e ISTFT inversa para obtener el audio final. El paquete incluye además un transcriptor opcional (SheetSage2 sobre MERT-v2-FullSong) para convertir grabaciones en partituras ABC y permitir el flujo de "cover".

Su relevancia radica en que permite ejecutar generación musical completa en hardware de consumo mediante cuantización GGUF (Q8_0, Q6_K, Q5_K_M), con soporte para CPU, CUDA, Metal y Vulkan, y con un servidor web embebido que permite escuchar la canción mientras se renderiza por ventanas solapadas de 30,72 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: LM looped (Qwen3.5 2B) + DiT flow matching (2,9B) + decodificador de audio (predicción de espectro e ISTFT inversa) |
| Parametros totales | 181.083.522 (metadatos del Hub; el LM y el DiT se distribuyen como ficheros GGUF separados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (LM y DiT); F32 para el decodificador; F32 y Q8_0 para el transcriptor |
| Idiomas soportados | en, zh, ja, ko, es, pt, fr, de, ru, it, th, vi, id, sv, pl, ms, uk, ro, tl, hu, tr, da, cs, hi, nl, sr, af, bg, no, el |
| Licencia | ace-music-v1-flash-community-license (TimeDomain, Inc.) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de generación condicionada por texto con tres componentes encadenados. El modelo de lenguaje es un transformer looped derivado de Qwen3.5-2B-Base (Apache 2.0) que produce primero un plan en YAML (bpm, caption, duración, tonalidad, idioma, compás), después una partitura ABC si se solicita y finalmente los códigos musicales a razón de 25 por segundo. El DiT es un backbone bidireccional de 2,9B parámetros entrenado con flow matching, condicionado por dos codificadores de texto, que renderiza los códigos musicales en latentes a 25 frames por segundo usando sampler AB3 o Euler. El decodificador de audio realiza predicción de espectro e ISTFT inversa para producir audio estéreo a 48 kHz y nunca se cuantiza, ya que sus pesos constituyen directamente la señal de audio.

El DiT renderiza en ventanas de 30,72 s con solapamiento de 10,24 s, de modo que cada ventana se procesa en cuanto existen sus códigos musicales, mientras el modelo de lenguaje sigue escribiendo los siguientes. El fichero del DiT incluye además sus dos codificadores de texto y el modelo de identificación de idioma de py3langid 0.3.0 recortado a los idiomas con los que fue entrenado. No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto a música completa en estéreo a 48 kHz a partir de caption y letra.
- Generación de plan de composición estructurado en YAML (bpm, tonalidad, duración, compás, idioma).
- Generación de partitura simbólica en notación ABC bajo petición.
- Generación de códigos musicales a 25 por segundo para renderizado posterior.
- Transcripción de audio a partitura ABC mediante el transcriptor opcional SheetSage2 sobre MERT-v2-FullSong (flujo de cover).
- Soporte multilingüe en 31 idiomas para caption y letra.
- Streaming de audio por ventanas solapadas durante la generación.
- Ejecución en CPU, CUDA, Metal y Vulkan mediante GGML.
- Servidor web embebido con WebUI para escribir caption y letra, generar, escuchar y descargar pistas.
- Herramienta CLI (`am-synth`) con esquema JSON de petición compartido con el servidor.
- Modo `--low-vram` que mantiene un solo grupo de modelos en VRAM a la vez.

## Casos de uso

- Composición musical asistida en local: un músico escribe un caption y una letra en la WebUI embebida y obtiene una canción estéreo a 48 kHz junto con la partitura ABC generada, todo en su propia máquina sin depender de servicios en la nube.
- Creación de bandas sonoras para prototipos de videojuegos o cortometrajes: el modelo permite iterar rápidamente sobre bpm, tonalidad y duración mediante el plan YAML, ajustando el resultado sin reentrenar.
- Generación de covers a partir de grabaciones: el transcriptor opcional convierte una grabación en partitura ABC y el modelo la reinterpreta con el caption y la letra nuevos, útil para versiones o adaptaciones.
- Investigación en generación musical simbólica: al exponer el plan y la partitura ABC intermedias, el modelo sirve para estudiar la relación entre descripción textual, estructura musical y audio resultante.
- Integración en pipelines de producción de audio: el servidor HTTP y el CLI con esquema JSON permiten automatizar la generación de pistas desde un sistema externo, con streaming de audio por ventanas mientras se renderiza.
- Despliegue en hardware modesto: gracias a las cuantizaciones Q5_K_M y Q6_K y al modo `--low-vram`, es viable generar canciones en GPUs de consumo o incluso en CPU, con un pico de 6,3 GB en VRAM para una canción de 2 minutos en Q8_0 con `--low-vram`.
- Educación musical: la partitura ABC y el plan YAML generados permiten mostrar al alumnado cómo se descompone una pieza en tempo, tonalidad, compás y notación simbólica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: una canción de 2 minutos alcanza un pico de 8,4 GB con el conjunto Q8_0 y 12,3 GB con el conjunto nativo (BF16); con `--low-vram` baja a 6,3 GB y 8,5 GB respectivamente.
- Tamaño en disco del conjunto Q8_0: aproximadamente 7,0 GB (LM 2,09 GB + DiT 3,20 GB + decodificador 724 MB); el repositorio completo ocupa 27,4 GB.
- GPU recomendadas: no disponible de forma explícita; el modelo soporta CUDA, Metal y Vulkan, por lo que puede ejecutarse en GPUs NVIDIA, Apple Silicon y AMD con Vulkan.
- Cabe en GPU de consumo: sí, con cuantizaciones Q5_K_M o Q6_K y el modo `--low-vram` (pico de 6,3 GB en Q8_0), lo que permite ejecutarlo en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: acemusic.cpp (servidor HTTP con WebUI embebida y CLI `am-synth`), con builds para CPU, CUDA, Metal y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ACE Music V1 Flash GGUF | 181.083.522 (metadatos Hub); LM 2B + DiT 2,9B | No disponible | ace-music-v1-flash-community-license | GGUF | Pipeline completo con plan, partitura ABC y audio 48 kHz |
| ACE-Music/ACE-Music-V1-Flash | No disponible | No disponible | ace-music-v1-flash-community-license | No disponible | Modelo base original del que deriva esta conversión |
| Serveurperso/YuE2-GGUF | No disponible | No disponible | No disponible (licencia propia) | GGUF | Mismo autor; aporta el transcriptor SheetSage2 y MERT-v2-FullSong reutilizado aquí |

No se dispone de datos de benchmarks ni de parámetros detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de deriva de calidad por debajo de Q5: la model card indica explícitamente que no se ofrece Q4 porque un LM de códigos musicales pierde calidad por debajo de Q5.
- El decodificador de audio nunca se cuantiza porque sus pesos constituyen directamente la señal de audio; cuantizarlo degradaría la salida.
- La licencia ace-music-v1-flash-community-license impone un enlace de atribución, una política de uso aceptable y condiciones específicas para servicios de generación musical; debe leerse antes de cualquier uso comercial o servicio alojado.
- El modelo de lenguaje deriva de Qwen3.5-2B-Base bajo Apache 2.0, pero los pesos de ACE Music V1 Flash están licenciados por TimeDomain, Inc. bajo su propia licencia comunitaria.
- El transcriptor opcional (SheetSage2 y MERT-v2-FullSong) se distribuye bajo su propia licencia, distinta de la del modelo principal.
- No se han publicado datos sobre sesgos conocidos, límites de contexto del modelo de lenguaje ni métricas de alucinación.
- El soporte de idiomas está limitado a los 31 idiomas listados; no se garantiza cobertura fuera de ellos.
- El modo `--low-vram` mantiene un solo grupo de modelos en VRAM a la vez y renderiza las ventanas tras el último código musical, por lo que no ofrece streaming de audio durante la generación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serveurperso/ACE-Music-V1-Flash-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Repositorio acemusic.cpp: https://github.com/ServeurpersoCom/acemusic.cpp
- Repositorio YuE2-GGUF (transcriptor): https://huggingface.co/Serveurperso/YuE2-GGUF
- py3langid: https://github.com/adbar/py3langid
