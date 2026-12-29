# redeian/capy-nano-tts

## Resumen

Capy Nano TTS v0.2.5 es un modelo de sintesis de voz (text-to-speech) desarrollado por redeian, orientado a la conversion de texto a audio en tailandes con soporte de cambios de codigo a ingles (code-switch th/en). Su rasgo diferencial es el despliegue en CPU y dispositivos de borde (edge): el grafo ONNX en streaming cuantizado en INT8_MIN ocupa 992.441 bytes (0,992 MB) y no requiere GPU, lo que lo hace adecuado para entornos con recursos muy limitados.

El modelo genera audio mono a 24 kHz con dos voces seleccionables (`clean_male`, voz por defecto en la demo web, y `clean_female`), cada una representada por un vector de 224 valores float32 de apenas 896 bytes. El checkpoint PyTorch de referencia contiene 804.671 parametros en la exportacion de dos voces, lo que sitúa al modelo en la categoria de los TTS ultra-ligeros.

Es relevante ahora porque cubre un nicho concreto de TTS en tailandes, un idioma con relativamente poca oferta open source, y lo hace con licencia Apache 2.0, un formato ONNX Runtime portable, soporte de streaming por chunks y un paquete offline completo con demo en navegador. La evaluacion se ha hecho con un proxy ASR (Pruksa-Stream) sobre 16 prompts retenidos y 3 prompts largos, con CER medio de 0,0325 y 0,2704 respectivamente en la configuracion INT8_MIN enviada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal secuencial con estado (grafo ONNX en streaming con tensores de estado `enc_kv`, `dec_kv`, `enc_pos`, `dec_pos`, `stem_buf`, `conv_buf`, `phase_state`, `ola_tail`, `noise_pos`); arquitectura base no detallada por el autor |
| Parametros totales | 804.671 (exportacion PyTorch de dos voces); modelo ONNX INT8_MIN de 0,992 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por ventanas de chunks: `chunk_init=36`, `chunk_step=8`, lookahead de 8 ids de fonema) |
| Tipos de cuantizacion | INT8_MIN (perrow), FP32 ONNX, FP32 PyTorch |
| Idiomas soportados | tailandes (th) e ingles (en), con code-switch th/en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (streaming), PyTorch `.pt`, vectores de voz `.bin` (float32), `vocab.json`, `prompt_ids.json` |

## Arquitectura y entrenamiento

El autor publica un grafo ONNX en streaming con estado explicito: el modelo mantiene tensores como `enc_kv` y `dec_kv` (claves y valores de encoder/decoder), posiciones (`enc_pos`, `dec_pos`), buffers de convolucion y estado de fase, ademas de un buffer OLA y una posicion de ruido. Esto sugiere una arquitectura autoregresiva o semi-autorregresiva con atencion cacheada y un vocoder integrado, aunque la ficha no detalla el tipo exacto de transformer o red. La inferencia se realiza por chunks con `chunk_init=36` y incrementos de 8, con un lookahead de 8 ids de fonema; el autor advierte que `chunk_init=8` empeora notablemente la calidad.

No se han publicado detalles del numero de tokens de entrenamiento, composicion exacta del dataset ni si hubo RLHF o DPO. La unica referencia a datos es el dataset `pythainlp/MakHamTTS-dataset`, lo que indica un entrenamiento en tailandes sobre MakHamTTS con posible añadido de datos en ingles para el code-switching. El modelo se exporta a ONNX Runtime Web 1.20.1 para ejecucion en navegador y en CPU. La version evaluada es la "B3 female HF -8 dB + INT8_MIN"; el autor indica que la variante B4 (-10 dB) fue rechazada por su mayor CER en prompts largos (0,3042 frente a 0,2635 de B3 en FP32).

## Capacidades

- Generacion de voz en tailandes a 24 kHz mono con dos voces (`clean_male` por defecto, `clean_female`).
- Soporte de code-switch tailandes/ingles dentro de una misma locucion.
- Streaming por chunks con estado persistente, pensado para inferencia incremental en CPU y navegador.
- Ejecucion offline sin GPU mediante ONNX Runtime (escritorio, movil o web con ONNX Runtime Web).
- Entrada basada en ids de fonema (vocabulario de 179 simbolos, 115 fonemas en `vocab.json`), con pipeline G2P FastThaiG2P/misaki-js en el paquete offline.
- Presets de texto precomputados en `prompt_ids.json` (nueve presets SME) con fonemas separados para voz masculina y femenina.
- No dispone de tool calling, modo "thinking", vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Avisos y mensajes de cola en comercios y cajeros: los presets SME de `prompt_ids.json` permiten precomputar fonemas y activar la sintesis al instante en dispositivos de borde con CPU, sin conexion.
- Lectura de notificaciones en apps moviles tailandesas: el modelo de menos de 1 MB INT8 se integra en el cliente y sintetiza avisos en tailandes o en mezcla tailandes/ingles sin enviar texto a la nube.
- Asistentes de voz embebidos en IoT y kioscos: con 0,992 MB de grafo ONNX y estado por chunk, cabe en microcontroladores con ONNX Runtime o en browsers via ONNX Runtime Web 1.20.1.
- Accesibilidad en pantallas y webs tailandesas: la demo en navegador (`redeian.github.io/capy-nano-tts`) y el paquete offline muestran como homologante de lectura en tiempo real sin servidor.
- Contenido educativo con terminos tecnicos en ingles: el soporte de code-switch th/en permite leer frases como "open file" o "CPU" dentro de narraciones en tailandes sin cambiar de voz.
- Prototipado de narracion para audiolibros y tutoriales en tailandes: dos voces permiten alternar narrador y personaje en el mismo flujo con solo cambiar el vector de voz de 896 bytes.
- Evaluacion y benchmarking de ASR en tailandes: el modelo genera audio controlado con texto conocido, util para construir datasets de prueba de sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

