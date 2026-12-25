# Sparkplugx1904/whisperid

## Resumen

whisperid es un ajuste fino (fine-tuning) de openai/whisper-small realizado por el usuario Sparkplugx1904 para reconocimiento automatico del habla (ASR) en indonesio, con soporte para mezcla de codigos con ingles (el denominado estilo "Jaksel", habitual en Yakarta). El modelo parte de la arquitectura Whisper small de OpenAI, un transformer encoder-decoder con unos 242 millones de parametros, y conserva el vocabulario completo de Whisper (51.865 tokens) sin poda de capas ni de vocabulario.

El problema que aborda es la transcripcion de audio indonesio en contextos informales donde se intercalan palabras y frases en ingles, un fenomeno muy extendido en medios digitales, podcasts y conversaciones urbanas de Indonesia. El ajuste se ha realizado sobre Mozilla Common Voice Indonesian durante 8 epocas, obteniendo un WER registrado de 0,2308 y una perdida de dev de 0,3033.

Su relevancia actual es practica: ofrece una alternativa ligera y de licencia MIT para tareas de ASR en indonesio que puede desplegarse en hardware modesto, y publica de forma transparente la configuracion de entrenamiento y las curvas de metricas por epoca, lo que facilita su reproduccion y evaluacion. No obstante, la informacion disponible sobre benchmarks independientes y sobre el rendimiento especifico en code-mixing es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper de 30 s) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar de Whisper, no documentada por el autor) |
| Idiomas soportados | Indonesio (id) e ingles (en) en mezcla de codigos; el resto de idiomas de Whisper no se garantiza tras el ajuste |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos tecnicos: tamano del repositorio de 153,3 GB, 602 descargas y 0 likes en el Hub. El modelo fue creado el 9 de diciembre de 2026 y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un Whisper small estandar: un encoder que procesa espectrogramas log-Mel de 80 canales (audio a 16 kHz) y un decoder autoregresivo que genera tokens de texto, con el tokenizador multilingue completo de Whisper (51.865 tokens). No se ha aplicado poda de vocabulario ni de capas (`full_vocab: True`, `drop_enc_layers: 0`, `drop_dec_layers: 0`). El entrenamiento emplea precision mixta FP16/BF16 segun el hardware, con TF32 activado en GPU Ampere o superiores, optimizador AdamW con cosine annealing y warmup, gradient clipping de 1,0, learning rate inicial de 3e-5 y weight decay de 0,01.

El dataset de entrenamiento es Mozilla Common Voice Indonesian (splits train y validated). Las tecnicas de entrenamiento incluyen empaquetado (packing) de utterances cortas en ventanas de hasta 29,5 s con recomposicion aleatoria en cada epoca, aumento de silencio con un 10 % de elementos etiquetados como etiqueta `nocaptions` de Whisper y SpecAugment con mascaras de tiempo y frecuencia (probabilidad 0,05 cada una). Se aplico early stopping basado en la perdida de dev con paciencia 4 y min_delta 0,003. El mejor checkpoint corresponde a la epoca 8, con perdida de dev de 0,3033 y WER de 0,2308.

## Capacidades

- Transcripcion de voz a texto en indonesio, con tolerancia a mezcla de codigos con ingles.
- Generacion de texto a partir de audio mediante el decoder autoregresivo de Whisper.
- Deteccion de silencio o ausencia de voz (etiqueta de no captions) gracias al aumento de silencio durante el entrenamiento.
- Procesamiento de audio a 16 kHz con ventanas de hasta 30 s por segmento (capacidad heredada de Whisper small).
- API compatible con la libreria `transformers` de Hugging Face (WhisperForConditionalGeneration y WhisperProcessor).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de podcasts y entrevistas en indonesio coloquial: el modelo puede convertir audio de larga duracion dividido en segmentos de 30 s en texto, y su ajuste sobre Common Voice lo hace adecuado para grabaciones con ruido de fondo moderado.
- Subtitulado de videos para plataformas digitales: se integraria en un pipeline que extrae audio, transcribe con el modelo y genera archivos de subtitulos; el soporte de mezcla con ingles ayuda en contenido como vlogs o streamings de creadores indonesios.
- Atencion al cliente por voz en Indonesia: transcripcion de llamadas o mensajes de voz para su posterior analisis por un modelo de lenguaje, con la advertencia de que el ajuste se basa en corpus de lectura y no en audio telefonico.
- Analisis de contenido para moderacion o investigacion: transcripcion masiva de audios en redes sociales para clasificacion posterior, aprovechando el bajo coste de ejecucion de un modelo de 242 millones de parametros.
- Sistemas de accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de conversaciones presenciales o reuniones en indonesio.
- Prototipado de asistentes de voz locales: el modelo puede ejecutarse en una GPU de consumo o en CPU mediante cuantizacion, lo que permite construir demos offline sin depender de servicios en la nube.
- Evaluacion comparativa y reproduccion academica: al publicar la configuracion completa y las metricas por epoca, sirve como linea base reproducible para investigaciones sobre ASR indonesio.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de entrenamiento publicadas por el autor. No hay benchmarks independientes (MMLU, HumanEval, GSM8K u otros) porque el modelo es de ASR y no de lenguaje generativo general.

