# TheStageAI/thewhisper-large-v3-turbo

## Resumen

TheWhisper-Large-V3-Turbo es una variante optimizada del modelo de reconocimiento automático del habla (ASR) Whisper Large V3 Turbo de OpenAI, desarrollada por TheStage AI. El objetivo es claro: llevar un modelo de transcripción multilingüe de alta calidad a entornos de tiempo real, baja latencia y bajo consumo en plataformas muy diversas, incluyendo GPUs NVIDIA, Apple Silicon (CoreML / Neural Engine) y dispositivos Android con Qualcomm Snapdragon. Frente al Whisper original, que resulta pesado para inferencia en dispositivo, esta versión aplica un proceso de compresión y compilación selectiva por capas mediante la herramienta propietaria ANNA (Automated Neural Networks Accelerator).

El modelo pertenece a la familia "ElasticModels", que ofrece cuatro variantes de compromiso entre tamaño, latencia y calidad: XL (matemáticamente equivalente, solo compilada), L (pérdida inferior al 1 %), M (degradación menor al 1,5 %) y S (la más rápida, con degradación menor al 2 %). Esta escalera permite elegir el punto de operación según el hardware y el presupuesto de latencia. El checkpoint subyacente conserva la arquitectura encoder-decoder transformer de Whisper y sus 808,9 millones de parámetros, y mantiene el soporte multilingüe de 99 idiomas del modelo base, aunque la model card lista explícitamente 27 idiomas en el campo `language`.

