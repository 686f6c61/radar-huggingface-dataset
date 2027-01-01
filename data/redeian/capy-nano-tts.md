# redeian/capy-nano-tts

## Resumen

Capy Nano TTS v0.2.5 es un modelo de síntesis de voz (text-to-speech) orientado al tailandés, desarrollado por el usuario redeian, diseñado para ejecutarse en CPU y dispositivos de borde (edge) con un grafo ONNX en streaming de apenas 0,99 MB en cuantización INT8_MIN. Incluye dos voces predefinidas (`clean_male` como voz por defecto y `clean_female`) y genera audio mono a 24 kHz. El repositorio incluye además una versión más reciente, v0.3, con 647.000 parámetros y 1,9 MB, que añade inglés y tailandés con soporte de code-switching.

El problema que resuelve es la síntesis de voz offline de muy bajo coste computacional para tailandés, con soporte de cambio de idioma (code-switch) tailandés-inglés, pensado para entornos sin GPU y sin conexión. Su relevancia radica en el tamaño extremo del modelo (menos de 1 MB en ONNX INT8) y en el soporte de streaming incremental con estado persistente, lo que permite integrarlo en navegadores (ONNX Runtime Web) y en dispositivos con recursos muy limitados.

La arquitectura subyacente es un modelo de secuencia a secuencia con estado (encoder/decoder con memorias KV, buffers de convolución, estado de fase y solapamiento OLA), exportado a ONNX con cuantización INT8_MIN por fila. El checkpoint PyTorch B3 tiene 804.671 parámetros en la exportación de dos voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con estado (KV de encoder y decoder, buffers de convolución, estado de fase, OLA tail y noise_pos) exportado a ONNX en streaming |
| Parametros totales | 804.671 parámetros en la exportación de dos voces (checkpoint PyTorch B3); v0.3 declara 647.000 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS por fonemas; ventana de streaming con `chunk_init=36`, `chunk_step=8` y lookahead de 8 ids de fonema) |
| Tipos de cuantizacion | INT8_MIN por fila (grafo ONNX de 992.441 bytes); también FP32 en ONNX y PyTorch |
| Idiomas soportados | Tailandés (th) e inglés (en); v0.2.5 es tailandés primero con soporte de code-switch; v0.3 añade inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`capy_nano_tts_stream_int8_min_perrow.onnx`), PyTorch (`capy_nano_tts.pt`), vectores de voz en `.bin` (float32), vocabulario en JSON |

## Arquitectura y entrenamiento

El modelo es un sistema TTS neuronal con encoder y decoder recurrentes con estado explícito. El grafo ONNX en streaming mantiene tensores de estado entre pasos: `enc_kv`, `dec_kv`, `enc_pos`, `dec_pos`, `stem_buf`, `conv_buf`, `phase_state`, `ola_tail` y `noise_pos`. La síntesis se realiza por bloques: un bloque inicial de 36 fonemas (`chunk_init=36`) y bloques sucesivos de 8 fonemas (`chunk_step=8`), con un lookahead de 8 ids de fonema. El modelo trabaja sobre ids de fonema (vocabulario de 179 entradas, 115 símbolos de fonema) y una representación de voz de 224 dimensiones float32 por voz.

El entrenamiento se apoya en el dataset `pythainlp/MakHamTTS-dataset`. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con un proxy ASR denominado "Small Pruksa-Stream ASR" sobre 16 prompts retenidos (8 femeninos y 8 masculinos) y 3 prompts largos, usando CER (character error rate) como métrica. No se realizó una re-ejecución completa del benchmark de v0.2.4 para v0.2.5.

## Capacidades

- Generación de voz tailandesa a 24 kHz mono con dos voces seleccionables (`clean_male` por defecto y `clean_female`).
- Soporte de code-switching tailandés-inglés (etiqueta `code-switch`), relevante para texto tailandés con términos en inglés.
- Síntesis en streaming con estado persistente, adecuada para reproducción incremental y baja latencia.
- Ejecución offline en CPU y dispositivos de borde mediante ONNX Runtime (también ONNX Runtime Web 1.20.1 en navegador).
- Cuantización INT8_MIN que reduce el grafo a menos de 1 MB, permitiendo despliegue en entornos con memoria muy limitada.
- Nueve textos predefinidos de presets SME (`prompt_ids.json`) con ids de fonema precalculados para voz femenina y masculina.
- No es un pipeline de `transformers`; la interfaz es el grafo ONNX de streaming o la demo web.
- No se declaran capacidades de vision, audio de entrada, tool calling ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente por voz en tailandés: el modelo puede sintetizar respuestas en tiempo real en entornos de call center sin GPU, gracias a su ejecución en CPU con ONNX Runtime y a su tamaño inferior a 1 MB, lo que reduce costes de infraestructura.
- Anuncios y avisos en comercios y transporte público: integración en dispositivos de borde (reproductores, paneles, altavoces) que necesitan generar locuciones tailandesas offline con dos voces, sin depender de servicios en la nube.
- Demos web en navegador: la inclusión de ONNX Runtime Web y del paquete offline en la release de GitHub permite ejecutar la síntesis directamente en el navegador del usuario, útil para prototipos y pruebas de accesibilidad.
- Lectura de texto en aplicaciones móviles sin conexión: para apps de lectura, navegación o asistencia que requieren TTS tailandés en dispositivos con recursos limitados y sin acceso a red.
- Sistemas de megafonía y automatización industrial: avisos pregrabados dinámicos generados en el propio dispositivo, con la ventaja de no requerir conectividad ni almacenamiento de audio pregenerado.
- Investigación en TTS de bajo coste: como línea base reproducible (licencia Apache-2.0, grafo ONNX y checksums incluidos) para estudiar compresión INT8, streaming con estado y code-switching tailandés-inglés.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: los checksums SHA-256 y la configuración exacta de runtime permiten verificar que las actualizaciones del modelo no degradan la calidad (CER) en conjuntos fijos de prompts.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación con el proxy ASR "Small Pruksa-Stream" sobre 16 prompts retenidos y 3 prompts largos, con `chunk_init=36`.

