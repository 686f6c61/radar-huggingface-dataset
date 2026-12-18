# super-libre/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF es una conversion a formato GGUF del modelo Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign, un sistema de sintesis de voz (text-to-speech) de 1.733.157.888 parametros desarrollado por el equipo Qwen (Alibaba Cloud). La variante VoiceDesign permite describir la voz deseada mediante una instruccion en lenguaje natural, en lugar de seleccionar una voz predefinida o clonar un audio de referencia.

La conversion la realiza el usuario super-libre, no el equipo Qwen, y esta pensada para ejecutarse con llama.cpp. El repositorio incluye dos ficheros que deben usarse conjuntamente: un "talker" cuantizado a Q4_K_M (1.035.971.520 bytes) y un fichero `mmproj` en BF16 (676.507.744 bytes) con el predictor de codigos y el decodificador de codec a audio. La licencia es Apache 2.0, heredada del modelo original.

El interes de esta ficha radica en que permite desplegar un TTS de 1.7B parametros en hardware modesto, sin GPU dedicada, con un peso total en disco de unos 1,7 GB para los dos ficheros GGUF, frente a los 2,8 GB del repositorio completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech autoregresivo con codec de audio; "talker" (modelo de texto) mas predictor de codigos y decodificador code2wav en el `mmproj` |
| Parametros totales | 1.733.157.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (talker); `mmproj` en BF16/F16/F32 sin cuantizar |
| Idiomas soportados | No disponible (el ejemplo de uso emplea `--tts-lang english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: talker y `mmproj`) |
| Tamano del repo | 2,8 GB |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (revision `5ecdb673`) |
| Fichero talker | `Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf` (1.035.971.520 bytes) |
| Fichero mmproj | `mmproj-Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16.gguf` (676.507.744 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-TTS en su variante VoiceDesign, de 1.7B parametros y una tasa de representacion de audio de 12 Hz (de ahi el sufijo "12Hz" del identificador). La conversion a GGUF separa el modelo en dos componentes: el talker, que procesa el texto y genera tokens de habla, y el `mmproj`, que contiene el predictor de codigos y el decodificador de codec (code2wav) que convierte esos tokens en audio.

La cuantizacion del talker se hizo con `llama-quantize` en Q4_K_M sin importancia matrix ni overrides: 169 tensores Q4_K, 29 Q6_K (en `attn_v`, `ffn_down` de las capas seleccionadas por `use_more_bits` y la cabeza `output` del codec) y 113 tensores F32 (normas). El `mmproj` permanece a precision completa (171 F32, 102 BF16, 29 F16), porque el convertidor fuerza F16 o F32 en kernels de convolucion y en el `ffn_down` del predictor de codigos. El autor probo una version con importance matrix y la descarto: empeoraba el WER y producia frases corruptas, porque el talker procesa texto y tokens de habla a la vez y la matriz se genero con texto generico.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida en fichero WAV.
- Diseno de voz mediante instruccion en lenguaje natural (variante VoiceDesign): la voz se describe en el prompt en lugar de elegir una voz fija.
- Generacion de tokens de habla y decodificacion a audio a 12 Hz mediante codec.
- Ejecucion en CPU con llama.cpp (verificado por el autor con una frase en ingles transcrita palabra por palabra por Qwen3-ASR-1.7B).
- Soporte de seleccion de idioma en tiempo de ejecucion (`--tts-lang`), con `english` confirmado en el ejemplo.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: es un modelo especializado en TTS, no un LLM conversacional.

## Casos de uso

- Generacion de audiolibros y narracion: el modelo sintetiza texto largo a WAV; la variante VoiceDesign permite definir un timbre concreto mediante una instruccion, util para mantener consistencia narrativa sin disponer de una muestra de voz.
- Sistemas de atencion al cliente con voz sintetica: se puede integrar en un pipeline que reciba el texto de respuesta y lo convierta en audio, ejecutandose en CPU en servidores sin GPU.
- Prototipado de interfaces de voz en desarrollo: al caber en hardware consumer y no requerir GPU, permite iterar sobre descripciones de voz en local antes de pasar a un servicio en produccion.
- Accesibilidad: conversion de articulos, correos o documentacion a audio para usuarios con discapacidad visual, con la posibilidad de describir una voz agradable en lenguaje natural.
- Generacion de contenido para video y podcasts: produccion de locuciones para videos explicativos o intros de podcast, eligiendo el estilo de voz por instruccion.
- Pruebas de calidad de ASR: el propio autor uso el modelo para generar audio y validarlo con Qwen3-ASR-1.7B, un flujo util para construir datasets sinteticos de evaluacion de reconocimiento de voz.
- Educacion y e-learning: lectura de materiales didacticos con voces configurables por idioma, aunque el soporte multilingue no esta documentado en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica comprobacion reportada por el autor es cualitativa: una frase en ingles sintetizada con `llama-tts` en CPU fue transcrita palabra por palabra por Qwen3-ASR-1.7B. No hay datos de WER, MOS, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB para los dos ficheros GGUF (1,04 GB del talker Q4_K_M mas 0,68 GB del `mmproj` BF16), mas overhead de contexto y buffers de audio.
- GPU recomendadas: no se especifican; el autor verifico la ejecucion en CPU con `llama-tts`. Cualquier GPU con 2-3 GB de VRAM libre deberia ser suficiente, aunque no hay datos publicados.
- Cabe en GPU consumer: si, por el tamano de los pesos; no hay confirmacion oficial de compatibilidad con GPU concretas.
- Opciones de despliegue: llama.cpp (binario `llama-tts`), con los dos ficheros GGUF obligatorios. No se documentan otras (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles. La prueba del autor fue en CPU con una sola frase y no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF (este) | 1,73B | No disponible | GGUF (talker + mmproj) | Apache 2.0 | Conversion comunitaria para llama.cpp |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign | 1,73B | No disponible | Pesos originales | Apache 2.0 | Modelo base oficial de Qwen |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | 1,73B | No disponible | GGUF | Apache 2.0 | Variante Base oficial en GGUF; no permite describir la voz por instruccion |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,73B | No disponible | Pesos originales | Apache 2.0 | Variante con voces personalizadas; no dispone de conversion GGUF en esta informacion |

La diferencia principal frente a la variante Base es que VoiceDesign acepta una instruccion en lenguaje natural para definir la voz, mientras que Base no. La conversion de ggml-org sirve como referencia de formato: el autor indica que la colocacion de tipos de tensor es identica, tensor por tensor.

## Limitaciones y advertencias

- La conversion no la realiza el equipo Qwen; es un trabajo comunitario de super-libre y no esta afiliado a Qwen.
- En el commit de llama.cpp usado (`b8d32bd`), `llama-tts` no tiene opcion para pasar la instruccion de descripcion de voz, por lo que sintetiza sin ella y el modelo elige una voz. Solo un runtime que construya el prompt completo (turno de instruccion antes del texto) aprovecha la funcionalidad VoiceDesign.
- El convertidor oficial de llama.cpp en ese commit falla con checkpoints Qwen3-TTS sin speaker encoder (CustomVoice, VoiceDesign); el autor aplico un parche local a `conversion/qwen3tts.py` que escribe solo el lado de generacion. No consta que se haya integrado upstream.
- La cuantizacion Q4_K_M puede degradar la calidad del habla; el autor descarto la version con importance matrix por empeorar el WER.
- El `mmproj` no esta cuantizado, por lo que el ahorro de memoria se limita al talker.
- No hay datos publicados de idiomas soportados; el unico idioma confirmado en el ejemplo es ingles.
- No se ha realizado una prueba de escucha extensa de esta variante (el autor indica que VoiceDesign no estaba en la prueba larga de los ficheros CustomVoice).
- Riesgo de alucinacion y artefactos de audio: no documentado, pero al ser un modelo generativo de audio cabe esperar pronunciaciones erroneas o frases corruptas, como reporta el autor con la version imatrix.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE original de QwenLM/Qwen3-TTS (Copyright 2026 Alibaba Cloud).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/super-libre/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Conversion de referencia (variante Base): https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia original: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
