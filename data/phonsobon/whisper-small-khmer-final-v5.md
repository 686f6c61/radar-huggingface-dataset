# phonsobon/Whisper-Small-Khmer-Final-v5

## Resumen

Whisper-Small-Khmer-Final-v5 es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario phonsobon, consistente en un ajuste fino (fine-tuning) del modelo Whisper Small de OpenAI especializado en jemer (khmer, codigo km) con soporte secundario de ingles. El modelo parte de phonsobon/Whisper-Small-Khmer-V2-Gov y ha sido entrenado sobre una mezcla de hasta 20 datasets distintos del propio autor, orientados a corpus gubernamentales, dominios especificos y datos abiertos en jemer.

Con 241,7 millones de parametros, el modelo ocupa la categoria Small de la familia Whisper, lo que lo hace desplegable en GPU de consumo, aunque su rendimiento declarado en la evaluacion propia es limitado (CER de 0,55 y WER de 3,11 sobre 576 clips de retencion de 17 datasets). Su relevancia radica en la escasez de modelos ASR especificos para jemer: se trata de una contribucion comunitaria en un idioma de bajos recursos, publicada bajo licencia Apache 2.0 y con acceso restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con atencion) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper Small: ventanas de audio de 30 s por defecto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; conversion a GGUF/otros no confirmada) |
| Idiomas soportados | Jemer (km), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante Small: un transformer encoder-decoder con atencion, disenado para transcripcion de audio con ventanas de 30 segundos. El ajuste parte del checkpoint phonsobon/Whisper-Small-Khmer-V2-Gov y se entrena sobre una combinacion de datasets del autor, entre ellos phonsobon/khmer-ASR-Datasets, sus versiones v1, Data-Gov-Mix, Datasets-Gov (v1, v2, v3), ASR-kh-datasets-Gov (v1, v2), ASR-Date-Khm (v1), datasets-ASR-khmer-english (v1), datasets-asr-generate y openslr42-khmer-male. La mezcla cubre dominios gubernamentales, fechas/numeros y datos abiertos de jemer, lo que apunta a una especializacion en vocabulario administrativo y dominios especificos.

No se dispone de informacion sobre el numero total de tokens de audio de entrenamiento, la composicion exacta de la mezcla, ni si se aplicaron tecnicas como RLHF o DPO (poco habituales en ASR). Tampoco se documentan innovaciones tecnicas adicionales mas alla del fine-tuning estandar sobre Whisper.

## Capacidades

- Transcripcion de voz a texto (ASR) en jemer, con soporte secundario de ingles.
- Identificacion de idioma entre jemer e ingles (heredada de Whisper).
- Procesamiento de ventanas de audio de hasta 30 segundos en inferencia estandar de Whisper.
- Reconocimiento de vocabulario especifico de dominios gubernamentales y administrativos en jemer, segun los datasets de entrenamiento.
- Manejo de numeros y fechas en jemer y mixto jemer-ingles (por los datasets ASR-Date-Khm y datasets-ASR-khmer-english).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de documentos audiovisuales gubernamentales en jemer: el modelo ha sido afinado sobre corp ora administrativos del autor (Data-Gov-Mix, Datasets-Gov), por lo que es adecuado para digitalizar actas, anuncios y comunicados institucionales en jemer.
- Subtitulado de contenido en jemer: al ser un modelo Whisper Small, puede desplegarse en pipelines de generacion de subtitulos con ventanas de 30 s, aunque la calidad debe validarse por su CER declarado de 0,55.
- Investigacion en ASR de bajos recursos: el conjunto de datasets y checkpoints del autor sirve como linea base reproducible para experimentar en jemer, dado el escaso numero de modelos especializados disponibles.
- Prototipado de asistentes de voz en jemer para entornos con recursos limitados: sus 241,7 M de parametros permiten ejecucion en GPU de consumo, adecuada para pruebas y demostraciones.
- Transcripcion de conversaciones mixtas jemer-ingles: gracias a la mezcla de datos bilinguales (datasets-ASR-khmer-english) el modelo puede gestionar habla code-switching ocasional.
- Normalizacion y transcripcion de fechas y numeros en jemer: el entrenamiento sobre ASR-Date-Khm orienta al modelo a manejar formularios, fechas y cifras tipicamente problematicos en transcripcion de dominios administrativos.
- Evaluacion comparativa de arquitecturas en jemer: util para equipos que quieran medir la brecha de Whisper Small frente a Whisper Large en este idioma, dado el benchmark de referencia publicado.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| Khmer ASR held-out eval (576 clips de 17 datasets, phonsobon/khmer-ASR-Datasets, split held-out) | CER | 0,55 | No (datos declarados por el autor) |
| Khmer ASR held-out eval (576 clips de 17 datasets, phonsobon/khmer-ASR-Datasets, split held-out) | WER | 3,11 | No (datos declarados por el autor) |