| Epoca | Train loss | Dev loss | WER | LR | Tiempo (h) |
|---|---|---|---|---|---|
| 1 | 8,2983 | 5,7546 | 2,0199 | 2,30e-05 | 0,27 |
| 2 | 5,2029 | 3,3983 | 1,2477 | 3,00e-05 | 0,59 |
| 3 | 2,7134 | 1,5828 | 0,6766 | 2,97e-05 | 0,87 |
| 4 | 1,2891 | 0,9116 | 0,4682 | 2,94e-05 | 1,16 |
| 5 | 0,7659 | 0,6298 | 0,3453 | 2,88e-05 | 1,48 |
| 6 | 0,5267 | 0,4809 | 0,2940 | 2,81e-05 | 1,78 |
| 7 | 0,3897 | 0,3712 | 0,2688 | 2,72e-05 | 2,10 |
| 8 | 0,2964 | 0,3033 | 0,2308 | 2,61e-05 | 0,31 |

El mejor resultado publicado es WER 0,2308 en la epoca 8. Se desconoce si el WER se midio sobre el split de validacion de Common Voice o sobre un conjunto adicional, y no se aportan comparaciones directas con whisper-small original en la misma metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: en peso FP16 el modelo ocupa aproximadamente 0,5 GB; con los buffers de activacion y el encoder/decoder, una GPU con 2-4 GB de VRAM es suficiente para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) o GPUs de datacenter (A10, L4, A100, H100). En CPU tambien es viable para transcripcion offline.
- Cabe en GPU consumer: si, incluso en GPUs de gama media con 4 GB de VRAM. En cuantizacion a 8 bits o 4 bits podria ejecutarse en dispositivos con menos de 1 GB de VRAM o en smartphones de gama alta.
- Opciones de despliegue: `transformers` (Python), `faster-whisper` (CTranslate2), `whisper.cpp`, `whisper` de OpenAI, y servidores como TGI o vLLM si se adapta el modelo. Ollama no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles. Para un modelo Whisper small, en trabajos publicos se reportan tiempos de transcripcion en torno a 5-10 veces mas rapidos que tiempo real en GPU consumer, pero no hay datos especificos para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparkplugx1904/whisperid | ~242 M | Ventana de 30 s | WER 0,2308 (dev, segun autor) | MIT | Hugging Face |
| openai/whisper-small | ~244 M | Ventana de 30 s | No disponible comparativa directa; el ajuste se hizo sobre el | MIT | Hugging Face |
| openai/whisper-medium | ~769 M | Ventana de 30 s | Mejor rendimiento general multilingue, sin ajuste a indonesio | MIT | Hugging Face |
| whisper-large-v3 | ~1,55 B | Ventana de 30 s | Mejor rendimiento en ASR multilingue, mayor requisito de hardware | MIT | Hugging Face |

La comparativa con whisper-small original es la mas pertinente: whisperid parte de ese checkpoint y aplica 8 epocas sobre Common Voice Indonesian. No hay datos publicados del WER de whisper-small en el mismo conjunto para cuantificar la mejora. Frente a whisper-medium o whisper-large-v3, whisperid tiene un coste de inferencia muy inferior (unas 3 a 6 veces menos parametros que medium y large respectivamente), a cambio de una calidad general menor y de estar especializado solo en indonesio e ingles.

## Limitaciones y advertencias

- El modelo solo se ha ajustado sobre audio en indonesio (con algo de ingles en el corpus); puede degradarse en otros idiomas soportados originalmente por Whisper.
- El corpus de entrenamiento (Common Voice) consiste en lecturas validadas y puede no representar bien acentos regionales, audio telefonico, ruido intenso o habla espontanea.
- La afirmacion sobre soporte de "code-mixing Jaksel" con ingles no viene acompanada de una evaluacion cuantificada del WER en audio con mezcla de codigos.
- Riesgo de alucinacion: como todo modelo de Whisper, puede inventar texto en segmentos con silencio, musica o ruido, especialmente si no se aplican umbrales de confianza o deteccion de voz.
- El WER reportado (0,2308) no especifica el conjunto de evaluacion exacto, y no se ha comparado con benchmarks publicos de ASR indonesio, por lo que la cifra debe tomarse con precaucion.
- La licencia MIT permite uso comercial, pero al derivar de Whisper de OpenAI conviene revisar la compatibilidad de licencias heredadas en produccion.
- El tamano del repositorio (153,3 GB) es anormalmente grande para un modelo de 242 millones de parametros; probablemente contiene multiples checkpoints o artefactos adicionales, lo que puede complicar la descarga y el despliegue.
- El modelo tiene 602 descargas y 0 likes, lo que indica escasa validacion por la comunidad; no se han encontrado reportes independientes de rendimiento en produccion.

## Enlaces

- [Hugging Face: Sparkplugx1904/whisperid](https://huggingface.co/Sparkplugx1904/whisperid)
- [OpenAI Whisper (repositorio)](https://github.com/openai/whisper)
- [Mozilla Common Voice](https://commonvoice.mozilla.org/)