| Modelo | CER medio (16 prompts retenidos) | CER medio (3 prompts largos) |
|---|---:|---:|
| v0.2.4 base (PyTorch FP32) | 0,0333 | 0,2816 |
| B3 PyTorch FP32 | 0,0173 | 0,2635 |
| B3 ONNX FP32 (chunk_init=36) | 0,0269 | 0,2647 |
| B3 ONNX INT8 (chunk_init=36) | 0,0309 | 0,2726 |
| B3 ONNX INT8_MIN (enviado, chunk_init=36) | 0,0325 | 0,2704 |
| B4 (-10 dB, PyTorch) rechazado | 0,0326 | 0,3042 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de LLM, ya que el modelo es un sistema TTS y no un modelo de lenguaje. La model card indica que no se re-ejecutó el benchmark completo de v0.2.4 para v0.2.5.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el grafo ONNX INT8_MIN ocupa 992.441 bytes (0,99 MB) y el checkpoint PyTorch B3 3.625.815 bytes (unos 3,6 MB). La memoria de trabajo depende de los tensores de estado del streaming, no cuantificada en la model card.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y edge. No se declara soporte de aceleración GPU en la documentación proporcionada.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 MB en ONNX), aunque no se documenta el rendimiento en GPU; el diseño apunta a CPU.
- Opciones de despliegue: ONNX Runtime (Python, con `onnxruntime`), ONNX Runtime Web 1.20.1 en navegador y el paquete offline de la release de GitHub. No es compatible con el pipeline `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Configuración de runtime recomendada: `intra_op_num_threads=2`, `inter_op_num_threads=1`, proveedor `CPUExecutionProvider`; `chunk_init=36` obligatorio para la calidad declarada (`chunk_init=8` es notablemente peor).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La model card únicamente compara variantes internas del propio modelo (v0.2.4 base, B3 PyTorch FP32, B3 ONNX FP32, B3 ONNX INT8, B3 ONNX INT8_MIN y B4 rechazado), cuyos resultados figuran en la sección de benchmarks.

| Modelo | Parametros | Contexto | CER (16 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Capy Nano TTS v0.2.5 (INT8_MIN) | 804.671 (exportación 2 voces) | No disponible | 0,0325 | Apache-2.0 | Hugging Face y GitHub release |
| Capy Nano TTS v0.3 | 647.000 | No disponible | No disponible (test de escucha en curso) | Apache-2.0 (heredada del repositorio) | Hugging Face (`capy/model.bin`) |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está orientado al tailandés; el soporte de inglés en v0.2.5 se limita al code-switching y la calidad en inglés no está cuantificada en la model card.
- El CER en prompts largos es alto (0,2704 en el conjunto de 3 prompts largos), lo que indica degradación en secuencias extensas.
- La evaluación se basa en un proxy ASR ("Small Pruksa-Stream") con solo 16 prompts retenidos y 3 largos; no sustituye a una evaluación perceptual completa, y no se re-ejecutó el benchmark completo de v0.2.4.
- `chunk_init=36` es obligatorio para la calidad declarada; usar `chunk_init=8` empeora notablemente el resultado.
- No es un pipeline de `transformers`; requiere integración manual con ONNX Runtime y gestión explícita de los tensores de estado.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un TTS, el riesgo principal es la mala pronunciación o la distorsión de audio más que la generación de contenido falso.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; no se declaran restricciones adicionales.
- La versión v0.3 está en el repositorio con un test de escucha aún en curso, por lo que su calidad no está validada.
- El repositorio figura con 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente (creado el 29 de diciembre de 2026) y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/redeian/capy-nano-tts
- Demo en navegador: https://redeian.github.io/capy-nano-tts/
- Release v0.2.5 en GitHub: https://github.com/redeian/capy-nano-tts/releases/tag/v0.2.5
- Test de escucha v0.3: https://redeian.github.io/capy-nano-tts/listen/
- Model card v0.3: https://huggingface.co/redeian/capy-nano-tts/blob/main/v0.3/MODEL_CARD.md
- Avisos v0.3: https://huggingface.co/redeian/capy-nano-tts/blob/main/v0.3/NOTICE.md
- Guía del modelo: https://huggingface.co/redeian/capy-nano-tts/blob/main/V025_B3_HF.md
- Model card: https://huggingface.co/redeian/capy-nano-tts/blob/main/MODEL_CARD.md
- Dataset: https://huggingface.co/datasets/pythainlp/MakHamTTS-dataset
