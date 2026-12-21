# pardis-studio/asr

## Resumen

Pardis Studio ASR es un repositorio de modelos preempaquetados y cuantizados para inferencia en CPU que agrupa cuatro componentes de un pipeline de voz completo: detección de actividad de voz (VAD), reconocimiento automático de habla (ASR) en inglés y persa, y embeddings para diarización de hablantes. Lo desarrolla Pardis Studio y se distribuye a través de Hugging Face con el formato propio PRDS0001 (`.prds`) y `.asmasr`/`.asmasrvad`, pensados para `mmap` de solo lectura con paneles SIMD preempaquetados y verificación SHA-256 integrada.

El paquete incluye FireRedVAD (2,2 MiB) para VAD ultrarrápido, Parakeet-TDT 1.1B (NVIDIA, inglés) en cuantización int8/v2/v3, Shenava FA 115M v4 (persa, Conformer CTC y RNNT) y WeSpeaker ResNet34-LM para embeddings de hablante. Además, ofrece manifiestos de enlace a Cohere Transcribe 2.0 (Nano 450M y 2B) en GGUF. Su relevancia radica en que permite ejecutar ASR, VAD y diarización en CPU x86_64, aarch64 y riscv64 con aceleraciones reportadas de hasta 6.598x RTFx en VAD y 1.381x RTFx en ASR persa, sin necesidad de GPU.

