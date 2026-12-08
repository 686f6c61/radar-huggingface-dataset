# saynaai/doom-v1

## Resumen

Doom v1 es un front-end de audio en tiempo real a 16 kHz desarrollado por Sayna AI, orientado a agentes de voz, pipelines de videoconferencia y aplicaciones de audio en el navegador o en el borde. Se distribuye como un paquete de modelos ONNX que resuelve cinco tareas sobre la misma señal: reduccion de ruido (modo reunion), aislamiento de hablante objetivo (modo agente), deteccion de actividad de voz (VAD), diarizacion e identificacion de hablantes, y deteccion de fin de turno conversacional.

El diseno es estrictamente causal, con 0 ms de lookahead, una latencia de solapamiento STFT de 22 ms y un tamano de bloque de streaming de 40 ms (640 muestras). Combina un modelo de enhancement y extraccion de hablante objetivo de 11,01 M de parametros que opera sobre STFT compleja, un codificador de huella de voz de 1,98 M de parametros, y un tronco de contexto de 100,07 M de parametros derivado de nvidia/Nemotron-3-Diarization que alimenta las cabezas de VAD, diarizacion y fin de turno.

La relevancia actual radica en que todo el conjunto se ejecuta en CPU estandar mediante onnxruntime o directamente en el navegador con onnxruntime-web (WASM), sin necesidad de GPU, y expone estados recurrentes como entradas y salidas ONNX explicitas, lo que facilita su despliegue en Python, C++, Rust, Go, Swift o WebAssembly. El repositorio ocupa 0,6 GB y la licencia combina Apache 2.0 con OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: STFT compleja con Band-Split Transformer y TCN dilatado causal (TSE/denoiser); CNN multi-escala con attentive statistics pooling (codificador de voz); Transformer RoPE de 31 capas (tronco de contexto) |
| Parametros totales | 113,06 M aproximados (11,01 M + 1,98 M + 100,07 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana asincrona de 10 s con paso de 640 ms en el tronco; cache KV deslizante de 96 frames (960 ms) en el TSE; 8 slots de hablante persistentes |
| Tipos de cuantizacion | Variante int8 con proyecciones lineales del tronco en QInt8 dinamico (106,3 MB) y salidas VAD, diarizacion, fin de turno y subpixel en FP32; variante FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 y OpenMDW 1.1 (other) |
| Formato de pesos | ONNX, con arrays de frontend en NumPy (.npz) y JSON |

## Arquitectura y entrenamiento

El flujo de senal parte de PCM mono a 16 kHz en bloques de 40 ms. El frontend calcula una STFT de 512 puntos (ventana de 32 ms, hop de 10 ms, 257 bins complejos) para el enhancement y el codificado de voz, ademas de un log-Mel de 128 bins con pre-enfasis de 0,97 para el tronco de contexto. Los arrays exactos de filterbank y ventana se distribuyen en formato NumPy y JSON para garantizar que Python y WebAssembly produzcan caracteristicas identicas.

El bloque TSE y denoiser (11,01 M) procesa cuatro frames STFT por llamada a traves de 31 sub-bandas con 8 capas de Band-Split Transformer y TCN dilatado causal (d_model de 256, 4 cabezas de atencion, cache KV de 96 frames, padding TCN de [4, 8, 16, 32, 64, 128, 4, 8]). Aplica un deep filter complejo de 3 taps para reconstruir voz limpia y emite una puntuacion de actividad del hablante primario a 10 ms y una estimacion continua de ancho de banda espectral que distingue telefonia de 8 kHz de voz completa a 16 kHz. Sus 29 tensores de estado recurrente se pasan explicitamente como entradas y salidas ONNX.

El codificador de huella de voz (1,98 M) opera en la banda de 0-4 kHz sobre 129 bins STFT complejos y produce un embedding L2-normalizado de 256 dimensiones, lo que mantiene la consistencia entre grabaciones telefonicas de banda estrecha y microfonos de banda ancha. El tronco de contexto (100,07 M) es un Transformer RoPE de 31 capas (d_model de 512, 8 cabezas) derivado de nvidia/Nemotron-3-Diarization, con adaptacion a voz de banda ancha integrada en los pesos de proyeccion de atencion en el momento del export. Las caracteristicas se apilan 8x (pasos de 80 ms) y se reescalan a 10 ms (192 dimensiones) mediante una capa subpixel para las cabezas de VAD de 3 clases (963 parametros), diarizacion de 8 hablantes (38,6 K) y fin de turno (843,4 K), que fusiona taps intermedios de las capas 15, 23 y 30 con dinamicas de VAD y cambio de hablante. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Reduccion de ruido en modo reunion: suprime ruido de fondo, conversacion de sala e interferencia estacionaria preservando a todos los hablantes activos.
- Aislamiento de hablante objetivo en modo agente: aisla un hablante primario mediante bloqueo automatico de campo cercano o una huella de voz enrolada de 256 dimensiones.
- Deteccion de actividad de voz: posteriores de 3 clases [silencio, habla, solapamiento] a 10 ms y puntuacion de actividad del hablante primario a 10 ms.
- Identificacion y diarizacion de hablantes: hasta 8 slots persistentes con resolucion de 10 ms y exposicion del embedding L2-normalizado de 256 dimensiones del hablante bloqueado.
- Deteccion de fin de turno: probabilidad de fin de turno conversacional a partir de contexto acustico multicapa y dinamicas de cambio de hablante.
- Estimacion de ancho de banda espectral: distingue audio telefonico de 8 kHz de voz completa a 16 kHz.
- Ejecucion en CPU y en navegador: compatible con onnxruntime y onnxruntime-web (WASM), sin GPU.
- Despliegue multi-lenguaje: estados recurrentes explicitos que permiten integracion en Python, C++, Rust, Go, Swift y WebAssembly.
- No se documentan en la informacion disponible capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes multi-paso; el modelo es exclusivamente de audio.

## Casos de uso

- Agentes de voz en tiempo real: el modelo actua como front-end causal con 0 ms de lookahead y bloques de 40 ms, aislando al hablante primario y detectando el fin de turno para que el agente sepa cuando responder sin cortar al usuario.
- Videoconferencia y reuniones: el modo reunion suprime ruido de sala y conversacion de fondo manteniendo intactos a todos los hablantes activos, adecuado para pipelines de conferencia que necesitan limpieza de senal en CPU.
- Diarizacion en transcripcion: los 8 slots de hablante con resolucion de 10 ms y el embedding de 256 dimensiones permiten etiquetar quien habla en cada momento dentro de pipelines de transcripcion y actas automaticas.
- Deteccion de turno en asistentes conversacionales: la probabilidad de fin de turno combinada con dinamicas de cambio de hablante mejora la gestion de interrupciones y solapamientos en dialogos multi-turno.
- Aplicaciones de audio en navegador: la demo en WebAssembly con onnxruntime-web demuestra que el modelo puede ejecutarse 100% en el cliente, util para herramientas de prueba de microfono, grabacion y edicion sin servidor.
- Telefonia y centros de contacto: la estimacion de ancho de banda espectral distingue audio de 8 kHz de 16 kHz, lo que permite adaptar el procesamiento a llamadas telefonicas y a microfonos de banda ancha con el mismo codificador de voz.
- Dispositivos de borde sin GPU: al ejecutarse en CPU estandar con ONNX, encaja en equipos embebidos, portatiles y servidores sin acelerador para procesamiento de audio en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecucion en CPU sin GPU. El paquete completo ocupa 0,6 GB y la variante int8 del tronco pesa 106,3 MB.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU compatible con onnxruntime podria usarse, pero no es el objetivo del diseno.
- Cabe en GPU de consumo: si, aunque el caso de uso previsto es CPU y navegador.
- Opciones de despliegue: onnxruntime (Python, C++, Rust, Go, Swift) y onnxruntime-web (WASM) en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0 ms de lookahead, 22 ms de latencia de solapamiento STFT y bloques de streaming de 40 ms (640 muestras); no se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el tronco de contexto deriva de nvidia/Nemotron-3-Diarization, pero no se han publicado metricas comparativas en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Ejecucion en CPU/navegador |
|---|---|---|---|---|
| Doom v1 | 113,06 M aproximados | Ventana de 10 s, cache KV de 960 ms | Apache 2.0 y OpenMDW 1.1 | Si (onnxruntime y WASM) |
| nvidia/Nemotron-3-Diarization | No disponible | No disponible | No disponible | No disponible |
| Alternativas de enhancement y diarizacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- El modelo es exclusivamente de audio: no genera texto, codigo ni realiza razonamiento simbolico.
- La licencia combina Apache 2.0 y OpenMDW 1.1; es necesario revisar THIRD_PARTY_NOTICES.md antes de un uso comercial, ya que parte del codigo o pesos puede estar sujeto a condiciones adicionales.
- La diarizacion esta limitada a 8 slots de hablante persistentes; escenarios con mas hablantes simultaneos pueden degradarse.
- El tronco de contexto opera con una ventana asincrona de 10 s y pasos de 640 ms, por lo que la deteccion de fin de turno y la diarizacion no son estrictamente instantaneas.
- No se han publicado resultados de benchmarks ni evaluaciones independientes en la informacion disponible, lo que limita la validacion objetiva del rendimiento.
- No se documentan sesgos conocidos ni tasas de error en la informacion proporcionada.
- Al ser un modelo causal sin lookahead, puede haber compromisos entre latencia y calidad de enhancement en comparacion con modelos no causales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saynaai/doom-v1
- Demo interactiva en el navegador: https://huggingface.co/spaces/saynaai/doom-v1
- Perfil del autor: https://huggingface.co/saynaai
- Avisos de terceros y licencia: https://huggingface.co/saynaai/doom-v1/blob/main/THIRD_PARTY_NOTICES.md
- Paper de referencia: arxiv:2611.12246