La relevancia actual reside en la combinación de tres factores: la licencia CC-BY-4.0 (permite uso comercial con atribución), la disponibilidad de pesos en safetensors, ONNX y CoreML, y la existencia de SDKs para iOS, macOS y Android. Esto lo convierte en una opción práctica para aplicaciones de transcripción en dispositivo donde enviar audio a la nube no es viable por latencia, privacidad o coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), optimizado por capas con ANNA |
| Parámetros totales | 808.878.080 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos; audio largo mediante pipeline VAD (TheStageASRPipelineVAD) |
| Tipos de cuantización | Variantes XL, L, M y S (compresión selectiva por capas); pesos en safetensors, ONNX y CoreML |
| Idiomas soportados | 99 idiomas en el modelo base; 27 listados explícitamente (en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, ONNX, CoreML |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con 809 millones de parámetros entrenado por OpenAI sobre datos de audio multilingües supervisados y no supervisados. Whisper Large V3 Turbo reduce el número de capas del decoder respecto a Large V3 (de 32 a 4), lo que rebaja sustancialmente el coste computacional manteniendo calidad cercana. TheStage AI no reentrena el modelo desde cero: aplica una compresión guiada por capas mediante ANNA, que decide qué algoritmos de compresión (cuantización, poda selectiva, fusión de operadores) aplicar a cada capa para alcanzar un objetivo de latencia o tamaño con una degradación controlada. Las variantes L, M y S corresponden a distintos niveles de agresividad, con degradaciones declaradas de menos del 1 %, 1,5 % y 2 % respectivamente sobre los benchmarks correspondientes.

La innovación técnica principal no está en el entrenamiento sino en el despliegue: compilación a CoreML para Neural Engine de Apple, exportación a ONNX y optimización para CUDA. El paquete incluye un pipeline ASR con detección de actividad de voz (Silero VAD) que segmenta audio largo en pausas, empaqueta la voz en ventanas de 30 segundos y calcula las características log-Mel en GPU, lo que permite transcribir grabaciones de cualquier duración sin perder contexto entre segmentos. No se documentan en la información disponible detalles sobre datos de entrenamiento adicionales, RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe con detección automática o selección explícita de idioma.
- Transcripción de audio de cualquier duración mediante pipeline VAD con segmentación por pausas.
- Inferencia en tiempo real con baja latencia en GPU NVIDIA, Apple Silicon y Qualcomm Snapdragon.
- Despliegue en dispositivo (on-device) en iOS, macOS y Android a través de los SDKs oficiales.
- Exportación a CoreML y ONNX para integración en aplicaciones nativas.
- Ejecución en streaming, con procesamiento por ventanas de 30 segundos.
- Compatibilidad con Hugging Face Transformers para el checkpoint original (sin motores de aceleración).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el modelo procesa audio en ventanas de 30 segundos con latencia baja, lo que permite generar subtítulos en directo en aplicaciones de escritorio o móvil sin depender de servicios en la nube.
- Subtitulado automático en dispositivos móviles: gracias a los SDKs de iOS y Android y a la compilación CoreML/Qualcomm, la transcripción se ejecuta en el propio teléfono, preservando la privacidad del audio del usuario.
- Asistentes de voz offline: aplicaciones de notas de voz o dictado que funcionan sin conexión, usando la variante S o M para minimizar consumo de batería en dispositivos con recursos limitados.
- Análisis de llamadas de atención al cliente: procesamiento por lotes de grabaciones largas con el pipeline VAD para generar transcripciones indexables, aprovechando la variante XL o L para máxima fidelidad.
- Accesibilidad y documentación médica: transcripción de consultas o dictados clínicos en entornos donde el audio no puede salir del dispositivo por cumplimiento normativo, con la variante L para minimizar errores.
- Investigación lingüística multilingüe: transcripción de corpus en 27 idiomas documentados para estudios comparativos, con la posibilidad de elegir la variante según el presupuesto de cómputo.
- Integración en pipelines de datos: despliegue como contenedor Docker con API REST para procesar grandes volúmenes de audio en servidores con GPUs NVIDIA (A100, H100, L4, L40S, RTX 4090).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card menciona gráficas comparativas entre Whisper original y TheStage AI Whisper, y declara degradaciones de precisión por variante (menos del 1 % para L, menos del 1,5 % para M, menos del 2 % para S), pero no incluye cifras concretas de WER, MMLU ni otros conjuntos de evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 809 millones de parámetros, la inferencia en fp16 requiere aproximadamente 1,6 GB de pesos más memoria de activaciones, por lo que cabe holgadamente en GPUs de consumo.
- GPUs recomendadas (según la model card): A100 (80 GB), H100, H200, L4, L40S, RTX 4090, RTX 5090, RTX PRO 6000.
- Tamaño máximo de lote declarado: H200 hasta 256; A100, H100 y RTX PRO 6000 hasta 128; L4, L40S, RTX 4090 y RTX 5090 hasta 64.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 5090 y presumiblemente en GPUs con 8 GB o más, aunque no se detalla el mínimo exacto.
- Despliegue: Python SDK ElasticModels, contenedores Docker con API REST, CoreML (Apple), ONNX, y Hugging Face Transformers para el checkpoint original.
- Requisitos de sistema: Linux con glibc 2.34 o superior, Python 3.10-3.12, CPU Intel/AMD x86_64, CUDA 12.8 o superior.
- Latencia y throughput: no disponibles cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheWhisper-Large-V3-Turbo (este) | 809 M | Ventanas de 30 s + VAD | 99 (27 documentados) | CC-BY-4.0 | HF, CoreML, ONNX, SDKs iOS/Android |
| openai/whisper-large-v3-turbo | 809 M | Ventanas de 30 s | 99 | MIT | HF |
| openai/whisper-large-v3 | 1.550 M | Ventanas de 30 s | 99 | MIT | HF |
| openai/whisper-small | 244 M | Ventanas de 30 s | 99 | MIT | HF |

La diferencia principal frente al Whisper Large V3 Turbo original es el proceso de compresión y los formatos de despliegue (CoreML, ONNX, SDKs móviles), no la arquitectura. Frente a Whisper Large V3, este modelo es aproximadamente la mitad de grande y más rápido, a costa de una ligera pérdida de calidad. Frente a Whisper Small, ofrece mayor precisión pero también mayor coste computacional. No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar estas diferencias.

## Limitaciones y advertencias

- La licencia CC-BY-4.0 permite uso comercial con atribución, pero requiere mantener el aviso de copyright y la referencia a la licencia.
- El acceso a las variantes optimizadas (ElasticModels) requiere un token de acceso de TheStage AI y la instalación de paquetes desde un repositorio privado (JFrog), lo que introduce una dependencia de proveedor.
- Las variantes S y M sacrifican precisión (hasta un 2 % y un 1,5 % de degradación respectivamente), lo que puede ser inaceptable en dominios sensibles como transcripción médica o legal.
- El modelo está especializado exclusivamente en ASR; no soporta tool calling, agentes, visión ni otras tareas generativas.
- El procesamiento de audio largo depende del pipeline VAD incluido en ElasticModels, no del modelo en sí; sin ese pipeline, la ventana se limita a 30 segundos.
- La model card lista 27 idiomas en el campo `language`, aunque el modelo base soporta 99; no se detalla el rendimiento por idioma ni si todos mantienen la calidad del original.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos con ruido, silencios o audio de baja calidad.
- Requiere CUDA 12.8 o superior y Linux con glibc 2.34 o superior para el despliegue en GPU; no se documenta soporte para Windows nativo.
- La versión 0.2.4.post0 del paquete ElasticModels falla con RTX PRO 6000 (error de licencia); se requiere una versión posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio GitHub TheWhisper: https://github.com/TheStageAI/TheWhisper/tree/main
- SDK para Apple: https://github.com/TheStageAI/AppleSDK
- SDK para Android: https://github.com/TheStageAI/AndroidSDK
