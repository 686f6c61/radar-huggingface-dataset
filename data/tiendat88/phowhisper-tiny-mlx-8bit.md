# Tiendat88/PhoWhisper-tiny-mlx-8bit

## Resumen
PhoWhisper-tiny-mlx-8bit es una cuantizacion de 8 bits en formato MLX de `vinai/PhoWhisper-tiny`, un modelo de reconocimiento automatico del habla (ASR) especializado en vietnamita. Lo publica el usuario Tiendat88 como conversion comunitaria, sin afiliacion con VinAI, y esta pensado para ejecutarse en Mac con chip Apple mediante la libreria `mlx-whisper`.

El modelo deriva de la familia PhoWhisper, una adaptacion al vietnamita de la arquitectura Whisper presentada en ICLR 2024 (Tiny Papers track) por VinAI. La variante tiny reduce el coste de inferencia hasta un repositorio de 40 MB, lo que permite transcripcion local en portatiles Apple sin GPU dedicada. La cuantizacion afecta a capas Linear y Embedding con `group_size=64`, manteniendo el resto en 16 bits.

Su relevancia practica es doble: por un lado, ofrece una alternativa ligera y de codigo abierto (BSD 3-Clause) para ASR en vietnamita, un idioma con menos soporte en los modelos multilingues genericos; por otro, sirve como referencia de hasta donde puede comprimirse un Whisper tiny sin degradar la calidad de forma significativa, segun las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) cuantizado en MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper; no se indica explicitamente) |
| Tipos de cuantizacion | 8 bits (Linear y Embedding, `group_size=64`); resto en 16 bits |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | BSD 3-Clause (Copyright (c) 2024 VinAI) |
| Formato de pesos | MLX (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento
El modelo base `vinai/PhoWhisper-tiny` es una adaptacion de Whisper tiny al vietnamita, con la arquitectura encoder-decoder estandar de Whisper basada en transformers. El proceso de ajuste se describe en el articulo PhoWhisper (ICLR 2024), aunque la model card de esta variante no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta version concreta es la cuantizacion a 8 bits realizada para MLX: se cuantizan las capas Linear y Embedding con `group_size=64` y se mantiene el resto de la red en 16 bits. Segun el autor, esto reduce el tamano de 74 MB (16 bits) a 40 MB sin degradar de forma apreciable el WER medido (FLEURS vi: 21,96 frente a 23,03; Common Voice 17 vi: 19,51 frente a 19,28). El autor tambien documenta que una version de 4 bits, no publicada, si degradaba de forma notable el rendimiento (27,70 en FLEURS vi y 23,91 en Common Voice 17 vi).

## Capacidades
- Reconocimiento automatico del habla en vietnamita.
- Transcripcion de audio con la API de `mlx-whisper` (funcion `transcribe`).
- Generacion de marcas de tiempo opcional (`without_timestamps=False`), aunque la model card recomienda desactivarlas porque en modelos tiny PhoWhisper pueden omitir o repetir texto.
- Escritura de numeros en texto (por ejemplo, "một" en lugar de "1"), lo que puede influir en evaluaciones con WER.
- Ejecucion local en Apple silicon mediante MLX.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; el modelo es exclusivamente ASR.

## Casos de uso
- Transcripcion local de notas de voz en vietnamita: en Mac con chip Apple, el usuario puede convertir grabaciones aportadas en texto con un unico script Python, sin conexion a internet y con un modelo de 40 MB.
- Prototipado rapido de aplicaciones ASR en vietnamita: el tamano y el consumo de memoria (0,3 GB en pico) permiten iterar sobre el pipeline en portatiles antes de escalar a modelos mayores.
- Sistemas de subtitulado simple en vietnamita: con `without_timestamps=True` se obtiene texto limpio para entregar subtitulos por bloque, evitando los errores de repeticion u omision que el propio autor documenta al pedir marcas de tiempo.
- Integracion en apps de escritorio para Mac: el modelo se puede incrustar en herramientas nativas usando MLX, sin dependencias de CUDA ni de servidores externos.
- Evaluacion comparativa de cuantizacion: sirve como referencia reproducible de como afecta la cuantizacion 8 bits al WER en idiomas de bajos recursos.
- Pipeline de investigacion academica en vietnamita: el modelo base PhoWhisper esta respaldado por un articulo en ICLR 2024 y permite reproducir experimentos de ASR de bajo coste en entornos sin GPU.
- Filtrado y transcripcion masiva de audio de dominio acotado (por ejemplo, audios limpios de speech de laboratorio), donde las limitaciones documentadas para ruido y audio telefonico no aplican.

## Benchmarks y rendimiento

WER (%), cuanto mas bajo, mejor. Cada conjunto consta de 300 frases seleccionadas aleatoriamente del test.

| Modelo | Tamano | FLEURS vi | Common Voice 17 vi | Memoria pico |
|---|---|---|---|---|
| Original PyTorch | no disponible | 21,59 | 19,64 | no disponible |
| 16 bits (MLX sin cuantizar) | 74 MB | 23,03 | 19,28 | 0,3 GB |
| 8 bits (esta version) | 40 MB | 21,96 | 19,51 | 0,3 GB |
| 4 bits (no publicado) | 22 MB | 27,70 | 23,91 | 0,3 GB |

Diferencia de WER frente a 16 bits (IC 95%, bootstrap pareado):

| Cuantizacion | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8 bits | -3,20 a +0,08 | -0,27 a +0,79 |
| 4 bits | +1,64 a +7,73 | +3,08 a +6,16 |

Metodologia declarada por el autor: decodificacion greedy (`temperature=0`), `language="vi"`, `without_timestamps=True`, minusculas, sin puntuacion y colocacion unificada de los acentos tonales. El autor advierte de que el modelo escribe los numeros con letras mientras que las referencias de FLEURS usan digitos, lo que infla el WER en FLEURS. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, por no ser aplicables a un modelo ASR.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 0,3 GB en pico para inferencia, segun la medicion del autor.
- GPU recomendadas: chips Apple silicon (M1, M2, M3 o superiores), unico entorno soportado por la libreria MLX.
- No se ha verificado su ejecucion en GPU NVIDIA o AMD; no es compatible con CUDA de forma nativa.
- Opciones de despliegue: `mlx-whisper` (Python), previa instalacion de `ffmpeg`.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de procesamiento.
- El modelo tambien puede consultarse con `path_or_hf_repo="Tiendat88/PhoWhisper-tiny-mlx-8bit"` desde cualquier Mac con MLX instalado, lo que permite su uso en portatiles consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoWhisper-tiny-mlx-8bit (este) | no disponible | vietnamita | MLX 8 bits | BSD 3-Clause | Hugging Face |
| vinai/PhoWhisper-tiny (original) | no disponible | vietnamita | PyTorch | BSD 3-Clause | Hugging Face |
| Whisper tiny (OpenAI) | ~39M (referencia publica; no confirmado para PhoWhisper) | multilingue | PyTorch / GGUF / otros | MIT | Hugging Face |
| Whisper small / medium | no disponible | multilingue | PyTorch / GGUF | MIT | Hugging Face |

La comparativa se limita a la informacion proporcionada: los datos de parametros exactos de PhoWhisper-tiny y los benchmarks de los Whisper originales en vietnamita no estan disponibles en la fuente consultada. La ventaja diferencial de esta variante es su tamano (40 MB) y su ejecucion local en Apple silicon; sus principales alternativas serian usar el modelo original en PyTorch (mayor peso, sin cuantizar) o modelos Whisper multilingues, que cubren mas idiomas pero no estan ajustados especificamente al vietnamita.

## Limitaciones y advertencias
- Evaluado unicamente en vietnamita; no soporta otros idiomas.
- No se ha evaluado con audio largo, ruidoso, con hablantes superpuestos ni con calidad telefonica, segun la model card.
- Las marcas de tiempo son problematicas en modelos tiny PhoWhisper: pueden omitir o repetir texto (WER del 29% frente al 19% en Common Voice cuando se piden timestamps en la version 16 bits).
- El modelo escribenumeros con letras, lo que puede requerir postprocesado para coincidir con formatos de referencia.
- Limitacion de plataforma: la libreria MLX esta pensada para Apple silicon; no se ha probado en GPU NVIDIA u otros aceleradores.
- Licencia BSD 3-Clause: permite uso comercial, pero exige conservar el aviso de copyright de VinAI, la lista de condiciones y la clausula de no endoso.
- Es una conversion comunitaria no oficial; puede no reflejar exactamente el comportamiento del modelo base publicado por VinAI.
- Riesgo de alucinacion tipico de los modelos Whisper en audio con silencio o ruido: conviene validar transcripciones en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-tiny-mlx-8bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-tiny
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
- Articulo PhoWhisper: Thanh-Thien Le, Linh The Nguyen, Dat Quoc Nguyen, "PhoWhisper: Automatic Speech Recognition for Vietnamese", Proceedings of the ICLR 2024 Tiny Papers track (2024).
