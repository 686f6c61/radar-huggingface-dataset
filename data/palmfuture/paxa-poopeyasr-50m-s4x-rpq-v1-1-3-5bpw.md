# palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw

## Resumen

`paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw` es la versión cuantizada a 3,5 bits por peso (bpw) del modelo de reconocimiento automático del habla (ASR) Paxa PoopeyASR de 50 millones de parámetros, desarrollado por Paxa Labs y distribuido en este repositorio por el usuario palmfuture. El modelo base es un sistema CTC de tres etapas orientado a tailandés e inglés con capacidad de code-switching, pensado para reconocimiento de voz en streaming y despliegue en dispositivo.

El problema que resuelve esta variante es el tamaño del checkpoint: aplicando la técnica S4X-RPQ v1.1 (Stratified Random-Phase Vector Trellis Quantization) sobre los pesos FP32 originales, el modelo pasa de 202,15 MB a 24,45 MiB, es decir, 7,9 veces menos espacio, con una degradación mínima medida en benchmarks reales fuera de dominio (CER en TVSpeech de 5,372 % a 5,403 %).

Es relevante ahora porque demuestra que se puede comprimir un ASR tailandés-inglés que funciona razonablemente bien en reuniones y audio de televisión hasta 25 MB conservando el 99,63 % de acuerdo en la clasificación de cortes silábicos, lo que facilita su integración en aplicaciones móviles o embebidas donde el presupuesto de memoria es ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 3 etapas a tasa silábica + CTC: Frame Encoder de 8 capas (df=384, 4 cabezas) + Syllable Encoder de 10 capas (db=512, 8 cabezas) + Char Decoder de 2 capas (dc=256, 4 cabezas) |
| Parametros totales | 50.531.787 (modelo base); 23.332.797 indicados en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming; no se especifica ventana máxima) |
| Tipos de cuantizacion | S4X-RPQ v1.1, perfil `rpq_3p5` (3,5 bpw, V=4, L=14, H1, K_C=2, F=3, n_bins=256, 448 B/strip); 83 capas lineales cuantizadas (95,97 % de los parámetros); 4,03 % restante preservado en BF16 |
| Idiomas soportados | tailandés (th) e inglés (en), con soporte de code-switching |
| Licencia | CC BY-SA 4.0 para los pesos; Apache-2.0 para los scripts de inferencia |
| Formato de pesos | safetensors con alineación de 256 B (librería pytorch) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `paxalabs/paxa-poopeyasr-50m`: un sistema híbrido de tres etapas con un encoder de frames de 8 capas que procesa la señal de audio, un encoder de sílabas de 10 capas que segmenta y agrupa unidades silábicas, y un decoder de caracteres de 2 capas que emite la transcripción. La cabeza CTC (`ch`) se mantiene en BF16 junto con las convoluciones (Conv2d y Conv1d agrupadas), el clasificador de cortes silábicos, el scorer de attention pooling, el embedding de duración, las LayerNorm y los sesgos, sumando ese 4,03 % de parámetros sensibles sin cuantizar.

El proceso de cuantización combina dos técnicas: una rotación ortogonal de doble cara `RHT-128` con semillas `u128=20261226` y `v128=20261227`, y una calibración mediante LDLQ con ponderación Hessiana en bloques de 64 sobre 192 clips reales (128 de tailandés y 64 de inglés) del split `dev` de FLEURS. La fidelidad de la cuantización reportada es de un error relativo medio Hessiano de 0,002630 y un SQNR medio de 18,20 dB, con cero discrepancia frente al decoder de referencia C99/Python. No se especifican datos del entrenamiento original del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Reconocimiento automático del habla (ASR) con salida CTC para transcripción de texto a partir de audio.
- Soporte de tailandés e inglés, incluyendo code-switching entre ambos idiomas dentro de una misma emisión.
- Decodificación en streaming, orientada a inferencia en tiempo real con baja latencia.
- Segmentación silábica con clasificador de cortes (cut agree del 99,63 % en FLEURS y del 100,00 % en TVSpeech respecto al modelo FP32).
- Optimización para despliegue en dispositivo (`on-device`), gracias al tamaño reducido de 24,45 MiB.
- Inferencia en FP32 de cómputo sobre los pesos cuantizados guardados en safetensors; no se menciona soporte de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de audio de televisión y YouTube en tailandés: con un CER del 5,403 % en TVSpeech (570 clips del benchmark), el modelo es adecuado para generar subtítulos o indexar contenido audiovisual tailandés sin necesidad de GPU de gama alta.
- Reuniones multihablante con micrófono de solapa o de mesa: los resultados de LOTUSDIS (17,008 % en `lav123` y 14,951 % en `con123`) indican una tasa de error aceptable para actas preliminares o búsqueda por palabra clave en grabaciones corporativas.
- Aplicaciones móviles de dictado o notas de voz bilingües tailandés-inglés: el tamaño de 24,45 MiB permite empaquetar el modelo en apps Android o iOS con inferencia en CPU.
- Dispositivos IoT y embebidos con presupuesto de memoria reducido: la cuantización a 3,5 bpw reduce el consumo frente a INT8 (56,90 MB) en más del doble, facilitando el despliegue en Raspberry Pi o DSPs.
- Pipeline de transcripción en streaming para asistentes de voz offline: la naturaleza CTC y el soporte de streaming permiten emitir texto incremental sin requerir modelos de atención con ventanas completas.
- Preprocesamiento de datasets de habla tailandesa: el modelo puede etiquetar audio no anotado para entrenar o afinar otros sistemas ASR, aprovechando la segmentación silábica que conserva.

