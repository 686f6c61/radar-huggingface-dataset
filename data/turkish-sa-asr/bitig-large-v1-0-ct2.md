# turkish-sa-asr/bitig-large-v1.0-ct2

## Resumen

Bitig Large 1.0 (CTranslate2) es la version convertida y cuantizada a CTranslate2 del modelo de reconocimiento automatico del habla Bitig Large 1.0, desarrollado por el colectivo turkish-sa-asr. Se trata de un fine-tuning de whisper-large-v3 orientado exclusivamente al turco, entrenado unicamente con datos con licencia comercial, lo que lo hace apto para productos de pago sin las restricciones derivadas de corpus con licencias no comerciales. Esta variante concreta existe para que faster-whisper pueda cargar el modelo por su nombre y ejecutarlo con pesos en float16.

El modelo resuelve el problema de la transcripcion de audio en turco con calidad superior a whisper-large-v3 original: reduce el WER de 6,05 a 4,69 en FLEURS tr y de 7,90 a 6,09 en Common Voice 17 tr, manteniendo la arquitectura encoder-decoder transformer de Whisper. El repositorio ocupa 3,1 GB y esta publicado bajo licencia Apache-2.0 desde el 19 de noviembre de 2026.

Es relevante ahora porque combina un rendimiento medido y superior al baseline en cuatro conjuntos de evaluacion turcos con un formato de despliegue optimizado (CTranslate2) que permite inferencia eficiente tanto en GPU como en CPU, y con una licencia permisiva que elimina la friccion legal habitual en el despliegue comercial de modelos ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | no disponible (arquitectura whisper-large-v3, aproximadamente 1550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16 (incluido); int8 para CPU segun la model card |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (ct2) |

## Arquitectura y entrenamiento

La arquitectura es la de whisper-large-v3: un transformer encoder-decoder con atencion completa, preprocesamiento log-Mel y decodificacion autoregresiva por segmentos de 30 segundos. El fine-tuning se realizo sobre whisper-large-v3 utilizando exclusivamente datos con licencia comercial, segun indica la model card principal. No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card remite a la ficha del modelo base para resultados, datos de entrenamiento, limitaciones y scripts de evaluacion.

La innovacion practica de esta variante no esta en la arquitectura sino en el empaquetado: la conversion a CTranslate2 con pesos float16 permite su uso directo con faster-whisper, con soporte de cuantizacion int8 para CPU y decodificacion con beam search (beam_size=5 en los ejemplos de evaluacion). Los pesos son identicos a la carpeta `ct2/` del repositorio principal.

## Capacidades

- Transcripcion de voz a texto en turco con marcas de tiempo opcionales (la evaluacion se realizo con without_timestamps=True).
- Decodificacion con beam search configurable (beam_size=5 en los resultados publicados).
- Inferencia en GPU con compute_type float16 e inferencia en CPU con int8.
- Integracion nativa con la libreria faster-whisper mediante carga por nombre de repositorio.
- Procesamiento de audio por segmentos de 30 segundos, propio de la familia Whisper.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y actas corporativas en turco: el modelo puede procesar grabaciones por segmentos de 30 segundos con beam search y generar transcripciones con un WER medido de 6,09 en Common Voice 17 tr, adecuado para actas que luego se revisan.
- Subtitulado de contenido audiovisual turco: la opcion de generar marcas de tiempo permite alinear subtitulos, y el WER de 10,16 en MediaSpeech tr lo hace viable para subtitulado asistido con revision humana.
- Analisis de sesiones parlamentarias: el modelo fue evaluado especificamente en el conjunto Turkish parliament con un WER de 9,48, por lo que es adecuado para indexar y buscar intervenciones en grabaciones de debates.
- Servicios de atencion al cliente con transcripcion de llamadas: la licencia Apache-2.0 y el entrenamiento solo con datos comercialmente licenciados permiten desplegar el modelo en productos de pago sin restricciones adicionales.
- Despliegue en infraestructura sin GPU: la cuantizacion int8 para CPU permite ejecutar faster-whisper en servidores convencionales para transcripcion por lotes de bajo volumen.
- Pipelines de datos para entrenamiento de modelos de lenguaje en turco: la transcripcion masiva de corpus de audio con un WER de 4,69 en FLEURS tr reduce el ruido en los datos generados.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en contenido hablado en turco, con la advertencia de marcar las salidas como generadas por maquina cuando procedan de Common Voice 27.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card, evaluados una vez con language="tr", beam_size=5 y without_timestamps=True:

| Conjunto de evaluacion | Bitig Large 1.0 | whisper-large-v3 |
|---|---|---|
| FLEURS tr | 4,69 | 6,05 |
| Common Voice 17 tr | 6,09 | 7,90 |
| Turkish parliament | 9,48 | 9,59 |
| MediaSpeech tr | 10,16 | 11,21 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en float16 para los pesos (repositorio de 3,1 GB); el consumo real depende del tamano de lote y de la longitud de audio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100 y H100 para alto throughput por lotes, RTX 4090 para inferencia de baja latencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060 y superiores) con compute_type float16.
- Opciones de despliegue: faster-whisper sobre CTranslate2 (soporte nativo de este repositorio), en GPU con float16 o en CPU con int8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER FLEURS tr |
|---|---|---|---|---|---|
| Bitig Large 1.0 ct2 | whisper-large-v3 (~1550 M) | segmentos de 30 s | turco | Apache-2.0 | 4,69 |
| whisper-large-v3 | ~1550 M | segmentos de 30 s | multilingue | MIT (upstream) | 6,05 |
| whisper-large-v3-turbo | no disponible | segmentos de 30 s | multilingue | MIT (upstream) | no disponible |

La comparativa se limita al baseline incluido en la propia evaluacion; no se dispone de resultados de otros modelos ASR especificos para turco en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta turco; no debe esperarse calidad en otros idiomas.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comportamiento comun en la familia Whisper.
- No se documentan sesgos especificos, pero al entrenarse solo con datos comercialmente licenciados la distribucion puede no representar todos los registros y dialectos del turco.
- La licencia Apache-2.0 permite uso comercial, pero los terminos de Common Voice 27 exigen marcar las transcripciones generadas con sus datos como producidas por maquina.
- El acceso al repositorio requiere autenticacion con una cuenta autorizada (`huggingface-cli login`).
- La evaluacion se realizo con una unica configuracion de decodificacion; el rendimiento puede variar con otros ajustes de beam search o con marcas de tiempo activadas.
- No se dispone de datos sobre latencia, throughput ni consumo energetico en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0-ct2
- Modelo base: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Libreria faster-whisper: no disponible en la informacion proporcionada
- CTranslate2: no disponible en la informacion proporcionada
