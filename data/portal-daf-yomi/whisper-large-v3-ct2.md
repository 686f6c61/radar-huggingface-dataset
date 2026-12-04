# portal-daf-yomi/whisper-large-v3-ct2

## Resumen

Whisper-large-v3-ct2 es una conversion al formato CTranslate2 del modelo Whisper Large v3, afinada especificamente para el reconocimiento automatico de habla en hebreo centrado en el estudio del Talmud y el Daf Yomi. Lo desarrolla el proyecto portal-daf-yomi, que mantiene un portal de estudio diario del Talmud, y resuelve un problema muy concreto: la transcripcion de clases y lecciones orales en hebreo rabinico, con terminologia aramea y estructura discursiva propia del texto talmudico, un dominio que los modelos Whisper genericos cubren con numerosos errores.

El modelo parte de Whisper Large v3 (arquitectura transformer encoder-decoder de tipo speech-to-text, aproximadamente 1.550 millones de parametros) y ha sido reentrenado o ajustado sobre el dataset propio portal-daf-yomi-whisper-talmud-dataset. El resultado se distribuye ya convertido a CTranslate2, el formato que consume faster-whisper, lo que permite inferencia significativamente mas rapida y con menor uso de memoria que la implementacion original de OpenAI, manteniendo la precision del ajuste.

Es relevante ahora porque el acceso esta restringido (gated) y el repositorio tiene un tamano de 3,1 GB, lo que refleja pesos en precision reducida (probablemente float16 o int8) listos para produccion. Su licencia CC BY 4.0 permite uso comercial con atribucion, algo poco habitual en modelos derivados de Whisper Large v3, cuyo peso original tiene licencia MIT, y lo hace atractivo para plataformas de transcripcion de contenido religioso o educativo en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3), convertido a CTranslate2 |
| Parametros totales | Aproximadamente 1.550 millones (heredados de Whisper Large v3; no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (caracteristica estandar de Whisper); contexto textual no aplicable |
| Tipos de cuantizacion | Pesos CTranslate2 (el repositorio de 3,1 GB sugiere float16 o int8; no se especifica en la informacion disponible) |
| Idiomas soportados | Hebreo (he) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large v3: un transformer encoder-decoder entrenado originalmente por OpenAI para transcripcion y traduccion de voz multilingue, con 1.550 millones de parametros y una ventana de audio de 30 segundos por inferencia. Este repositorio no contiene los pesos en formato PyTorch/safetensors, sino su conversion a CTranslate2, que aplica optimizaciones de inferencia (fusión de operaciones, cuantizacion opcional y gestion eficiente de memoria) orientadas al runtime de faster-whisper.

El ajuste se realizo sobre el dataset portal-daf-yomi-whisper-talmud-dataset, un corpus propio del proyecto con grabaciones de estudio talmudico en hebreo. No se detalla en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; Whisper se entrena de forma supervisada sobre pares audio-transcripcion, por lo que lo esperable es un fine-tuning supervisado sobre el modelo base. La innovacion principal no es arquitectonica sino de dominio: especializacion en vocabulario rabinico, arameo y estructura de leccion oral, junto con el empaquetado en CTranslate2 para despliegue rapido.

## Capacidades

- Reconocimiento automatico de habla (ASR) en hebreo, con especializacion en discurso rabinico y terminologia talmudica.
- Transcripcion de audio de hasta 30 segundos por segmento, con encadenamiento de segmentos para audios largos.
- Manejo de vocabulario tecnico del Talmud, incluyendo terminos en arameo y nombres de tratados y comentaristas.
- Capacidad de transcribir clases y lecciones orales de estructura larga y discursiva.
- No se documentan capacidades de traduccion, diarizacion de hablantes ni salida con marcas de tiempo en la model card; faster-whisper las soporta a nivel de runtime, pero su calidad en este ajuste concreto no esta verificada.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de clases de Talmud y Daf Yomi: el modelo convierte grabaciones de shiurim (lecciones) en texto, aprovechando su ajuste sobre vocabulario rabinico para reducir errores en terminos arameos y referencias a tratados.
- Plataformas de estudio diario: integracion en el portal Daf Yomi para generar transcripciones buscables de cada leccion, con la ventaja de que el modelo ya esta en formato CTranslate2 y puede servirse con faster-whisper en CPU o GPU modesta.
- Accesibilidad para personas con discapacidad auditiva: subtitulado de contenido educativo religioso en hebreo, donde los modelos genericos fallan en la terminologia especializada.
- Archivo y preservacion digital: transcripcion masiva de archivos de audio historicos de estudio talmudico para indexacion y busqueda semantica.
- Generacion de material de estudio: conversion de lecciones orales en apuntes textuales que alimenten bases de conocimiento o sistemas de recuperacion (RAG) sobre el Talmud.
- Investigacion en linguistica del hebreo rabinico: corpus transcritos que permiten analisis de frecuencia terminologica, variantes de pronunciacion y estructuras discursivas.
- Subtitulado de videos educativos: integracion en pipelines de publicacion de contenido religioso en plataformas de video, con la licencia CC BY 4.0 como ventaja para uso comercial con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), comparaciones con Whisper Large v3 original ni evaluaciones sobre conjuntos de prueba estandar como Common Voice hebreo o FLEURS.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 3,1 GB, por lo que la inferencia en float16 requiere aproximadamente 3-4 GB de VRAM; en int8 puede bajar a unos 2 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque aceleran el throughput en lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: faster-whisper (runtime nativo para CTranslate2), CTranslate2 directamente, integracion con servidores compatibles con la API de OpenAI para audio, y contenedores con el runtime de CTranslate2. No es compatible directamente con vLLM ni llama.cpp, que no soportan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; en general CTranslate2 ofrece mejoras de velocidad de 2 a 4 veces frente a la implementacion original de Whisper, pero no se han publicado cifras concretas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| portal-daf-yomi/whisper-large-v3-ct2 | ~1.550 M | 30 s por segmento | Hebreo | CC BY 4.0 | Gated en Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s por segmento | Multilingue (99 idiomas) | MIT | Abierto |
| ivrit-ai/whisper-large-v3 (referencia de ASR hebreo) | ~1.550 M | 30 s por segmento | Hebreo | MIT o similar (verificar) | Abierto |
| faster-whisper large-v3 (conversion generica) | ~1.550 M | 30 s por segmento | Multilingue | MIT | Abierto |