## Benchmarks y rendimiento

Evaluaciones reportadas por el autor sobre los pesos cuantizados, en inferencia FP32 con decodificación CTC codiciosa y normalización NFKC (espacios eliminados para CER tailandés). El out-of-domain cubre TVSpeech (570 clips, 3,75 h) y LOTUSDIS (reuniones, 3.379 clips, 1,68 h). El held-out cubre FLEURS (`test`: 1.011 clips TH + 200 EN, 3,86 h).

| Variante | Tamano en disco | TVSpeech CER ↓ | LOTUSDIS lav123 ↓ | LOTUSDIS con123 ↓ | FLEURS TH CER ↓ | FLEURS EN WER ↓ |
|---|---:|---:|---:|---:|---:|---:|
| FP32 (upstream) | 202,15 MB | 5,372 % | 16,749 % | 14,532 % | 9,853 % | 20,121 % |
| BF16 (upstream) | 101,09 MB | 5,380 % | 16,751 % | 14,492 % | no disponible | no disponible |
| INT8 (upstream) | 56,90 MB | 5,375 % | 16,692 % | 14,550 % | no disponible | no disponible |
| S4X-RPQ 2,5 bpw | 19,58 MB | 5,745 % | 18,206 % | 15,999 % | no disponible | no disponible |
| S4X-RPQ 3,0 bpw | 22,61 MB | 5,542 % | 17,236 % | 15,094 % | no disponible | no disponible |
| **S4X-RPQ 3,5 bpw (este)** | **25,64 MB** | **5,403 %** | **17,008 %** | **14,951 %** | **9,929 %** | **20,284 %** |

Fidelidad de cuantización: error relativo Hessiano medio 0,002630; SQNR medio 18,20 dB; acuerdo de corte 99,63 % (FLEURS) y 100,00 % (TVSpeech); pre-export gate `max_diff=0` frente al decoder de referencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 24,45 MiB en disco; la inferencia opera en FP32 de cómputo, por lo que la memoria efectiva ronda los 100–200 MB incluyendo activaciones, muy por debajo de 500 MB.
- GPUs recomendadas: funciona en cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o RTX 3060 lo ejecuta con holgura; también cabe en GPUs integradas y Apple Silicon.
- Consumer GPU: sí, cabe en cualquier GPU de consumo actual y en hardware ARM/Raspberry Pi.
- Opciones de despliegue: inferencia directa con PyTorch (scripts `infer.py` e `infer_s4x.py`); kernels y especificación del formato en github.com/palmfuture/s4x. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a LLM y este es un ASR CTC).
- Latencia y throughput: no disponibles en la información proporcionada; el modelo está etiquetado como streaming/on-device, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| paxa-poopeyasr-50m (FP32) | 50,53 M | no disponible | no disponible | Hugging Face (`paxalabs/paxa-poopeyasr-50m`) | TVSpeech 5,372 % CER, FLEURS TH 9,853 % |
| S4X-RPQ 3,0 bpw | 50,53 M | no disponible | CC BY-SA 4.0 | Hugging Face (`palmfuture/...3.0bpw`) | 22,61 MB, TVSpeech 5,542 % CER |
| S4X-RPQ 2,5 bpw | 50,53 M | no disponible | CC BY-SA 4.0 | Hugging Face (`palmfuture/...2.5bpw`) | 19,58 MB, TVSpeech 5,745 % CER |
| **S4X-RPQ 3,5 bpw (este)** | **50,53 M** | no disponible | **CC BY-SA 4.0** | **Hugging Face (`palmfuture/...3.5bpw`)** | **25,64 MB, TVSpeech 5,403 % CER, FLEURS TH 9,929 %** |

No se dispone de comparativas con otros modelos ASR tailandeses de referencia en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en ASR: con CER del 14,95 %–17,01 % en reuniones multihablante (LOTUSDIS), las transcripciones pueden contener palabras erróneas, especialmente con ruido o solapamiento de hablantes.
- Rendimiento en inglés limitado: WER del 20,284 % en FLEURS EN, considerablemente peor que el tailandés (CER 9,929 %); no es adecuado como ASR principal para inglés.
- Code-switching: aunque está soportado, no se publican métricas específicas para audio con mezcla intensa de idiomas.
- Sesgos y cobertura: no se documentan sesgos conocidos ni evaluación por dialectos, acento, género o edad en la información disponible.
- Licencia restrictiva: los pesos están bajo CC BY-SA 4.0, lo que obliga a atribución y a que cualquier obra derivada mantenga la misma licencia; conviene revisar el archivo NOTICE para cumplir la atribución a Paxa Labs.
- Contexto: al ser un modelo CTC, no hay ventana de contexto declarada; la longitud máxima de audio depende del segmentador silábico y no se documenta explícitamente.
- Inferencia: el repo no incluye un binario compilado; los scripts de inferencia son Apache-2.0 y se apoyan en el repo `palmfuture/s4x`.
- Cifra de parámetros: los metadatos del Hub indican 23.332.797, mientras que la model card afirma 50.531.787 para el modelo base; la diferencia probablemente refleja el conteo de tensores cuantizados, pero no se aclara.

## Enlaces

- Hugging Face: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper: https://arxiv.org/abs/2612.05198
- Kernels y especificación del formato: https://github.com/palmfuture/s4x
- Variante 2,5 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw
- Benchmarks referenciados: `typhoon-ai/TVSpeech` y `nectec/LOTUSDIS` (en Hugging Face, según la model card)
