# noson71/Whisper_KH_ENG_CS

## Resumen

Whisper_KH_ENG_CS es un modelo de reconocimiento automatico del habla (ASR) especializado en camboyano (jemer, `km`) y en el fenomeno del code-switching jemer-ingles, desarrollado por el usuario de Hugging Face noson71. Se trata de un fine-tuning del modelo metythorn/whisper-large-v3-turbo, que a su vez deriva de la familia Whisper de OpenAI. El modelo resuelve un problema concreto y poco cubierto: la transcripcion de habla en la que los hablantes alternan entre jemer e ingles dentro de la misma frase, algo habitual en contextos profesionales, tecnologicos y educativos de Camboya.

Con 808.878.080 parametros, el modelo conserva la arquitectura encoder-decoder transformer de Whisper, pero el ajuste fino prioriza el vocabulario y la fonetica jemer junto con la transferencia del ingles que ya trae el modelo base. Su relevancia actual radica en que la mayoria de sistemas ASR multilingues tratan el jemer como un idioma de bajos recursos y rara vez gestionan code-switching de forma explicita; este modelo declara metricas CER especificas por corpus jemer, lo que permite evaluar su utilidad real en produccion.

El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es Apache 2.0 y el tamano del repositorio es de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | km (jemer), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de metythorn/whisper-large-v3-turbo, una variante optimizada de Whisper large-v3 que reduce el numero de capas del decoder para disminuir la latencia de inferencia manteniendo la calidad del encoder. Sobre esa base se ha realizado un fine-tuning supervisado orientado a dos objetivos: mejorar la transcripcion de jemer y modelar el code-switching jemer-ingles. No se dispone de informacion sobre el volumen de horas de audio utilizado, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas.

La innovacion principal no reside en la arquitectura, que es la estandar de Whisper, sino en la especializacion linguistica: el autor reporta evaluaciones sobre cinco corpus distintos, incluido un conjunto propio de code-switching, lo que sugiere un entrenamiento y una validacion centrados en ese escenario. No hay datos publicados sobre el uso de RLHF, DPO ni sobre tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en jemer (km) e ingles (en).
- Reconocimiento de habla con code-switching jemer-ingles dentro de una misma intervencion.
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana, con encadenamiento para audios mas largos.
- Salida de texto plano con puntuacion basica heredada del modelo Whisper.
- Compatible con la pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision ni audio mas alla del propio ASR.
- Capacidades multilingues limitadas a los dos idiomas declarados.

## Casos de uso

- Transcripcion de reuniones corporativas en Camboya: el modelo maneja intervenciones donde los ponentes mezclan jemer con terminos tecnicos en ingles (por ejemplo, "deployment", "KPI"), algo frecuente en entornos empresariales y que los ASR monolingues transcriben mal.
- Subtitulado de contenido audiovisual y formacion online: permite generar subtitulos en jemer para cursos que incluyen vocabulario ingles, manteniendo ambos idiomas en la misma linea temporal.
- Atencion al cliente en centros de contacto: transcripcion de llamadas de soporte tecnico donde el agente usa terminologia inglesa y el cliente responde en jemer, facilitando el analisis posterior de calidad.
- Documentacion clinica y administrativa: dictado de informes en los que se intercalan diagnosticos y farmacos en ingles con explicaciones en jemer.
- Investigacion linguistica sobre code-switching: el modelo sirve como linea base cuantificable (CER 10,47 en su corpus de code-switching) para estudiar la alternancia de codigos en habla camboyana.
- Sistemas de accesibilidad para personas con discapacidad auditiva en Cambodia: transcripcion en tiempo casi real de clases y charlas con terminologia tecnica en ingles.
- Pipeline de analisis de medios: procesamiento por lotes de archivos de audio de radios y televisiones locales para indexacion y busqueda de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS Khmer (test) | CER | 19,98 |
| Khmer-English Code-Switch (test) | CER | 10,47 |
| khm-asr-open (test) | CER | 24,67 |
| km-speech-corpus (test) | CER | 27,15 |
| khmer-mpwt-speech (test) | CER | 12,83 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas de WER, latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,2 GB solo para pesos, mas memoria para activaciones y cache.
- En fp16/bf16: alrededor de 1,6 GB para pesos, lo que permite ejecucion en GPU consumer con 4 GB o mas.
- Cuantizacion a int8: aproximadamente 0,8 GB de pesos, viable en GPUs integradas y en CPU con suficiente RAM.
- GPUs recomendadas: RTX 3060, RTX 4060, RTX 4090 para baja latencia; A100 o H100 solo si se procesa en lote a gran escala.
- Cabe en cualquier GPU consumer moderna (GTX 1660 en adelante) y en Apple Silicon mediante MPS.
- Opciones de despliegue: transformers, vLLM (con soporte Whisper), Faster-Whisper, whisper.cpp, Ollama (si se convierte a GGUF) y Text Generation Inference con backend de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada; al derivar de large-v3-turbo se espera una latencia inferior a large-v3, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Code-switching | Licencia | Acceso |
|---|---|---|---|---|---|
| Whisper_KH_ENG_CS | 808,9 M | km, en | Si (especifico) | Apache 2.0 | Restringido (gated) |
| openai/whisper-large-v3-turbo | 809 M | 99 idiomas | No especifico | Apache 2.0 | Abierto |
| metythorn/whisper-large-v3-turbo | 809 M | km, en (fine-tuning) | No declarado | no disponible | no disponible |
| openai/whisper-large-v3 | 1,55 B | 99 idiomas | No especifico | Apache 2.0 | Abierto |

La ventaja diferencial frente a Whisper large-v3-turbo es la especializacion en jemer y code-switching; frente a large-v3, un menor coste de inferencia al tener la mitad de parametros, a costa de una cobertura linguistica mucho menor.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones del repositorio en Hugging Face antes de descargar los pesos.
- Metricas no verificadas: todos los CER declarados proceden del autor y no han sido validados de forma independiente.
- El CER en corpus genericos de jemer (24,67 y 27,15) indica un rendimiento moderado fuera de los dominios de entrenamiento.
- Solo cubre jemer e ingles; no es util para otros idiomas ni para traduccion.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o audio musical, especialmente en la variante turbo.
- La ventana de 30 segundos por segmento obliga a implementar troceado y alineacion para audios largos.
- No hay informacion sobre sesgos demograficos ni sobre el equilibrio del dataset de entrenamiento (genero, edad, acentos regionales del jemer).
- Para uso comercial, la licencia Apache 2.0 del modelo base es permisiva, pero conviene revisar las condiciones del modelo intermedio metythorn/whisper-large-v3-turbo, cuya licencia no esta documentada en la informacion disponible.
- Sin soporte de puntuacion avanzada, diarizacion de hablantes ni marcas de tiempo a nivel de palabra de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noson71/Whisper_KH_ENG_CS
- Modelo base: https://huggingface.co/metythorn/whisper-large-v3-turbo
- Repositorio original de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset khmer-mpwt-speech: https://huggingface.co/datasets/seanghay/khmer_mpwt_speech
