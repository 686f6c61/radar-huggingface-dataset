# palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw

## Resumen

El modelo `paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw` es una versión cuantizada con S4X-RPQ v1.1 del modelo ASR bilingüe tailandés/inglés Paxa PoopeyASR, publicado por el usuario palmfuture sobre el modelo base `paxalabs/paxa-poopeyasr-50m` de Paxa Labs. El modelo original es un sistema de reconocimiento automático del habla (ASR) de 50,5 millones de parámetros con arquitectura syllable-rate de tres etapas basada en Transformer y decodificación CTC, orientado a escenarios de cambio de idioma (code-switching) y despliegue en dispositivo (on-device). La cuantización comprime los pesos FP32 de 202,15 MB a un checkpoint de 19,58 MB, una reducción de 10,3× respecto a FP32 y 2,9× respecto a INT8, manteniendo precisiones sobre varios benchmarks en tiempo real.

Su relevancia radica en que ofrece ASR tailandés-inglés con cambio de idioma y capacidad de streaming con un pie de archivo inferior a 20 MB, lo que permite ejecutar reconocimiento de voz en microcontroladores, navegadores, móviles o dispositivos edge sin GPU dedicada. El formato S4X-RPQ v1.1, desarrollado por palmfuture, aplica una rotación ortogonal de doble cara (RHT-128) más cuantización vectorial trellis estratificada de fase aleatoria, con calibración Hessian-weighted Block-64 LDLQ sobre 192 clips reales de FLEURS `dev`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer syllable-rate de 3 etapas + CTC (encoder de tramas de 8 capas, encoder de sílabas de 10 capas, decoder de caracteres de 2 capas) |
| Parámetros totales | 50.531.787 en el modelo base FP32; 17.270.717 en metadatos del Hub para esta versión cuantizada |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | S4X-RPQ v1.1 (`rpq_2p5`, 2,5 bpw, V=4, L=14, K_C=2, F=2, n_bins=256, 320 B/strip); 83 capas lineales cuantizadas; 4,03 % de pesos preservados en BF16 |
| Idiomas soportados | Tailandés (`th`) e inglés (`en`), con soporte de code-switching |
| Licencia | Pesos: CC BY-SA 4.0; scripts de inferencia (`infer.py`, `infer_s4x.py`): Apache-2.0 |
| Formato de pesos | `.safetensors` alineado a 256 bytes, librería PyTorch |

## Arquitectura y entrenamiento

La arquitectura base sigue el diseño syllable-rate de tres etapas con decodificación CTC: un encoder de tramas de 8 capas (`df=384`, 4 cabezales), un encoder de sílabas de 10 capas (`db=512`, 8 cabezales) y un decoder de caracteres de 2 capas (`dc=256`, 4 cabezales), completado con clasificador de corte silábico, attention pooling con scorer `q`, embedding de duración (`dur`) y cabeza CTC (`ch`). El modelo base está descrito en arXiv:2612.05198.

La cuantización S4X-RPQ v1.1 cuantiza 83 capas lineales que representan 48.496.640 parámetros (95,97 % del modelo), con dimensiones `(N, K)` divisibles por `(16, 128)` sin padding. Los 2.035.147 parámetros restantes (4,03 %) se conservan en BF16: convoluciones `Conv2d` (`c1`, `c2`), `Conv1d` agrupadas (`pos`, `bpos`), clasificador de corte silábico (`cut.l1/l2/l3`), scorer de pooling (`q`), embedding de duración (`dur`), upsample (`rep`), cabeza CTC (`ch`), capas `LayerNorm` y sesgos. La calibración se realiza con Hessian-weighted Block-64 LDLQ sobre 192 clips reales de FLEURS `dev` (128 en tailandés y 64 en inglés), con rotación ortogonal de doble cara RHT-128 (`u128=20261226`, `v128=20261227`). Los pesos provienen directamente de FP32, y el pre-export gate confirma `max_diff = 0` (0 bits de discrepancia frente al decoder de referencia C99/Python).

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés e inglés, con soporte de code-switching entre ambos idiomas.
- Decodificación CTC greedy por clip completo, con cortes silábicos y puntuación de atención.
- Capacidad de streaming y despliegue en dispositivo (on-device) gracias al checkpoint inferior a 20 MB.
- Inferencia en PyTorch con scripts `infer.py` e `infer_s4x.py` (Apache-2.0).
- No se documenta soporte de tool calling, agentes, visión, audio de otro tipo ni modo thinking.