La diferencia clave frente a Whisper Large v3 original y sus conversiones genericas es el ajuste de dominio en terminologia talmudica y el empaquetado CTranslate2 listo para faster-whisper. Frente a otros ajustes de hebreo como los de ivrit-ai, la ventaja es la especializacion en discurso rabinico; la desventaja es que el acceso esta restringido y no hay benchmarks publicados que permitan comparar WER de forma objetiva.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que complica la automatizacion de pipelines.
- Solo hebreo: no soporta otros idiomas, a diferencia de Whisper Large v3 original, que es multilingue.
- Sin benchmarks publicados: no hay metricas de WER que permitan verificar la mejora frente al modelo base en dominios fuera del talmudico.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en silencios o audio ruidoso, especialmente con vocabulario fuera de su dominio de ajuste.
- Ventana de 30 segundos: los audios largos requieren segmentacion y encadenamiento, con riesgo de errores en las fronteras entre segmentos.
- Sesgos: al estar ajustado sobre un corpus especifico de estudio talmudico, puede tener sesgo hacia el estilo discursivo de ese tipo de grabaciones y peor rendimiento en hebreo coloquial o moderno.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base (Whisper Large v3, MIT) y del dataset de ajuste, cuyo termino no se detalla en la informacion disponible.
- Cuantizacion no especificada: el repositorio de 3,1 GB no indica la precision exacta de los pesos, lo que puede afectar a la reproducibilidad de los resultados.
- Fecha de creacion futura (2026-12-03): dato anomalo en los metadatos que conviene verificar antes de confiar en el repositorio para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/portal-daf-yomi/whisper-large-v3-ct2
- Modelo base: https://huggingface.co/portal-daf-yomi/whisper-large-v3
- Dataset de ajuste: https://huggingface.co/datasets/portal-daf-yomi/portal-daf-yomi-whisper-talmud-dataset
- Whisper Large v3 original (OpenAI): https://huggingface.co/openai/whisper-large-v3
- faster-whisper (runtime CTranslate2): https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
