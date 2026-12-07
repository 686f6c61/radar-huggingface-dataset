# SanookAi/drama-3-thai-8gb-toolkit

## Resumen

Drama-3 Thai 8 GB VRAM Toolkit es un conjunto de herramientas de código abierto publicado por SanookAi para adaptar el modelo de síntesis de voz `fishaudio/drama-3` V2 (arquitectura MoE de 35,9 mil millones de parámetros) al idioma tailandés y comprimirlo hasta que quepa íntegramente en una GPU de consumo con 8 GB de VRAM. No se distribuyen pesos del modelo: el repositorio contiene únicamente scripts de Python, documentación y plantillas de licencia que permiten reproducir el proceso de poda de expertos, calibración, cuantización e inferencia.

El toolkit resuelve un problema concreto de ingeniería: el GGUF Q4_K original de Drama-3 ocupa 22,97 GiB, lo que impide su ejecución en tarjetas de 8 GB sin descargar expertos a la RAM del host. Mediante poda selectiva de expertos guiada por asignación dinámica (programación dinámica sobre presupuesto exacto de VRAM), cuantización heterogénea con matriz de importancia (imatrix) específica para tailandés y un refit ridge en forma cerrada del `shared_expert` sin retropropagación, el pipeline reduce el modelo a aproximadamente 6,9–7,0 GiB, manteniendo las 40 capas de expertos enrutados residentes en GPU.

La relevancia actual radica en que demuestra una vía práctica para ejecutar modelos MoE de gran tamaño en hardware de consumo, con clonación de voz multihablante (etiquetas de hablante 0 y 1), etiquetas de emoción en línea y una tasa de tiempo real de aproximadamente 1,9–2,0x RTF verificada en una RTX 3070 Ti bajo Windows 11 con `audio.cpp` v0.9.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido (30 capas GatedDeltaNet de atención lineal + 10 capas GQA de atención completa, torre de audio con 13 capas MTP) |
| Parametros totales | 35,9 mil millones (modelo base Drama-3 V2) |
| Parametros activos | no disponible (el número de expertos por capa se asigna dinámicamente tras la poda) |
| Longitud de contexto | no disponible (contexto de inferencia verificado a `ctx=1536`) |
| Tipos de cuantizacion | Q4_0, Q4_K, Q6_K, Q8_0, F16, F32 (asignación heterogénea por componente) |
| Idiomas soportados | tailandés (el modelo base cubre 83 idiomas; este toolkit poda a tailandés) |
| Licencia | MIT |
| Formato de pesos | GGUF (no se incluyen pesos en el repositorio; solo scripts) |

## Arquitectura y entrenamiento

El modelo base Drama-3 V2 es un MoE de 35,9 mil millones de parámetros con una arquitectura híbrida: 30 capas de atención lineal GatedDeltaNet y 10 capas de atención completa con GQA, más una torre de audio compuesta por 13 capas MTP (multi-token prediction) y 78 proyecciones. Incluye un `shared_expert` con SwiGLU y un codec Fish DAC para la decodificación de audio. El modelo original soporta 83 idiomas; este toolkit lo especializa en tailandés.

El entrenamiento del modelo base no está documentado en la información proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). La innovación técnica del toolkit reside en el post-entrenamiento: perfilado de saliencia por capa con Hessiano diagonal exacto (`sum(x^2)`) como imatrix, refit ridge en forma cerrada del `shared_expert` (sin retropropagación, aplicado solo si la MSE de validación baja más del 0,5%), asignación de expertos por capa mediante programación dinámica bajo un presupuesto exacto de VRAM, y cuantización heterogénea que mantiene `shared_expert` en Q8_0 y las proyecciones de la torre de audio en Q6_K para preservar la calidad de los codebooks residuales.

## Capacidades

- Síntesis de voz (text-to-speech) en tailandés con salida a 44,1 kHz.
- Clonación de voz multihablante: soporta dos hablantes por clip mediante etiquetas de hablante (`<|speaker:0|>` y `<|speaker:1|>`).
- Etiquetas de emoción en línea: `[grimly, tense suspense]`, `[softly, warm and confiding]`, `[excited, fast and thrilling]`, entre otras.
- Inferencia completamente en GPU sin descarga de expertos a RAM del host (zero host-RAM expert offloading).
- Ejecución sin compilación de C++/CUDA: usa binarios precompilados de `audio.cpp` v0.9.7 para Windows CUDA 13.3 (sm_75–sm_120).
- Manejo de peculiaridades del tailandés: chunking de texto con `text_chunk_size=2000` (el tailandés no usa espacios entre palabras) y estimación empírica de `frames/char` sobre el corpus de calibración.
- Muestreo con `top_k=4097` por defecto para evitar pausas de silencio prolongadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales de visión o audio de entrada: no disponible.

## Casos de uso

