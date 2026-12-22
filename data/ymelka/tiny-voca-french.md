# ymelka/tiny-voca-french

## Resumen

tiny-voca-french (v2) es un modelo de síntesis de voz (text-to-speech) en francés desarrollado por el usuario ymelka sobre el framework tiny-voca. Se trata de un modelo muy compacto, con 2.530.726 parámetros, diseñado para inferencia en entornos con recursos muy limitados: la model card reporta unos 265× tiempo real en un único hilo de CPU con ONNX y unos 21× tiempo real en JavaScript puro con GGUF Q8_0 de 6,1 MB, sin WASM ni librerías externas.

La versión v2 sustituye el modelo cepstral de 4,53 M parámetros de v1 por una arquitectura asimétrica Tier 2 con un vocoder armónico de FIR espectral denominado `pulse_vocos` (2,53 M parámetros, un 44 % menos). Se entrenó desde cero durante 115.000 pasos sobre 55,6 horas de habla francesa en una NVIDIA L4 en bf16, sin pesos preentrenados. Ofrece cinco voces (F1, M1, GF2, NM y SW) y salida mono a 24 kHz.

Su relevancia radica en la combinación de tamaño mínimo, licencia Apache-2.0 y despliegue en navegador o dispositivos sin GPU, lo que lo hace adecuado para TTS embebido en francés donde los modelos convencionales de cientos de millones de parámetros resultan inviables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tier 2 asimétrica con vocoder `pulse_vocos` (FIR espectral armónico); `synth_fft=512`, `synth_hop=128`, `vocos_band=[8, 42]` |
| Parametros totales | 2.530.726 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX), INT8 dinámico (ONNX, tronco por canal; cabezas y DSP en FP32), GGML Q8_0 (GGUF) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17), GGUF v3 |
| Voces | F1 (femenina), M1 (masculina), GF2 (femenina), NM (masculina), SW (femenina) |
| Frecuencia de salida | 24 kHz mono |
| Entrada | Texto convertido a fonemas con eSpeak NG 1.51 (`fr`) y reglas francesas v3 |
| Entrenamiento | 115.000 pasos desde cero, 55,6 h de habla francesa, 1 × NVIDIA L4, bf16 |
| Pesos preentrenados | Ninguno |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura asimétrica Tier 2 que sustituye el enfoque cepstral de v1 por un vocoder `pulse_vocos` basado en FIR espectral armónico, con parámetros de síntesis `synth_fft=512`, `synth_hop=128` y `vocos_band=[8, 42]`. Según la model card, este cambio elimina el zumbido en voces graves (70–105 Hz) que afectaba a las voces M1 y NM en la versión anterior. El modelo no es un transformer generativo de texto: es un sistema TTS que recibe fonemas y produce audio.

El entrenamiento se realizó íntegramente desde cero (sin pesos preentrenados) durante 115.000 pasos sobre 55,6 horas de habla francesa, con una única NVIDIA L4 en precisión bf16. Las voces F1, M1, GF2 y NM son sintéticas, diseñadas a partir de descripciones textuales (Qwen3-TTS y Gemini TTS), mientras que SW se aprendió de grabaciones de estudio de un hablante real procedente de la base SIWIS French Speech Synthesis Database (CC BY 4.0). No se menciona uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en francés a partir de texto, con conversión previa a fonemas mediante eSpeak NG 1.51 y reglas francesas v3.
- Cinco voces diferenciadas: tres femeninas (F1, GF2, SW) y dos masculinas (M1, NM).
- Control de velocidad de habla (`--speed`), desplazamiento de tono (`--pitch-shift`, en escala log F0) y rango de tono (`--pitch-range`).
- Salida de audio mono a 24 kHz.
- Inferencia en CPU muy rápida: aproximadamente 265× tiempo real en un hilo y 450× en cuatro hilos con ONNX; aproximadamente 21× tiempo real en JavaScript puro con GGUF Q8_0.
- Ejecución en navegador mediante la demo de Hugging Face Spaces.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües más allá del francés.

## Casos de uso

