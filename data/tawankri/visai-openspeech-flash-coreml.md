# tawankri/visai-openspeech-flash-coreml

## Resumen

VISAI OpenSpeech flash-coreml es un paquete de conversion a formato Core ML de dos modelos de reconocimiento automatico del habla (ASR) en tailandes desarrollados por VISAI AI: una variante en streaming y otra offline, ambas bajo la familia "flash-preview". Este repositorio, publicado por el usuario tawankri, no entrena ni ajusta pesos: unicamente transforma los grafos originales (ONNX) en ML Programs de Core ML con computo FP16 y una variante opcional de pesos INT8 por canal, ademas de exportaciones auxiliares a ONNX para el frontend y las mascaras.

La relevancia del paquete es practica: permite ejecutar ASR en tailandes directamente sobre la Apple Neural Engine (ANE) de los Mac con Apple Silicon, con la mayor parte de las operaciones (98,7-98,8 %) colocadas en el acelerador neuronal. Segun las mediciones del autor en un MacBook Air M1 de 8 GB, la variante offline con decodificador de atencion alcanza un RTF de 0,083 con pesos INT8, y el CTC offline baja hasta RTF 0,005, con un CER que se mantiene dentro de 0,1 puntos del referencia en CPU.

La ficha describe los artefactos incluidos (encoders, decoders, frontend, tokenizer y utilidades), las metricas reportadas y las condiciones de licencia CC BY-SA 4.0 heredadas del modelo base, con la atribucion obligatoria a VISAI AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza CTC y decodificador de atencion (AED) opcional; conversion a Core ML ML Programs |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 30 s en modo offline; en streaming, chunks de 1, 5 y 14 (look-ahead 0 / 320 / 1040 ms) |
| Tipos de cuantizacion | FP16 (computo) e INT8 por canal (pesos, variante opcional); frontend en FP32 ONNX |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML `.mlpackage`, ONNX auxiliares, `.npy` para embeddings, SentencePiece (`.model`) |
| Tamano del repositorio | 2,2 GB |
| Cache de auto-atencion | 256 posiciones fijas |
| Cobertura de cross-attention | 376 frames de encoder (30 s) |
| Capas del decodificador | 6 |
| Prompt del decodificador | 7 tokens (ejecutado como 7 llamadas step) |

## Arquitectura y entrenamiento

El modelo subyacente es un sistema ASR hibrido con dos cabezas posibles: un encoder transformer con salida CTC y un decodificador de atencion (AED) que consume las representaciones del encoder mediante cross-attention. La conversion a Core ML fija las formas de los grafos: el cache de auto-atencion tiene 256 ranuras, la cross-attention cubre 376 frames de encoder (equivalentes a 30 s de audio) y cada paso del decodificador devuelve la nueva fila K/V de cada una de las 6 capas, que el host escribe en su propio cache y enmascara con valores de -1e4 en las ranuras no usadas. El argmax codicioso se calcula dentro del grafo.

No se ha realizado ningun reentrenamiento ni ajuste fino: el autor indica explicitamente que es "una conversion de formato unicamente". Los cambios aplicados son la conversion de grafo a ML Programs, el computo en FP16 y una variante INT8 por canal para los pesos. Los embeddings de token y posicion se entregan como ficheros `.npy` que el host suma, de modo que el grafo step no contiene gathers enteros. El frontend, las mascaras y las tablas RoPE se exportan como grafos ONNX auxiliares para CPU. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original.

## Capacidades

- Reconocimiento automatico del habla en tailandes, en dos modos: streaming (chunks de 1, 5 y 14, con look-ahead de 0, 320 y 1040 ms) y offline (ventanas de 30 s).
- Decodificacion CTC pura o con decodificador de atencion (AED) autorregresivo con cache KV.
- Decodificacion codiciosa integrada en el grafo (argmax interno).
- Ejecucion acelerada en Apple Neural Engine con FP16 e INT8 por canal, con mas del 98 % de operaciones en la ANE.
- Inferencia end-to-end de ejemplo incluida en `example.py` para CTC o AED, streaming u offline.
- Tokenizacion SentencePiece incluida en el repositorio.
- No soporta tool calling, agentes, vision, audio de entrada mas alla del propio ASR, ni capacidades multilingues fuera del tailandes.

## Casos de uso

- Transcripcion de reuniones y notas de voz en tailandes en Mac: el modo offline con AED procesa ventanas de 30 s con un CER de 6,39 en FLEURS-th completo y RTF de 0,083 con INT8, adecuado para procesar grabaciones en lote en un portatil.
- Subtitulado casi en tiempo real en tailandes: el modo streaming c5 (look-ahead de 320 ms) con decodificador de atencion logra RTF 0,177-0,200 en un M1, suficiente para generar subtitulos con latencia controlada en aplicaciones nativas de macOS.
- Dictado por voz en aplicaciones macOS: la integracion via Core ML permite invocar el encoder y el decoder step a step desde Swift, manteniendo el cache KV en el host y evitando dependencias de Python en produccion.
- Transcripcion de archivos largos por lotes: el CTC offline en ANE alcanza RTF 0,005 con CER 8,84, por lo que dividir el audio en ventanas de 30 s y encadenar inferencias resulta viable para grandes volumenes en hardware de consumo.
- Investigacion y evaluacion de ASR tailandes: el repositorio incluye `results/cpu_ref_full.csv` con CER sobre FLEURS-th completo y LOTUSDIS, lo que facilita reproducir y comparar resultados con las cifras oficiales de VISAI.
- Despliegue en dispositivos Apple sin GPU dedicada: con un footprint maximo de 289-317 MB en el decodificador AED y 326-443 MB en CTC, el modelo cabe en Macs de 8 GB y en entornos con memoria limitada.
- Prototipado rapido con `example.py`: permite validar las cuatro combinaciones (CTC/AED, streaming/offline) antes de integrar los `.mlpackage` en una app.