- **Generación de audiolibros en tailandés**: el modelo sintetiza texto largo con dos voces diferenciadas (narrador y diálogo) mediante las etiquetas de hablante, y las etiquetas de emoción permiten modular el tono por pasaje. El chunking a 2000 caracteres evita cortes a mitad de palabra en un idioma sin espacios.
- **Doblaje y localización de contenido**: con clonación de voz se puede replicar la voz de un actor original y aplicar etiquetas de emoción para mantener la intención dramática. La salida a 44,1 kHz es adecuada para producción de vídeo.
- **Asistentes de voz para atención al cliente**: la inferencia a 1,9–2,0x RTF en una RTX 3070 Ti permite respuestas en tiempo real o casi real, y el despliegue local con coste cero de GPU en la nube reduce el coste operativo.
- **Accesibilidad para personas con discapacidad visual**: conversión de texto a voz tailandesa de alta calidad ejecutada en hardware de consumo, sin dependencia de servicios en la nube ni envío de datos a terceros.
- **Prototipado de productos de voz en investigación**: el toolkit reproducible permite experimentar con poda de expertos y cuantización sobre un MoE real, sirviendo como banco de pruebas para técnicas de compresión.
- **Generación de contenido para redes sociales y pódcast**: creación de clips con voz clonada y emoción controlada en una estación de trabajo con GPU de 8 GB, sin infraestructura dedicada.
- **Evaluación de modelos TTS en tailandés**: el pipeline de calibración con Mozilla Common Voice Thai (CC0) permite construir variantes redistribuibles y comparar curvas de poda por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento medidos que aporta la model card son de inferencia:

| Metrica | Valor verificado |
|---|---|
| Tamaño GGUF original | 22,97 GiB (Q4_K) |
| Tamaño tras el pipeline | ~6,94–6,97 GiB (reducción ~70%) |
| VRAM dedicada en inferencia | ~6,00 GiB (zero_spill, ctx=1536, prefill_cache_mb=0) |
| VRAM del codec DAC | 0 MiB (se ejecuta en CPU) |
| Tiempo de carga | ~15 s |
| RAM del host | ~8 GB |
| Velocidad | ~1,9–2,0x RTF en RTX 3070 Ti (8.192 MiB, sm_86, Windows 11) |
| Hardware de verificación | NVIDIA RTX 3070 Ti, `audio.cpp` v0.9.7 |

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,00 GiB dedicados con el pipeline completo (ctx=1536, sin offloading de expertos a RAM).
- GPU verificada: NVIDIA RTX 3070 Ti (8.192 MiB, sm_86) bajo Windows 11.
- GPUs compatibles con los binarios precompilados: arquitecturas sm_75 a sm_120 (CUDA 13.3), lo que cubre desde Turing hasta Blackwell.
- Cabe en GPU de consumo de 8 GB; no se ha verificado en tarjetas de 6 GB ni en GPUs de datacenter (A100, H100) en la información disponible.
- Opciones de despliegue: `audio.cpp` v0.9.7 (prebuilt Windows CUDA); el pipeline de construcción usa PyTorch con CUDA para el perfilado y `ggml-base.dll` (`ggml_quantize_chunk`) para la cuantización paralela a 8 hilos.
- Latencia y throughput: ~1,9–2,0x RTF en RTX 3070 Ti; tiempo de carga ~15 s; RAM del host ~8 GB.
- No requiere compilación de C++/CUDA ni alquiler de GPU en la nube para el proceso de destilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| Drama-3 Thai 8 GB VRAM Toolkit (este) | 35,9B (MoE, podado) | no disponible | MIT | Solo scripts, sin pesos | Especializado en tailandés, 8 GB VRAM |
| fishaudio/drama-3 (base) | 35,9B (MoE) | no disponible | no disponible en la información | Pesos del modelo base | 83 idiomas, GGUF Q4_K de 22,97 GiB |
| Alternativas TTS de código abierto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio no incluye pesos `.gguf`, cachés de calibración ni archivos de audio: es exclusivamente un toolkit reproducible. Para obtener un modelo utilizable hay que ejecutar el pipeline sobre un dataset tailandés con licencia abierta (por ejemplo, Mozilla Common Voice Thai, CC0).
- La licencia MIT del repositorio cubre el código y la documentación; la licencia de los pesos derivados del modelo base `fishaudio/drama-3` no está especificada en la información disponible y debe verificarse antes de su redistribución o uso comercial.
- El modelo está especializado en tailandés; el rendimiento en otros idiomas tras la poda no está documentado.
- Riesgo de alucinación y artefactos de audio: la propia model card menciona una "textura metálica sutil" en los codebooks residuales c1..c9 que se corrige subiendo las proyecciones de la torre de audio de Q4_K a Q6_K; sin ese ajuste la calidad se degrada.
- La cuantización agresiva (Q4_K en atención, Q4_0 en embeddings) puede introducir degradaciones no medidas en la información disponible; no se aportan métricas objetivas de calidad de voz (MOS, WER).
- El chunking de texto debe fijarse en `text_chunk_size=2000`: valores menores provocan cortes a mitad de palabra o errores por la ausencia de espacios en tailandés.
- El muestreo debe usar `top_k=4097`; con `top_k=30` se han documentado pausas de silencio prolongadas.
- La verificación se ha realizado únicamente en Windows 11 con una RTX 3070 Ti y `audio.cpp` v0.9.7; el comportamiento en Linux, macOS u otras GPUs no está confirmado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SanookAi/drama-3-thai-8gb-toolkit
- Modelo base: https://huggingface.co/fishaudio/drama-3
- `audio.cpp` v0.9.7 (runtime de inferencia): https://github.com/0xShug0/audio.cpp
- Mozilla Common Voice Thai (dataset de calibración sugerido): https://commonvoice.mozilla.org/th/datasets
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
