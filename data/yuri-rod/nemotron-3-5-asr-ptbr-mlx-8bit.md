# yuri-rod/nemotron-3.5-asr-ptbr-mlx-8bit

## Resumen

`yuri-rod/nemotron-3.5-asr-ptbr-mlx-8bit` es una conversion al formato MLX, con cuantizacion de 8 bits, del modelo de reconocimiento automatico del habla `ottema/nemotron-3.5-asr-ptbr`, un ajuste fino para portugues de Brasil (pt-BR) del modelo de NVIDIA `nemotron-3.5-asr-streaming-0.6b`. El objetivo es ofrecer transcripcion local rapida en Apple Silicon, aprovechando el framework MLX de Apple, sin necesidad de GPU dedicada ni servicios en la nube.

El modelo base emplea una arquitectura FastConformer con decodificador RNNT (transducer), orientada a reconocimiento en streaming, y cuenta con aproximadamente 638 millones de parametros. El ajuste fino se realizo sobre unas 264 horas de habla brasilena procedente de CORAA, Multilingual LibriSpeech PT y Common Voice 9.0 PT, lo que mejora de forma sustancial el rendimiento en habla espontanea frente al modelo base sin ajuste.

La relevancia de esta ficha radica en que combina un modelo especializado en portugues brasileno con una optimizacion practica para hardware de consumo Apple: la cuantizacion de 8 bits mantiene la precision del bf16 (8,09 % frente a 8,07 % de WER en FLEURS) y multiplica por mas de dos la velocidad de inferencia, alcanzando un factor de tiempo real de 47x en un Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (transducer), streaming |
| Parametros totales | 637.991.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina (group size 64) en capas Linear y Embedding; convoluciones y normalizaciones en bfloat16 |
| Idiomas soportados | pt (portugues de Brasil, `default_language` = `pt-BR`) |
| Licencia | openmdw-1.1 (OpenMDW 1.1); modelo base bajo NVIDIA Open Model License |
| Formato de pesos | safetensors (MLX), libreria mlx-audio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, una variante eficiente del Conformer con atencion por bloques y submuestreo de la secuencia de entrada, acoplada a un decodificador RNNT (Recurrent Neural Network Transducer). Esta combinacion esta disenada para reconocimiento en streaming, es decir, transcripcion incremental de audio a medida que llega la senal, con latencia controlada. El modelo base `nemotron-3.5-asr-streaming-0.6b` lo publica NVIDIA.

El ajuste fino para portugues brasileno se realizo sobre aproximadamente 264 horas de audio: CORAA (habla espontanea, licencia CC BY-SA 4.0), Multilingual LibriSpeech PT (CC BY 4.0) y Common Voice 9.0 PT (CC0). No se dispone de informacion sobre el numero exacto de tokens de audio, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo ASR estos metodos no suelen aplicarse del mismo modo que en LLM. La conversion a MLX aplica cuantizacion afina de 8 bits con group size 64 sobre capas Linear y Embedding, manteniendo convoluciones y normalizaciones en bfloat16, lo que reduce el tamano del repositorio a 0,8 GB.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en portugues de Brasil.
- Transcripcion en modo streaming, adecuada para audio en tiempo real.
- Salida con marcas temporales a nivel de token y de frase (`result.sentences`, `token.start`, `token.end`).
- Salida en minusculas y sin puntuacion, coherente con el ajuste fino original.
- Parametro `default_language` configurado a `pt-BR` para forzar el idioma.
- Ejecucion local en Apple Silicon mediante MLX y la libreria mlx-audio.
- Generacion de ficheros de salida en texto (`--format txt`) desde linea de comandos.

## Casos de uso

- Transcripcion de reuniones y entrevistas en portugues brasileno: el modelo convierte audio de forma local en un Mac con Apple Silicon, con marcas temporales por token que permiten alinear la transcripcion con el audio original.
- Subtitulado de contenido audiovisual: la salida por frases con tiempos de inicio y fin facilita la generacion de subtitulos en formato estandar para videos en pt-BR.
- Asistentes de voz y dictado: el soporte de streaming y el factor de tiempo real de 47x permiten transcripcion casi instantanea en aplicaciones de dictado o comandos de voz.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones de call center en portugues brasileno para su posterior analisis de calidad o mineria de texto, ejecutandose integramente en local por motivos de privacidad.
- Investigacion en procesamiento de habla: evaluacion de modelos ASR sobre corpus brasilenos (CORAA, FLEURS pt_br) sin depender de infraestructura en la nube.
- Prototipado rapido en macOS: gracias a la integracion con mlx-audio 0.6.7 o superior, un desarrollador puede cargar el modelo con una sola llamada `load()` y obtener transcripciones en pocas lineas de codigo.
- Aplicaciones offline en dispositivos Apple: al no requerir conexion a red, es apto para escenarios con requisitos de privacidad o conectividad limitada.

