# palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw

## Resumen

paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw es una cuantización a 3,0 bits por peso (bpw) del modelo de reconocimiento automático del habla Paxa PoopeyASR 50M, desarrollado por Paxa Labs y cuantizado por el usuario palmfuture mediante el formato S4X-RPQ v1.1 (Stratified Random-Phase Vector Trellis Quantization). El modelo resuelve transcripción de voz a texto (ASR) en tailandés e inglés, incluyendo cambio de código (code-switching) entre ambos idiomas, y está pensado para inferencia en dispositivos (on-device) y streaming mediante decodificación CTC.

El modelo base tiene 50.531.787 parámetros en FP32 y una arquitectura de transformer de tres etapas a ritmo de sílaba con CTC: un codificador de frames de 8 capas, un codificador de sílabas de 10 capas y un decodificador de caracteres de 2 capas. La versión cuantizada reduce el checkpoint a 22,61 MB (8,9 veces menos que FP32 y 2,5 veces menos que INT8), manteniendo el 95,97 % de los parámetros en 83 capas lineales cuantizadas y preservando en BF16 el 4,03 % restante (convoluciones, capas LayerNorm, sesgos y cabecera CTC).

Es relevante ahora porque demuestra que es posible comprimir modelos ASR a menos de 25 MB con una degradación mínima en precisión: en el benchmark out-of-domain TVSpeech el CER pasa de 5,372 % en FP32 a 5,542 % en esta versión (+0,170 %), y en FLEURS tailandés de 9,853 % a 9,938 % (+0,085 %). Esto habilita transcripción bilingüe tailandés-inglés en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 3 etapas a ritmo de sílaba + CTC: 8 capas de codificador de frames (df=384, 4 cabeceras) + 10 capas de codificador de sílabas (db=512, 8 cabeceras) + 2 capas de decodificador de caracteres (dc=256, 4 cabeceras) |
| Parametros totales | 50.531.787 (modelo base FP32); 20.301.757 según metadatos del Hub para los pesos del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | S4X-RPQ v1.1 `rpq_3p0` (3,0 bpw, V=4, L=14, H1, K_C=4, F=2, n_bins=256, 384 B/strip); 83 capas lineales cuantizadas (95,97 % de los parámetros) y 4,03 % preservado en BF16 |
| Idiomas soportados | Tailandés (th) e inglés (en), incluyendo code-switching |
| Licencia | CC BY-SA 4.0 para los pesos; Apache-2.0 para los scripts de inferencia |
| Formato de pesos | safetensors (alineado a 256 B), librería pytorch |

## Arquitectura y entrenamiento

El modelo base, Paxa PoopeyASR 50M, emplea una arquitectura de transformer de tres etapas con salida CTC. El codificador de frames (8 capas, dimensión 384, 4 cabeceras de atención) procesa la señal acústica; el codificador de sílabas (10 capas, dimensión 512, 8 cabeceras) opera a ritmo de sílaba; y el decodificador de caracteres (2 capas, dimensión 256, 4 cabeceras) genera la transcripción. La cuantización S4X-RPQ v1.1 aplica rotación ortogonal de dos lados RHT-128 (u128=20261226, v128=20261227) y calibración Hessian-weighted Block-64 LDLQ sobre 192 clips reales de FLEURS `dev` (128 en tailandés y 64 en inglés), partiendo directamente de los pesos FP32 originales. El perfil `rpq_3p0` usa 384 B/strip y 256 bins.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; se referencia el paper arXiv:2612.05198 del modelo original. La cuantización sí documenta métricas de fidelidad: `mean_rel_H_err = 0.005080`, `mean_SQNR = 15.39 dB` y una verificación de exportación con `max_diff = 0` (0 bits de discrepancia frente al decodificador de referencia C99/Python).

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en tailandés e inglés.
- Cambio de código (code-switching) entre tailandés e inglés dentro de una misma intervención.
- Decodificación CTC con modo greedy sobre clips completos.
- Soporte de streaming, orientado a inferencia continua.
- Diseñado para ejecución on-device por su tamaño reducido (22,61 MB).
- Segmentación de sílabas mediante clasificador de corte (syllable-cut) con concordancia de corte del 99,46 % en FLEURS y 99,18 % / 98,77 % en TVSpeech y reuniones.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción bilingüe en dispositivos móviles: el checkpoint de 22,61 MB permite integrar ASR tailandés-inglés en aplicaciones móviles o embebidas sin conexión a la nube, con una degradación de solo +0,085 % de CER en FLEURS tailandés respecto a FP32.
- Subtitulado y transcripción de contenido de YouTube/TV en tailandés: el modelo mantiene un CER de 5,542 % en el conjunto TVSpeech (570 clips), adecuado para pipelines de subtitulado automático de contenido audiovisual real.
- Actas de reuniones multihablante: con CER de 17,236 % en micrófono de solapa (`lav123`) y 15,094 % en micrófono de mesa (`con123`) sobre LOTUSDIS, sirve para transcripción de reuniones en tailandés donde no se requiere precisión perfecta sino cobertura y bajo coste.
- Asistentes de voz locales con cambio de código: el soporte de code-switching permite manejar órdenes o dictado que mezclan inglés y tailandés en un único flujo de reconocimiento.
- Streaming de voz a texto de baja latencia en edge: la arquitectura CTC y el tamaño reducido facilitan la decodificación incremental en dispositivos con poca memoria.
- Investigación en cuantización de modelos ASR: el repositorio publica métricas de fidelidad (SQNR, error relativo de Hessian) y comparativas entre 2,5, 3,0, 3,5 bpw, FP32, BF16 e INT8, útil como referencia reproducible para estudiar compresión.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en FP32 sobre los archivos `.safetensors` guardados, CTC greedy sobre clip completo, CER tailandés sin espacios):