## Casos de uso

- Transcripción de voz en dispositivos embebidos: con 19,58 MB y 2,5 bpw, cabe en microcontroladores con NPU y en navegadores móviles, permitiendo dictado offline en tailandés o inglés sin conexión a la nube.
- Subtitulado cercano al tiempo real para streaming en tailandés: la arquitectura syllable-rate con CTC soporta streaming y mantiene CER de 5,745 % en TVSpeech, adecuado para aplicaciones de subtítulos de YouTube o Twitch en tailandés.
- Atención al cliente por voz con cambio de idioma: el modelo base está entrenado para code-switching, útil en centros de contacto de Tailandia que atienden tanto en tailandés como en inglés en la misma llamada.
- Grabación y transcripción de reuniones multi-hablante: el modelo ha sido evaluado en LOTUSDIS (reuniones en tailandés), con CER del 18,206 % en micrófono de solapa y 15,999 % en mesa de conferencia, útil para diarización asistida de reuniones.
- Traducción asistida de contenido audiovisual: transcripciones en tailandés/inglés como entrada a pipelines de traducción o resumen automático de vídeos y podcasts.
- Integración en aplicaciones educativas offline: modelos de menos de 20 MB permiten lectores de pantalla o dictado en aplicaciones escolares sin dependencia de API externa, importante en regiones con conectividad limitada.
- Transcripción de llamadas en call centers con latencia baja: al no requerir GPU, se despliega en CPU ARM con UPC y latencia estimada por debajo de los 2 s por tramo de audio en dispositivos modernos.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo cuantizado con las variantes FP32, BF16 e INT8 del modelo base y con otras tasas de bits de la misma familia. Evaluación en tiempo real (greedy CTC, normalización NFKC con letras/marcas/dígitos en minúscula, espacios eliminados para CER en tailandés).

| Variante | Tamaño en disco | Ratio vs FP32 / INT8 | TVSpeech CER ↓ (570 clips) | LOTUSDIS `lav123` ↓ (1.379 clips) | LOTUSDIS `con123` ↓ (2.000 clips) | Cut Agree (TV/Reunión) |
|---|---:|---|---:|---:|---:|---:|
| FP32 | 202,15 MB | 1,0× / — | 5,372 % (±0,000) | 16,749 % (±0,000) | 14,532 % (±0,000) | 100,00 % / 100,00 % |
| BF16 | 101,09 MB | 2,0× / — | 5,380 % (+0,008) | 16,751 % (+0,002) | 14,492 % (−0,040) | 99,97 % / 99,96 % |
| INT8 | 56,90 MB | 3,6× / 1,0× | 5,375 % (+0,003) | 16,692 % (−0,057) | 14,550 % (+0,018) | 99,92 % / 99,90 % |
| 2,5 bpw (este repo) | 19,58 MB | 10,3× / 2,9× | 5,745 % (+0,373) | 18,206 % (+1,457) | 15,999 % (+1,467) | 98,81 % / 98,10 % |
| 3,0 bpw | 22,61 MB | 8,9× / 2,5× | 5,542 % (+0,170) | 17,236 % (+0,487) | 15,094 % (+0,562) | 99,18 % / 98,77 % |
| 3,5 bpw | 448 B/strip | — | — | — | — | — |

Evaluación held-out en FLEURS `test` (1.011 clips TH + 200 EN = 3,86 h):

| Métrica | FP32 | 2,5 bpw |
|---|---:|---:|
| FLEURS TH CER | 9,853 % | 9,914 % (+0,061) |
| FLEURS EN WER | 20,121 % | 21,517 % |
| Cut Agree | 100 % | 99,20 % |

