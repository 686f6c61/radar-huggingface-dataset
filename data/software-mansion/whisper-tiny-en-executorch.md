# software-mansion/whisper-tiny.en-ExecuTorch

## Resumen

whisper-tiny.en-ExecuTorch es la exportación del modelo de reconocimiento automático del habla whisper-tiny.en de OpenAI al formato `.pte` de ExecuTorch, publicada por Software Mansion para su uso en la librería React Native ExecuTorch. El modelo original es un transformer encoder-decoder de 39 millones de parámetros entrenado por OpenAI para transcripción de audio en inglés, y esta versión lo empaqueta en artefactos listos para ejecutarse en el dispositivo (on-device) en plataformas móviles y de escritorio.

La relevancia de esta ficha radica en que permite integrar transcripción de voz en inglés directamente en aplicaciones React Native sin depender de servicios en la nube, con variantes optimizadas para distintos backends de hardware: CoreML (Apple), MLX (Apple Silicon), Vulkan (GPU multiplataforma) y XNNPACK (CPU). Se ofrecen versiones en fp32, fp16, bf16 e int8, con tamaños que van desde 57,1 MB hasta 222 MB, lo que facilita el despliegue en dispositivos con recursos limitados.

El repositorio está bajo licencia Apache 2.0, soporta únicamente inglés y está pensado para tareas de transcripción de audio (pipeline `automatic-speech-recognition`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 39 millones (modelo original whisper-tiny.en) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos en Whisper) |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (8da8w: activaciones int8 dinamicas, pesos int8 por canal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch) |

## Arquitectura y entrenamiento

El modelo subyacente es whisper-tiny.en de OpenAI, un transformer encoder-decoder con 39 millones de parámetros diseñado para transcripción de audio en inglés. El encoder procesa espectrogramas mel de audio y el decoder genera tokens de texto de forma autorregresiva. El entrenamiento original de Whisper se realizó sobre 680.000 horas de audio supervisado multilingüe y multitarea, aunque esta ficha no incluye detalles adicionales sobre la composición del dataset ni sobre fases de RLHF o DPO.

La innovación principal de esta publicación no está en el modelo base, sino en la exportación a ExecuTorch con múltiples backends y precisiones. Las variantes int8 de XNNPACK y Vulkan emplean cuantización 8da8w (activaciones int8 dinámicas y pesos int8 por canal), mantienen los embeddings de tokens en int8 (`embedding_byte`) y, en el caso de XNNPACK, cuantizan también la cabeza de logits. Según la model card, el WER greedy en LibriSpeech test-clean (150 clips) es de 4,64 para fp32 y 4,67 para int8, lo que indica una degradación mínima por la cuantización.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Ejecución on-device mediante el runtime ExecuTorch, sin necesidad de conexión a red.
- Compatibilidad con múltiples backends de aceleración: CoreML (Apple), MLX (Apple Silicon), Vulkan (GPU) y XNNPACK (CPU).
- Variantes cuantizadas en int8 para reducir huella de memoria y tamaño de artefacto.
- Integración con React Native ExecuTorch mediante el registro de modelos de la librería.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión ni capacidades de agente.
- Capacidad multilingüe limitada al inglés exclusivamente.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo puede convertir grabaciones de audio en texto directamente en el dispositivo, sin enviar datos a servidores externos, lo que reduce latencia y mejora la privacidad.
- Subtitulado en tiempo real de contenido en inglés: integrado en una app React Native, permite generar subtítulos de vídeos o reuniones grabadas en inglés con un modelo de 39 millones de parámetros que cabe en memoria de móvil.
- Asistentes de voz offline: aplicaciones de accesibilidad o productividad que necesitan dictado por voz en inglés sin conexión, usando la variante int8 de XNNPACK (61,1 MB) para minimizar el tamaño de la app.
- Procesamiento de audio en el borde (edge computing): dispositivos IoT o wearables con capacidad de cómputo limitada que requieren transcripción local de comandos o mensajes cortos en inglés.
- Anonimización y análisis de llamadas: pipelines que transcriben audio localmente antes de aplicar filtros de privacidad o extracción de entidades, evitando exponer audio crudo a servicios cloud.
- Aplicaciones educativas de idiomas: práctica de pronunciación o evaluación de speaking en inglés mediante transcripción on-device que compara la salida del modelo con el texto esperado.
- Prototipado rápido en React Native: desarrolladores que quieren añadir ASR a una app sin gestionar infraestructura de servidores ni claves de API, usando el registro de modelos de React Native ExecuTorch.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER greedy en LibriSpeech test-clean (150 clips), fp32 | 4,64 |
| WER greedy en LibriSpeech test-clean (150 clips), int8 | 4,67 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 57,1 MB (MLX int8) y 222 MB (XNNPACK fp32) según la variante; el modelo base tiene 39 millones de parámetros.
- GPU recomendadas: no se especifican modelos concretos; las variantes CoreML y MLX están orientadas a hardware Apple (Apple Silicon y Neural Engine), la variante Vulkan a GPU compatibles con Vulkan en móvil y escritorio.
- Cabe en GPU de consumo: sí, por tamaño (menos de 250 MB en todas las variantes), aunque el objetivo principal es la ejecución en dispositivos móviles.
- Opciones de despliegue: runtime ExecuTorch (v1.4.1 para fp32/fp16/bf16; v1.6.0 para int8 XNNPACK y Vulkan), integrado en React Native ExecuTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-tiny.en-ExecuTorch | 39 M | No disponible (audio 30 s) | Ingles | Apache 2.0 | `.pte` (ExecuTorch) | Hugging Face |
| whisper-tiny.en (OpenAI) | 39 M | No disponible (audio 30 s) | Ingles | Apache 2.0 | PyTorch/safetensors | Hugging Face |
| whisper-tiny (OpenAI) | 39 M | No disponible (audio 30 s) | Multilingue | Apache 2.0 | PyTorch/safetensors | Hugging Face |

La diferencia clave frente a las versiones originales de OpenAI es el formato de despliegue: `.pte` para ExecuTorch con variantes por backend y precisión, orientado a ejecución on-device en React Native, frente a los pesos PyTorch estándar. No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe otros idiomas.
- Al ser un modelo tiny (39 M), la precisión en audio con ruido, acentos marcados o vocabulario técnico es inferior a la de modelos Whisper de mayor tamaño.
- Riesgo de alucinación en segmentos de silencio o audio de baja calidad, comportamiento conocido en la familia Whisper.
- Los archivos están exportados para ExecuTorch v1.4.1 (y v1.6.0 para int8 XNNPACK y Vulkan); ExecuTorch no garantiza compatibilidad hacia adelante, por lo que un runtime más antiguo puede fallar al cargar los `.pte`.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo original de OpenAI.
- El repositorio ocupa 8,8 GB en total, aunque cada artefacto individual es mucho menor; hay que descargar solo la variante necesaria.
- No se proporcionan datos de latencia ni throughput, por lo que el rendimiento real depende del dispositivo y del backend elegido.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/whisper-tiny.en-ExecuTorch
- Modelo original: https://huggingface.co/openai/whisper-tiny.en
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
