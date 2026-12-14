# RobertasTa/paprika-whisper-lt-v3-ct2-int8

## Resumen

paprika-whisper-lt-v3-ct2-int8 es una conversión a formato CTranslate2 con cuantización int8 del modelo kristijonas/paprika-whisper-lt-v3, un fine-tune de whisper-large-v3-turbo especializado en reconocimiento automático del habla en lituano. No se trata de un modelo nuevo: los pesos, el entrenamiento y el corpus de datos pertenecen a Kristijonas Jakubsonas, mientras que Robertas Tarasevičius se ha encargado únicamente de la conversión de formato y la cuantización. El propósito es permitir que faster-whisper, que solo carga modelos CTranslate2, pueda ejecutar el modelo sin pasos intermedios de conversión.

La relevancia práctica del artefacto es doble: reduce el peso del repositorio de 1,62 GB a 814 MB y habilita el despliegue en CPU con la librería faster-whisper, lo que lo hace adecuado para aplicaciones de dictado y transcripción offline en Windows. El modelo base fue entrenado sobre el corpus LIEPA-3 (unas 3.281 horas de audio lituano), por lo que su dominio natural es el habla lituana de esa familia de datos.

La licencia CC BY 4.0 permite uso comercial con atribución. El autor advierte explícitamente de que no se ha medido la pérdida de precisión introducida por la cuantización int8 frente a los pesos fp16 originales, por lo que la ficha debe interpretarse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (base: whisper-large-v3-turbo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | int8 (CTranslate2); en ejecución se admite int8, int8_float16 |
| Idiomas soportados | lituano (lt) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (model.bin y ficheros auxiliares); tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de whisper-large-v3-turbo, un transformer encoder-decoder con atención estándar orientado a transcripción de audio. El modelo original fue afinado por Kristijonas Jakubsonas sobre el corpus LIEPA-3, con aproximadamente 3.281 horas de audio en lituano. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta versión concreta no introduce ningún cambio arquitectónico ni de entrenamiento: es una conversión realizada con ct2-transformers-converter aplicando cuantización int8, fechada el 3 de septiembre de 2026. La innovación es puramente operativa: empaquetar los pesos en el formato que consume faster-whisper, eliminando la necesidad de instalar transformers y ctranslate2 para convertir el modelo antes de usarlo. No hay decodificación especulativa ni mecanismos de atención lineal; se mantiene la decodificación por beams estándar de Whisper (beam_size configurable, por ejemplo 5).

## Capacidades

- Transcripción de voz a texto en lituano, con salida por segmentos y marcas temporales.
- Reconocimiento de habla continua y de comandos de voz cortos.
- Funcionamiento offline, sin dependencia de servicios en la nube.
- Ejecución en CPU mediante faster-whisper con compute_type int8, y en GPU con int8_float16.
- Detección y segmentación de audio gestionada por faster-whisper (VAD opcional en la librería).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidades multilingües limitadas al lituano; no se declaran otros idiomas.
- No incluye modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado offline en Windows: integrado en la herramienta Diktuoklė, el modelo transcribe dictados largos en lituano sin conexión, aprovechando la ventana de 30 s por segmento de Whisper y el bajo peso del artefacto int8.
- Intérprete de voz offline: empleado como oído lituano en SpeakDream, convierte el habla en texto para su posterior traducción o síntesis en un pipeline local.
- Transcripción de reuniones y entrevistas en lituano: faster-whisper permite procesar ficheros de audio por lotes en CPU, con marcas temporales para revisión posterior.
- Subtitulado de vídeo en lituano: la salida segmentada con timestamps se puede volcar directamente a formatos SRT o VTT.
- Asistentes de voz para domótica: aunque para comandos cortos en CPU el autor recomienda LT_ausys (0,21 s por comando frente a 3,55 s de este modelo), sigue siendo válido cuando se prioriza la calidad de transcripción sobre la latencia.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones lituanas para indexación textual y búsqueda por palabras clave.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con dificultades motoras en entornos sin conexión.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS (Lithuanian, lt_lt, test) | WER | 11,97 % |
| FLEURS (Lithuanian, lt_lt, test) | CER | 6,49 % |

Medición propia del autor de la conversión, en su entorno Wyoming sobre audio lituano de origen LIEPA (in-domain):

| Modelo | WER |
|---|---|
| paprika-whisper-lt-v3-ct2-int8 | 7,63 % |
| whisper-large-v3-turbo genérico | 25,95 % |

No se ha medido la diferencia entre esta versión int8 y los pesos fp16 originales, por lo que se desconoce el coste exacto de la cuantización.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 814 MB de pesos en int8, la huella en memoria es inferior a 1 GB para los pesos, más el overhead de activaciones y decodificación.
- GPU recomendadas: cualquier GPU con soporte CUDA; usar compute_type int8_float16. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- CPU: el modelo está pensado para ejecutarse en CPU con compute_type int8; el autor lo probó en un mini PC con 3,55 s por comando de voz.
- Cabe en GPU de consumo: sí, por el reducido tamaño del artefacto, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: faster-whisper (principal), CTranslate2 directamente, integración con Wyoming para Home Assistant. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 3,55 s por comando en el mini PC de referencia; sin datos de throughput para audio largo.
- Advertencia: no combinar compute_type int8 con device cuda, ya que CTranslate2 cae silenciosamente a CPU; en GPU usar int8_float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER lituano | Licencia | Formato |
|---|---|---|---|---|---|
| paprika-whisper-lt-v3-ct2-int8 | no disponible (base turbo) | 30 s por segmento | 11,97 % (FLEURS) | CC BY 4.0 | CTranslate2 int8 |
| kristijonas/paprika-whisper-lt-v3 | no disponible (base turbo) | 30 s por segmento | no disponible en esta ficha | CC BY 4.0 | safetensors |
| RobertasTa/lt-ausys (kmynas-parakeet-lt-v4 ONNX int8) | no disponible | no disponible | 10,6 % (FLEURS) | no disponible en esta ficha | ONNX int8 |
| whisper-large-v3-turbo genérico | no disponible | 30 s por segmento | 25,95 % (medición in-domain del autor) | licencia OpenAI | safetensors / CTranslate2 |

## Limitaciones y advertencias

- La cuantización int8 es con pérdida y no se ha medido su impacto frente a los pesos fp16 originales; no se debe asumir equivalencia con el modelo base.
- El WER de 7,63 % procede de un conjunto in-domain (familia LIEPA); el propio autor del modelo original advierte de que no existe una cifra correcta para datos fuera de dominio.
- El modelo está especializado exclusivamente en lituano; no se declaran capacidades en otros idiomas.
- Riesgo de alucinación propio de Whisper en audio ruidoso, silencios o solapamientos de habla.
- Sesgos: no documentados en la información disponible; dependen de la composición del corpus LIEPA-3.
- Licencia CC BY 4.0: permite uso comercial, modificación y redistribución siempre que se atribuya a Kristijonas Jakubsonas y se indique que hubo cambios (conversión de formato y cuantización).
- Para comandos de voz cortos en CPU, el autor recomienda LT_ausys por su menor latencia (0,21 s frente a 3,55 s); este modelo es preferible para dictado largo.
- El repositorio no declara el número de parámetros ni la longitud de contexto en su model card; esos datos deben consultarse en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RobertasTa/paprika-whisper-lt-v3-ct2-int8
- Modelo base: https://huggingface.co/kristijonas/paprika-whisper-lt-v3
- Herramientas originales: https://github.com/kristijonasatpro/paprika
- Diktuoklė (dictado offline para Windows): https://github.com/RobertasTa/diktuokle
- SpeakDream (intérprete de voz offline): https://github.com/RobertasTa/speakdream
- Alternativa de baja latencia LT_ausys: https://huggingface.co/RobertasTa/lt-ausys
- Modelo Parakeet lituano: https://huggingface.co/kristijonas/kmynas-parakeet-lt-v4
