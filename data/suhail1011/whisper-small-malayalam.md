# Suhail1011/whisper-small-malayalam

## Resumen

whisper-small-malayalam es un ajuste fino del modelo de reconocimiento automático del habla openai/whisper-small para malabar (malayalam), desarrollado por Suhail1011. El modelo parte de los pesos originales de Whisper Small (241,7 millones de parámetros) y se adapta mediante LoRA sobre el corpus IMaSC, con los adaptadores fusionados en los pesos base para que se cargue como cualquier checkpoint de Whisper en transformers.

El problema que resuelve es concreto: Whisper Small en modo zero-shot es prácticamente inutilizable en malabar, con un WER del 214,13 % en IMaSC y del 338,85 % en FLEURS. Tras el ajuste, el modelo baja al 18,23 % de WER en IMaSC con hablantes no vistos en entrenamiento y al 50,15 % en FLEURS, un corpus de habla leída fuera de dominio. La relevancia actual está en que democratiza un ASR funcional para un idioma con pocos recursos, con licencia Apache 2.0 y un tamaño que cabe en GPU de consumo.

La arquitectura es la de Whisper Small: un transformer encoder-decoder con 12 capas en cada bloque, atención estándar y una ventana de contexto de audio de 30 segundos. El modelo solo transcribe; no traduce ni genera texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizacion estandar de transformers/GGUF por ser Whisper) |
| Idiomas soportados | Malabar (ml) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper Small estándar: encoder-decoder transformer con 12 capas por bloque, atención multi-cabeza completa y representaciones de audio en espectrograma mel. No incorpora innovaciones arquitectónicas propias; la modificación es exclusivamente en los pesos mediante ajuste fino.

El entrenamiento se realizó con LoRA (r=32, alpha=64) manteniendo congelado el encoder de audio, durante 3000 pasos con batch de 8 y learning rate de 0,001. Los datos provienen de IMaSC (CC-BY-SA-4.0) en el commit `c3443fae8da8cc473b1f1b6ced73ae07b7d14529`, con particiones disjuntas por hablante, de modo que los hablantes de test nunca aparecieron en entrenamiento. Los adaptadores LoRA se fusionaron en los pesos base. El proceso se ejecutó dentro de un pipeline de entrenamiento continuo con control de promoción: el modelo se publicó porque superó al checkpoint anterior `Suhail1011/whisper-small-malayalam@46b5b72` en WER de test con intervalos de confianza del 95 % no solapados. No se menciona RLHF ni DPO; es un ajuste supervisado puro sobre transcripciones.

## Capacidades

- Reconocimiento automático del habla en malabar, con salida de texto transcrito.
- Transcripción de audio de hasta 30 segundos por segmento, con procesamiento por ventanas para audios más largos.
- Manejo de habla leída y relativamente limpia, que es el dominio de IMaSC.
- Integración directa con el pipeline `automatic-speech-recognition` de transformers.
- Carga como checkpoint Whisper estándar, sin necesidad de cargar adaptadores LoRA por separado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio generativo ni traducción a otros idiomas.
- Capacidad multilingüe limitada al malabar; el resto de idiomas de Whisper queda degradado por el ajuste.

## Casos de uso

- Transcripción de archivos de audio en malabar para medios de comunicación: el modelo convierte entrevistas y reportajes en texto con un WER del 18,23 % sobre habla leída, suficiente para una primera transcripción que luego se revisa.
- Generación de subtítulos para vídeo: con segmentación en ventanas de 30 segundos, se pueden producir subtítulos en malabar para contenido grabado, aunque conviene revisar nombres propios y cifras.
- Archivado y búsqueda de contenido hablado: transcribir un archivo de audio histórico permite indexarlo y hacerlo buscable, aprovechando la licencia Apache 2.0 para uso interno sin restricciones.
- Asistentes de voz para dominios acotados: en atención al cliente con vocabulario controlado, el modelo sirve como capa de transcripción previa a un sistema de intenciones, siempre que el audio sea razonablemente limpio.
- Herramientas de accesibilidad: conversión de notas de voz a texto para usuarios de malabar, desplegable en local con `pipeline` de transformers en una GPU de consumo.
- Investigación lingüística y creación de corpus: transcripción asistida de grabaciones para anotación posterior, con la ventaja de que el modelo es pequeño y se puede ejecutar en lote sobre muchos archivos.
- Prototipado de ASR para malabar en entornos con pocos recursos: al ser un modelo de 241 millones de parámetros con licencia permisiva, sirve como línea base para comparar futuros ajustes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). WER y CER en porcentaje, con intervalos de confianza del 95 % por bootstrap sobre enunciados.