## Benchmarks y rendimiento

Evaluacion del autor sobre FLEURS `pt_br` (test, primeras 300 locuciones, ~62 minutos de audio), decodificacion greedy, `language="pt-BR"`, offline, WER y CER normalizados. Velocidad expresada como factor de tiempo real (segundos de audio por segundo de reloj) en un Apple M5 Pro con mlx-audio 0.6.7.

| Pesos | WER | CER | Velocidad |
|---|---:|---:|---:|
| bf16 | 8,07 % | 3,89 % | 20x |
| 8 bits (este repo) | 8,09 % | 3,96 % | 47x |
| 4 bits | 11,08 % | 4,79 % | 49x |

En CORAA (habla espontanea brasilena), el modelo base ajustado reporta 20,96 % de WER normalizado, frente a 31,87 % del modelo base sin ajuste y 25,15 % de Whisper Large v3. En FLEURS, el modelo base sin ajuste (`mlx-community/nemotron-3.5-asr-streaming-0.6b-8bit`) obtiene 7,37 % de WER en las mismas 300 locuciones, lo que indica que la mejora del ajuste fino se concentra en habla espontanea.

## Requisitos de hardware

- VRAM/unificacion de memoria: el repositorio ocupa 0,8 GB en 8 bits; la inferencia requiere aproximadamente 1-2 GB de memoria unificada, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: Apple Silicon (M-series). El autor reporta mediciones en un Apple M5 Pro; no se documenta soporte para GPU NVIDIA, AMD ni otros aceleradores.
- Compatibilidad con GPU de consumo: disenado para Mac con chip Apple Silicon; no esta pensado para GPU de consumo tipo RTX.
- Opciones de despliegue: mlx-audio 0.6.7 o superior (libreria Python y CLI `mlx_audio.stt.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 47x en Apple M5 Pro con 8 bits (20x en bf16, 49x en 4 bits).
- Almacenamiento: ~0,8 GB para los pesos cuantizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS pt_br | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3.5-asr-ptbr-mlx-8bit (este) | 638 M | no disponible | 8,09 % | OpenMDW 1.1 | MLX en HF |
| nemotron-3.5-asr-streaming-0.6b-8bit (base sin ajuste) | 0,6 B | no disponible | 7,37 % | NVIDIA Open Model License | MLX en HF |
| Whisper Large v3 | no disponible | no disponible | no disponible | MIT | amplia (transformers, whisper.cpp, etc.) |

En CORAA (habla espontanea), el ajuste fino obtiene 20,96 % de WER frente a 25,15 % de Whisper Large v3 y 31,87 % del modelo base. En FLEURS (habla leida), el modelo base sin ajuste es ligeramente mejor que el ajuste fino, lo que refleja que la mejora se concentra en habla espontanea.

## Limitaciones y advertencias

- Solo soporta portugues de Brasil; no se ha validado para portugues europeo ni otros idiomas.
- Salida en minusculas y sin puntuacion, lo que puede requerir postprocesado para ciertos usos.
- WER de 8,09 % en FLEURS y 20,96 % en CORAA implican errores de transcripcion no despreciables, especialmente en habla espontanea.
- La cuantizacion de 4 bits degrada la precision en unos 3 puntos de WER, por lo que el autor no la publica.
- Requiere hardware Apple Silicon y mlx-audio 0.6.7 o superior; no hay soporte documentado para otras plataformas.
- Licencia OpenMDW 1.1 para los pesos convertidos; el modelo base esta bajo NVIDIA Open Model License, con condiciones adicionales que deben revisarse para uso comercial.
- Las licencias de los datos de entrenamiento (CORAA CC BY-SA 4.0, MLS CC BY 4.0, Common Voice CC0) pueden imponer obligaciones de atribucion o compartir-igual.
- El autor recomienda evaluar sobre audio propio antes de usar en produccion.
- No se dispone de informacion sobre sesgos especificos, robustez ante ruido o acentos regionales distintos de los del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuri-rod/nemotron-3.5-asr-ptbr-mlx-8bit
- Modelo base ajustado: https://huggingface.co/ottema/nemotron-3.5-asr-ptbr
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Version MLX del modelo base sin ajuste: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b-8bit
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
