# redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2500

## Resumen

Esta ficha describe una conversión del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, adaptada para ejecutarse en la NPU del SoC Samsung Exynos 2500 (identificador E9955) mediante el runtime LiteRT. El trabajo lo publica el usuario redenbacher y parte del artefacto `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` del repositorio litert-community, compilado en modo ahead-of-time con el plugin de compilador de Samsung (LiteRT 2.4.1 y Samsung Exynos AI LiteCore 1.3.0). No se modifica la arquitectura ni los pesos: las firmas `encode`, `decode` y `decode_1` se mantienen idénticas y cada una se materializa como un único bloque de NPU.

El modelo base, Parakeet TDT 0.6B v3, es un sistema ASR de NVIDIA con aproximadamente 600 millones de parámetros basado en Token-and-Duration Transducer (TDT), una variante de transducer que predice de forma conjunta tokens y duraciones para acelerar la decodificación. Esta conversión concreta no es un modelo nuevo: es un artefacto de despliegue orientado a inferencia en dispositivo (on-device) sobre hardware móvil, lo que resulta relevante para escenarios de transcripción local con baja latencia y sin dependencia de la nube.

La relevancia práctica está en el rendimiento medido: en un Galaxy Z Flip7 con Exynos 2500, un clip de 74 segundos en inglés se transcribió en 4,0-5,2 segundos en la NPU frente a 25,6-26,4 segundos con el fichero TFLite original ejecutado en GPU, con el mismo texto de salida. El repositorio ocupa 1,3 GB y se distribuye bajo licencia CC BY 4.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT) sobre encoder-decoder; convertida a TFLite con firmas `encode`, `decode`, `decode_1` compiladas para NPU |
| Parametros totales | aproximadamente 0,6 mil millones (heredado de Parakeet TDT 0.6B v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el artefacto se denomina "5s", ventana de audio de 5 segundos por fragmento) |
| Tipos de cuantizacion | no disponible; el artefacto de origen es f32 (`..._f32_stateful.tflite`) |
| Idiomas soportados | no disponible en esta ficha; la prueba de rendimiento documentada es en inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite` compilado para NPU) |

## Arquitectura y entrenamiento

El modelo base Parakeet TDT 0.6B v3 emplea una arquitectura transducer con decodificación TDT (Token-and-Duration Transducer), en la que el decodificador predice simultáneamente el token siguiente y su duración, lo que reduce el número de pasos de decodificación frente a un transducer clásico. Esta conversión no reentrena ni modifica los pesos: parte del fichero `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` (revisión `d4eae169c98e8e74706426bf2f81c5402fdf2ae6`) y lo compila ahead-of-time para la NPU del Exynos 2500 con el plugin de compilador de Samsung.

El detalle técnico destacable es la corrección aplicada al plugin: este indexaba los tensores por índice y los índices colisionaban tras el inlining de operaciones compuestas, lo que hacía fallar al compilador de Samsung con el error "Tensor's producer must be unique"; la corrección consiste en indexar por tensor. La inferencia se ejecuta con `CompiledModel` de LiteRT sobre la NPU mediante la librería de despacho de Samsung, que utiliza el runtime propio del dispositivo (`libenn_public_api_cpp.so`). No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO).

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante pipeline `automatic-speech-recognition`.
- Decodificación TDT con predicción conjunta de tokens y duraciones, orientada a reducir pasos de decodificación.
- Procesamiento por fragmentos con ventana de 5 segundos (según el nombre del artefacto de origen, `5s`).
- Ejecución en la NPU del Exynos 2500 con estado persistente entre fragmentos (sufijo `stateful`).
- Inferencia local en dispositivo, sin necesidad de conexión a la nube.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio más allá del ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción local en móviles con Exynos 2500: integración en aplicaciones Android que necesiten transcribir notas de voz o dictado sin enviar audio a servidores, aprovechando la aceleración por NPU (4,0-5,2 s para un clip de 74 s en el dispositivo de referencia).
- Subtitulado y actas de reuniones en dispositivo: procesamiento por fragmentos de 5 segundos con estado persistente para mantener coherencia entre segmentos en grabaciones largas.
- Asistentes de voz offline: dictado y comandos por voz en aplicaciones que deban funcionar sin conectividad, con latencia baja gracias a la ejecución en NPU.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, ejecutada íntegramente en el teléfono.
- Herramientas de periodismo y campo: grabación y transcripción de entrevistas en entornos sin red, con el audio sin salir del dispositivo por motivos de privacidad.
- Evaluación de hardware y benchmarking: comparación de rendimiento NPU frente a GPU en el mismo dispositivo, útil para equipos que optimizan pipelines de ASR embebido.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son medidas de latencia en un Galaxy Z Flip7 (Exynos 2500):

| Escenario | Clip | Tiempo | Texto de salida |
|---|---|---|---|
| NPU (LiteRT, este artefacto) | 74 s en inglés | 4,0-5,2 s | idéntico |
| GPU (fichero TFLite original) | 74 s en inglés | 25,6-26,4 s | idéntico |

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU del Samsung Exynos 2500 (E9955); no es un artefacto portable a otras NPU sin recompilación.
- Runtime: LiteRT con `CompiledModel` y la librería de despacho de Samsung, que requiere el runtime NPU del dispositivo (`libenn_public_api_cpp.so`).
- Compilación: LiteRT 2.4.1 con el plugin de compilador de Samsung y Samsung Exynos AI LiteCore 1.3.0 (comando `apply_plugin_main` con `--soc_manufacturer=Samsung --soc_model=E9955 --samsung_soc_model=E9955`).
- VRAM estimada para inferencia: no disponible (el modelo se ejecuta en NPU de móvil, no en GPU de escritorio).
- GPU recomendadas: no aplica para este artefacto; el fichero TFLite original puede ejecutarse en GPU del dispositivo (25,6-26,4 s para el clip de referencia).
- Cabe en GPU de consumo: no disponible como dato para este artefacto; el tamaño del repositorio es de 1,3 GB.
- Opciones de despliegue: LiteRT en Android sobre Exynos 2500; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 4,0-5,2 s por clip de 74 s en NPU del dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Parakeet TDT 0.6B v3, LiteRT NPU Exynos 2500) | aproximadamente 0,6 B | ventana de 5 s por fragmento (según nombre del artefacto) | 4,0-5,2 s por clip de 74 s en NPU (Z Flip7) | CC BY 4.0 | Hugging Face (redenbacher) |
| Parakeet TDT 0.6B v3 (NVIDIA, original) | aproximadamente 0,6 B | no disponible | no disponible en esta ficha | CC BY 4.0 | Hugging Face (nvidia) |
| litert-community/parakeet-tdt-0.6b-v3 (TFLite genérico) | aproximadamente 0,6 B | ventana de 5 s por fragmento | 25,6-26,4 s por clip de 74 s en GPU (Z Flip7) | CC BY 4.0 | Hugging Face (litert-community) |

No se dispone de datos de benchmarks de precisión para comparar con otros sistemas ASR en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el artefacto está compilado específicamente para la NPU del Exynos 2500 (E9955); no funcionará en otros SoC sin recompilación con el plugin correspondiente.
- Dependencia de runtime propietario: requiere el runtime NPU de Samsung (`libenn_public_api_cpp.so`) presente en el dispositivo.
- Idiomas: la información disponible no documenta la lista de idiomas soportados; la única prueba de rendimiento publicada es en inglés.
- Precisión: no se publican métricas de WER ni evaluaciones de calidad en la información disponible.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de error específicas; como todo sistema ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar a NVIDIA como autor del modelo base y respetar los términos de la licencia.
- Producción: al ser un artefacto de despliegue para un SoC concreto, conviene validar el rendimiento y la calidad en el dispositivo objetivo antes de integrarlo.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/redenbacher/parakeet-tdt-0.6b-v3-litert-exynos2500
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Artefacto TFLite de origen: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
