# yaocl/Taiwan-Tongues-ASR-CE-v1.0

## Resumen

Taiwan-Tongues-ASR-CE-v1.0 es un modelo de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-large-v2` mediante fine-tuning, publicado por el autor `yaocl` en Hugging Face. Forma parte del proyecto Taiwan-Tongues-ASR-CE, orientado a la transcripcion de lenguas habladas en Taiwan: mandarin (`zh`), taiwanes min nan (`nan`), hakka (`hak`) e ingles (`en`). El modelo se distribuye exclusivamente en formato CTranslate2 (`model.bin`) para su uso con faster-whisper, lo que lo hace directamente desplegable en entornos de inferencia sin necesidad de conversion adicional.

La relevancia de este modelo radica en su cobertura de lenguas de bajos recursos como el taiwanes min nan y el hakka, que rara vez estan representadas en modelos ASR multilingues de proposito general. Al partir de Whisper large-v2, hereda la arquitectura encoder-decoder transformer de aproximadamente 1550 millones de parametros y una ventana de audio de 30 segundos por segmento, adaptada aqui mediante fine-tuning supervisado a las cuatro lenguas objetivo.

Se trata de un modelo de inferencia pura: el autor indica explicitamente que no esta pensado para reentrenamiento y remite a la variante `Taiwan-Tongues-ASR-CE-pretrained` para quienes necesiten pesos continuables. El repositorio ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | aproximadamente 1550 millones (heredados de whisper-large-v2; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (caracteristica de Whisper; no detallada en la model card) |
| Tipos de cuantizacion | no disponible (formato CTranslate2, admite cuantizacion int8/float16 en el runtime, no especificado por el autor) |
| Idiomas soportados | zh (mandarin), nan (taiwanes min nan), hak (hakka), en (ingles) |
| Licencia | other (sujeta a los terminos del proyecto Taiwan-Tongues-ASR-CE) |
| Formato de pesos | CTranslate2 (`model.bin`), con `config.json`, `preprocessor_config.json`, `tokenizer.json`, `vocabulary.json` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper large-v2 de OpenAI: un transformer encoder-decoder con atencion completa, disenado originalmente para transcripcion multilingue y traduccion de voz. El autor ha realizado un fine-tuning supervisado sobre el corpus del proyecto Taiwan-Tongues-ASR-CE, que incluye datos de mandarin, taiwanes min nan, hakka e ingles. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; solo remite al repositorio de GitHub del proyecto para consultar el pipeline de entrenamiento completo.

Tras el fine-tuning, los pesos se convirtieron al formato CTranslate2 para su uso con faster-whisper, una implementacion optimizada de inferencia que reduce latencia y consumo de memoria frente a la version original en PyTorch. El repositorio incluye los scripts de entrenamiento (`run.sh`, `train_asr.py`) y recomienda el uso de WebDataset en formato tar para entrenamiento en streaming. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion de voz a texto en mandarin, taiwanes min nan, hakka e ingles.
- Deteccion y manejo de audio multilingue dentro de la misma sesion, heredada de Whisper.
- Procesamiento de segmentos de audio de hasta 30 segundos por inferencia.
- Integracion directa con faster-whisper y CTranslate2 para despliegue de baja latencia.
- Soporte de marcas de tiempo a nivel de segmento (funcionalidad estandar de Whisper, no confirmada explicitamente en la model card).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No incluye modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y actas en entornos taiwaneses: el modelo puede procesar audio en mandarin y taiwanes min nan, util para empresas con plantillas mixtas linguisticas donde los modelos ASR estandar fallan con el min nan.
- Subtitulado de contenido audiovisual en hakka: permite generar subtitulos para television publica o archivos culturales en hakka, una lengua con escasa cobertura en herramientas comerciales.
- Digitalizacion de archivos orales historicos: el modelo facilita la transcripcion de grabaciones en taiwanes min nan para proyectos de preservacion linguistica y archivo sonoro.
- Atencion al cliente en centros de llamadas: integrado en pipelines de faster-whisper, permite transcribir llamadas en tiempo real o diferido con latencia reducida gracias a CTranslate2.
- Investigacion linguistica: util para corpus de habla espontanea en las cuatro lenguas, con marcas de tiempo que facilitan la alineacion forzada y el analisis fonetico.
- Sistemas de accesibilidad: transcripcion automatica de discursos y clases en entornos educativos taiwaneses donde se alterna mandarin, taiwanes e ingles.
- Moderacion y analisis de contenido audiovisual: transcripcion masiva de video para busqueda por texto en plataformas que alojan contenido en lenguas locales de Taiwan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-6 GB en float16 con CTranslate2 para whisper-large-v2 (estimacion estandar de la arquitectura base; no confirmada por el autor).
- GPU recomendadas: NVIDIA A100, H100, L4, T4 para produccion; RTX 3090 y RTX 4090 para desarrollo y despliegue local.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070 en adelante) usando cuantizacion int8 en CTranslate2.
- Opciones de despliegue: faster-whisper (recomendado por el autor), CTranslate2 directamente, servidores compatibles con faster-whisper (por ejemplo, wyoming-faster-whisper o endpoints propios). No es compatible con vLLM ni llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Taiwan-Tongues-ASR-CE-v1.0 | aprox. 1550 M | 30 s por segmento | zh, nan, hak, en | other | CTranslate2 |
| openai/whisper-large-v2 | aprox. 1550 M | 30 s por segmento | multilingue (99 idiomas) | MIT | PyTorch, safetensors |
| openai/whisper-large-v3 | aprox. 1550 M | 30 s por segmento | multilingue (99 idiomas) | MIT | PyTorch, safetensors |
| Taiwan-Tongues-ASR-CE-pretrained | aprox. 1550 M | 30 s por segmento | zh, nan, hak, en | other | PyTorch (continuable) |

La ventaja diferencial de este modelo frente a Whisper large-v2 y large-v3 es su especializacion en taiwanes min nan y hakka, lenguas con cobertura marginal en los modelos originales. Su limitacion principal es el formato de solo inferencia y una licencia restrictiva frente a la licencia MIT de los modelos base de OpenAI.

## Limitaciones y advertencias

- Modelo de solo inferencia: el autor indica explicitamente que no es adecuado para reentrenamiento; para fine-tuning adicional debe usarse `Taiwan-Tongues-ASR-CE-pretrained`.
- Licencia `other`: los terminos exactos dependen del proyecto Taiwan-Tongues-ASR-CE; es necesario revisarlos antes de cualquier uso comercial.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comportamiento comun en la familia Whisper.
- Cobertura limitada a cuatro lenguas; no se documenta rendimiento en otras variedades de min nan o hakka distintas de las del corpus de entrenamiento.
- Ventana de audio de 30 segundos por segmento: requiere segmentacion previa para audios largos.
- Sin benchmarks publicados: no es posible cuantificar la mejora frente a Whisper large-v2 en las lenguas objetivo.
- Sin descargas ni validacion comunitaria en el momento de la consulta: la robustez en produccion no esta contrastada por terceros.
- El repositorio no incluye pesos en formato PyTorch ni safetensors, lo que limita su uso fuera del ecosistema CTranslate2/faster-whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaocl/Taiwan-Tongues-ASR-CE-v1.0
- Repositorio del proyecto: https://github.com/adi-gov-tw/Taiwan-Tongues-ASR-CE
- Modelo preentrenado continuable: https://huggingface.co/adi-gov-tw/Taiwan-Tongues-ASR-CE-pretrained
- Dataset del proyecto: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-zhtw
- Modelo base: https://huggingface.co/openai/whisper-large-v2
