# webkul/hinglish-asr-transcribe2-nano-finetuned

## Resumen
`webkul/hinglish-asr-transcribe2-nano-finetuned` es un modelo de reconocimiento automático del habla (ASR) obtenido por ajuste fino completo de Cohere Transcribe 2 Nano, publicado por Webkul el 23 de diciembre de 2026. Su objetivo es transcribir habla con alternancia de idiomas hindi-inglés (hinglish), priorizando la salida en hindi romanizado, un caso frecuente en contenido audiovisual, atención al cliente y grabaciones informales del subcontinente indio donde los sistemas ASR genéricos degradan la precisión al mezclar idiomas en la misma frase.

El checkpoint conserva la arquitectura del modelo base: un codificador FastConformer de 24 capas y un decodificador Transformer de cuatro capas, con un tamaño de repositorio de 0,9 GB (unos 916 MB en FP16). La adaptación se realiza únicamente mediante entrenamiento supervisado sobre datos de habla hinglish, sin introducir cambios estructurales.

Su relevancia radica en que aborda un nicho mal cubierto: la transcripción con cambio de código y escritura romanizada, con métricas internas reportadas de 6,91 % de WER y 4,65 % de CER (con normalización ITN) sobre un subconjunto de evaluación de aproximadamente 100,2 minutos de audio. Al publicarse bajo licencia Apache 2.0, puede integrarse en productos comerciales sin fricción legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer: FastConformer de 24 capas (encoder) + Transformer de 4 capas (decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (checkpoint publicado), FP32 para CPU; el autor menciona variantes int8 e int4 en los tags |
| Idiomas soportados | hindi (hi) e inglés (en), con foco en habla code-switched hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento
El modelo parte de CohereLabs/cohere-transcribe-2.0-nano y mantiene su arquitectura de tipo encoder-decoder para voz: un codificador FastConformer de 24 capas que procesa la forma de onda de audio convertida en características acústicas y un decodificador Transformer de cuatro capas que genera la secuencia de texto. La entrada esperada es audio mono a 16 kHz.

El ajuste se realizó con entrenamiento supervisado de parámetros completos sobre datos de habla hinglish, con el objetivo de reproducir el estilo de transcripción romanizada presente en el conjunto de entrenamiento. La model card no detalla el volumen de tokens de audio, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. No se introdujeron innovaciones arquitectónicas adicionales: el trabajo se limita a la adaptación de pesos.

## Capacidades
- Transcripción automática de voz (ASR) en audio mono a 16 kHz.
- Reconocimiento de habla con cambio de código hindi-inglés (hinglish) en una misma emisión.
- Generación de transcripciones en hindi romanizado, coherente con el estilo del dataset de entrenamiento.
- Salida configurable mediante solicitud de transcripción con modo "verbatim" y parámetro de idioma opcional.
- Plantilla de chat específica para transcripción (`chat_template.jinja`) y procesador de audio incluido.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni razonamiento agéntico.

## Casos de uso
- Subtitulado de contenido audiovisual indio: el modelo transcribe vídeos, pódcast y directos donde los hablantes alternan hindi e inglés, produciendo subtítulos en hindi romanizado que evitan la barrera de la escritura devanagari para audiencias internacionales.
- Atención al cliente en centros de contacto: permite transcribir llamadas reales de usuarios que mezclan términos en inglés (producto, facturación) con frases en hindi, facilitando análisis de calidad y búsqueda posterior.
- Análisis de reuniones y entrevistas de investigación: investigadores y equipos de producto que trabajan con mercados del sur de Asia pueden convertir entrevistas en texto con terminología mixta sin perder préstamos del inglés.
- Generación de datos de entrenamiento para modelos de lenguaje: las transcripciones obtenidas alimentan corpus de hinglish romanizado para ajustar chatbots o clasificadores específicos del mercado indio.
- Accesibilidad y búsqueda en archivos de audio: transcripción de archivos históricos o grabaciones de campo para habilitar búsqueda por palabras clave y lectura de contenido a personas sordas.
- Moderación y cumplimiento en plataformas sociales: procesamiento de audio generado por usuarios para detectar contenido sensible o clasificar temas, aprovechando la tolerancia a mix de idiomas en la misma frase.

## Benchmarks y rendimiento
Los resultados proceden de una evaluación interna del proyecto sobre un subconjunto emparejado de aproximadamente 100,2 minutos de audio; el propio autor advierte de que no son benchmarks verificados de forma independiente.

| Metrica | Resultado (checkpoint FP16) |
|---|---|
| WER con normalización ITN | 6,91 % |
| CER con normalización ITN | 4,65 % |
| WER en bruto (raw) | 6,94 % |
| CER en bruto (raw) | 4,69 % |

La model card menciona además una comparación entre el checkpoint base y tres variantes de precisión ajustadas sobre el mismo subconjunto, aunque los valores de dichas variantes no se incluyen en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa unos 916 MB en FP16, por lo que la inferencia en GPU requiere aproximadamente 2-3 GB considerando el modelo, el procesador de audio y las activaciones; en CPU se emplea FP32 y el consumo de memoria ronda los 2 GB.
- GPU recomendadas: cualquier GPU con soporte FP16 y al menos 4 GB de VRAM; en la práctica cabe en RTX 3050, RTX 4060, RTX 4090, A10, L4, A100 y H100 sin particionado.
- Cabe en GPU de consumo: sí, incluido hardware modesto como GTX 16xx o RTX 20xx con 4-6 GB.
- Opciones de despliegue: Transformers con soporte nativo de Cohere Transcribe 2 (según el autor, requiere una versión reciente de Transformers junto con PyTorch y dependencias de audio). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni existe conversión GGUF publicada.
- Latencia y throughput: no disponibles. El autor no proporciona mediciones de velocidad o RTF en la información accesible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webkul/hinglish-asr-transcribe2-nano-finetuned | no disponible (~916 MB FP16) | no disponible | WER 6,91 % (ITN) / 6,94 % (raw) en subconjunto interno de 100,2 min | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (base) |
| Whisper (variantes multilingües de OpenAI) | desde 39 M hasta 1,5 B | 30 s por ventana | no disponible en esta informacion | MIT (variantes publicadas por OpenAI) | Hugging Face, Whisper.cpp |

La comparativa se limita a la relación con el modelo base y una referencia conocida del nicho. No hay datos públicos verificables sobre el rendimiento de hingeshinglish romanizado en otras soluciones ASR dentro de la información disponible, por lo que no se ofrecen comparaciones numéricas adicionales.

## Limitaciones y advertencias
- Los resultados de WER y CER son evaluaciones internas del proyecto; no deben considerarse benchmarks independientes.
- No se documenta la cobertura de idiomas ni el comportamiento del modelo cuando el hablante usa devanagari, tamil-english u otras combinaciones fuera de hinglish.
- El estilo de transcripción está condicionado al dataset de entrenamiento; salidas en hindi romanizado pueden no alinearse con las convenciones ortográficas esperadas por usuarios que deseen devanagari estándar.
- El riesgo de alucinación existe en todos los modelos generativos de ASR: fragmentos ininteligibles o ruido pueden producir palabras plausibles pero incorrectas.
- No hay información pública sobre sesgos demográficos, acentos regionales ni rendimiento con audio telefónico o con ruido de fondo severo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base CohereLabs/cohere-transcribe-2.0-nano no incluye información sobre términos adicionales en la información disponible; conviene revisar la licencia del modelo base antes de usos críticos.
- No se ofrecen variantes cuantizadas verificadas (int8/int4) más allá de la mención en los tags; el despliegue en CPU requiere FP32 y no hay datos de velocidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Muestras de audio: https://huggingface.co/webkul/hinglish-asr-transcribe2-nano-finetuned/tree/main/samples
- No se encontraron papers, blogs ni repositorios adicionales en la información disponible.