El tamaño total del repositorio es de 3,6 GB. La licencia global figura como "other", aunque cada submodelo declara su propia licencia (Apache-2.0, CC-BY-4.0 o Cohere License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: FireRedVAD (VAD), Conformer (Shenava FA 115M, CTC/RNNT), TDT (Parakeet-TDT 1.1B), ResNet34-LM (WeSpeaker, embeddings de hablante) |
| Parametros totales | No disponible de forma agregada; por componente: 115M (Shenava FA), 1.1B (Parakeet-TDT), 450M y 2B (Cohere Transcribe 2.0, enlazados) |
| Parametros activos | No disponible (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos de audio; ventana de audio no especificada) |
| Tipos de cuantizacion | int8, v2, v3 (Parakeet-TDT); v4-int8 (Shenava); q8_0, bf16, f32 (WeSpeaker); f16, q4_k, q5_0, q5_k, q6_k, q8_0, q4_k-down-q5_k (Cohere, GGUF) |
| Idiomas soportados | Ingles y persa (segun tags y model card); idiomas adicionales de Cohere Transcribe no disponibles |
| Licencia | other (global); por submodelo: Apache-2.0 (FireRedVAD, Shenava, WeSpeaker), CC-BY-4.0 (Parakeet-TDT), Cohere License (Cohere Transcribe) |
| Formato de pesos | PRDS0001 (`.prds`), `.asmasr`, `.asmasrvad`, GGUF (Cohere, enlazado) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: empaqueta y cuantiza modelos upstream de terceros y propios para su ejecución en CPU. El formato PRDS0001 define un contenedor de 64 bytes y páginas alineadas a 4 KiB de solo lectura, con paneles SIMD preempaquetados, arenas estáticas `PLAN0001` y hashes SHA-256 embebidos, lo que permite `mmap` directo y reduce el consumo de memoria privada sucia (83,5 MiB reportados para Parakeet-TDT 1.1B).

Los componentes son: FireRedVAD (detección de actividad de voz), Parakeet-TDT 1.1B de NVIDIA (ASR en inglés, arquitectura TDT), Shenava FA 115M v4 (Conformer persa con cabeceras CTC y RNNT) y WeSpeaker ResNet34-LM (extractor de embeddings para diarización). Cohere Transcribe 2.0 se ofrece como manifiesto de enlaces a GGUF en Hugging Face. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento automático de habla (ASR) en inglés (Parakeet-TDT 1.1B) y persa (Shenava FA 115M v4, con decodificación CTC y RNNT).
- Detección de actividad de voz (VAD) ultrarrápida con FireRedVAD.
- Extracción de embeddings de hablante para diarización con WeSpeaker ResNet34-LM.
- Inferencia en CPU en arquitecturas x86_64, aarch64 y riscv64 mediante el binario `pardis-studio`.
- Cuantizaciones verificadas con hashes SHA-256 y manifiestos que enlazan a revisiones fijas de los repositorios upstream.
- Catálogo legible por máquina (`catalog.json`) para el CLI y el gestor de modelos de la GUI.
- Soporte de modelos Cohere Transcribe 2.0 (Nano 450M y 2B) mediante manifiesto de enlace a GGUF.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de audio en inglés en servidores sin GPU: Parakeet-TDT 1.1B en cuantización v3 (1.053 MiB) ofrece 185,3x RTFx en CPU con 15 hilos y un WER de 1,88% en `en_5min`, adecuado para procesar archivos largos por lotes.
- Transcripción de audio en persa: Shenava FA 115M v4 (117,6 MiB) con decodificación RNNT alcanza 1.347x RTFx en CPU y un WER de 7,68% en Golden6669, útil para pipelines de subtitulado o análisis de llamadas en persa.
- Segmentación previa de audio: FireRedVAD (2,2 MiB) a 6.598x RTFx en inglés y 6.486x RTFx en persa permite filtrar silencios antes del ASR y reducir el coste computacional del pipeline.
- Diarización de reuniones: WeSpeaker ResNet34-LM en cuantización q8_0 (11,4 MiB) genera embeddings de hablante que, combinados con clustering, permiten etiquetar quién habla en grabaciones multi-participante.
- Despliegue en dispositivos de borde: los binarios para aarch64 y riscv64 y el formato `mmap` de solo lectura facilitan la ejecución en Raspberry Pi o placas RISC-V con memoria limitada.
- Integración en herramientas CLI y GUI: el catálogo `catalog.json` y los manifiestos con revisión fijada permiten que el gestor de modelos descargue y verifique automáticamente las versiones correctas en entornos de producción.
- Transcripción multilingüe con Cohere Transcribe 2.0: el manifiesto de enlace ofrece variantes Nano (481,1 MiB en q8_0, 69,5x RTFx) y 2B (1.253,2 MiB en q4_k-down-q5_k, 27,0x RTFx) para escenarios donde se requiera cobertura de idiomas más amplia.

## Benchmarks y rendimiento

| Modelo / variante | Metrica | Resultado | Referencia comparativa |
|---|---|---|---|
| FireRedVAD | RTFx (EN / FA) @ 8p x 1T | 6.598x / 6.486x | No disponible |
| Parakeet-TDT 1.1B (v3) | RTFx @ 15p | 185,3x | 43,6x ORT INT8; 38,3x PyTorch |
| Parakeet-TDT 1.1B | WER en `en_5min` | 1,88% | No disponible |
| Parakeet-TDT 1.1B | Memoria privada sucia | 83,5 MiB | No disponible |
| Shenava FA 115M v4 | RTFx CTC / RNNT @ 15p | 1.381x / 1.347x | 297x ORT INT8 |
| Shenava FA 115M v4 | WER Golden6669 CTC / RNNT | 8,16% / 7,68% | No disponible |
| Cohere Transcribe 2.0 Nano (q8_0) | RTFx | 69,5x | 6,24x vs PyTorch |
| Cohere Transcribe 2.0 Nano (q8_0) | Delta FLEURS WER | +0,05 pp | No disponible |
| Cohere Transcribe 2.0 2B (q4_k-down-q5_k) | RTFx | 27,0x | 6,67x vs PyTorch |
| Cohere Transcribe 2.0 2B (q4_k-down-q5_k) | Delta WER | +0,15 pp | No disponible |

## Requisitos de hardware

- Inferencia exclusivamente en CPU (x86_64, aarch64, riscv64); no se documenta soporte GPU.
- Huella de memoria por componente (tamaño en disco, apto para `mmap`): FireRedVAD 2,2 MiB; Shenava FA 115M v4 117,6 MiB; WeSpeaker q8_0 11,4 MiB; Parakeet-TDT 1.1B v3 1.053,1 MiB; Cohere Nano q8_0 481,1 MiB; Cohere 2B q4_k-down-q5_k 1.253,2 MiB.
- Memoria privada sucia reportada para Parakeet-TDT 1.1B: 83,5 MiB, lo que permite ejecución en equipos con poca RAM libre.
- Número de hilos recomendado en las mediciones: 8 hilos x 1 hilo por prueba (VAD) y 15 hilos (ASR).
- No se especifican requisitos mínimos de CPU, conjunto de instrucciones SIMD requerido (AVX2, NEON, RVV) ni latencias absolutas.
- Opciones de despliegue: CLI `pardis-studio` y catálogo `catalog.json` para gestor de modelos; los modelos Cohere se enlazan como GGUF, compatibles con runtimes GGUF habituales, aunque no se detalla cuáles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pardis Studio ASR (paquete) | 115M a 1,1B (componentes) | No disponible | Hasta 6.598x RTFx (VAD); 185,3x RTFx (Parakeet); 1.381x RTFx (Shenava) | other (por submodelo Apache-2.0 / CC-BY-4.0 / Cohere) | Hugging Face (repo 3,6 GB) |
| Parakeet-TDT 1.1B (NVIDIA, upstream) | 1,1B | No disponible | 38,3x RTFx en PyTorch segun datos del repo | CC-BY-4.0 | Hugging Face |
| Cohere Transcribe 2.0 Nano | 450M | No disponible | 69,5x RTFx (q8_0, segun datos del repo) | Cohere License | Hugging Face (GGUF) |
| ORT INT8 (referencia de comparacion) | No disponible | No disponible | 43,6x RTFx (Parakeet); 297x RTFx (Shenava) | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia global es "other"; el uso comercial depende de la licencia de cada submodelo (Apache-2.0, CC-BY-4.0 o Cohere License) y debe revisarse individualmente.
- La model card no detalla sesgos, dominios de entrenamiento ni calidad fuera de inglés y persa.
- No se especifican límites de duración de audio ni segmentación máxima; el rendimiento en audios muy largos no está documentado.
- Los modelos Cohere Transcribe 2.0 no se incluyen en el repositorio: son enlaces a archivos GGUF en otros repositorios, con riesgo de indisponibilidad si cambian las revisiones fijadas.
- El formato PRDS0001 y los binarios `.asmasr`/`.asmasrvad` son propietarios de Pardis Studio; su uso requiere el runtime `pardis-studio` y no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI (salvo los GGUF enlazados de Cohere).
- No hay información sobre latencia absoluta, consumo energético ni comportamiento en CPU sin SIMD vectorial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/asr
- Motor y código fuente: https://github.com/pardis-studio
- FireRedVAD (upstream): https://github.com/FireRedTeam/FireRedVAD
- Parakeet-TDT 1.1B (upstream): https://huggingface.co/nvidia/parakeet-tdt-1.1b
- WeSpeaker ResNet34-LM (upstream): https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Cohere Transcribe 2.0 Nano GGUF: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- Cohere Transcribe 2.0 GGUF: https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
