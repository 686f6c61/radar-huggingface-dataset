# ShamsNabih/whisper-small-arabic-msa-to-pooled

## Resumen

Whisper-small-arabic-msa-to-pooled es un ajuste fino del modelo Whisper Small de OpenAI para reconocimiento automatico del habla (ASR) en arabe estandar moderno (MSA). Lo publica el usuario ShamsNabih en Hugging Face bajo el ecosistema transformers, con pesos en formato safetensors y un total de 241.734.912 parametros, coherente con la arquitectura encoder-decoder transformer de Whisper Small (12 capas de encoder y 12 de decoder, 768 dimensiones de modelo).

El modelo parte del checkpoint original whisper-small de OpenAI, descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:1910.09700), y ha sido reentrenado o ajustado para transcribir audio en arabe MSA. El sufijo "to-pooled" en el identificador sugiere que el proceso de entrenamiento o la cabeza de salida emplea algun tipo de pooling sobre las representaciones, aunque la model card no aporta detalles al respecto.

Es relevante porque el arabe es un idioma con alta variacion dialectal y relativamente pocos recursos ASR abiertos de calidad. Un ajuste especifico sobre MSA permite obtener transcripciones mas precisas que el Whisper Small multilingue generico en contextos formales (noticias, discursos, documentacion), con un coste computacional reducido al tratarse de un modelo de 241 millones de parametros. La model card, sin embargo, esta practicamente vacia: no documenta datos de entrenamiento, licencia ni evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre indica arabe MSA) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small: un transformer encoder-decoder con 12 capas en cada bloque, 768 dimensiones ocultas y 12 cabezas de atencion, que procesa espectrogramas mel de audio de 30 segundos y genera tokens de texto de forma autoregresiva. El modelo original se entreno con 680.000 horas de audio debilmente supervisado y multilingue, con tareas combinadas de transcripcion, traduccion y deteccion de idioma.

No se dispone de informacion sobre el proceso de ajuste fino de esta variante concreta: ni el volumen de datos en arabe MSA, ni la composicion del corpus, ni si se aplico alguna tecnica de regularizacion o aumentacion de datos. Tampoco se documenta si el entrenamiento uso RLHF, DPO o simplemente ajuste supervisado. El sufijo "to-pooled" podria indicar una modificacion en la forma de agregar las representaciones del encoder o del decoder, pero la model card no lo aclara.

## Capacidades

- Reconocimiento automatico del habla en arabe estandar moderno (MSA), segun el nombre del modelo.
- Transcripcion de audio a texto mediante el pipeline automatic-speech-recognition de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue adicional; el ajuste parece orientado exclusivamente al arabe MSA.
- No se documenta vision, audio generativo ni modo thinking.
- Capacidad de traduccion del audio a ingles: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y actas en arabe formal: el modelo puede convertir grabaciones de reuniones corporativas o institucionales en arabe MSA a texto, aprovechando que Whisper procesa ventanas de 30 segundos y permite segmentar audios largos con solapamiento.
- Subtitulado de contenido audiovisual educativo: utili para generar subtitulos en arabe de cursos, conferencias y documentales donde el registro es formal y se aproxima al MSA.
- Digitalizacion de archivos sonoros institucionales: transcripcion de discursos oficiales, sesiones parlamentarias o comunicados de organismos publicos en arabe estandar.
- Preprocesamiento de corpus para NLP en arabe: generar transcripciones que alimenten pipelines de analisis de sentimiento, extraccion de entidades o indexacion de contenido en buscadores internos.
- Asistentes de voz para atencion ciudadana: integrado en un sistema de IVR o chatbot telefonico, el modelo puede transcribir la consulta del usuario en arabe formal antes de pasarla a un modulo de comprension.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de contenido hablado en arabe MSA, con latencia moderada al ser un modelo de 241 millones de parametros.
- Investigacion en ASR para arabe: servir como linea base o punto de partida para comparar tecnicas de ajuste fino en MSA frente al Whisper Small original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (241M parametros x 2 bytes), mas overhead de activaciones y buffers de audio; en la practica suele requerir entre 1 y 2 GB.
- VRAM estimada en fp32: alrededor de 1 GB para los pesos, con picos de 2 a 3 GB segun el tamano del lote.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para audios cortos.
- Cabe holgadamente en GPU consumer, incluso en tarjetas con 4 GB de VRAM.
- Opciones de despliegue: transformers con pipeline de ASR, vLLM (soporte limitado para Whisper), faster-whisper (requiere conversion a CTranslate2), llama.cpp no aplica a este modelo, Ollama no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 se espera procesamiento en tiempo real o mas rapido para audios de 30 segundos, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamsNabih/whisper-small-arabic-msa-to-pooled | 241,7 M | 30 s por ventana | arabe MSA (segun nombre) | no disponible | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s por ventana | multilingue (99 idiomas) | MIT (modelo original) | Hugging Face, OpenAI |
| openai/whisper-medium | 769 M | 30 s por ventana | multilingue | MIT (modelo original) | Hugging Face, OpenAI |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | multilingue | MIT (modelo original) | Hugging Face, OpenAI |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento del modelo ajustado que permitan contrastarlo con alternativas especializadas en arabe. El modelo original whisper-small es la referencia directa; whisper-medium y whisper-large-v3 ofrecen mayor capacidad a costa de mas VRAM.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no documenta datos de entrenamiento, evaluacion, sesgos ni limitaciones conocidas.
- La licencia no esta disponible, lo que impide determinar si se permite uso comercial; hay que contactar con el autor antes de desplegarlo en produccion.
- No hay resultados de benchmarks que permitan verificar la calidad real de la transcripcion en arabe MSA frente al Whisper Small original.
- El ajuste parece limitado al arabe estandar moderno; es probable que tenga un rendimiento pobre en dialectos arabes (egipcio, levantino, magrebi, golf) y en audio con ruido o acentos marcados.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios, musica o habla ininteligible.
- El sufijo "to-pooled" sugiere una modificacion arquitectonica no documentada; puede afectar a la compatibilidad con el pipeline estandar de transformers y con herramientas como faster-whisper.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion (2026-12-12) es futura respecto a la mayoria de referencias; conviene verificar la integridad del repositorio antes de usarlo.
- No se documenta el preprocesado de audio esperado (frecuencia de muestreo, normalizacion); se asume el estandar de Whisper (16 kHz, mono).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamsNabih/whisper-small-arabic-msa-to-pooled
- Paper de Whisper (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Modelo original whisper-small: https://huggingface.co/openai/whisper-small
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Calculadora de impacto medioambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
