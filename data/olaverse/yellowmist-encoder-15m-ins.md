# olaverse/YellowMIST-Encoder-15M-INS

## Resumen

YellowMIST-Encoder-15M-INS es un encoder de caracteres de 15 millones de parametros desarrollado por Olaverse, disenado como modelo base para ajuste fino en tareas de procesamiento de texto a nivel de caracter, orientado a ejecucion en dispositivo (on-device). Cubre seis lenguas del sur de la India escritas en alfabetos indicos: tamil, malabar (malayalam), telugu, kannada, cingales y tulu (tcy). El modelo no genera texto: etiqueta y corrige, al estilo de BERT, con lectura bidireccional.

La relevancia de este modelo reside en su enfoque character-level: opera directamente sobre puntos de codigo Unicode NFC, sin tokenizador, lo que le permite manejar cualquier ortografia o marca diacritica de su script sin depender de un vocabulario subword predefinido. Con 15,0 M de parametros y 60 MB en fp32 (unos 15 MB en int8), esta pensado para tareas de deteccion de cambio de codigo, segmentacion de palabras, autocorreccion, restauracion de marcas, puntuacion y mayusculas, y NER ligero.

La arquitectura es un hibrido "Dew" que combina capas de Gated DeltaNet bidireccional con capas de atencion, una eleccion poco habitual en encoders de este tamano que, segun el autor, supera a un transformer encoder de igual tamano en pruebas piloto. El modelo se distribuye bajo licencia Apache-2.0 y esta disponible en Hugging Face con soporte para la libreria transformers mediante el paquete `dew-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder (Gated DeltaNet bidireccional + atencion, FFN SwiGLU densa) |
| Parametros totales | 15.005.648 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 caracteres en entrenamiento (funciona con textos mas largos) |
| Tipos de cuantizacion | int8 (aproximadamente 15 MB, archivo aun no exportado); fp32 disponible |
| Idiomas soportados | kan (kannada), mal (malayalam), sin (cingales), tam (tamil), tcy (tulu), tel (telugu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; exportacion a ONNX prevista via libreria yellowmist |

## Arquitectura y entrenamiento

El modelo emplea un encoder hibrido denominado "Dew" con 6 capas en patron `GGAGGA`: cuatro capas de Gated DeltaNet bidireccional (memoria de tamano fijo leida en ambas direcciones) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. El tamano oculto es 320. El primer token de cada texto es una etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`, lo que permite al modelo condicionar el procesamiento segun la lengua de entrada. La lectura es bidireccional, como en BERT, y produce un vector por caracter.

El entrenamiento usa un objetivo de caracteres enmascarados: se ocultan spans de 3 caracteres en el 15% de las posiciones y el modelo los rellena. Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencias), con 1.560 millones de caracteres unicos en este grupo linguistico. Se entrenaron 8.000 millones de caracteres en 122.070 pasos de 128 × 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles se limita a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre datos de Africa Occidental, la arquitectura Dew supero a un transformer encoder del mismo tamano en todas las pruebas, con margenes superiores a la variabilidad entre semillas.

## Capacidades

- Relleno de caracteres enmascarados (fill-mask) a nivel de caracter.
- Deteccion de cambio de codigo (code-switching) entre lenguas del grupo indico y latin.
- Segmentacion de palabras y limites de palabra.
- Autocorreccion y normalizacion ortografica.
- Restauracion de marcas diacriticas y de tono (solo en lenguas que las usan).
- Prediccion de puntuacion y mayusculas (F1 de 69,5 en sonda de ajuste fino).
- NER ligero a nivel de caracter o palabra tras ajuste fino.
- Procesamiento de texto en ambas direcciones (bidireccional).
- Soporte de etiqueta de idioma explicita por texto.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.

## Casos de uso