Evaluacion con Pruksa-Stream ASR como proxy sobre 16 prompts retenidos (8 femeninos y 8 masculinos) y 3 prompts largos. El autor indica que no se reejecuto el benchmark completo de v0.2.4 para v0.2.5.

| Modelo | CER medio en 16 prompts retenidos | CER medio en 3 prompts largos |
|---|---:|---:|
| v0.2.4 base (PyTorch FP32) | 0,0333 | 0,2816 |
| B3 PyTorch FP32 | 0,0173 | 0,2635 |
| B3 ONNX FP32 (`chunk_init=36`) | 0,0269 | 0,2647 |
| B3 ONNX INT8 (`chunk_init=36`) | 0,0309 | 0,2726 |
| B3 ONNX INT8_MIN (enviado, `chunk_init=36`) | 0,0325 | 0,2704 |
| B4 (-10 dB, PyTorch) — rechazado | 0,0326 | 0,3042 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo TTS. No se han publicado mediciones de MOS (Mean Opinion Score) ni comparativas con otros TTS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el grafo INT8_MIN de 0,992 MB cabe en memoria RAM del orden de decenas de megabytes junto con ONNX Runtime.
- GPU recomendadas: no aplica; el autor disena y valida el modelo para `CPUExecutionProvider` con `intra_op_num_threads=2` e `inter_op_num_threads=1`.
- Cabe en GPU de consumo y en CPU de consumo sin problema; tambien en navegador mediante ONNX Runtime Web 1.20.1.
- Opciones de despliegue: ONNX Runtime (Python, C++, movil), ONNX Runtime Web en navegador, o el paquete offline del release de GitHub con `serve.py`. No es un pipeline de `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El diseno por chunks (`chunk_init=36`, `chunk_step=8`, lookahead de 8 ids) implica sintesis incremental, pero no se publican cifras de tiempo real factor (RTF).
- El checkpoint PyTorch `capy_nano_tts.pt` ocupa 3.625.815 bytes y puede ejecutarse en CPU para desarrollo.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos TTS en la informacion disponible. Los unicos puntos de comparacion internos son las variantes del propio modelo (v0.2.4 base, B3 FP32, B3 INT8, B3 INT8_MIN, B4) mostradas en la tabla de benchmarks. Los modelos TTS open source en tailandes son escasos y no se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que no se puede elaborar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La evaluacion se limita a 16 prompts retenidos y 3 prompts largos con un ASR proxy; no hay MOS ni pruebas con hablantes nativos reportadas.
- El CER en prompts largos (0,2704 en INT8_MIN) es notablemente alto, lo que indica degradacion en locuciones extensas; para textos largos conviene trocear o revisar la salida.
- La calidad depende criticamente de `chunk_init=36`; con `chunk_init=8` el autor advierte que empeora de forma perceptible.
- La cuantizacion INT8_MIN introduce una penalizacion de CER de aproximadamente 0,015 puntos frente a FP32 en los 16 prompts retenidos; si la calidad es critica, usar la variante FP32.
- Solo cubre tailandes e ingles con code-switch; no hay soporte de otros idiomas ni de voz clonada arbitraria (solo dos voces fijas).
- La entrada es por ids de fonema, no por texto crudo: es necesario preprocesar con un G2P (FastThaiG2P/misaki-js) compatible, y errores en el G2P se propagan al audio.
- Aunque la licencia es Apache 2.0, el modelo incluye datos derivados de `pythainlp/MakHamTTS-dataset`; conviene revisar los terminos del dataset antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo el 29 de diciembre de 2026; no hay historial de mantenimiento ni comunidad que valide su robustez en produccion.
- El campo `inference: false` en la model card indica que no funciona con la inferencia estandar de Hugging Face; requiere el runtime ONNX propio.

## Enlaces

- Hugging Face: https://huggingface.co/redeian/capy-nano-tts
- Demo en navegador: https://redeian.github.io/capy-nano-tts/
- Release GitHub con paquete offline: https://github.com/redeian/capy-nano-tts/releases/tag/v0.2.5
- Repositorio GitHub: https://github.com/redeian/capy-nano-tts
- Guia del modelo: `V025_B3_HF.md` (en el repositorio de Hugging Face)
- Model card extendida: `MODEL_CARD.md` (en el repositorio de Hugging Face)
- Dataset de entrenamiento: https://huggingface.co/datasets/pythainlp/MakHamTTS-dataset
