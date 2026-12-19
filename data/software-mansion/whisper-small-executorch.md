# software-mansion/whisper-small-ExecuTorch

## Resumen

`software-mansion/whisper-small-ExecuTorch` es la exportación del modelo de reconocimiento automático del habla Whisper Small de OpenAI a formato ExecuTorch (`.pte`), preparada por Software Mansion para su uso con la librería React Native ExecuTorch. El objetivo es ejecutar transcripción de audio directamente en dispositivos (móviles, escritorio) sin depender de la nube, mediante runtimes optimizados para distintos backends de aceleración.

El repositorio incluye seis variantes compiladas para Core ML (fp16), MLX (int8), Vulkan (fp16 e int8) y XNNPACK (fp32 e int8), cubriendo así iOS/macOS, Apple Silicon, GPUs multiplataforma y CPU genérica. La variante XNNPACK int8 ocupa 283 MB y mantiene una degradación mínima de WER respecto a fp32, lo que la hace adecuada para despliegues en dispositivos con memoria limitada.

La relevancia actual radica en la creciente demanda de ASR local y privado en aplicaciones móviles, donde el coste y la latencia de la inferencia en servidor son problemáticos y la normativa de privacidad desaconseja enviar audio a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI, exportado a ExecuTorch) |
| Parametros totales | No disponible en la informacion proporcionada (modelo upstream: whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | fp32, fp16, int8 (8da8w: activaciones int8 dinamicas, pesos int8 por canal) |
| Idiomas soportados | Evaluado en en, de, es, pl, fr, zh; lista completa de idiomas no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.pte` (ExecuTorch), con `tokenizer.json` y ficheros `config.json` por backend |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small de OpenAI, un transformer encoder-decoder diseñado para transcripción y traducción de voz, entrenado por OpenAI sobre datos de audio supervisado a gran escala. Esta ficha no contiene detalles adicionales sobre el entrenamiento del modelo upstream (número de tokens, composición del dataset, uso de RLHF/DPO, etc.), por lo que esos datos se consideran no disponibles en la información proporcionada.

La aportación de este repositorio es la exportación a ExecuTorch, un runtime de PyTorch para inferencia en dispositivo. Se ofrecen variantes específicas por backend: Core ML con fp16 (462 MB), MLX con int8 (276 MB), Vulkan con fp16 (881 MB) e int8 (371 MB), y XNNPACK con fp32 (1,1 GB) e int8 (283 MB). Las variantes int8 de XNNPACK y Vulkan mantienen el embedding de tokens en int8 (`embedding_byte`) y la de XNNPACK cuantiza además la cabeza de logits en 8da8w. Los ficheros están publicados para ExecuTorch v1.4.1, salvo las variantes int8 de XNNPACK y Vulkan, exportadas con v1.6.0; ExecuTorch no garantiza compatibilidad hacia adelante.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en múltiples idiomas.
- Ejecución en dispositivo mediante ExecuTorch, sin necesidad de servidor.
- Variantes optimizadas para distintos aceleradores: Core ML (Apple), MLX (Apple Silicon), Vulkan (GPU multiplataforma) y XNNPACK (CPU).
- Cuantización int8 con pérdida mínima de precisión respecto a fp32 según los datos publicados.
- Integración con React Native ExecuTorch mediante las constantes del registro de modelos de la librería.
- Soporte de tool calling, agentes, visión, audio de salida o modo de razonamiento: no disponible (el modelo es exclusivamente ASR).

## Casos de uso

- Transcripción local en aplicaciones móviles React Native: usar la variante XNNPACK int8 (283 MB) o Core ML fp16 (462 MB) para transcribir notas de voz sin enviar audio a servidores, reduciendo latencia y cumpliendo requisitos de privacidad.
- Subtitulado de vídeo en tiempo casi real en dispositivos Apple: la variante MLX int8 (276 MB) aprovecha Apple Silicon para transcripción en local en apps de edición o reproducción.
- Asistentes de voz offline: integrar el modelo en un pipeline de captura de audio y transcripción en el dispositivo, evitando dependencias de red en escenarios sin conectividad.
- Dictado y accesibilidad: aplicaciones de entrada de texto por voz para usuarios con movilidad reducida, donde la ejecución local elimina costes recurrentes de API.
- Procesamiento por lotes de grabaciones en CPU genérica: la variante XNNPACK fp32 (1,1 GB) permite transcribir ficheros en servidores sin GPU, con la variante int8 como alternativa de menor huella.
- Transcripción multilingüe en aplicaciones de viaje o atención al cliente: el modelo cubre al menos en, de, es, pl, fr y zh según la evaluación publicada, útil para interfaces multilingües en dispositivo.
- Pipelines de análisis de audio en escritorio con GPU: la variante Vulkan fp16 (881 MB) o int8 (371 MB) permite acelerar la transcripción en equipos con GPU compatibles con Vulkan.

## Benchmarks y rendimiento

WER (CER para zh) con decodificación greedy frente al fichero fp32, en LibriSpeech test-clean (150 clips) y FLEURS (80 por idioma):

| Precision | en | de | es | pl | fr | zh |
|---|---|---|---|---|---|---|
| fp32 | 2,84 | 12,01 | 8,05 | 22,57 | 20,71 | 10,81 |
| int8 | 2,90 | 11,69 | 8,10 | 22,92 | 20,90 | 10,96 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje generativo general.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: depende de la variante; los ficheros `.pte` ocupan entre 276 MB (MLX int8) y 1,1 GB (XNNPACK fp32), más el overhead del runtime y de las activaciones.
- GPU recomendadas: no se especifican modelos concretos; la variante Vulkan está pensada para GPUs compatibles con Vulkan, la variante Core ML para hardware Apple y la variante MLX para Apple Silicon.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño reducido de los ficheros (283-462 MB en las variantes cuantizadas), aunque no se aportan requisitos mínimos confirmados.
- Opciones de despliegue: ExecuTorch (v1.4.1 para la mayoría de variantes, v1.6.0 para int8 de XNNPACK y Vulkan) y React Native ExecuTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-ExecuTorch | No disponible (upstream whisper-small) | No disponible | WER 2,84-2,90 en LibriSpeech test-clean (en), según tabla publicada | apache-2.0 | Hugging Face, formato `.pte` |
| openai/whisper-small | No disponible en esta ficha | No disponible | No disponible en esta ficha | apache-2.0 | Hugging Face, formato PyTorch |
| Otras variantes ExecuTorch de Whisper | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas más allá del modelo upstream.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo; al tratarse de Whisper Small, cabe esperar los sesgos propios del modelo upstream, pero no están documentados aquí.
- Riesgo de alucinación en transcripciones con audio ruidoso o silencioso: no se documenta en la información disponible, aunque es un comportamiento conocido de la familia Whisper.
- La lista completa de idiomas soportados no está disponible; la evaluación solo cubre en, de, es, pl, fr y zh.
- Compatibilidad de runtime: los ficheros están publicados para ExecuTorch v1.4.1 (y v1.6.0 para int8 de XNNPACK y Vulkan); ExecuTorch no garantiza compatibilidad hacia adelante, por lo que un runtime más antiguo puede fallar al cargarlos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El tamaño del repositorio (37,2 GB) es muy superior a la suma de los ficheros listados en la model card; conviene revisar el contenido real antes de clonar.
- No se proporcionan datos de latencia, throughput ni requisitos mínimos de hardware, lo que dificulta estimar el rendimiento en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/whisper-small-ExecuTorch
- Modelo upstream: https://huggingface.co/openai/whisper-small
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