- Lectura de notificaciones y avisos en aplicaciones web en francés: el modelo puede sintetizar mensajes cortos en el navegador con el GGUF Q8_0 de 6,1 MB en JavaScript puro, sin WASM ni dependencias externas, lo que permite integrarlo en frontends ligeros.
- Asistentes de voz embebidos en dispositivos sin GPU: al ejecutarse a ~265× tiempo real en un solo hilo de CPU con ONNX, es viable en Raspberry Pi o dispositivos IoT que necesiten respuestas habladas en francés.
- Accesibilidad para personas con discapacidad visual: conversión de contenido textual (artículos, correos, documentación) a audio en francés con cinco voces seleccionables según preferencia del usuario.
- Sistemas de megafonía y anuncios automatizados: generación de avisos pregrabados en transporte, comercio o industria donde se requiere baja latencia y no se justifica un modelo grande.
- Prototipado de interfaces conversacionales en francés: permite iterar sobre guiones de voz y variaciones de tono y velocidad sin coste de GPU, gracias a los controles `--speed`, `--pitch-shift` y `--pitch-range`.
- Generación de audiolibros o pódcasts de bajo coste: la velocidad de ~450× tiempo real en cuatro hilos permite procesar horas de texto en minutos en una CPU convencional.
- Pruebas de localización y doblaje sintético: las voces sintéticas F1, M1, GF2 y NM no imitan a personas reales, lo que reduce riesgos de derechos de imagen en materiales de demostración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta métricas de rendimiento de inferencia: ~265× tiempo real en 1 hilo de CPU y ~450× en 4 hilos con ONNX, y ~21× tiempo real en JavaScript puro con GGUF Q8_0. No se proporcionan métricas de calidad subjetiva (MOS) ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU. Con 2,53 M parámetros, los pesos ocupan entre 5,83 MB (ONNX INT8) y 12,72 MB (ONNX FP32).
- GPU recomendadas: no se requiere GPU. El entrenamiento se realizó en una NVIDIA L4, pero la inferencia está optimizada para CPU.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; el tamaño de pesos es inferior a 13 MB en todos los formatos.
- Opciones de despliegue: PyTorch (`tiny_voca.infer`), ONNX Runtime (FP32 o INT8), GGUF v3 con JavaScript puro (sin WASM), y demo en Hugging Face Spaces.
- Latencia y throughput: ~265× tiempo real en 1 hilo de CPU y ~450× en 4 hilos (ONNX); ~21× tiempo real en JavaScript puro (GGUF Q8_0). Requiere eSpeak NG 1.51 instalado para la fonemización.
- Repo de 0,1 GB; ficheros individuales: `tiny-voca-french.pt` 10,18 MB, `onnx/model.onnx` 12,72 MB, `onnx/model_int8.onnx` 5,83 MB, `gguf/tiny-voca-french-f32.gguf` 10,14 MB, `gguf/tiny-voca-french-q8_0.gguf` 6,09 MB.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la información proporcionada. A continuación se comparan únicamente características estructurales conocidas de la ficha:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tiny-voca-french v2 | 2,53 M | no aplica (TTS) | Apache-2.0 | PyTorch, ONNX, GGUF | Francés, 5 voces, 24 kHz, CPU/navegador |
| tiny-voca-french v1 | 4,53 M | no aplica (TTS) | Apache-2.0 | PyTorch (revisión `v1`) | Modelo cepstral anterior; zumbido en voces graves |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos TTS en la información disponible |

## Limitaciones y advertencias

- Solo soporta francés; no hay capacidades multilingües.
- Requiere eSpeak NG 1.51 y las reglas francesas v3 para la fonemización; sin esa dependencia no se puede alimentar texto directamente.
- Las voces F1, M1, GF2 y NM son sintéticas y no imitan a personas reales; SW se basa en grabaciones de un hablante real bajo CC BY 4.0, por lo que su uso debe respetar la atribución correspondiente.
- La model card no documenta sesgos, tasas de error de pronunciación ni evaluación de calidad (MOS); no hay datos objetivos de fidelidad.
- Al ser un modelo de 2,53 M parámetros entrenado con 55,6 h de audio, la cobertura de nombres propios, siglas, números y extranjerismos depende de las reglas de eSpeak NG y puede degradarse.
- La licencia Apache-2.0 permite uso comercial, pero la atribución de la base SIWIS (CC BY 4.0) debe verificarse para la voz SW.
- No dispone de clonación de voz, control emocional ni síntesis en streaming documentada.
- La versión v2 requiere la rama `exp/tier2-asymmetric` del repositorio `yoch/tiny-voca`; la instalación desde PyPI no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ymelka/tiny-voca-french
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ymelka/tiny-voca-french
- Repositorio de código: https://github.com/yoch/tiny-voca (rama `exp/tier2-asymmetric` para v2; etiqueta `french-v1` para v1)
- Framework tiny-voca: https://github.com/n4ze3m/tiny-voca
- Revisión v1: https://huggingface.co/ymelka/tiny-voca-french/tree/v1
