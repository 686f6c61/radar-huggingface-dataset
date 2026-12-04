# stevyhacker/Qwen3-ASR-0.6B-LokalBot-GGUF

## Resumen

Qwen3-ASR-0.6B-LokalBot-GGUF es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, publicado por el desarrollador stevyhacker para el proyecto LokalBot. Se distribuye unicamente en formato GGUF cuantizado Q8_0 y esta pensado para transcripcion de reuniones y dictado en dispositivo (on-device) mediante llama.cpp y su servidor `llama-server`. El objetivo concreto es mejorar el rendimiento del modelo base en las lenguas eslavas del sur (serbio, croata y bosnio) y en situaciones de code-switching, sin degradar el resto de idiomas soportados.

El modelo base Qwen3-ASR-0.6B es un sistema ASR de unos 751 millones de parametros (dato real de safetensors) con licencia Apache 2.0. Este ajuste congela por completo el codificador de audio (`audio_tower`) y entrena exclusivamente un LoRA sobre el decodificador, de modo que el proyector de audio original (`mmproj`) permanece bit a bit identico al del repositorio oficial ggml-org. El paquete combinado ocupa 1,02 GB, lo que lo hace apto para equipos de consumo.

La relevancia actual reside en que demuestra que un ajuste LoRA de apenas 20,2 millones de parametros entrenables puede reducir el WER en croata/serbio/bosnio en mas de 20 puntos porcentuales y acelerar la inferencia un 32,9 % respecto al modelo original, manteniendo intacto el resto de idiomas de guarda. Es una pieza practica para quien necesite dictado multilingue ligero en local, especialmente en el ambito balcanico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en Qwen3 (decodificador transformer de 28 capas + codificador de audio congelado) |
| Parametros totales | 751.632.384 (modelo base); LoRA entrenable: 20,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada) |
| Idiomas soportados | en, hr, sr, bs, de, fr, es, ru, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un sistema de reconocimiento del habla formado por un codificador de audio y un decodificador transformer de 28 capas. El ajuste aplica un LoRA exclusivamente al decodificador: rango r=32, alpha=64, dropout=0,05, sobre las 196 proyecciones lineales q/k/v/o/gate/up/down, con 20,2 millones de parametros entrenables. El `audio_tower` se mantiene congelado, de forma que el proyector de audio GGUF (`mmproj-Qwen3-ASR-0.6B-Q8_0.gguf`, 214.392.480 bytes) es identico byte a byte al del repositorio oficial ggml-org.