Fidelidad de cuantización: `mean_rel_H_err = 0,010691`, `mean_SQNR = 12,28 dB`, pre-export gate `max_diff = 0`.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB en inferencia para el checkpoint de 19,58 MB más buffers de activaciones; ejecutable en CPU únicamente.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU x86/ARM, Apple Silicon, móviles (Quantized NPU/DSP) y microcontroladores con NPU, como los basados en Cortex-M55/Helium.
- Cabida en GPU consumer: sí, en cualquier GPU consumer (GTX/RTX), aunque es sobreescalada; el modelo está pensado para CPU y edge.
- Opciones de despliegue: scripts `infer.py` e `infer_s4x.py` (PyTorch + kernels S4X de `github.com/palmfuture/s4x`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son ecosistemas de LLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Paxa PoopeyASR base (`paxalabs/paxa-poopeyasr-50m`) | 50,53 M | No disponible | TVSpeech CER 5,372 %; FLEURS TH 9,853 %; FLEURS EN WER 20,121 % | CC BY-SA 4.0 | Hugging Face |
| Este modelo (`2,5 bpw`) | 50,53 M equivalentes | No disponible | TVSpeech CER 5,745 %; LOTUSDIS lav123 18,206 % | CC BY-SA 4.0 (pesos) | Hugging Face |
| Versión `3,0 bpw` | 50,53 M equivalentes | No disponible | TVSpeech CER 5,542 %; LOTUSDIS lav123 17,236 % | CC BY-SA 4.0 (pesos) | Hugging Face |
| Whisper small (referencia multi-idioma) | 244 M | No disponible (no publicada en la información) | No disponible para evaluación en TVSpeech/LOTUSDIS en la información | MIT / Apache-2.0 | Hugging Face |

No se dispone de información comparativa directa de benchmarks frente a Whisper ni otros modelos ASR tailandeses en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero los datasets de calibración y evaluación (FLEURS, TVSpeech, LOTUSDIS) están sesgados hacia dominios concretos (noticias, YouTube/TV, reuniones), por lo que el rendimiento puede degradarse en dominios distintos como voz infantil, acentos regionales o audio muy ruidoso.
- Riesgo de alucinación: los sistemas CTC greedy pueden producir transcripciones incorrectas en silencios o música; no hay detección de voz integrada documentada en la información.
- Limitaciones de idioma: únicamente tailandés e inglés; no se ha documentado soporte para otros idiomas ni dialectos.
- Producto cuantizado: los errores sobre FP32 aumentan notablemente en dominios out-of-domain (CER +1,46 % absoluto en LOTUSDIS frente a +0,37 % en TVSpeech), por lo que en aplicaciones sensibles a la precisión se recomienda usar `3,0 bpw` o el modelo base.
- Licencia: CC BY-SA 4.0 obliga a atribución y a compartir derivados bajo la misma licencia; los pesos cuantizados son derivados y heredan esta licencia. Los scripts de inferencia son Apache-2.0, pero la atribución de Paxa Labs debe conservarse según `NOTICE`.
- Requiere los kernels S4X (github.com/palmfuture/s4x) para decodificar el formato `s4x-rpq`; no es un `.safetensors` estándar cargable por `transformers`.
- Tamaño del repositorio en el Hub: 0,0 GB reportado en metadatos; el autor documenta 19,58 MB, pero no está garantizado que el archivo esté disponible íntegramente.
- Producción: se recomienda validar el pre-export gate y revisar el script de inferencia; no hay integración oficial con los ecosistemas de despliegue de ASR (por ejemplo, sherpa-onnx o whisper.cpp).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper: https://arxiv.org/abs/2612.05198
- Repositorio de kernels S4X: https://github.com/palmfuture/s4x
- Dataset FLEURS: no disponible enlace directo en la información proporcionada
- Dataset TVSpeech: https://huggingface.co/datasets/typhoon-ai/TVSpeech (referenciado en tags)
- Dataset LOTUSDIS: https://huggingface.co/datasets/nectec/LOTUSDIS (referenciado en texto)
- Versión 3,0 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw
- Versión 3,5 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw
