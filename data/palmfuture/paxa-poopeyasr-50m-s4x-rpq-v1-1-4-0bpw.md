# palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw

## Resumen

`paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw` es la versión cuantizada a 4,0 bits por peso (bpw) del modelo de reconocimiento automático del habla Paxa PoopeyASR-50M, desarrollado originalmente por Paxa Labs y cuantizado por el usuario palmfuture mediante el esquema S4X-RPQ v1.1. El modelo original tiene 50,5 millones de parámetros y está orientado a transcripción de voz en tailandés e inglés, incluyendo cambio de código (code-switching) entre ambos idiomas, con soporte para CTC, streaming y despliegue en dispositivo.

La relevancia de esta versión radica en que reduce el peso del checkpoint a 28,67 MB (7,1 veces menos que FP32, 3,5 veces menos que BF16 y 2,0 veces menos que INT8) manteniendo una precisión prácticamente idéntica a la del modelo original: la tasa de error de caracteres (CER) en el conjunto TVSpeech pasa de 5,372 % a 5,437 % (+0,065 %) y la CER en tailandés de FLEURS mejora ligeramente de 9,853 % a 9,831 %. La cuantización afecta al 95,97 % de los parámetros (83 capas lineales), mientras que el 4,03 % restante se conserva en BF16.

