# Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex

## Resumen

RWKV7-G1n-2.9B-L2-FullDuplex es un conjunto de pesos y plugins para dotar de capacidad de full-duplex (turn-taking en tiempo real) a los modelos RWKV-7 de 2.9B parámetros publicados por BlinkDL. Lo desarrolla el usuario Nice0o0 y se distribuye bajo licencia Apache 2.0, con soporte para chino e inglés. El problema que resuelve es la gestión de turnos en asistentes de voz: decidir en tiempo real si el usuario ha terminado de hablar, si debe ignorarse una intervención o si hay que responder, sin modificar el backbone de texto del modelo.

La propuesta principal es un plugin de control L2 de 44 MB (`plugin_v1/`) que se acopla sobre cualquier checkpoint oficial RWKV-7 2.9B W8A16 `.rwkvq` sin LoRA ni fusión de pesos, manteniendo un 0,00 % de degradación en la inteligencia de texto y con transferencia zero-shot verificada entre las variantes `G1n` y `G1m`. Se complementa con un frontend de audio SenseVoice en ONNX (214 MB, ejecutado en CPU) y checkpoints LoRA fusionados de tres etapas entrenados sobre 40 h de audio SmoothConv.

El interés actual radica en que permite inferencia local sin PyTorch sobre una única GPU de consumo NVIDIA mediante `RWKV-Infer4CUDA`, con una latencia de decisión de turno de 8,83 ms en una RTX 5070 Ti. La arquitectura base es RWKV-7, un modelo recurrente lineal (no transformer), lo que da un coste de inferencia constante respecto a la longitud de la secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal) con plugin de control L2 y frontend de audio SenseVoiceSmall (SAN-M) en ONNX |
| Parametros totales | 2.9B (backbone RWKV-7); plugin de control de 44 MB adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (`.rwkvq`) para el backbone; INT8 dinamico para el encoder SenseVoice; BF16 para pesos sin cuantizar |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rwkvq`, `.pth` (BF16), `.npz`, `.pt`, ONNX |
| Tamano del repositorio | 9.7 GB |
| Pipeline | audio-text-to-text |
| Modelo base | BlinkDL/rwkv7-g1 |

## Arquitectura y entrenamiento

El backbone es RWKV-7, un modelo recurrente con estado lineal que sustituye la atención cuadrática de los transformers por una recurrencia de coste constante. Sobre él se añade un plugin de control L2 compuesto por tres piezas: un proyector de audio causal en NumPy puro (`CausalAudioProjector`) que fusiona frames de voz 6×512 con cabeceras de 1024 dimensiones de SenseVoice `[emo_vec, event_vec]`, un estado recurrente inicial de State Tuning en BF16 (`blocks.0..31.att.time_state`, formato `[V, K]` de BlinkDL) y una cabeza lineal `Linear(2560 -> 3)` en NumPy puro que lee el estado oculto post-`ln_out` y clasifica en `[incomplete, ignore, response]`.

El entrenamiento del plugin se realizó con 1200 pasos sobre 450 clips SmoothConv (35,6 h de audio con perspectiva dual). El estado recurrente inicial aporta un +12,9 % de precisión en datos no vistos según la ablación, con coseno de 0,99994 frente a FLA. El frontend de audio usa SenseVoiceSmall en ONNX con cuantización INT8 dinámica (214 MB, 0 MB de VRAM en CPU), un cabezal CTC en NumPy puro con decodificador de cuatro cabeceras `[lang, emotion, event, itn]` y vocabulario BPE de 25k. Existen además checkpoints LoRA fusionados de tres etapas (r=32) entrenados sobre 40 h SmoothConv, con un delta independiente `l2_delta.npz` de 90 MB.

## Capacidades

- Clasificación de turno en tiempo real en tres clases: `incomplete`, `ignore` y `response`.
- Detección de fin de turno y gestión de interrupciones en conversaciones de voz full-duplex.
- Reconocimiento de emociones y eventos acústicos mediante las cabeceras de SenseVoice.
- Detección de idioma e inversión de texto normalizada (ITN) en el frontend de audio.
- Inferencia local sin PyTorch sobre GPU NVIDIA de consumo mediante `RWKV-Infer4CUDA`.
- Acoplamiento hot-pluggable sobre checkpoints oficiales RWKV-7 2.9B W8A16 sin modificar el backbone.
- Transferencia zero-shot entre variantes `G1n` y `G1m` del modelo base.
- Capacidades de generación de texto heredadas del backbone RWKV-7 (razonamiento, código, multilingüe zh/en), aunque el repositorio no las evalúa específicamente.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de voz local en tiempo real: el plugin decide en 8,83 ms si el usuario ha terminado de hablar, permitiendo barge-in natural sin depender de la nube y ejecutándose en una RTX 5070 Ti con el backbone W8A16.
- Atención al cliente telefónica automatizada: la clasificación `[incomplete, ignore, response]` con F1 de 84,9 % en `incomplete` y 86,4 % en `ignore` permite gestionar pausas y ruido de fondo sin cortar al usuario.
- Sistemas de transcripción con diarización de turnos: el frontend SenseVoice en CPU (0 MB de VRAM) más el proyector causal permiten etiquetar quién habla y cuándo en grabaciones o streams.
- Integración hot-pluggable en despliegues existentes: al no modificar el backbone y mantener 0,00 % de pérdida de texto, se puede añadir full-duplex a un RWKV-7 2.9B ya desplegado sin reentrenar ni re-cuantizar.
- Investigación en state tuning y control de modelos recurrentes: el estado inicial BF16 y el delta LoRA independiente (`l2_delta.npz`) permiten reproducir ablaciones y experimentar con el estado recurrente.
- Prototipado de asistentes multilingües zh/en en hardware de consumo: el conjunto completo (plugin 44 MB + frontend 214 MB + backbone W8A16 de 2,99 GB) cabe en GPUs de gama media con VRAM moderada.
- Evaluación de transferencia entre variantes del backbone: el caso verificado `G1n -> G1m` con idénticos resultados (77,1 % de precisión global) sirve para validar pipelines de actualización de modelo base sin reentrenar el plugin.

## Benchmarks y rendimiento

Resultados verificados en RTX 5070 Ti sobre `unseen_test_clip.wav` (inferencia sin PyTorch):

| Configuracion | Precision global | Macro-F1 | incomplete | ignore | Latencia GPU | Perdida de texto |
|---|---:|---:|---:|---:|---:|---:|
| `g1n-2.9b-w8a16.rwkvq` + `plugin_v1` (44 MB) | 77,1 % | 63,6 % | R 90,9 % / F1 84,9 % | R 89,9 % / F1 86,4 % | 8,83 ms | 0,00 % |
| Ablacion: `plugin_v1` sin `ctrl_init_state.pth` | 64,2 % | 59,2 % | no disponible | no disponible | 8,83 ms | 0,00 % |
| Zero-shot: `g1m-2.9b-w8a16.rwkvq` + `plugin_v1` | 77,1 % | 63,6 % | R 90,9 % / F1 84,9 % | R 89,9 % / F1 86,4 % | 8,93 ms | 0,00 % |
| LoRA fusionado `rwkv7-g1n-2.9b-l2-w8a16.rwkvq` (v0.2) | 85,4 % | no disponible | 99,0 % | 78,8 % | 15,0–19,1 ms | minima |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Backbone cuantizado W8A16 (`.rwkvq`): 2,99 GB de pesos; con el plugin de 44 MB y el frontend ONNX en CPU, la VRAM necesaria para inferencia ronda los 4 GB.
- Pesos BF16 sin cuantizar (`rwkv7_l2_duplex_merged.pth`): 5,49 GB, requieren aproximadamente 8–12 GB de VRAM según el estado recurrente y el batch.
- GPU recomendada verificada: NVIDIA RTX 5070 Ti (latencia de 8,83 ms en la cabeza de control).
- Cabe en GPU de consumo NVIDIA con al menos 6–8 GB de VRAM en la configuración cuantizada; el frontend de audio SenseVoice corre en CPU con 0 MB de VRAM.
- Motor de despliegue: `RWKV-Infer4CUDA` (inferencia local sin PyTorch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia adicionales: no disponibles; solo se reporta la latencia de la cabeza de control (8,83 ms) y del LoRA fusionado (15,0–19,1 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RWKV7-G1n-2.9B-L2-FullDuplex | 2.9B + 44 MB plugin | RWKV-7 recurrente + plugin L2 | no disponible | Si (plugin hot-pluggable) | Apache 2.0 | Hugging Face + GitHub |
| BlinkDL/rwkv7-g1 (modelo base) | 2.9B | RWKV-7 recurrente | no disponible | No | no disponible | Hugging Face |
| Modelos de turn-taking tipo VAD/endpointing clasicos | decenas de millones | CNN/RNN | no aplica | Parcial (solo fin de turno) | variable | amplia |

No se dispone de comparativas publicadas frente a otros sistemas full-duplex (por ejemplo, modelos de diálogo por voz de tipo speech-to-speech) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no hay cobertura documentada de otros idiomas.
- La precisión global del plugin sobre datos no vistos es del 77,1 %, con Macro-F1 de 63,6 %; el LoRA fusionado sube a 85,4 % pero con latencia 1,7–2,2 veces mayor.
- La ablación muestra que sin `ctrl_init_state.pth` la precisión cae 12,9 puntos, por lo que el estado inicial es crítico para el rendimiento.
- El frontend SenseVoice y el plugin se distribuyen en formatos NumPy/ONNX/PyTorch heterogéneos; la integración requiere seguir el script de instalación del repositorio.
- No se documenta soporte para tool calling, agentes ni contexto largo, por lo que no debe asumirse en producción.
- El modelo no ha sido evaluado en benchmarks estándar de texto (MMLU, HumanEval, GSM8K); el rendimiento en tareas de razonamiento o código del backbone no está verificado en este repositorio.
- Riesgo de alucinación y sesgos del backbone RWKV-7: no se han publicado análisis específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `BlinkDL/rwkv7-g1` tiene licencia no especificada en esta ficha; conviene verificarla antes de desplegar en producción.
- Repositorio con 215 descargas y 0 likes: ecosistema reducido, lo que implica menor soporte comunitario y menor validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Nice0o0/RWKV7-G1n-2.9B-L2-FullDuplex
- Repositorio GitHub: https://github.com/Nice0o0/RWKV-Full-Duplex
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
