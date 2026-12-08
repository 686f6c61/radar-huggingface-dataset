# software-mansion/whisper-base.en-ExecuTorch

## Resumen

whisper-base.en-ExecuTorch es la exportación del modelo de reconocimiento automático del habla Whisper base.en de OpenAI al formato `.pte` de ExecuTorch, empaquetada por Software Mansion para su uso con la librería React Native ExecuTorch. El modelo original es un transformer encoder-decoder de 74 millones de parámetros entrenado por OpenAI sobre 680.000 horas de audio supervisado, y esta versión lo adapta para ejecución en dispositivo (on-device) en plataformas móviles y de escritorio a través del runtime de PyTorch.

La relevancia de este repositorio no está en el modelo en sí, sino en la infraestructura: proporciona variantes compiladas para cinco backends (CoreML, MLX, Vulkan, XNNPACK) y varias precisiones (fp32, fp16, bf16, int8), lo que permite desplegar transcripción de voz en inglés sin conexión ni dependencia de servicios en la nube. El repositorio pesa 12 GB en total, aunque cada variante individual ocupa entre 97,8 MB (MLX int8) y 380 MB (XNNPACK fp32).

El modelo está orientado exclusivamente al inglés y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en aplicaciones comerciales. Su contexto de audio es de 30 segundos por ventana, con capacidad de procesar audio de mayor duración mediante segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 74 millones (modelo base de Whisper) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (contexto de audio) |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (8da8w: activaciones int8 dinamicas, pesos int8 por canal) |
| Idiomas soportados | ingles unicamente (variante `.en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base.en de OpenAI, un transformer encoder-decoder con 74 millones de parámetros que procesa espectrogramas log-Mel de 80 canales y genera tokens de texto de forma autorregresiva. El encoder transforma el audio en representaciones latentes y el decoder produce la transcripción condicionada a tokens especiales de idioma, tarea y marcas de tiempo. El entrenamiento original de Whisper se realizó sobre 680.000 horas de audio débilmente supervisado, con una mezcla de datos multilingües y de traducción, aunque la variante `.en` se especializa en inglés y prescinde de la detección de idioma.

La contribución de este repositorio es la exportación a ExecuTorch, el runtime de PyTorch para inferencia en dispositivo. Cada variante se compila para un backend específico: CoreML (aceleración en Apple), MLX (Apple Silicon), Vulkan (GPU multiplataforma), XNNPACK (CPU optimizada) y las precisiones correspondientes. La variante XNNPACK int8 emplea cuantización dinámica de activaciones (8da8w) con pesos int8 por canal, y el autor reporta un WER codicioso en LibriSpeech test-clean de 3,94 para fp32 y 3,88 para int8 sobre 150 clips, lo que indica que la cuantización no degrada la precisión en esa muestra.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés con marcas de tiempo a nivel de segmento.
- Transcripción de audio de hasta 30 segundos por ventana, con segmentación para audio más largo.
- Ejecución completamente en dispositivo mediante ExecuTorch, sin necesidad de red.
- Compatibilidad con React Native ExecuTorch para integración en aplicaciones móviles.
- Variantes para CPU (XNNPACK), GPU (Vulkan, MLX) y aceleración Apple (CoreML).
- Cuantización int8 con precisión prácticamente idéntica a fp32 en la muestra evaluada.
- No soporta tool calling, agentes, visión ni otras modalidades; es un modelo puramente ASR.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo se ejecuta en el dispositivo mediante XNNPACK o CoreML, transcribiendo grabaciones de hasta 30 segundos por ventana sin enviar audio a servidores externos, lo que preserva la privacidad del usuario.
- Subtitulado en tiempo real de reuniones o clases en inglés: con la variante Vulkan fp16 o MLX bf16 se puede procesar audio en streaming por segmentos de 30 segundos, generando transcripciones con marcas de tiempo.
- Asistentes de voz offline para aplicaciones React Native: la integración con React Native ExecuTorch permite añadir dictado por voz a apps móviles sin depender de APIs de terceros ni de conectividad.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de grabaciones almacenadas en el dispositivo para generar índices de texto buscables, usando la variante XNNPACK int8 por su menor huella de memoria (254 MB).
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en directo en inglés dentro de aplicaciones de videollamada o reproducción de medios, ejecutándose localmente en el dispositivo.
- Preprocesamiento de voz en pipelines de agentes: transcripción de comandos de voz en inglés que alimentan un LLM local o remoto, actuando como primer eslabón del pipeline sin exponer el audio original.
- Prototipado rápido en escritorio: uso de la variante MLX int8 (97,8 MB) en Macs con Apple Silicon para pruebas de concepto de ASR sin infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| WER codicioso en LibriSpeech test-clean (150 clips) | 3,94 | 3,88 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 97,8 MB (MLX int8) y 380 MB (XNNPACK fp32) de pesos, más overhead del runtime de ExecuTorch y del buffer de audio.
- GPU recomendadas: no aplica para un modelo de este tamaño; cualquier GPU integrada o discreta con soporte Vulkan o Metal es suficiente.
- Cabe en cualquier GPU de consumo y en la mayoría de dispositivos móviles; no requiere A100 ni H100.
- Opciones de despliegue: runtime de ExecuTorch v1.4.1 (obligatorio por compatibilidad), React Native ExecuTorch para apps móviles, y backends CoreML, MLX, Vulkan y XNNPACK.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto de audio |
|---|---|---|---|---|---|
| whisper-base.en-ExecuTorch | 74 M | Ingles | `.pte` (ExecuTorch) | Apache 2.0 | 30 s |
| whisper-base.en (OpenAI) | 74 M | Ingles | safetensors / PyTorch | Apache 2.0 | 30 s |
| whisper-small.en (OpenAI) | 244 M | Ingles | safetensors / PyTorch | Apache 2.0 | 30 s |
| whisper-tiny.en (OpenAI) | 39 M | Ingles | safetensors / PyTorch | Apache 2.0 | 30 s |

La ventaja diferencial de esta variante frente a los pesos originales de OpenAI es la disponibilidad de binarios precompilados para ejecución en dispositivo con múltiples backends y precisiones, además de la integración directa con React Native ExecuTorch. Frente a whisper-small.en pierde precisión pero reduce el tamaño de pesos a aproximadamente un tercio.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe ni traduce otros idiomas.
- Ventana de audio de 30 segundos: requiere segmentación para grabaciones más largas, lo que puede introducir errores en las fronteras de segmento.
- Riesgo de alucinación en audio con ruido, silencios prolongados o habla no inglesa, comportamiento conocido de la familia Whisper.
- Sesgos heredados de los datos de entrenamiento de Whisper, que pueden afectar a la precisión según acento, dialecto o calidad del audio.
- Compatibilidad estricta con ExecuTorch v1.4.1: el runtime no garantiza compatibilidad hacia delante, por lo que versiones anteriores pueden fallar al cargar los `.pte`.
- El repositorio completo pesa 12 GB; conviene descargar solo la variante necesaria.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo upstream y de las dependencias del runtime.
- No incluye detección de idioma ni traducción, a diferencia de las variantes multilingües de Whisper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/whisper-base.en-ExecuTorch
- Modelo upstream: https://huggingface.co/openai/whisper-base.en
- Libreria React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentacion de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