| Variante | Tamano en disco | TVSpeech CER (570 clips) | LOTUSDIS lav123 CER (1.379 clips) | LOTUSDIS con123 CER (2.000 clips) | Cut Agree (TV / Reunión) |
|---|---:|---:|---:|---:|---:|
| FP32 | 202,15 MB | 5,372 % | 16,749 % | 14,532 % | 100,00 % / 100,00 % |
| BF16 | 101,09 MB | 5,380 % | 16,751 % | 14,492 % | 99,97 % / 99,96 % |
| INT8 | 56,90 MB | 5,375 % | 16,692 % | 14,550 % | 99,92 % / 99,90 % |
| 2,5 bpw | 19,58 MB | 5,745 % | 18,206 % | 15,999 % | 98,81 % / 98,10 % |
| 3,0 bpw (este) | 22,61 MB | 5,542 % | 17,236 % | 15,094 % | 99,18 % / 98,77 % |
| 3,5 bpw | datos truncados en la model card | no disponible | no disponible | no disponible | no disponible |

En FLEURS held-out: CER tailandés 9,938 % (FP32: 9,853 %, +0,085 %) y WER inglés 20,796 % (FP32: 20,121 %). No se publican resultados de MMLU, HumanEval ni GSM8K (no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 22,61 MB; con activaciones y buffers de inferencia, es ejecutable en dispositivos con menos de 100 MB de memoria.
- GPU recomendadas: cualquier GPU, incluida la integración en CPU o dispositivos embebidos; no requiere A100/H100.
- Cabe holgadamente en GPUs de consumo (RTX 4090, RTX 3060 o inferiores) y en dispositivos móviles.
- Opciones de despliegue: inferencia con PyTorch usando los scripts `infer.py` / `infer_s4x.py` del repositorio; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere kernels o decodificador S4X-RPQ v1.1 (especificación y kernels en github.com/palmfuture/s4x); no es un safetensors estándar cargable sin ese soporte.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (TVSpeech CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paxa-poopeyasr-50m S4X-RPQ 3,0 bpw (este) | 50,5 M (base) | no disponible | 5,542 % | CC BY-SA 4.0 (pesos) / Apache-2.0 (código) | Hugging Face |
| paxalabs/paxa-poopeyasr-50m FP32 | 50,5 M | no disponible | 5,372 % | CC BY-SA 4.0 (según el autor) | Hugging Face |
| paxa-poopeyasr-50m S4X-RPQ 2,5 bpw | 50,5 M (base) | no disponible | 5,745 % | CC BY-SA 4.0 (pesos) | Hugging Face |
| paxa-poopeyasr-50m S4X-RPQ 3,5 bpw | 50,5 M (base) | no disponible | no disponible | CC BY-SA 4.0 (pesos) | Hugging Face |

No se dispone de datos de otros modelos ASR tailandés-inglés comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0 en los pesos: obliga a compartir bajo la misma licencia y a dar atribución; puede ser restrictiva para uso comercial propietario.
- El CER en inglés en FLEURS es elevado (20,796 %), por lo que la calidad en inglés es notablemente inferior a la de otros modelos ASR específicos de inglés.
- Riesgo de alucinación en transcripción con audio ruidoso o fuera de dominio; no hay mecanismos de confianza documentados.
- El CER en reuniones (LOTUSDIS) supera el 15 %, con errores considerables en audio de reunión multihablante.
- Requiere el decodificador S4X-RPQ v1.1 y kernels específicos; no es compatible con cargadores estándar de safetensors ni con stacks como llama.cpp sin adaptación.
- No se documenta longitud de contexto ni soporte de puntuación o normalización más allá de NFKC en minúsculas y eliminación de espacios en tailandés.
- La model card proporcionada está truncada en la fila de 3,5 bpw; faltan datos de esa variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper del modelo base: https://arxiv.org/abs/2612.05198
- Especificación de formato y kernels S4X: https://github.com/palmfuture/s4x
- Variante 2,5 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw
- Variante 3,5 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.5bpw
- Benchmark TVSpeech: https://huggingface.co/datasets/typhoon-ai/TVSpeech
- Benchmark LOTUSDIS: https://huggingface.co/datasets/nectec/LOTUSDIS