El modelo está pensado para aplicaciones de ASR en tiempo real o en dispositivos con recursos limitados, especialmente en escenarios tailandés-inglés, donde el tamaño compacto y la alineación a 256 bytes de los tensores `.safetensors` facilitan su integración en kernels personalizados y despliegues embebidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 3 etapas a velocidad de sílaba + CTC: codificador de tramas de 8 capas (df=384, 4 cabezas) + codificador de sílabas de 10 capas (db=512, 8 cabezas) + decodificador de caracteres de 2 capas (dc=256, 4 cabezas) |
| Parámetros totales | Modelo base: 50.531.787; pesos presentes en este checkpoint cuantizado: 26.363.837 (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | S4X-RPQ v1.1 `rpq_4p0` (4,0 bpw, V=4, L=14, H1, K_C=4, F=3, n_bins=1024, 512 B/strip); el 4,03 % de parámetros sensibles se conserva en BF16 |
| Idiomas soportados | Tailandés (th) e inglés (en), con soporte de code-switching |
| Licencia | Pesos: CC BY-SA 4.0; scripts de inferencia (`infer.py`, `infer_s4x.py`): Apache-2.0 |
| Formato de pesos | `.safetensors` alineado a 256 B |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida de tres etapas con salida CTC: un codificador de tramas de 8 capas con dimensión 384 y 4 cabezas de atención, un codificador de sílabas de 10 capas con dimensión 512 y 8 cabezas, y un decodificador de caracteres de 2 capas con dimensión 256 y 4 cabezas. Además, incorpora componentes específicos: convoluciones 2D (`c1`, `c2`), convoluciones 1D agrupadas posicionales (`pos`, `bpos`), un clasificador de corte de sílabas (`cut.l1/l2/l3`), un puntuador de atención-pooling (`q`), embedding de duración (`dur`) y upsample (`rep`).

La cuantización se realizó con el esquema S4X-RPQ v1.1 (Stratified Random-Phase Vector Trellis Quantization), con rotación ortogonal bilateral RHT-128 (`u128=20261226`, `v128=20261227`), cuantización de bloques de 64 con LDLQ ponderado por Hessian, calibrado sobre 192 clips reales de FLEURS `dev` (128 en tailandés y 64 en inglés). Se cuantificaron 83 capas lineales (48.496.640 parámetros, el 95,97 % del total), con dimensiones `(N, K)` divisibles por `(16, 128)` sin relleno. El 4,03 % restante (2.035.147 parámetros) se preservó en BF16 por su sensibilidad. No se dispone de información sobre los datos de entrenamiento del modelo base, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés e inglés, con soporte de cambio de código entre ambos idiomas.
- Decodificación CTC con modo greedy para transcripción de clips completos.
- Corte y segmentación a nivel de sílaba mediante el clasificador de corte integrado.
- Soporte de streaming y despliegue en dispositivo (on-device) según las etiquetas del modelo.
- Cuantización de 4,0 bpw con kernels personalizados disponibles en el repositorio `palmfuture/s4x`.
- Compatibilidad con arquitecturas de inferencia en PyTorch y con scripts propios `infer.py` e `infer_s4x.py`.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio u otras modalidades.

## Casos de uso

- Transcripción en tiempo real en dispositivos móviles o embebidos: el checkpoint de 28,67 MB y la cuantización de 4,0 bpw permiten ejecutar ASR local en hardware con memoria limitada, con soporte de streaming y sin depender de servicios en la nube.
- Atención al cliente en tailandés e inglés: el modelo maneja code-switching, adecuado para usuarios que alternan idiomas en una misma conversación.
- Subtitulado automático de vídeo y contenido de YouTube: los benchmarks en TVSpeech (CER 5,437 %) muestran un rendimiento sólido en audio de dominio abierto, apropiado para generar subtítulos en tailandés.
- Actas de reuniones multihablante: los experimentos en LOTUSDIS (reuniones con micrófono de solapa y micrófono de mesa) lo validan para transcripción de reuniones en tailandés.
- Sistemas de dictado para aplicaciones de productividad: la salida a nivel de carácter y el corte de sílabas permiten ofrecer transcripción incremental con corrección de puntuación.
- Integración en pipelines de voz a texto con requisitos de privacidad: el despliegue on-device evita enviar audio a servidores externos, útil en entornos sanitarios o legales.
- Investigación en cuantización y kernels ASR: el modelo sirve como caso de estudio de cuantización de 4,0 bpw con verificación de fidelidad (SQNR medio de 21,38 dB y diferencia máxima de 0 bits frente al decodificador de referencia).

## Benchmarks y rendimiento

Los resultados de fidelidad de cuantización son: `mean_rel_H_err = 0,001258`, `mean_SQNR = 21,38 dB` y puerta pre-exportación con `max_diff = 0` (0 bits de discrepancia frente al decodificador de referencia en C99/Python).

| Variante | Tamaño en disco | Ratio vs FP32 | TVSpeech CER ↓ (570 clips) | LOTUSDIS lav123 ↓ (1.379 clips) | LOTUSDIS con123 ↓ (2.000 clips) | Cut Agree (TV / Reunión) |
|---|---:|---:|---:|---:|---:|---:|
| FP32 original | 202,15 MB | 1,0× | 5,372 % | 16,749 % | 14,532 % | 100,00 % / 100,00 % |
| BF16 original | 101,09 MB | 2,0× | 5,380 % | 16,751 % | 14,492 % | 99,97 % / 99,96 % |
| INT8 original | 56,90 MB | 3,6× | 5,375 % | 16,692 % | 14,550 % | 99,92 % / 99,90 % |
| S4X-RPQ 2,5 bpw | 19,58 MB | 10,3× | 5,745 % | 18,206 % | 15,999 % | 98,81 % / 98,10 % |
| S4X-RPQ 3,0 bpw | 22,61 MB | 8,9× | 5,542 % | 17,236 % | 15,094 % | 99,18 % / 98,77 % |
| S4X-RPQ 3,5 bpw | 25,64 MB | 7,9× | No disponible (tabla truncada) | No disponible | No disponible | No disponible |
| S4X-RPQ 4,0 bpw (este modelo) | 28,67 MB | 7,1× | 5,437 % | 16,865 % | 14,722 % | No disponible |

En el conjunto de prueba FLEURS retenido: CER en tailandés de 9,831 % (FP32: 9,853 %, diferencia de -0,022 %) y WER en inglés de 20,563 % (FP32: 20,121 %). La tasa de acuerdo de corte es del 99,75 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 28,67 MB en disco, por lo que la inferencia en FP32 de cómputo requiere memoria para activaciones y pesos descomprimidos, estimada en torno a 0,1-0,3 GB para clips cortos.
- GPU recomendadas: no disponible. Dado el tamaño reducido, cualquier GPU con más de 1 GB de VRAM debería ser suficiente, así como CPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU de consumo actual (RTX 2060, RTX 3060, RTX 4090, etc.), aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: PyTorch con scripts `infer.py` e `infer_s4x.py` del repositorio; kernels personalizados C99/Python en `github.com/palmfuture/s4x`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER TVSpeech | CER LOTUSDIS lav123 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Paxa PoopeyASR-50M FP32 (original) | 50,53 M | No disponible | 5,372 % | 16,749 % | No disponible | Hugging Face |
| Paxa PoopeyASR-50M INT8 | 50,53 M | No disponible | 5,375 % | 16,692 % | No disponible | Hugging Face |
| S4X-RPQ v1.1 3,0 bpw | 50,53 M | No disponible | 5,542 % | 17,236 % | CC BY-SA 4.0 (pesos) | Hugging Face |
| S4X-RPQ v1.1 4,0 bpw (este modelo) | 50,53 M | No disponible | 5,437 % | 16,865 % | CC BY-SA 4.0 (pesos) | Hugging Face |

No se dispone de información sobre otros modelos ASR tailandeses comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación mínima pero medible: +0,065 % de CER en TVSpeech, +0,116 % en LOTUSDIS lav123 y +0,190 % en LOTUSDIS con123 respecto a FP32.
- El WER en inglés de FLEURS (20,563 %) es notablemente superior a la CER en tailandés, lo que sugiere un rendimiento inferior en inglés.
- La licencia CC BY-SA 4.0 de los pesos es una licencia share-alike: los modelos derivados deben compartirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- Los scripts de inferencia son Apache-2.0, pero los pesos conservan la licencia CC BY-SA 4.0.
- No se dispone de información sobre sesgos, riesgo de alucinación o cobertura dialéctica del modelo base.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.
- El checkpoint está verificado camuflado en cuanto a fidelidad numérica, pero no se han publicado requisitos oficiales de hardware ni guías de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-4.0bpw
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper del modelo base (arXiv): https://arxiv.org/abs/2612.05198
- Repositorio de especificación S4X y kernels: https://github.com/palmfuture/s4x
- Variante 2,5 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/palmfuture/paxa-poopeyasr-50m-S4X-RPQ-v1.1-3.0bpw