| Test set | Modelo | WER (ml-norm) | CER (ml-norm) | WER (raw) | WER (Whisper basic norm) |
|---|---|---|---|---|---|
| IMaSC, hablantes no vistos (n=3242) | openai/whisper-small (zero-shot) | 214,13 [200,56–227,65] | 152,08 [146,81–157,42] | 340,85 [306,56–373,25] | 152,76 [147,11–158,40] |
| IMaSC, hablantes no vistos (n=3242) | este modelo | 18,23 [17,61–18,90] | 2,75 [2,63–2,87] | 18,85 [18,20–19,54] | 4,92 [4,71–5,14] |
| FLEURS ml_in test (n=958) | openai/whisper-small (zero-shot) | 338,85 [310,75–369,38] | 165,43 [154,65–178,44] | 355,60 [324,48–390,50] | 150,87 [144,43–157,64] |
| FLEURS ml_in test (n=958) | este modelo | 50,15 [48,64–51,53] | 16,33 [15,11–17,49] | 52,04 [50,61–53,46] | 22,01 [20,80–23,17] |

Nota del autor: la columna ml-norm usa un normalizador específico para malabar (NFC, unificación de chillu, eliminación de ZWJ/ZWNJ y puntuación). La normalización básica de Whisper sustituye los signos diacríticos combinantes por espacios, lo que fragmenta las palabras en malabar y produce WER engañosamente bajos; la columna comparable es la de ml-norm.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB de pesos más memoria de activaciones; con fp16 baja a unos 0,5 GB, más el overhead de procesamiento de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y también en GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo sin problema; incluso puede ejecutarse en CPU para lotes pequeños, con mayor latencia.
- Opciones de despliegue: transformers con `pipeline("automatic-speech-recognition")`, servidores de inferencia compatibles con Whisper (vLLM no soporta Whisper de forma nativa en todas sus versiones; TGI tiene soporte limitado), y conversión a GGUF para llama.cpp/whisper.cpp si se necesita ejecución en CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER en malabar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suhail1011/whisper-small-malayalam | 241,7 M | 30 s | 18,23 % (IMaSC), 50,15 % (FLEURS) | Apache 2.0 | Hugging Face |
| thennal/whisper-medium-ml | ~769 M (Whisper Medium) | 30 s | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| smcproject/Malwhisper-v1-medium | ~769 M (Whisper Medium) | 30 s | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| openai/whisper-small (zero-shot) | 241,7 M | 30 s | 214,13 % (IMaSC), 338,85 % (FLEURS) | Apache 2.0 | Hugging Face |

Los dos modelos de malabar de referencia citados por el autor (thennal y smcproject) son de tamaño Medium, con más parámetros y presumiblemente mayor coste de inferencia, pero no se dispone de sus cifras de WER en la información proporcionada para una comparación numérica directa.

## Limitaciones y advertencias

- El entrenamiento se hizo sobre IMaSC, que es habla leída de un número reducido de hablantes; se espera un error notablemente mayor en habla conversacional, con ruido o con mezcla de inglés y malabar (Manglish).
- Los números, los préstamos del inglés y los nombres propios son fuentes frecuentes de error, según el propio autor.
- Riesgo de alucinación en pasajes de audio ambiguos o silenciosos, inherente a los modelos Whisper.
- El ajuste está especializado en malabar; el rendimiento en otros idiomas queda degradado respecto al Whisper Small original.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento IMaSC tienen licencia CC-BY-SA-4.0; conviene revisar las implicaciones de la licencia de los datos si se redistribuye el modelo en contextos comerciales.
- El modelo solo transcribe; no traduce ni ofrece marcas de tiempo por palabra de forma nativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suhail1011/whisper-small-malayalam
- Repositorio de código y evaluación: https://github.com/suhail1011/whisper-malayalam
- Pipeline de entrenamiento continuo: https://github.com/suhail1011/asr-continuous-training
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset IMaSC: https://huggingface.co/datasets/thennal/IMaSC
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Modelo de referencia thennal/whisper-medium-ml: https://huggingface.co/thennal/whisper-medium-ml
- Modelo de referencia smcproject/Malwhisper-v1-medium: https://huggingface.co/smcproject/Malwhisper-v1-medium