El entrenamiento consta de 450 pasos del optimizador con batch de 64, learning rate coseno de 1,3e-4 en bf16. La funcion de perdida combina entropia cruzada supervisada con anclaje KL top-64 hacia el decodificador original congelado: KL puro (peso 1,0) en los 7 idiomas de guarda (EN/DE/FR/ES/RU/JA/ZH), KL ligero (0,015) en eslavo del sur, y una mezcla de CE 0,25 + KL 0,85 en el subconjunto AMI `sdm`. Un 3 % del entrenamiento se dedica a silencio acustico puro y ruido. Los datos de entrenamiento son 100 % de licencia abierta (CC0 / CC-BY-4.0): FLEURS (los diez idiomas), VoxPopuli (hr, en), ParlaSpeech-RS (sr), AMI (ihm y sdm de train), concatenaciones bilingues sinteticas y pares de silencio/habla baja. No se usa audio privado ni datos CC-BY-SA, y no hay solapamiento con los conjuntos de test.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en diez idiomas: ingles, croata, serbio, bosnio, aleman, frances, espanol, ruso, japones y chino.
- Transcripcion de code-switching bilingue (pares EN+SR y EN+DE), con supresion del sesgo hacia alfabetos no latinos.
- Dictado con sesgo de vocabulario (vocabulary biasing): recall del 100 % en el conjunto de evaluacion, con WER de sesgo de 10,67 %.
- Manejo de silencio acustico limpio: 100 % de clips de silencio sin eco ni palabras alucinadas.
- Transcripcion de reuniones en microfono cercano (`ihm`) y en campo lejano (`sdm`) sobre el corpus AMI.
- Seleccion de idioma fijado (`pinned`) o deteccion automatica (`auto`) mediante el prompt de control `[language {code}]`.
- Integracion con `llama.cpp` mediante `llama-server` (endpoint `/completion` con `--mmproj`), marcado como `endpoints_compatible`.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Dictado en local para profesionales: el modelo transcribe voz a texto en el dispositivo con un paquete de 1,02 GB y un RTFx de 52,7x en Apple M4 Max, adecuado para portatiles sin GPU dedicada.
- Transcripcion de reuniones en balcanico: con WER de 30,57 % en eslavo del sur automatico y 10,72 % en AMI `ihm`, sirve para actas de reuniones en serbio, croata o bosnio con microfono cercano.
- Reuniones en campo lejano: el rendimiento en AMI `sdm` (26,23 % de WER) lo hace util para salas con microfonos de techo o captacion indirecta.
- Subtitulado de contenido bilingue: el soporte de code-switching EN+SR y EN+DE con WER de 20,72 % permite generar subtitulos en videos donde se mezclan idiomas.
- Asistentes de voz embebidos: al ejecutarse con llama.cpp y `llama-server`, puede desplegarse en dispositivos de borde para comandos de voz y transcripcion continua.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas, con latencia baja gracias al RTFx superior a 50.
- Procesado por lotes de archivos de audio: la velocidad de 52,7x respecto al tiempo real permite transcribir horas de grabacion en minutos en un solo equipo.
- Investigacion en ASR de bajos recursos: como punto de partida para ajustes LoRA en otras lenguas eslavas, dado que el codificador de audio permanece intacto y reutilizable.

## Benchmarks y rendimiento

Evaluacion en Apple M4 Max con `llama-server` v1.0.0, comparando con el modelo original `ggml-org/Qwen3-ASR-0.6B-GGUF` (Q8_0), decodificacion greedy.

Retencion ciega (466 clips):

| Prueba | Original Q8_0 | LokalBot v1 Q8_0 | Delta |
|---|---:|---:|---:|
| WER eslavo del sur automatico (no latino %) | 52,26 % (33,6 %) | 30,57 % (0,02 %) | -21,69 pp |
| WER eslavo del sur fijado hr (no latino %) | 48,32 % (1,68 %) | 29,95 % (0,02 %) | -18,37 pp |
| WER VoxPopuli hr automatico (OOD) | 46,95 % | 24,56 % | -22,39 pp |
| WER VoxPopuli hr fijado (OOD) | 37,92 % | 22,40 % | -15,52 pp |
| WER code-switch EN+SR, EN+DE (no latino %) | 49,21 % (22,1 %) | 20,72 % (0,0 %) | -28,49 pp |
| Silencio en dictado limpio (ecos / alucinaciones) | 100,0 % (0 / 0) | 100,0 % (0 / 0) | mantenido |
| Recall de vocabulario / WER de sesgo | 80,0 % / 16,33 % | 100,0 % / 10,67 % | +20,0 pp / -5,66 pp |
| WER de distractor (inyecciones) | 30,50 % (0) | 23,05 % (0) | -7,45 pp |
| 7 idiomas de guarda (EN/DE/FR/ES/RU/JA/ZH) | 6,64 % | 6,77 % | +0,13 pp |
| AMI holdout (n=25) ihm / sdm | 7,59 % / 25,71 % | 10,13 % / 26,29 % | +2,54 / +0,58 pp |
| Throughput (RTFx) | 39,67x | 52,72x | +32,9 % mas rapido |

AMI ampliado (400 clips: 200 ihm + 200 sdm):

