# playstonex/CosyVoice3-0.5B-MLX-8bit

## Resumen

CosyVoice3-0.5B-MLX-8bit es una conversion del modelo de sintesis de voz CosyVoice 3 (0.5B) al formato MLX safetensors, optimizada para inferencia en Apple Silicon. Lo publica el usuario playstonex a partir del modelo original FunAudioLLM/Fun-CosyVoice3-0.5B-2512 de FunAudioLLM (Alibaba). Resuelve el problema de ejecutar un sistema TTS de calidad con clonacion de voz zero-shot de forma local en Macs, sin depender de GPUs NVIDIA ni de servicios en la nube.

La arquitectura combina un LLM Qwen2.5-0.5B (24 capas, 896 dimensiones ocultas, 14 cabezas Q y 2 KV) que genera tokens de habla, un decodificador DiT de flow matching de 22 capas y un vocoder HiFi-GAN, mas un encoder de referencia S3-Tokenizer-v3 para la clonacion zero-shot. La cuantizacion es mixta: LLM en int8 (group_size 64), DiT en bf16 y vocoder en fp32, con un total de repo de 1,9 GB.

Es relevante porque permite sintesis de voz multilingue (9 idiomas, incluido el espanol) a 24 kHz con un factor de tiempo real de 0,40 RTF medido en Apple Silicon, y porque mantiene el decodificador DiT en bf16 en lugar de cuantizarlo a baja precision, lo que preserva mas calidad de audio que exportaciones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM Qwen2.5-0.5B + DiT flow matching (22 capas) + vocoder HiFi-GAN + encoder S3-Tokenizer-v3 |
| Parametros totales | 0,5B (LLM) + DiT + vocoder (no se desglosa el total agregado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LLM int8 group_size=64; DiT bf16; vocoder fp32; speech tokenizer bf16 |
| Idiomas soportados | chino, ingles, japones, coreano, aleman, espanol, frances, italiano, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El pipeline es de tres etapas. Primero, un LLM basado en Qwen2.5-0.5B (24 capas, 896 dimensiones ocultas, 14 cabezas de query y 2 de key/value) recibe el texto y la transcripcion de referencia y emite tokens de habla con un codebook FSQ de 6561 entradas. Despues, un decodificador DiT de flow matching de 22 capas, 1024 dimensiones ocultas y 16 cabezas, con 10 pasos de ODE, convierte los tokens en mel-espectrogramas, condicionado por el prompt_token y el flow_embedding extraidos de la referencia. Finalmente, un vocoder HiFi-GAN con NSF, predictor de F0 e ISTFT sintetiza audio a 24 kHz.

La clonacion zero-shot se apoya en S3-Tokenizer-v3, un encoder de audio de referencia en bf16, combinado con Matcha mel y CAM++ para extraer el embedding de flujo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion destacable de esta conversion es la cuantizacion mixta: solo el LLM se cuantiza a int8, mientras el DiT se mantiene en bf16 para no degradar la calidad de sintesis.

## Capacidades

- Sintesis de texto a voz a 24 kHz con salida de audio WAV.
- Clonacion de voz zero-shot mediante un clip de referencia corto y su transcripcion.
- Soporte multilingue en 9 idiomas: chino, ingles, japones, coreano, aleman, espanol, frances, italiano y ruso.
- Control de idioma explicito en la API (parametro `language`, por ejemplo "english").
- Generacion de tokens de habla mediante codebook FSQ de 6561 entradas.
- Inferencia local en Apple Silicon mediante la libreria MLX.
- Integracion con SDK Swift (CosyVoiceTTSModel) y CLI (`speech speak`).
- No se documenta soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Audiolibros y narracion local en Mac: el modelo sintetiza texto largo a 0,40 RTF, de modo que genera audio mas rapido que tiempo real en Apple Silicon, adecuado para producir capitulos completos sin conexion.
- Clonacion de voz para doblaje: con un clip de referencia y su transcripcion se puede replicar una voz concreta en varios idiomas, util para localizar contenido a espanol, frances o aleman manteniendo el timbre del hablante.
- Asistentes de voz en aplicaciones macOS/iOS: el SDK Swift permite integrar sintesis en apps nativas con `CosyVoiceTTSModel.fromPretrained`, sin enviar texto a servidores externos.
- Accesibilidad: lectura de pantalla y conversion de documentos a audio para usuarios con discapacidad visual, ejecutandose en el propio dispositivo.
- Prototipado de interfaces conversacionales: el CLI `speech speak` permite generar muestras rapidas para pruebas de UX de voz antes de invertir en infraestructura.
- Generacion de voces para videojuegos y contenido multimedia: la clonacion zero-shot permite crear varias voces de personaje a partir de pocas muestras de referencia.
- Investigacion en TTS: al estar en MLX y con pesos abiertos, sirve para experimentar con cuantizacion y decodificacion en hardware Apple.

## Benchmarks y rendimiento

Los datos disponibles son comprobaciones de sanidad del runtime, no una suite de benchmarks formal.

| Prueba | Resultado |
|---|---|
| Ruta de carga | Cuantizacion de bundle (LLM): 8-bit (group_size 64) |
| Sintesis en ingles (smoke test) | 6,16 s de audio en 2,44 s de generacion |
| Factor de tiempo real (RTF) | 0,40 |
| Roundtrip ASR | "This fixed eight-bit cozy voice export still loads." |

No se han publicado resultados de benchmarks comparativos (MOS, WER, similitud de hablante) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 1,9 GB; en la practica se necesita algo mas para activaciones y buffers de audio, por lo que se recomienda un minimo de 4-8 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (serie M). No se documenta soporte para GPUs NVIDIA ni CUDA.
- Cabe en equipos consumer Apple: Mac con chip M1 o superior con memoria suficiente.
- Opciones de despliegue: libreria MLX, SDK Swift `speech-swift` y CLI `speech speak`; tambien la app Speech Studio para generacion local y clonacion.
- Latencia y throughput: RTF de 0,40 medido en Apple Silicon, es decir, aproximadamente 2,5 veces mas rapido que tiempo real en la prueba de sintesis en ingles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| CosyVoice3-0.5B-MLX-8bit (este) | 0,5B LLM + DiT + vocoder | 9 | MLX safetensors, Apple Silicon | Apache 2.0 | Cuantizacion mixta int8/bf16/fp32 |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (original) | 0,5B LLM + DiT + vocoder | 9 | PyTorch (upstream) | Apache 2.0 | Referencia de la conversion; requiere stack PyTorch |
| Otros TTS zero-shot multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon mediante MLX; no es portable a CUDA ni a CPU generica sin reconversion.
- La clonacion de voz exige un clip de referencia y su transcripcion exacta; una transcripcion incorrecta degrada la calidad.
- Riesgo de alucinacion o artefactos en pronunciacion de nombres propios, siglas y texto fuera de dominio; conviene validar con roundtrip ASR.
- La cuantizacion int8 del LLM puede introducir perdida de calidad frente al modelo original en bf16/fp32.
- No se documentan sesgos especificos ni evaluaciones de robustez por idioma; el espanol figura como soportado pero sin metricas publicadas.
- Riesgo de uso indebido de la clonacion de voz (suplantacion); la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad etica y legal recae en el desplegador.
- Los datos de rendimiento son comprobaciones de sanidad del autor, no benchmarks reproducibles.
- El modelo es una conversion de terceros (playstonex), no una publicacion oficial de FunAudioLLM.

## Enlaces

- Hugging Face: https://huggingface.co/playstonex/CosyVoice3-0.5B-MLX-8bit
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Paper CosyVoice 3: https://arxiv.org/abs/2505.17589
- speech-swift (SDK y CLI): https://github.com/soniqo/speech-swift
- Documentacion: https://soniqo.audio/getting-started
- Speech Studio: https://soniqo.audio/speech-studio
- Web del proyecto: https://soniqo.audio
- Blog: https://soniqo.audio/blog
- S3Tokenizer (reimplementacion PyTorch): https://github.com/xingchensong/S3Tokenizer
