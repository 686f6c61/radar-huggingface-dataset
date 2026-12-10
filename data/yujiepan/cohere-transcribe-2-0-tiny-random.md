# yujiepan/cohere-transcribe-2.0-tiny-random

## Resumen

Este repositorio contiene una versión aleatoria y de tamaño mínimo del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. Se trata de un checkpoint creado por el usuario yujiepan con fines exclusivamente de prueba y depuración, no de un modelo funcional para transcripción real. El modelo conserva la arquitectura del original pero con dimensiones drásticamente reducidas: 1,81 millones de parámetros frente a los 2,15 mil millones del modelo base.

La relevancia de este artefacto es práctica: permite a desarrolladores e investigadores validar pipelines de inferencia, integraciones con la librería transformers y flujos de decodificación sin necesidad de descargar los 4,29 GB del checkpoint completo. Al mantener el procesador, el tokenizador de alineación y la configuración de generación del modelo original, sirve como banco de pruebas fiel a la estructura del sistema Cohere Transcribe 2.0.

Arquitectónicamente reproduce un encoder Conformer con decoder autorregresivo de atención cruzada y una cabeza de alineación para marcas de límites de palabra, aunque con capas y anchuras reducidas. No debe confundirse con el modelo de producción: sus pesos son aleatorios y no producen transcripciones coherentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decoder transformer con atención cruzada + cabeza de alineación |
| Parametros totales | 1.805.095 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo replica la topología del Cohere Transcribe 2.0 original: un encoder Conformer con dos capas, anchura 64 y 4 cabezas de atención, con canales de MLP de 128 y subsampling de 32 canales. El decoder consta de dos capas, anchura 32, MLP de 64, 4 cabezas de consulta y 4 cabezas clave-valor con dimensión de cabeza 8. La cabeza de alineación tiene anchura 32 y una capa de límites de palabra de tamaño 1, frente a las 256 y 24 del modelo base respectivamente.

No ha habido entrenamiento: los pesos son inicializaciones aleatorias. Se conservan el vocabulario de 16.384 tokens (SentencePiece más tokens de alineación), el procesador de audio con banco de filtros mel y ventana de Hann serializados bajo `preprocessor.*`, y la configuración de generación. El checkpoint mantiene los nombres originales `encoder.*` y `transf_decoder._decoder.*`, y el ejemplo de uso fija `use_kernels=False` para emplear la ruta de referencia en PyTorch sin depender del paquete opcional `kernels` del Hub.

## Capacidades

- Generación de texto a partir de audio mediante decodificación autorregresiva, con la misma interfaz que el modelo base.
- Procesamiento de audio con banco de filtros mel y ventana de Hann serializados en el checkpoint.
- Alineación de transcripción a nivel de palabra mediante cabeza de alineación dedicada.
- Soporte de peticiones de transcripción con especificación de idioma a través de `apply_transcription_request`.
- Compatibilidad con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` de transformers.
- Capacidad de ejecución en GPU con dtype bfloat16.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del pipeline ASR.
- Al ser pesos aleatorios, no produce transcripciones significativas: sus salidas son ruido.

## Casos de uso

- Pruebas unitarias de pipelines ASR: permite validar la integración de `AutoModelForSpeechSeq2Seq` y `AutoProcessor` en CI sin descargar 4,29 GB ni requerir GPU de gran capacidad.
- Depuración de formas y tensores: al conservar los nombres `encoder.*` y `transf_decoder._decoder.*`, sirve para verificar contratos de entrada/salida en código que envuelva el modelo base.
- Desarrollo de interfaces de decodificación: valida flujos de `generate` con `max_new_tokens` y decodificación con `skip_special_tokens=True` de forma rápida.
- Verificación de procesadores de audio: comprueba que el banco de filtros mel y la ventana de Hann serializados se cargan correctamente antes de migrar al modelo completo.
- Pruebas de despliegue ligero: permite ensayar contenedores, scripts de arranque y configuraciones de dtype sin coste de almacenamiento.
- Formación y demos: útil en talleres para explicar la estructura interna de un sistema ASR Conformer sin necesidad de infraestructura pesada.
- Integración continua de librerías: sirve como fixture en tests de transformers o de herramientas de serialización de safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier métrica de calidad ASR (WER, CER) carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en BF16, dado el tamaño de 3,63 MB del archivo de pesos.
- GPU recomendadas: cualquier GPU con soporte bfloat16; el ejemplo oficial usa CUDA, pero también puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060 o superiores; también en entornos sin GPU.
- Opciones de despliegue: transformers con `use_kernels=False`; no se ha verificado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, la latencia estará dominada por el procesamiento de audio y el overhead de Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| yujiepan/cohere-transcribe-2.0-tiny-random | 1,81 M | no disponible | no disponible | Pruebas y depuracion |
| CohereLabs/cohere-transcribe-2.0 | 2,15 B | no disponible | no disponible | ASR de produccion |
| Whisper large-v3 | 1,55 B | 30 s de audio | MIT | ASR multilingue |
| Whisper tiny | 39 M | 30 s de audio | MIT | ASR ligero |

La comparación con Whisper es orientativa por categoría de tarea; no se dispone de datos de rendimiento del modelo Cohere original en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no transcribe audio de forma útil y no debe usarse en producción.
- No se especifica licencia, lo que impide determinar condiciones de uso comercial.
- No se declaran idiomas soportados; el ejemplo usa `language="en"` pero no hay garantía de cobertura.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base.
- El checkpoint conserva el vocabulario y el procesador del modelo original, pero las dimensiones reducidas pueden provocar incompatibilidades con utilidades que asuman las formas del modelo completo.
- Requiere `use_kernels=False` para evitar dependencias del paquete opcional `kernels`; otras configuraciones no están verificadas.
- Generado automáticamente por GPT-6.1-Sol según la model card, lo que añade un caveat sobre la revisión manual del contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/cohere-transcribe-2.0-tiny-random
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Script de creación: .meta/create_model.py (dentro del repositorio)
- Estructura del modelo: .meta/model.log (dentro del repositorio)
- Entorno: .meta/env.json (dentro del repositorio)