- Deteccion de cambio de codigo en chat multilingue: el modelo etiqueta cada caracter o palabra con su lengua de origen, util para enrutar mensajes en aplicaciones de mensajeria que mezclan tamil e ingles.
- Segmentacion de palabras en tamil y malayalam: al no tener tokenizador, se ajusta una cabeza sobre las representaciones por caracter para delimitar palabras en textos sin espacios consistentes.
- Restauracion de marcas diacriticas en malayalam y cingales: se ajusta el modelo para reponer marcas omitidas en texto informal de redes sociales.
- Puntuacion y mayusculas automaticas en telugu y kannada: se usa como paso de postprocesado en pipelines de transcripcion de voz a texto para estos idiomas.
- Autocorreccion ortografica en dispositivo: con 15 MB en int8, cabe en moviles y se integra en teclados o apps de edicion de texto para tamil y telugu sin conexion.
- NER ligero para extraccion de entidades en documentos administrativos en cingales y kannada, con un modelo de 15 M que se ejecuta en CPU.
- Normalizacion de texto para pipelines de TTS o ASR en lenguas indicas del sur, donde la consistencia de marcas y puntuacion afecta a la calidad de sintesis.

## Benchmarks y rendimiento

Resultados en documentos reservados (no vistos en entrenamiento), segun la model card:

| Idioma | Caracteres enmascarados (%) | Restauracion de marcas (%) | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| tam_Taml | 82,5 | – | 73,3 | 85,5 | 326 M |
| mal_Mlym | 84,4 | – | 57,2 | 92,3 | 301 M |
| tel_Telu | 81,9 | – | 73,4 | 91,2 | 291 M |
| kan_Knda | 75,4 | – | 70,9 | 68,0 | 303 M |
| sin_Sinh | 78,2 | – | 72,9 | 64,3 | 332 M |
| tcy_Knda | – | – | – | – | 3 M |

Media global de caracteres enmascarados correctos: 80,5%. F1 de puntuacion en sonda corta: 69,5. Un guion indica ausencia de sonda o menos de 1 M de caracteres, con test demasiado pequeno para una puntuacion estable. La columna de mayusculas solo refleja palabras latinas mezcladas, ya que el script indico no distingue mayusculas y minusculas. No se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 60 MB en fp32 y unos 15 MB en int8 (cuantizacion aun no exportada).
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o integradas; tambien se ejecuta en CPU sin problema.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se puede usar cualquier GPU moderna (RTX 3060 o superior) sin limitaciones.
- Despliegue: transformers con el paquete `dew-lm[hf]`, libreria `yellowmist`, exportacion a ONNX para inferencia en dispositivo; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-INS | 15,0 M | 512 caracteres | Encoder hibrido character-level, 6 lenguas indicas | Apache-2.0 | Hugging Face |
| Transformer encoder 15M (referencia del piloto) | 15 M | no disponible | Encoder transformer clasico | no disponible | no disponible |
| Modelos BERT multilingues (p. ej. mBERT) | 178 M | 512 tokens subword | Encoder subword multilingue | Apache-2.0 | Hugging Face |

La comparacion directa con mBERT no esta respaldada por datos publicados en la informacion disponible; se incluye solo como referencia de categoria por tamano y tarea. El piloto interno del autor compara Dew hybrid con un transformer encoder de igual tamano, con ventaja para Dew en caracteres enmascarados (65,89 frente a 64,43), restauracion de marcas (82,89 frente a 82,44), F1 de puntuacion (36,67 frente a 34,33) y F1 de mayusculas (59,07 frente a 57,07) sobre datos de Africa Occidental.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta final: requiere ajuste fino para cualquier tarea concreta.
- La precision de caracteres enmascarados mide el conocimiento de las lenguas, no el rendimiento en una tarea; debe compararse dentro del mismo grupo linguistico, no entre scripts.
- El tulu (tcy) tiene solo 3 M de caracteres unicos y no cuenta con sondas estables; su rendimiento es incierto.
- No genera texto ni soporta tool calling, agentes ni razonamiento multi-paso.
- La ventana de 512 caracteres en entrenamiento limita el rendimiento en documentos largos, aunque el modelo acepta entradas mas largas.
- La restauracion de marcas solo aplica a lenguas con diacriticos o marcas de tono; en las demas no se evalua.
- Riesgo de sesgo por la composicion del corpus (texto web y de chat), con posible sobrerrepresentacion de registros informales.
- Riesgo de alucinacion en el relleno de caracteres enmascarados, especialmente en contextos ambiguos o lenguas de bajos recursos.
- La cuantizacion int8 esta anunciada pero el archivo no se ha exportado todavia.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-INS
- Documentacion de yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