Los resultados son los declarados en el model-index de la model card; no constan verificacion externa ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Parametros: 241,7 millones (Whisper Small), lo que supone en torno a 1 GB en fp32 y aproximadamente 0,5 GB en fp16 para los pesos.
- VRAM estimada para inferencia: alrededor de 1-2 GB en fp16 para procesar ventanas de 30 s, dependiendo del framework.
- GPU recomendadas: cualquier GPU moderna con 4 GB o mas de VRAM; funciona en RTX 3060/4060/4090, A10, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM; tambien es viable en CPU para uso puntual.
- Opciones de despliegue: el tag safetensors permite carga con transformers (pipeline automatic-speech-recognition) y despliegues con frameworks compatibles con Whisper como faster-whisper (requiere conversion a CTranslate2) o servidores tipo TGI si se adapta el formato. La disponibilidad de versiones GGUF no este confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | CER jemer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Small-Khmer-Final-v5 (phonsobon) | 241,7 M | km, en | 0,55 (declarado) | Apache 2.0 | Hugging Face (gated) |
| Whisper Small original (OpenAI) | 241,7 M | Multilingue (incluye km de forma marginal) | No disponible | MIT | Hugging Face (abierto) |
| Whisper-Small-Khmer-V2-Gov (phonsobon, modelo base) | 241,7 M | km, en | No disponible | Apache 2.0 | Hugging Face (gated) |
| Whisper Large v3 | 1.550 M | Multilingue (incluye km) | No disponible | MIT | Hugging Face (abierto) |

La comparativa directa de rendimiento en jemer no esta disponible porque solo se publican metricas del modelo evaluado; los demas modelos citados sirven como referencia estructural (mismo tamano o misma familia) pero no cuentan con resultados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El CER declarado de 0,55 y el WER de 3,11 son elevados para asr en produccion; indican que la transcripcion puede degradarse significativamente sobre audio fuera de dominio.
- Los resultados no estan verificados de forma independiente y solo se han medido sobre 576 clips del propio conjunto de retencion del autor, una muestra pequena y de dominio restringido a los datasets que el propio autor ha compilado.
- Sesgos potenciales derivados de los datasets: predominio de habla masculina (openslr42-khmer-male) y de dominios gubernamentales/administrativos, con menor cobertura de otros registros o generos.
- Riesgo de alucinacion en pasajes de silencio, ruido o audio de baja calidad, comportamiento tipico de la familia Whisper Small.
- Contexto limitado a ventanas de 30 s por defecto; la larga duracion requiere segmentacion y ensamblaje manual.
- El soporte de ingles es secundario y probablemente inferior al de un Whisper Small nativo.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede afectar a la automatizacion de pipelines de produccion.
- El tamano del repositorio es de 29,0 GB, muy superior al tamano de los pesos (241,7 M de parametros), lo que sugiere la inclusion de checkpoints intermedios o artefactos de entrenamiento; conviene revisar antes de descargar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es Whisper Small de OpenAI (MIT); verificar la compatibilidad de licencias en el producto final no esta documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phonsobon/Whisper-Small-Khmer-Final-v5
- Modelo base: https://huggingface.co/phonsobon/Whisper-Small-Khmer-V2-Gov
- Dataset principal: https://huggingface.co/datasets/phonsobon/khmer-ASR-Datasets
- Otros datasets del autor: phonsobon/khmer-ASR-Datasets-v1, phonsobon/Data-Gov-Mix, phonsobon/Data-Gov-Mix-V1, phonsobon/Datasets-Gov, phonsobon/Datasets-Gov-v1, phonsobon/Datasets-Gov-v2, phonsobon/Datasets-Gov-v3, phonsobon/ASR-kh-datasets-Gov, phonsobon/ASR-kh-datasets-Gov-v1, phonsobon/ASR-kh-datasets-Gov-v2, phonsobon/ASR-Date-Khm, phonsobon/ASR-Date-Khm-v1, phonsobon/datasets-ASR-khmer-english, phonsobon/datasets-ASR-khmer-english-v1, phonsobon/datasets-asr-generate, phonsobon/openslr42-khmer-male
- Whisper Small de OpenAI (modelo base de la familia): https://huggingface.co/openai/whisper-small
