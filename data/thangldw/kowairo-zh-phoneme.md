# thangldw/kowairo-zh-phoneme

## Resumen

Kowairo zh phoneme es un modelo de reconocimiento fonetico del mandarin desarrollado por thangldw, pensado para dar retroalimentacion de pronunciacion a estudiantes de chino. En lugar de transcribir caracteres, el modelo emite tokens CTC correspondientes a iniciales de pinyin y finales con tono (por ejemplo `zh`, `ang1`), lo que permite identificar que inicial, final o tono se ha pronunciado realmente. Se usa dentro de Kowairo, un entrenador de pronunciacion gratuito orientado a hablantes nativos de vietnamita.

El modelo es un fine-tuning de `TencentGameMate/chinese-wav2vec2-large` (315.722.645 parametros segun los metadatos del Hub, unos 1,5 GB de repositorio) con una cabeza CTC y un vocabulario de pinyin con tonos 1 a 5, donde el 5 marca el tono neutro. Se entrenó con aproximadamente 300 horas de habla mandarina de THCHS-30, AISHELL-3 y AISHELL-1, y se distribuye tanto en pesos completos para transformers como en un ONNX cuantizado a 4 bits (`model_q4.onnx`) ejecutable con onnxruntime y onnxruntime-web.

Su relevancia practica esta en el caso de uso: la deteccion de errores de pronunciacion en habla nativa alcanza cifras altas (97,4 % de tonos reconocidos en el split dev de FLEURS), aunque en habla de aprendices el rendimiento cae notablemente (F1 de tono del 47,8 %), lo que el autor documenta explicitamente como limitacion. El proyecto incluye modelos comparativos frente a una version anterior y evaluacion sobre el corpus OMPAL de aprendices franceses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer de audio) con cabeza CTC |
| Parametros totales | 315.722.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (framing de 20 ms por token, ventana maxima no documentada) |
| Tipos de cuantizacion | 4 bits para MatMul (ONNX), pesos completos en safetensors |
| Idiomas soportados | zh (mandarin) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch/transformers), ONNX (`model_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `TencentGameMate/chinese-wav2vec2-large`, un checkpoint preentrenado por Tencent sobre WenetSpeech, y se afina con un objetivo CTC para predecir secuencias de iniciales y finales de pinyin con tono a partir de audio. La salida se genera a una tasa aproximada de un token por cada 20 ms de audio, y el vocabulario (almacenado en `vocab.json`) contiene iniciales como `zh` y finales con tono como `ang1`, con los tonos 1 a 5 (5 = neutro). Se recomienda una entrada de 16 kHz mono, normalizada a media cero y varianza unitaria, con 0,2 s de silencio a ambos lados.

El entrenamiento utilizó THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33), bajo licencia Apache-2.0, sumando alrededor de 300 horas. Las etiquetas proceden del pinyin anotado en los corpus con los tonos tal como se pronuncian, aplicando sandhi tonico con pypinyin. El codigo de entrenamiento esta en `tools/zh-train/` del repositorio Kowairo. No se documenta el uso de RLHF, DPO ni tecnicas como decodificacion especulativa.

## Capacidades

- Reconocimiento fonetico de mandarin: iniciales y finales de pinyin con tono, como tokens CTC.
- Deteccion de errores de pronunciacion: identifica si una inicial, final o tono se ha pronunciado mal frente a una transcripcion esperada.
- Salida a nivel de fonema con marcas de tiempo implicitas (20 ms por token), util para señalar la region exacta del error.
- Aplicacion de sandhi tonico en la salida, reflejando el tono realmente hablado.
- Ejecucion en navegador y en servidor mediante onnxruntime y onnxruntime-web con el modelo cuantizado a 4 bits.
- Ajuste fino adicional con transformers usando los pesos safetensors completos.
- No incorpora generacion de texto libre, razonamiento, tool calling, agentes ni vision; es un modelo especializado de ASR fonetico.

## Casos de uso

- Entrenador de pronunciacion para estudiantes de chino: el modelo compara la secuencia de iniciales, finales y tonos reconocida con la transcripcion esperada y devuelve al alumno que sonido o tono corregir, aprovechando la granularidad de 20 ms para localizar el fallo.
- Evaluacion en navegador: al distribuirse como `model_q4.onnx`, puede ejecutarse en cliente con onnxruntime-web sin enviar audio a un servidor, lo que facilita aplicaciones de practica con privacidad y coste cercanos a cero.
- Deteccion de tonos en habla nativa: con un 97,4 % de tonos reconocidos y un 2,1 % de nativos marcados por error en FLEURS dev, sirve para tareas de etiquetado tonal de corpus o verificacion automatica de lecturas.
- Analisis de corpus L2 en investigacion: el pipeline de calibracion documentado (`tools/phoneme-calibrate-zh.py`) permite medir F1 de tonos, consonantes y vocales frente a juicios humanos y estudiar la evolucion de aprendices.
- Anotacion asistida de materiales didacticos: generacion de transcripciones pinyin con tono real para audios de clase, usando el modelo como primera pasada y revision humana.
- Control de calidad en grabaciones de voz: detectar segmentos con iniciales o finales por debajo del umbral de confianza (1,5 % en nativos en FLEURS) para descartar tomas defectuosas.
- Aplicaciones de lectura guiada: comparar la lectura de un texto con la referencia y señalar el tono o la final incorrecta en tiempo real, siempre con la cautela de no usarlo como unico juez en habla de aprendices.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`) sobre FLEURS mandarin, no usado en entrenamiento. Los umbrales se ajustaron en una mitad de cada split y se midieron en la otra.