| Microfono AMI | Original Q8_0 | LokalBot v1 Q8_0 | Delta |
|---|---:|---:|---:|
| AMI ihm (200 clips) | 10,87 % (0/200 vacios) | 10,72 % (0/200 vacios) | -0,15 pp |
| AMI sdm (200 clips) | 26,57 % (0/200 vacios) | 26,23 % (1/200 vacios) | -0,34 pp |
| Throughput (RTFx) | 51,87x | 51,30x | paridad |

## Requisitos de hardware

- VRAM estimada: el paquete combinado Q8_0 ocupa 1,02 GB (804,7 MB el decodificador + 214,4 MB el proyector de audio), por lo que cabe en cualquier GPU con 2 GB o mas de memoria.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo moderno sirve; el benchmark se realizo en Apple M4 Max con backend Metal.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos 2 GB de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060) y tambien en equipos Apple Silicon.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con `--mmproj` (formato de prompt `/completion`), y cualquier frontend compatible con GGUF de llama.cpp.
- Latencia y throughput: RTFx de 52,72x en Apple M4 Max Metal para la retencion ciega y 51,30x en el conjunto AMI ampliado, es decir, mas de 50 veces mas rapido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Qwen3-ASR-0.6B-LokalBot-GGUF (este) | 751,6 M | 10 (en, hr, sr, bs, de, fr, es, ru, ja, zh) | GGUF Q8_0 | Apache 2.0 | Ajuste LoRA para eslavo del sur y code-switching |
| Qwen3-ASR-0.6B (original) | 751,6 M | no disponible en la informacion | safetensors / GGUF | Apache 2.0 | Modelo base; WER eslavo del sur de 52,26 % |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | safetensors, GGUF, etc. | MIT | Referencia ASR multilingue; no comparable en datos de esta ficha |
| Whisper small | no disponible en la informacion | no disponible en la informacion | safetensors, GGUF, etc. | MIT | Alternativa ligera; sin datos de WER en eslavo del sur en esta ficha |

No se dispone de resultados de benchmarks de terceros en la informacion proporcionada para establecer una comparacion cuantitativa con Whisper u otros sistemas ASR.

## Limitaciones y advertencias

- Solo se publica la cuantizacion Q8_0; no hay versiones Q4, Q5 ni de menor tamano para equipos muy limitados.
- El ajuste se ha optimizado para eslavo del sur y code-switching; en los 7 idiomas de guarda el WER empeora ligeramente (+0,13 pp), por lo que no es la mejor opcion si solo se necesita ingles u otros idiomas mayoritarios.
- En AMI holdout con `ihm` el WER sube de 7,59 % a 10,13 % (+2,54 pp) respecto al original, aunque en el conjunto ampliado de 400 clips la diferencia se reduce a -0,15 pp; conviene validar en el dominio concreto antes de desplegar.
- Riesgo de alucinacion en audio ruidoso o con habla muy baja: aunque el entrenamiento incluye silencio y ruido, el modelo puede generar texto espurio en condiciones acusticas adversas.
- El codificador de audio esta congelado, de modo que las mejoras dependen exclusivamente del decodificador; no se corrigen posibles sesgos acusticos del modelo base.
- La deteccion automatica de idioma puede confundir variedades cercanas (sr/hr/bs); para produccion se recomienda fijar el idioma con `[language {code}]` cuando se conozca.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base Qwen y a ggml-org el proyector de audio.
- No soporta tool calling ni razonamiento multi-paso; no debe usarse como modelo de chat o agente.
- El modelo se creo en noviembre de 2026 y tiene 415 descargas y 0 likes, por lo que su validacion por la comunidad es todavia escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stevyhacker/Qwen3-ASR-0.6B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Proyector de audio original (ggml-org): https://huggingface.co/ggml-org/Qwen3-ASR-0.6B-GGUF
- Proyecto LokalBot: https://github.com/stevyhacker/LokalBot
