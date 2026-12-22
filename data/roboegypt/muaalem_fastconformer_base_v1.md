# roboegypt/muaalem_fastconformer_base_v1

## Resumen

`muaalem_fastconformer_base_v1` es un espejo (mirror) de los ficheros del modelo `obadx/muaalem-fastconformer-base-v1`, mantenido por el usuario `roboegypt` para que la aplicación gratuita «روبو المُصلّي» (Robo Egypt) pueda descargarlos de forma fiable. El modelo original pertenece al proyecto Quran Muaalem y está orientado al reconocimiento de voz en árabe aplicado a la recitación del Corán y a la evaluación de tajweed (reglas de recitación).

Se distribuye como dos ficheros TFLite de streaming: un procesador de audio en coma flotante de 1,19 MB y un modelo cuantizado int8 de 120,19 MB. La arquitectura declarada es FastConformer base, un encoder de tipo Conformer optimizado para streaming, con etiquetas de reconocimiento de voz, Corán y tajweed. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero específica: cubre una tarea de nicho (verificación de recitación coránica en tiempo real en dispositivos móviles) con un modelo int8 pequeño, licencia propia restrictiva y despliegue en TFLite, en lugar de los formatos habituales de LLM (safetensors, GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer base (encoder Conformer para reconocimiento de voz en streaming) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `fastconformer_streaming_int8.tflite`); procesador en float32 |
| Idiomas soportados | arabe (ar) |
| Licencia | Quran Muaalem License 1.0 (`quran-muaalem-license-1.0`, etiqueta `other`) |
| Formato de pesos | TFLite (`.tflite`) |

Ficheros del repositorio:

| Fichero | Tamano (bytes) | SHA-256 |
|---|---|---|
| `fastconformer_streaming_processor_f32.tflite` | 1.187.284 | `22a1974947a1d46fb38a7d4193aa4765801f711504802456de7ae0a0544ccf2b` |
| `fastconformer_streaming_int8.tflite` | 120.192.384 | `882353de75defb2fd9c28f671497da848ebd8bc0f124aa1639a09f489bca9677` |

## Arquitectura y entrenamiento

La model card identifica el modelo como FastConformer base, una variante de encoder Conformer (convolución + self-attention) diseñada para reconocimiento de voz en streaming. Los ficheros publicados separan el procesador de audio (float32, 1,19 MB) del modelo de red cuantizado a int8 (120,19 MB), lo que permite ejecución en dispositivo.

No se proporciona información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. Tampoco se detalla el procedimiento de cuantización ni la metodología de evaluación del tajweed. El repositorio es un espejo sin modificaciones del original `obadx/muaalem-fastconformer-base-v1` en la revisión `72a26d0765c70f8359b83972d034fbd11022acc8`.

## Capacidades

- Reconocimiento de voz en árabe orientado a recitación coránica.
- Evaluación de tajweed (reglas de recitación) según las etiquetas del repositorio.
- Inferencia en streaming mediante TFLite, apta para procesamiento incremental de audio.
- Ejecución en dispositivo con modelo cuantizado int8.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni otras modalidades (visión, audio generativo).
- Capacidad multilingüe: no disponible; solo árabe declarado.

## Casos de uso

- Aplicación móvil de ayuda a la recitación: integración del fichero TFLite int8 en la app «روبو المُصلّي» para reconocer en tiempo real la recitación del usuario y señalar errores de tajweed, aprovechando el modo streaming y el tamaño reducido del modelo.
- Corrección de pronunciación en escuelas coránicas: uso en tablets o dispositivos de bajo coste para dar retroalimentación inmediata al alumno sin conexión a servidor.
- Verificación de memorización (hifz): comparar la recitación del estudiante con el texto esperado mediante el reconocimiento en streaming y detectar omisiones o sustituciones.
- Aplicaciones sin conexión: el formato TFLite int8 permite empaquetar el modelo en la app y ejecutar la inferencia localmente, útil en entornos con conectividad limitada.
- Investigación en ASR especializado en árabe clásico: uso del modelo como base o referencia para experimentos de reconocimiento de voz coránica y evaluación de tajweed.
- Integración en pipelines de audio en servidor: despliegue del modelo TFLite mediante runtimes de TensorFlow Lite para procesar grabaciones por lotes en tareas de evaluación.
- Demostraciones educativas de cuantización int8: el par de ficheros (procesador float32 + modelo int8) sirve como ejemplo reproducible de despliegue móvil de un encoder Conformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero int8 ocupa 120,19 MB y el procesador 1,19 MB; el modelo está pensado para ejecución en CPU móvil, por lo que la huella de memoria es del orden de cientos de MB incluyendo el runtime de TFLite. No se publican cifras oficiales de memoria pico.
- GPU recomendadas: no disponible; el formato TFLite y el tamaño indican despliegue en CPU o aceleradores móviles (NNAPI, GPU delegate), no en GPU de centro de datos.
- Cabe en cualquier dispositivo móvil o equipo de escritorio con TensorFlow Lite; no requiere GPU dedicada.
- Opciones de despliegue: TensorFlow Lite (runtime estándar), con delegates NNAPI/GPU en Android y Core ML delegate en iOS si el runtime lo soporta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación se limita a características declaradas:

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `roboegypt/muaalem_fastconformer_base_v1` (espejo) | ASR FastConformer base, tajweed | ar | TFLite (int8, f32) | Quran Muaalem License 1.0 | Hugging Face (espejo) |
| `obadx/muaalem-fastconformer-base-v1` (original) | ASR FastConformer base, tajweed | ar | TFLite (int8, f32) | Quran Muaalem License 1.0 | Hugging Face |
| Otros modelos ASR en árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: Quran Muaalem License 1.0 exige mostrar un aviso de IA antes del primer uso, prohíbe publicidad y limita el uso a lo conforme con la Sharia; conviene revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Es un espejo, no el repositorio canónico: los ficheros deben verificarse contra los SHA-256 publicados y frente al repositorio original `obadx/muaalem-fastconformer-base-v1`.
- Dominio muy acotado: reconocimiento de voz en árabe para recitación coránica y tajweed; no es un modelo de propósito general ni un LLM.
- Solo árabe declarado; no se documenta cobertura de otros idiomas ni de árabe dialectal.
- No se publican métricas de precisión, tasas de error (WER/CER) ni evaluación del tajweed, por lo que el rendimiento real no puede verificarse con los datos disponibles.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; en ASR especializado, los errores se manifiestan como transcripciones incorrectas o falsos positivos/negativos en la detección de tajweed.
- Longitud de contexto y ventana de audio máxima: no disponibles.
- Sin descargas ni likes registrados en el momento de la consulta; el soporte de la comunidad es inexistente.
- Fecha de creación del repositorio: 2026-12-22 (según metadatos de Hugging Face).

## Enlaces

- Repositorio espejo: https://huggingface.co/roboegypt/muaalem_fastconformer_base_v1
- Repositorio original: https://huggingface.co/obadx/muaalem-fastconformer-base-v1
- Revisión espejada del original: `72a26d0765c70f8359b83972d034fbd11022acc8`
- Licencia: fichero `LICENSE` en el repositorio (Quran Muaalem License 1.0) y `NOTICE`