## Benchmarks y rendimiento

MacBook Air M1 (8 GB), subconjunto FLEURS-th 100 (1171 s de audio), CER tras normalizacion estilo VISAI. Decodificador de atencion:

| Modo | Backend | CER | ΔCER vs CPU | RTF | ms/token | Footprint MB | ANE % |
|---|---|---|---|---|---|---|---|
| streaming c5 + dec | CPU fp32 (ONNX Runtime) | 8,50 | – | 0,692 | 64,7 | 2221 | – |
| streaming c5 + dec | ANE Core ML FP16 | 8,59 | +0,09 | 0,200 | 52,5 | 301 | 98,81 |
| streaming c5 + dec | ANE FP16 + INT8 | 8,56 | +0,06 | 0,177 | 48,9 | 289 | 98,81 |
| offline + dec | CPU fp32 (ONNX Runtime) | 8,58 | – | 0,166 | 19,8 | 2038 | – |
| offline + dec | ANE Core ML FP16 | 8,63 | +0,05 | 0,131 | 42,3 | 317 | 98,74 |
| offline + dec | ANE FP16 + INT8 | 8,59 | +0,01 | 0,083 | 26,6 | 312 | 98,74 |

Solo CTC en Mac:

| Modo | Backend | CER | RTF | RSS MB | ANE % |
|---|---|---|---|---|---|
| streaming c5 (320 ms) | CPU fp32 | 10,30 | 0,364 | 1160 | – |
| streaming c5 (320 ms) | ANE FP16 / INT8 | 10,34 / 10,30 | 0,069 / 0,046 | 594 / 326 | 98,8 |
| offline | CPU fp32 | 8,84 | 0,079 | 1189 | – |
| offline | ANE FP16 / INT8 | 8,84 / 8,85 | 0,005 / 0,005 | 687 / 443 | 98,7 |

FLEURS-th completo (1021 clips) frente a las cifras oficiales:

| Modo | CPU fp32 (grafos origen) | Tarjeta oficial |
|---|---|---|
| streaming 320 ms (c5), CTC | 8,55 | no disponible |
| streaming 320 ms (c5), AED | 7,37 | 7,63 (Normal) |
| offline, CTC | 7,13 | no disponible |
| offline, AED | 6,39 | 6,66 (Normal) |

El autor senala que las cifras de velocidad son conservadoras porque el Mac estaba bajo presion de swap, y que el paso del decodificador esta limitado por E/S al copiar el cache KV dentro y fuera de Core ML en cada token.

## Requisitos de hardware

- VRAM/footprint: 289-317 MB en el decodificador AED (FP16/INT8) y 326-443 MB en CTC con INT8; el referencia CPU fp32 llega a 2038-2221 MB.
- GPU recomendadas: no aplica GPU discreta; el objetivo es la Apple Neural Engine de los chips Apple Silicon (M1 en adelante).
- Cabe en hardware de consumo: si, validado en un MacBook Air M1 de 8 GB.
- Opciones de despliegue: Core ML (ML Programs) con `coremltools` y ejecucion nativa en macOS/iOS; los grafos auxiliares y el frontend se ejecutan via ONNX Runtime en CPU.
- Latencia y throughput: RTF 0,005 (CTC offline INT8), 0,046-0,069 (CTC streaming c5 INT8), 0,083 (offline AED INT8) y 0,177 (streaming c5 AED INT8); 26,6-52,5 ms por token en el decodificador.

## Comparativa con modelos similares

| Modelo | Idioma | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISAI OpenSpeech flash-coreml (este) | tailandes | no disponible | 30 s offline; chunks 1/5/14 streaming | CC BY-SA 4.0 | Core ML en HF |
| VISAI-AI/visai-openspeech-offline-flash-preview | tailandes | no disponible | 30 s | CC BY-SA 4.0 | ONNX/original en HF |
| VISAI-AI/visai-openspeech-streaming-flash-preview | tailandes | no disponible | streaming | CC BY-SA 4.0 | ONNX/original en HF |
| Whisper (variantes multilingues) | multilingue (incluye th) | 39M-1,55B | 30 s | MIT | multiple (PyTorch, GGUF, Core ML) |

La comparacion con Whisper es generica: no se dispone de cifras de CER de Whisper sobre FLEURS-th en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Solo tailandes: no soporta otros idiomas ni cambio de idioma en inferencia.
- Es una conversion de formato: cualquier sesgo o limitacion del modelo original de VISAI AI se hereda sin cambios.
- Riesgo de alucinacion y transcripciones vacias: en streaming, 3 de los 1021 clips de FLEURS-th produjeron transcripcion vacia.
- Licencia CC BY-SA 4.0: obliga a atribucion a VISAI AI y a compartir las adaptaciones bajo la misma licencia; revisar compatibilidad antes de uso comercial propietario.
- Dependencia de Apple Silicon: el rendimiento reportado se limita a la ANE; en CPU el RTF sube hasta 0,692 (streaming AED) y el footprint supera los 2 GB.
- El paso del decodificador esta limitado por E/S (copia del cache KV en cada token), lo que penaliza la latencia frente a una implementacion con cache residente.
- Formas fijas: cache de 256 posiciones y cross-attention de 376 frames; no admite secuencias mas largas sin rediseno del grafo.
- Mediciones de velocidad tomadas bajo presion de swap; no deben interpretarse como maximos del hardware.
- Las cifras oficiales de VISAI usan una normalizacion de texto que puede diferir de la del autor, lo que afecta a la comparacion de CER.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tawankri/visai-openspeech-flash-coreml
- Modelo base streaming: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- Modelo base offline: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
