# software-mansion/whisper-base.en-ExecuTorch

## Resumen

`software-mansion/whisper-base.en-ExecuTorch` es la exportación del modelo Whisper base.en de OpenAI al formato `.pte` de ExecuTorch, preparada por Software Mansion para su uso con la librería React Native ExecuTorch. Whisper es un modelo de reconocimiento automático del habla (ASR) basado en una arquitectura transformer encoder-decoder entrenada por OpenAI sobre datos de audio supervisados a gran escala. Esta variante concreta no altera los pesos del modelo original: los convierte y cuantiza para su ejecución en dispositivo (on-device) en plataformas móviles y de escritorio.

El repositorio publica múltiples variantes por backend (CoreML, MLX, Vulkan y XNNPACK) y precisión (fp32, fp16, bf16 e int8), lo que permite elegir entre máxima fidelidad numérica y mínimo consumo de memoria según el hardware objetivo. El modelo está especializado únicamente en inglés y trabaja con la ventana estándar de 30 segundos de Whisper. Su relevancia actual radica en que facilita la integración de transcripción de voz local en aplicaciones React Native sin depender de servicios en la nube, con tamaños de artefacto que van desde los ~98 MB de la variante int8 de MLX hasta los 380 MB de la variante fp32 de XNNPACK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible en la informacion proporcionada (modelo base de Whisper, ~74 M segun el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (estandar de Whisper); no disponible como tokens |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (8da8w: activaciones int8 dinamicas, pesos int8 por canal) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch) |

Variantes publicadas:

| Ruta | Backend | Precision | Tamano |
|---|---|---|---|
| `coreml/whisper_base_en_coreml_fp16.pte` | coreml | fp16 | 140 MB |
| `mlx/whisper_base_en_mlx_bf16.pte` | mlx | bf16 | 139 MB |
| `mlx/whisper_base_en_mlx_int8.pte` | mlx | int8 | 97.8 MB |
| `vulkan/whisper_base_en_vulkan_fp16.pte` | vulkan | fp16 | 335 MB |
| `vulkan/whisper_base_en_vulkan_int8.pte` | vulkan | int8 | 120 MB |
| `xnnpack/whisper_base_en_xnnpack_fp32.pte` | xnnpack | fp32 | 380 MB |
| `xnnpack/whisper_base_en_xnnpack_int8.pte` | xnnpack | int8 | 103 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base.en de OpenAI, un transformer encoder-decoder que procesa espectrogramas log-Mel de audio de 30 segundos y genera tokens de texto. La exportación a ExecuTorch conserva la topología del modelo original y aplica cuantización selectiva según la variante: la versión int8 de XNNPACK usa activaciones int8 dinámicas y pesos int8 por canal (8da8w), mantiene los embeddings de tokens en int8 (`embedding_byte`) y cuantiza también la cabeza de logits con el mismo esquema. Las variantes int8 de Vulkan aplican la misma estrategia de embeddings en int8.

