# vanch007/Drama-3-MLX-4bit

## Resumen

Drama-3-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Fish Audio Drama 3, un sistema de sintesis de voz conversacional (text-to-speech) publicado por Fish Audio. La version original es un MoE de 35.000 millones de parametros con unos 3.000 millones activos, con un backbone hibrido de atencion lineal (GatedDeltaNet) y atencion softmax completa, y un decodificador de audio Codebook-MTP de 10 codebooks. Esta release concreta, mantenida por el usuario vanch007, adapta el modelo para ejecucion nativa en Apple Silicon mediante MLX, sin dependencia de PyTorch en tiempo de ejecucion.

El modelo resuelve dos problemas practicos: la sintesis de voz de alta fidelidad a 44,1 kHz con clonacion zero-shot, y la generacion de dialogos con hasta 16 hablantes distintos en una misma locucion. Incluye ademas etiquetas paralinguisticas en el texto (`[sighs]`, `[laughs]`, `[whispers]`) y salida en streaming. Su relevancia actual radica en que permite ejecutar un TTS MoE de gran tamano en memoria unificada de Mac, con una reduccion del 75 % del trafico de bus de memoria frente a BF16.

La cuantizacion afecta solo a los 10.240 expertos MoE (afina de 4 bits, `group_size=64`), mientras que el codec Modded DAC, los embeddings, las normalizaciones y la torre del decodificador MTP se mantienen en precision completa. El repo ocupa 28,3 GB y los metadatos del Hub declaran 8.720.553.088 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con backbone hibrido GatedDeltaNet (atencion lineal) + atencion softmax completa; decodificador de audio Codebook-MTP de 10 codebooks |
| Parametros totales | 35.000 millones (modelo original Drama 3); 8.720.553.088 declarados en metadatos de pesos del Hub para esta release |
| Parametros activos | Aproximadamente 3.000 millones (segun model card upstream) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afina de 4 bits en MLX (`group_size=64`, `bits=4`) aplicada a los 10.240 expertos MoE; codec, embeddings, normalizacion y torre MTP en precision completa |
| Idiomas soportados | zh, en, ja, ko, es, fr, de, it, ru, pt |
| Licencia | fish-audio-community-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con un backbone hibrido que combina capas de atencion lineal GatedDeltaNet con capas de atencion softmax completa. La parte de sintesis de audio emplea un decodificador Codebook-MTP con 10 codebooks sobre un codec neuronal Modded DAC a 44,1 kHz. El modelo base cuenta con 35.000 millones de parametros totales, de los cuales unos 3.000 millones estan activos por token.

En esta release de vanch007 solo se cuantizan los 10.240 expertos MoE a 4 bits afines con `group_size=64`; el resto de componentes (embeddings, normalizaciones, codec DAC y torre MTP) permanecen en precision completa para preservar la calidad del audio. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card tampoco documenta innovaciones especificas de decodificacion especulativa.

## Capacidades

- Sintesis de voz (text-to-speech) de alta fidelidad a 44,1 kHz mediante codec neuronal Modded DAC de 10 codebooks.
- Clonacion de voz zero-shot a partir de un clip de audio de referencia y su transcripcion.
- Generacion de dialogos multi-hablante con etiquetas `<|speaker:0|>` a `<|speaker:15|>`, hasta 16 personajes distintos en una misma locucion.
- Control paralinguistico y emocional mediante etiquetas en el texto, como `[sighs]`, `[laughs]` y `[whispers]`.
- Salida en streaming: entrega fragmentos en tiempo real a medida que se generan las tramas.
- Soporte multilingue en diez idiomas: chino, ingles, japones, coreano, espanol, frances, aleman, italiano, ruso y portugues.
- Ejecucion nativa en Apple Silicon via MLX, sin PyTorch en tiempo de ejecucion.
- Interfaz de linea de comandos (`drama3-mlx tts`) y API de Python (`Drama3Model.from_pretrained`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, por tratarse de un modelo de sintesis de voz.

## Casos de uso

- Audiolibros y narracion de ficcion: el modelo admite etiquetas de emocion y paralinguisticas como `[whispers]` o `[sighs]`, lo que permite matizar la interpretacion de dialogos narrativos sin postprocesado adicional.
- Doblaje y localizacion de contenido: al cubrir diez idiomas y permitir clonacion zero-shot con un clip de referencia, se puede generar una voz consistente en castellano a partir de una muestra del actor original.
- Videojuegos y experiencias interactivas: la capacidad de hasta 16 hablantes en un mismo dialogo mediante `<|speaker:N|>` simplifica la generacion de escenas conversacionales completas en un solo pasaje.
- Asistentes de voz y atencion al cliente: la salida en streaming reduce el tiempo hasta el primer fragmento audible, adecuada para respuestas interactivas en tiempo real.
- Prototipado rapido de audios en Mac: con la release MLX 4-bit, un equipo de desarrollo en Apple Silicon puede iterar sobre guiones sin acceso a GPUs dedicadas, con 24,38 s de latencia total para 7,06 s de audio en un M3 Max.
- Accesibilidad y lectura de contenidos: la generacion multilingue permite convertir articulos o documentos en audio en cualquiera de los diez idiomas soportados, con control de tono mediante etiquetas.
- Creacion de contenido y podcasts sinteticos: la combinacion de clonacion de voz y dialogos multi-hablante permite montar entrevistas o conversaciones con voces diferenciadas y control de pausas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a benchmarks de latencia y calidad medidos por el autor de la release en un Apple Silicon M3 Max con 128 GB de memoria unificada, ejecutando MLX puro:

| Precision | Tamano del modelo | Latencia frase completa (7,06 s de audio) | Latencia por paso | RTF | Precision ASR con Whisper |
|---|---|---|---|---|---|
| 4-bit (este modelo) | 28,3 GB | 24,38 s | 160,4 ms/paso | 3,453 | 100,0 % |
| 8-bit | 32,6 GB | 28,29 s | 210,0 ms/paso | 4,827 | 100,0 % |
| BF16 | 69,0 GB | 42,90 s | 350,0 ms/paso | 5,238 | 100,0 % |

Segun el autor, la version 4-bit es 1,89 veces mas rapida que BF16 en memoria unificada de Apple Silicon debido a una reduccion del 75 % en el trafico del bus de memoria. No se han publicado en la informacion disponible resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u equivalentes para TTS).

