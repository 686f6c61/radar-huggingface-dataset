# tomato949/zipformer-ko-streaming-323m

## Resumen

`tomato949/zipformer-ko-streaming-323m` es un modelo de reconocimiento automático del habla (ASR) en streaming para coreano, publicado por el usuario tomato949 en Hugging Face. Se basa en la arquitectura Zipformer con decodificador de tipo transducer (RNN-T), un diseño habitual en el ecosistema sherpa-onnx para transcripción en tiempo real con baja latencia. El nombre indica un tamaño de aproximadamente 323 millones de parámetros y capacidad de operación en modo streaming.

El modelo se distribuye en formato ONNX y está etiquetado para su uso con sherpa-onnx, lo que facilita su despliegue en entornos de producción sin necesidad de frameworks de deep learning completos. El repositorio ocupa 1,5 GB y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La relevancia de este modelo radica en su especialización en coreano y su orientación a streaming, un nicho con menos opciones abiertas que el ASR en inglés. No obstante, la información pública disponible es muy limitada: no hay métricas de benchmarks, detalles de entrenamiento ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con decodificador transducer (RNN-T) |
| Parametros totales | ~323 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | sherpa-onnx |
| Tamano del repositorio | 1,5 GB |
| Modo de inferencia | streaming |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer, una variante eficiente del transformer diseñada para tareas de reconocimiento de voz que combina capas con resoluciones temporales decrecientes y mecanismos de atención optimizados. El decodificador es de tipo transducer (RNN-T), lo que permite decodificación incremental sin necesidad de ventanas de audio completas, característica esencial para el modo streaming.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o horas de audio utilizadas, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco hay detalles sobre innovaciones técnicas específicas más allá de las propias de Zipformer y sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla en coreano en modo streaming.
- Transcripción incremental con baja latencia, adecuada para audio en tiempo real.
- Integración nativa con sherpa-onnx para despliegue en C++, Python, Android, iOS y otros entornos.
- Ejecución en formato ONNX, compatible con runtime de inferencia ligero.
- No se ha documentado soporte de tool calling, agentes, visión, audio adicional ni capacidades multilingües más allá del coreano.

## Casos de uso

- Subtitulado en directo de contenido en coreano: el modo streaming permite generar transcripciones incrementales con latencia reducida, adecuado para retransmisiones o videollamadas.
- Asistentes de voz en coreano: integración en aplicaciones móviles o de escritorio mediante sherpa-onnx para comandos y dictado.
- Transcripción de reuniones y llamadas: el modelo puede procesar audio continuo y emitir texto parcial conforme se habla.
- Sistemas de atención al cliente con reconocimiento de voz: transcripción en tiempo real de consultas telefónicas en coreano.
- Indexación y búsqueda de audio: conversión de archivos de audio en coreano a texto para motores de búsqueda o sistemas de archivado.
- Accesibilidad: generación de subtítulos automáticos para personas con discapacidad auditiva en contenido coreano.
- Pipelines de análisis de medios: extracción de transcripciones para análisis de sentimiento o resumen posterior en entornos de producción ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 323 millones de parámetros en ONNX, la inferencia en CPU es viable y en GPU requeriría aproximadamente 1-2 GB en precisión completa, menos con cuantización.
- GPU recomendadas: no hay datos específicos; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4090 o superiores, así como en A100/H100 para despliegues a gran escala.
- Compatibilidad con GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: sherpa-onnx (principal), con soporte en Python, C++, Android, iOS y otros; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Streaming | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tomato949/zipformer-ko-streaming-323m | ~323M | no disponible | Sí | Coreano | no disponible | Gated |
| Whisper large-v3 (OpenAI) | ~1550M | 30 s por ventana | No nativo | Multilingüe | MIT | Abierta |
| Zipformer streaming (k2-fsa/sherpa-onnx) | Variable | no disponible | Sí | Multilingüe | Apache 2.0 (habitual) | Abierta |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Solo soporta coreano; no hay capacidades multilingües documentadas.
- No hay benchmarks publicados que permitan evaluar su precisión frente a alternativas.
- No se documenta el dataset de entrenamiento, lo que dificulta evaluar sesgos o cobertura domain-specific.
- Riesgo de alucinación en transcripciones con audio ruidoso o acentos no representados en el entrenamiento, aunque no hay datos específicos al respecto.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un modelo reciente o poco validado por la comunidad.
- Fecha de creación en el futuro (2026-12-23) según los metadatos, lo que puede indicar un error de registro o un modelo de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/tomato949/zipformer-ko-streaming-323m
- sherpa-onnx (repositorio del runtime): https://github.com/k2-fsa/sherpa-onnx
- Zipformer (paper de referencia): https://arxiv.org/abs/2310.11230
