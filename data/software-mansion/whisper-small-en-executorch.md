# software-mansion/whisper-small.en-ExecuTorch

## Resumen

whisper-small.en-ExecuTorch es una exportación del modelo de reconocimiento automático del habla (ASR) Whisper small.en de OpenAI, empaquetado en formato ExecuTorch `.pte` para su ejecución en dispositivo (on-device). Lo publica el equipo de Software Mansion como parte del ecosistema de la librería React Native ExecuTorch, orientada a integrar modelos de IA en aplicaciones móviles React Native sin depender de servicios en la nube. El modelo base resuelve transcripción de audio en inglés con una arquitectura transformer encoder-decoder entrenada por OpenAI.

La relevancia de esta ficha no está en el modelo original, ampliamente conocido, sino en el formato de distribución: seis variantes compiladas para distintos backends (CoreML, MLX, Vulkan, XNNPACK) y precisiones (fp32, fp16, int8), con tamaños que van de 276 MB a 1,1 GB. Esto permite ejecutar ASR en hardware de consumo —móviles, portátiles, GPUs integradas— con latencias y huella de memoria controladas.

El repositorio ocupa 32,1 GB, aunque cada artefacto individual es mucho menor. La licencia es Apache 2.0, heredada del modelo original de OpenAI, y el único idioma soportado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 M (whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | fp32, fp16, int8 (dynamic activations, per-channel weights) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch), con `config.json` y `tokenizer.json` |

Variantes incluidas en el repositorio:

| Ruta | Backend | Precision | Tamano |
|---|---|---|---|
| `coreml/whisper_small_en_coreml_fp16.pte` | coreml | fp16 | 462 MB |
| `mlx/whisper_small_en_mlx_int8.pte` | mlx | int8 | 276 MB |
| `vulkan/whisper_small_en_vulkan_fp16.pte` | vulkan | fp16 | 881 MB |
| `vulkan/whisper_small_en_vulkan_int8.pte` | vulkan | int8 | 484 MB |
| `xnnpack/whisper_small_en_xnnpack_fp32.pte` | xnnpack | fp32 | 1,1 GB |
| `xnnpack/whisper_small_en_xnnpack_int8.pte` | xnnpack | int8 | 510 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small.en de OpenAI: un transformer encoder-decoder con 244 millones de parámetros, entrenado sobre pares audio-texto y especializado en inglés. Procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, que el encoder transforma en representaciones y el decoder convierte en tokens de texto de forma autoregresiva. La model card de esta exportación no aporta detalles adicionales sobre el dataset de entrenamiento ni sobre etapas de RLHF o DPO, por lo que esos datos se consideran no disponibles en esta ficha.

La innovación de esta distribución es el pipeline de exportación a ExecuTorch v1.4.1, que compila el grafo para backends específicos de hardware. La variante XNNPACK int8 usa cuantización 8da8w (activaciones int8 dinámicas y pesos int8 por canal), lo que reduce el artefacto a 510 MB frente a los 1,1 GB de la versión fp32. No se documentan técnicas como decodificación especulativa ni atención lineal; se trata de una exportación fiel del modelo original, no de una reimplementación.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Ejecución on-device en móviles y dispositivos de borde mediante ExecuTorch.
- Selección de backend según hardware: CoreML (Apple), MLX (Apple Silicon), Vulkan (GPU multiplataforma), XNNPACK (CPU).
- Cuantización int8 con precisión prácticamente idéntica a fp32 en la variante XNNPACK (WER 2,72 frente a 2,78 en LibriSpeech test-clean).
- Integración con la librería React Native ExecuTorch para pipelines de tareas en apps React Native.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.

## Casos de uso