No se proporcionan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, composición de datos ni procesos de ajuste (RLHF/DPO), ya que esta ficha cubre únicamente la exportación. La innovación técnica destacable de este repositorio es la compilación multiplataforma a `.pte` con backends específicos (CoreML para Apple, MLX para Apple Silicon, Vulkan para GPU multiplataforma, XNNPACK para CPU) y la verificación de que la cuantización int8 no degrada la precisión: el WER en LibriSpeech test-clean es de 3,88 para int8 frente a 3,94 para fp32.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con transcripción de audio de hasta 30 segundos por ventana.
- Ejecución en dispositivo (on-device) mediante el runtime ExecuTorch, sin necesidad de conexión a red.
- Múltiples backends de aceleración: CoreML (Apple), MLX (Apple Silicon), Vulkan (GPU) y XNNPACK (CPU).
- Cuantización int8 con precisión de transcripción equivalente o ligeramente superior a fp32 en la prueba reportada.
- Integración con React Native ExecuTorch mediante el pipeline de tareas de la librería.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de voz en aplicaciones React Native: el modelo se integra como pipeline de ASR en React Native ExecuTorch, permitiendo dictado y transcripción local en iOS y Android sin enviar audio a servidores.
- Notas de voz offline en móviles: con la variante int8 de XNNPACK (~103 MB) o MLX (~98 MB), la transcripción puede ejecutarse en dispositivo en escenarios sin conectividad.
- Subtitulado y accesibilidad en tiempo real: la ventana de 30 segundos de Whisper permite procesar fragmentos de audio y generar texto para subtítulos en aplicaciones de accesibilidad.
- Procesamiento por lotes de grabaciones cortas en escritorio: la variante Vulkan fp16/int8 permite transcribir archivos de audio localmente en equipos con GPU compatible con Vulkan.
- Asistentes de voz locales: como componente de entrada de texto en asistentes que operan íntegramente en el dispositivo, reduciendo la exposición de datos de voz.
- Pipelines de análisis de llamadas o reuniones en inglés: transcripción local de segmentos de 30 segundos para posterior resumen o indexación, con la ventaja de que el modelo base (~74 M parámetros) tiene requisitos de memoria reducidos.
- Prototipado de aplicaciones de voz multiplataforma: el soporte de cuatro backends permite validar el mismo modelo en distintos entornos (Apple, GPU, CPU) cambiando únicamente el artefacto `.pte`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER LibriSpeech test-clean (150 clips), XNNPACK fp32 | 3,94 |
| WER LibriSpeech test-clean (150 clips), XNNPACK int8 | 3,88 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- Memoria: los artefactos van de 97,8 MB (MLX int8) a 380 MB (XNNPACK fp32); el requisito de VRAM/RAM para inferencia es del orden del tamaño del artefacto más los buffers de activación, por lo que cabe holgadamente en dispositivos móviles y GPUs de consumo.
- GPU recomendadas: no se especifican modelos concretos; las variantes CoreML y MLX están orientadas a hardware Apple, Vulkan a GPUs compatibles con Vulkan, y XNNPACK a CPU.
- Compatibilidad con GPU de consumo: sí, las variantes int8 (~98-120 MB) son adecuadas para dispositivos móviles y GPUs de gama media/baja.
- Despliegue: runtime ExecuTorch v1.4.1 para la mayoría de variantes; las variantes int8 de XNNPACK y Vulkan se exportaron con v1.6.0. Integración mediante React Native ExecuTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base.en-ExecuTorch | ~74 M (base de Whisper) | audio 30 s | WER 3,88-3,94 (LibriSpeech test-clean) | Apache 2.0 | Hugging Face (`.pte`) |
| openai/whisper-base.en | ~74 M | audio 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face (PyTorch) |
| whisper-small.en | ~244 M | audio 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face (PyTorch) |

La principal diferencia frente al modelo original de OpenAI es el formato: `.pte` para ExecuTorch en lugar de pesos PyTorch, con cuantizaciones int8/fp16/bf16 y backends específicos para ejecución en dispositivo. No se dispone de datos comparativos de rendimiento con otras variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no transcribe otros idiomas.
- Ventana de audio limitada a 30 segundos por segmento, estándar de Whisper; audios más largos requieren segmentación previa.
- Los archivos se publicaron para ExecuTorch v1.4.1 (y v1.6.0 para int8 XNNPACK/Vulkan); ExecuTorch no garantiza compatibilidad hacia adelante, por lo que runtimes más antiguos pueden fallar al cargarlos.
- Riesgo de alucinación inherente a los modelos Whisper en audio con ruido, silencios o habla no inglesa, donde pueden generar texto inventado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo original de OpenAI y de la librería React Native ExecuTorch.
- El repositorio ocupa 13,4 GB en total por incluir todas las variantes; para producción conviene descargar solo el artefacto necesario.
- No se documentan sesgos específicos ni evaluaciones fuera de LibriSpeech test-clean.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/whisper-base.en-ExecuTorch
- Modelo original: https://huggingface.co/openai/whisper-base.en
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