| Medida | dev este modelo | dev modelo anterior | test este modelo | test modelo anterior |
|---|---|---|---|---|
| Tono reconocido en habla nativa | 97,4 % | 85,8 % | 96,6 % | 85,3 % |
| Nativos marcados como error | 2,1 % | 10,2 % | 2,6 % | 10,0 % |
| Tono incorrecto detectado (tono objetivo permutado) | 98,8 % | 91,4 % | 98,4 % | 90,7 % |
| Iniciales y finales nativas bajo umbral | 1,5 % | 4,2 % | 1,5 % | 3,7 % |

Evaluacion sobre habla de aprendices (OMPAL, 46 hablantes franceses, 1749 enunciados; el veredicto "incorrecto" se compara contra la mayoria de tres evaluadores humanos):

| Sonido | F1 este modelo | F1 modelo anterior | Falsas alarmas este modelo | Falsas alarmas anterior | Errores detectados este modelo | Errores detectados anterior |
|---|---|---|---|---|---|---|
| Tono | 47,8 % | 45,3 % | 11,1 % | 18,6 % | 55 % | 65 % |
| Consonante | 29,9 % | 26,4 % | 5,0 % | 6,9 % | 62 % | 68 % |
| Vocal | 25,1 % | 19,0 % | 5,1 % | 7,9 % | 55 % | 56 % |

El autor advierte que los intervalos de confianza al 95 % de los F1 se solapan, por lo que la mejora en F1 debe considerarse pequeña, y que un evaluador humano individual frente a los otros dos alcanza un F1 de tono del 55,6 % con un 4,4 % de falsas alarmas.

## Requisitos de hardware

- VRAM estimada: los pesos completos suman 315,7 M de parametros; en safetensors FP32 ocupan aproximadamente 1,2 GB de disco y una cantidad similar en GPU para inferencia por lotes pequeños; el repositorio completo ocupa 1,5 GB.
- El archivo `model_q4.onnx` con pesos MatMul de 4 bits reduce la huella de forma sustancial y esta pensado para ejecucion en CPU y en navegador con onnxruntime-web.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente para los pesos completos; para lotes grandes o entrenamiento adicional conviene una RTX 4090, A100 o H100, aunque no hay datos publicados de throughput.
- Cabe sin problema en GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y en CPU con el modelo ONNX cuantizado.
- Opciones de despliegue: transformers con `Wav2Vec2ForCTC` y `Wav2Vec2Processor`; onnxruntime en Python; onnxruntime-web en aplicaciones de navegador; tambien puede servirse con TGI o vLLM si se requiere, aunque el modelo no esta optimizado ni documentado para esos servidores.
- Latencia y throughput estimados: no disponible. El repositorio no publica mediciones de velocidad; el modelo procesa marcos de 20 ms, pero no se documenta el factor de tiempo real.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables de deteccion de errores de pronunciacion en mandarin en la informacion disponible. La unica comparacion documentada es con la version anterior del propio modelo, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Rendimiento en FLEURS dev (tono reconocido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kowairo zh phoneme (este modelo) | 315,7 M | no disponible | 97,4 % | Apache-2.0 | Hugging Face, ONNX 4 bits |
| Modelo anterior de Kowairo | no disponible | no disponible | 85,8 % | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluacion en aprendices limitada: el unico corpus L2 medido es OMPAL con hablantes franceses; el autor advierte que aprendices de otros idiomas maternos pueden comportarse de forma distinta.
- No usar como unico juez: el F1 de tono en aprendices (47,8 %) esta por debajo del acuerdo de un evaluador humano contra los otros dos (55,6 %), y los intervalos de confianza del F1 se solapan con el modelo anterior.
- Mejor deteccion de falsos positivos que de errores: el modelo reduce las falsas alarmas respecto a la version anterior pero captura menos errores (55 % de tonos detectados frente al 65 % anterior).
- Sesgo de dominio: el entrenamiento usa THCHS-30 y AISHELL, habla leida de nativos; no hay evaluacion sobre habla espontanea, ruido de fondo ni acentos regionales.
- Licencia del modelo base: los pesos liberados por Tencent llevan MIT, pero el preentrenamiento se hizo sobre WenetSpeech, cuyos terminos, segun el autor, parecen restringir el uso a fines no comerciales; conviene revisar esa cadena de licencias antes de un uso comercial.
- Riesgo de alucinacion en sentido de ASR: en audio con ruido o silencio, la salida CTC puede producir secuencias de pinyin o tonos con baja confianza; el pipeline de referencia contempla umbrales de confianza, pero no se documentan conductas en audio fuera de dominio.
- Entrada restringida a 16 kHz mono con normalizacion y 0,2 s de silencio de padding; audio con otras condiciones puede degradar el reconocimiento.
- Protocolo de evaluacion: los resultados de benchmarks estan marcados como no verificados por un tercero (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangldw/kowairo-zh-phoneme
- Modelo base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-large
- Repositorio Kowairo: https://github.com/thangldw/kowairo
- Corpus OMPAL: https://github.com/phantomhsieh/OMPAL-corpus
- AISHELL-1 (OpenSLR 33): https://www.openslr.org/33/
- AISHELL-3 (OpenSLR 93): https://www.openslr.org/93/
- THCHS-30 (OpenSLR 18): https://www.openslr.org/18/
- FLEURS: https://huggingface.co/datasets/google/fleurs
