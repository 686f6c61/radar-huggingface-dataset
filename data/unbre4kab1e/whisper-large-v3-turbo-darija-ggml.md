# unbre4kab1e/whisper-large-v3-turbo-darija-ggml

## Resumen

whisper-large-v3-turbo-darija-ggml es una distribucion lista para usar del modelo de reconocimiento automatico del habla Whisper large-v3-turbo de OpenAI, con un adaptador LoRA para dariya marroqui (arabe dialectal de Marruecos) fusionado en los pesos base y convertido al formato ggml para el runtime whisper.cpp. Lo publica el usuario unbre4kab1e (MyDeveloper) y esta pensado para ejecucion totalmente offline en dispositivos, sin Python, sin PEFT y sin GPU.

El modelo resuelve un problema concreto: Whisper large-v3-turbo original tiene un rendimiento muy pobre sobre dariya, un dialecto sin ortografia estandar y con una cobertura limitada en los corpus de entrenamiento de OpenAI. El adaptador de anaszil ajusta el modelo base al dominio y esta distribucion lo empaqueta en un unico fichero ggml cuantizado a q5_0 de 574 MB, invocable directamente con whisper-cli.

Es relevante porque demuestra el flujo completo de adaptacion y despliegue de un modelo ASR grande en un runtime C/C++ sin dependencias, orientado a aplicaciones moviles (el caso real es Kalam, un teclado de voz offline para Android). La contrapartida es que las cifras de evaluacion publicas son muy modestas y el propio autor advierte que no reproducen las metricas reportadas por el creador del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), 32 capas de encoder |
| Parametros totales | no disponible (el modelo base large-v3-turbo ronda los 809 M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, comportamiento estandar de Whisper) |
| Tipos de cuantizacion | q5_0 (unico fichero publicado); el pipeline de conversion permite otras cuantizaciones de whisper.cpp |
| Idiomas soportados | ar (arabe), ary (dariya marroqui); requiere forzar `-l ar` |
| Licencia | MIT |
| Formato de pesos | ggml (`ggml-turbo-darija-q5_0.bin`, 574.041.195 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo de OpenAI: un transformer encoder-decoder con 32 capas de encoder y un decoder reducido (la variante turbo recorta el decoder respecto a large-v3 para acelerar la inferencia). Sobre ese modelo base, el autor anaszil entreno un adaptador LoRA para dariya marroqui. Esta distribucion carga el adaptador con PEFT 0.22, lo fusiona con `merge_and_unload()`, convierte el checkpoint a ggml f16 con `models/convert-h5-to-ggml.py` de whisper.cpp v1.9.6 y lo cuantiza a q5_0 con `whisper-quantize`.

No se dispone de informacion sobre el volumen de datos de entrenamiento del adaptador, su composicion, ni si se aplicaron tecnicas de RLHF o ajuste supervisado mas alla del propio fine-tuning LoRA. El tokenizer se toma del modelo base. El adaptador se entreno con el token de idioma arabe, de ahi la necesidad de forzar `-l ar` en la inferencia.

## Capacidades

- Transcripcion de voz a texto en dariya marroqui escrita en grafia arabe.
- Reconocimiento de arabe estandar (heredado del modelo base), aunque el ajuste esta orientado a dariya.
- Ejecucion totalmente offline en CPU mediante whisper.cpp, sin Python ni GPU.
- Funcionamiento en dispositivos moviles y sistemas embebidos gracias al formato ggml cuantizado.
- Procesamiento de audio de 16 kHz mono; requiere remuestreo previo (por ejemplo con ffmpeg).
- Capacidades multilingues limitadas al par ar/ary; no se documenta soporte de traduccion a otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (no aplica a un modelo ASR).

## Casos de uso

- Teclado de voz offline en Android: es el caso real del proyecto Kalam; el modelo transcribe notas de voz del usuario sin enviar audio a la nube, con 574 MB de pesos que caben en el almacenamiento de un movil.
- Transcripcion de notas de voz y grabaciones: el autor lo recomienda explicitamente para grabar y transcribir despues, no para dictado en vivo, porque en telefonos de gama media la velocidad es inferior al tiempo real.
- Aplicaciones de accesibilidad para hablantes de dariya: subtitulado de conversaciones o conversion de voz a texto en entornos sin conectividad.
- Procesamiento por lotes en servidores sin GPU: al ser ggml y CPU-only, se puede integrar en pipelines de transcripcion masiva con whisper-cli sin dependencias de CUDA.
- Investigacion en ASR de dialectos arabes: sirve como punto de partida para evaluar y comparar adaptaciones LoRA sobre Whisper en variedades sin ortografia estandar.
- Despliegue en entornos con requisitos de privacidad: al no requerir red ni servicios externos, el audio no sale del dispositivo, lo que encaja en contextos sanitarios o legales.
- Prototipado rapido de interfaces de voz: la invocacion con un unico binario y un fichero de modelo simplifica la integracion en demos y pruebas de concepto.

## Benchmarks y rendimiento

Evaluacion sobre 80 clips aleatorios (semilla 42) del split de test de DVoice Darija v2.0, con whisper.cpp `-l ar`, decodificacion greedy y texto normalizado (diacriticos, formas de alef/ya/ta-marbuta/hamza, puntuacion):

| Modelo (ggml) | WER | CER |
|---|---|---|
| openai whisper large-v3-turbo (q5_0) | 93,1 % | 56,9 % |
| este modelo (q5_0) | 92,8 % | 54,7 % |

El autor advierte que estas cifras subestiman el modelo porque las referencias de DVoice usan su propia ortografia del dariya, que carece de estandar, y el modelo escribe formas naturales que difieren palabra por palabra. El autor del adaptador reporta WER 24,9 % y CER 8,3 % en su propio conjunto de evaluacion privado, cifra que el publicador de esta version no ha podido reproducir con datos publicos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU con whisper.cpp.
- Memoria RAM: el fichero q5_0 ocupa 574 MB; se necesita espacio adicional para el audio y el estado del runtime, del orden de 1 GB en total (estimacion, no confirmada en la informacion).
- GPU recomendadas: no aplica; el modelo esta empaquetado para CPU. No se documenta soporte CUDA en esta distribucion.
- Consumer GPU: irrelevante para este formato; el objetivo es ejecucion en CPU y en moviles.
- Moviles: en flagships recientes se espera velocidad cercana al tiempo real; en gama media es mas lento, segun el autor.
- Opciones de despliegue: whisper.cpp (`whisper-cli`), con el binario y el fichero ggml; no se documenta integracion con vLLM, TGI, llama.cpp ni Ollama (no aplican a ASR).
- Latencia y throughput: no se proporcionan cifras concretas; solo la indicacion cualitativa de velocidad cercana al tiempo real en flagships y mas lenta en gama media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento dariya | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este modelo (q5_0) | no disponible | 30 s por segmento (estandar Whisper) | WER 92,8 % / CER 54,7 % en DVoice | MIT | ggml, whisper.cpp |
| openai whisper large-v3-turbo (q5_0) | no disponible | 30 s por segmento | WER 93,1 % / CER 56,9 % en DVoice | MIT | ggml, whisper.cpp |
| anaszil/whisper-large-v3-turbo-darija | no disponible | 30 s por segmento | WER 24,9 % / CER 8,3 % (evaluacion privada del autor) | MIT | Transformers + PEFT (no ggml) |

La comparativa se limita a estos tres porque la informacion proporcionada no incluye otros modelos ASR para dariya. La diferencia principal frente al adaptador original es el formato: este modelo corre sin Python ni GPU, a costa de una evaluacion publica mucho peor y no reproducible.

## Limitaciones y advertencias

- Solo dariya en grafia arabe; es obligatorio forzar `-l ar`, y no se documenta soporte de transliteracion a latin.
- Las metricas publicas (WER 92,8 %) son muy altas y no se corresponden con las del autor del adaptador (24,9 %); la discrepancia no esta resuelta y conviene validar en datos propios antes de produccion.
- Puede alucinar en silencios o musica, como cualquier modelo Whisper.
- Es mas pesado y lento que las variantes small; no es adecuado para telefonos de gama baja ni para dictado en vivo segun el autor.
- El audio debe ser 16 kHz mono; sin remuestreo previo la calidad se degrada.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Whisper hereda los del modelo base de OpenAI, no evaluados aqui.
- Licencia MIT, por lo que el uso comercial esta permitido; deben respetarse las atribuciones a anaszil, OpenAI y whisper.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unbre4kab1e/whisper-large-v3-turbo-darija-ggml
- Adaptador dariya de origen: https://huggingface.co/anaszil/whisper-large-v3-turbo-darija
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime whisper.cpp / ggml: https://github.com/ggml-org/whisper.cpp