## Requisitos de hardware

- VRAM estimada para inferencia: 28,3 GB en la configuracion 4-bit de esta release; 32,6 GB en 8-bit; 69,0 GB en BF16 (todas sobre memoria unificada de Apple Silicon en las pruebas del autor).
- GPU recomendadas: el autor ha validado el modelo en Apple M3 Max con 128 GB. No hay datos publicados sobre ejecucion en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: requiere al menos 28,3 GB de memoria disponible para la version 4-bit, por lo que no cabe en GPUs de consumo con 8, 16 o 24 GB. Se necesita un Mac con memoria unificada de 32 GB o superior, y 64 GB o mas para trabajar con holgura.
- Opciones de despliegue: la release esta pensada para MLX en Apple Silicon, con CLI (`drama3-mlx tts`) y API de Python (`Drama3Model.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun las pruebas del autor en M3 Max 128 GB, 24,38 s de latencia total para 7,06 s de audio, 160,4 ms por paso y un RTF de 3,453. La salida es en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-MLX-4bit (este modelo) | 35.000 M totales / ~3.000 M activos | No disponible | RTF 3,453 en M3 Max 128 GB (4-bit) | fish-audio-community-license | Hugging Face (vanch007) y GitHub |
| Fish Audio Drama 3 (BF16 upstream) | 35.000 M totales / ~3.000 M activos | No disponible | RTF 5,238 en M3 Max 128 GB | fish-audio-community-license | Hugging Face (fishaudio/drama-3) |
| Drama-3-MLX-8bit | 35.000 M totales / ~3.000 M activos | No disponible | RTF 4,827 en M3 Max 128 GB | fish-audio-community-license | No disponible en la informacion proporcionada |

No se dispone de datos sobre otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; la clonacion de voz puede heredar caracteristicas del audio de referencia.
- Riesgo de alucinacion: no se documenta para un modelo TTS; el riesgo real es la generacion de prosodia o pronunciacion incorrecta en textos fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto del modelo. Se soportan diez idiomas, pero no hay datos de calidad por idioma.
- Restricciones de licencia: la licencia es fish-audio-community-license (marcada como `other` en el Hub). Conviene revisar el texto completo antes de usos comerciales, ya que las licencias comunitarias suelen imponer restricciones de atribucion, ingresos o uso.
- Caveat de produccion: la version 4-bit solo cuantiza los expertos MoE; cambios en la precision del codec o del decodificador MTP pueden afectar la calidad del audio. El modelo esta optimizado para MLX en Apple Silicon y no se documenta compatibilidad con hardware CUDA.
- El repositorio ocupa 28,3 GB, lo que exige espacio en disco y memoria unificada considerables para el despliegue.
- La release cuenta con 52 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Drama-3-MLX-4bit
- GitHub de la release MLX: https://github.com/vanch007/drama-3-mlx
- Modelo upstream en Hugging Face: https://huggingface.co/fishaudio/drama-3
- Repositorio upstream Fish Speech: https://github.com/fishaudio/fish-speech
- Metodologia de evaluacion: https://github.com/vanch007/drama-3-mlx/tree/main/reports/evaluation
- Licencia upstream: https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE
- MLX (libreria de Apple): https://github.com/ml-explore/mlx
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