- Transcripción de notas de voz en apps móviles: la variante XNNPACK int8 (510 MB) puede ejecutarse en CPU de smartphone y transcribir grabaciones en inglés sin enviar audio a un servidor, lo que reduce latencia y protege la privacidad.
- Subtitulado en tiempo casi real de contenido en inglés: con la variante CoreML fp16 en dispositivos Apple, el modelo procesa segmentos de 30 segundos y genera subtítulos localmente en reproductores o apps de vídeo.
- Dictado por voz en aplicaciones de productividad: integración en React Native mediante la librería de Software Mansion para convertir voz en texto en editores, chats o formularios.
- Accesibilidad para personas con discapacidad auditiva: transcripción on-device de conversaciones presenciales en inglés en apps de asistencia.
- Procesamiento por lotes de audio en el borde: la variante Vulkan fp16 o int8 permite transcribir archivos en GPUs integradas de portátiles sin infraestructura cloud.
- Filtrado y búsqueda de contenido hablado: transcripción local de grabaciones para indexación y búsqueda semántica en aplicaciones de archivo personal.
- Prototipado de pipelines ASR en investigación: las seis variantes permiten comparar precisión y rendimiento entre backends y precisiones sin reentrenar ni reconvertir el modelo.

## Benchmarks y rendimiento

La única métrica publicada en la model card es el WER (word error rate) codicioso sobre LibriSpeech test-clean con 150 clips, para la variante XNNPACK:

| Variante | WER LibriSpeech test-clean (150 clips) |
|---|---|
| XNNPACK fp32 | 2,78 |
| XNNPACK int8 (8da8w) | 2,72 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible, ya que no aplican a un modelo ASR. Tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 276 MB (MLX int8) y 1,1 GB (XNNPACK fp32) de pesos; el consumo real de memoria incluye buffers de activación y el runtime de ExecuTorch, por lo que conviene reservar al menos el doble del tamaño del artefacto.
- GPU recomendadas: no se especifican modelos concretos; la variante Vulkan está pensada para GPUs compatibles con Vulkan, la CoreML para Apple Neural Engine/GPU en dispositivos Apple y MLX para Apple Silicon.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs integradas y en móviles; la variante XNNPACK int8 (510 MB) está diseñada para CPU de smartphone.
- Opciones de despliegue: runtime ExecuTorch v1.4.1, librería React Native ExecuTorch, o carga directa en un runtime ExecuTorch propio siguiendo la nota de compatibilidad del repositorio de PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small.en-ExecuTorch (esta ficha) | 244 M | ventanas de 30 s | en | Apache 2.0 | `.pte` (ExecuTorch) |
| openai/whisper-small.en (upstream) | 244 M | ventanas de 30 s | en | Apache 2.0 | safetensors / PyTorch |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue | Apache 2.0 | safetensors / PyTorch |
| whisper-tiny.en | 39 M | ventanas de 30 s | en | Apache 2.0 | safetensors / PyTorch |

La diferencia principal frente al upstream es el formato y el pipeline de ejecución: esta versión está optimizada para on-device con backends específicos, mientras que el modelo original requiere PyTorch o un runtime de servidor. Frente a whisper-tiny.en, ofrece mayor precisión a costa de un tamaño unas seis veces mayor. No se dispone de comparativas de rendimiento con otros modelos ASR on-device en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas.
- Es una exportación, no un modelo nuevo: hereda los sesgos y errores de whisper-small.en de OpenAI.
- Riesgo de alucinación en audio con ruido, silencios largos o habla no inglesa, un comportamiento documentado en la familia Whisper.
- Compatibilidad estricta con ExecuTorch v1.4.1: versiones anteriores del runtime pueden fallar al cargar los `.pte`; no hay garantía de compatibilidad hacia adelante.
- El repositorio completo ocupa 32,1 GB, aunque cada variante individual es mucho menor; hay que descargar solo el artefacto necesario.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo upstream y de las dependencias de ExecuTorch.
- No se documentan latencias ni consumo energético en dispositivo, datos críticos para producción móvil.
- El pipeline de audio (resampling, normalización, espectrograma) debe replicarse correctamente; errores en el preprocesado degradan el WER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/software-mansion/whisper-small.en-ExecuTorch
- Modelo upstream: https://huggingface.co/openai/whisper-small.en
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
