# nfa04/texteller-onnx-8bit

## Resumen

TexTeller 3.0 en formato ONNX de 8 bits es una conversion del modelo original de OleehyO y colaboradores, publicada por el usuario nfa04. El modelo resuelve una tarea muy concreta: leer una imagen de una formula matematica, impresa o manuscrita, y transcribirla a LaTeX. Se compone de dos redes ONNX separadas, un encoder visual de 88 MB y un decoder de texto de 229 MB con cache de claves y valores, que en conjunto ocupan 317 MB frente a los 1,25 GB de los pesos originales en float32.

La relevancia de esta version esta en el despliegue: al reducir el peso a 8 bits y empaquetarlo en ONNX, el modelo cabe en dispositivos con recursos limitados, como una tablet o una aplicacion Flutter mediante el plugin `flutter_onnxruntime`. No se ha reentrenado ni ajustado nada; el autor documenta explicitamente que la conversion consiste solo en cuantizacion dinamica de pesos con onnxruntime (`QuantType.QInt8`) y en la fusion de los dos grafos del decoder (con y sin cache) para compartir pesos.

La arquitectura subyacente es un modelo imagen-a-texto de tipo encoder-decoder transformer, con un vocabulario de 15.000 tokens y una entrada de imagen de 448 x 448 pixeles en escala de grises. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (vision encoder + text decoder con cache KV) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decoder autoregresivo con cache de claves y valores) |
| Tipos de cuantizacion | 8 bits, cuantizacion dinamica de pesos con onnxruntime (`QuantType.QInt8`) |
| Idiomas soportados | no disponible (la salida es LaTeX, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` de 88 MB, `decoder.onnx` de 229 MB) |

## Arquitectura y entrenamiento

El modelo es una conversion directa de TexTeller 3.0. El encoder procesa una imagen en escala de grises redimensionada para que el lado mayor mida 448 px, manteniendo proporciones, normalizada con media 0,9545467 y desviacion 0,15394445, y colocada en la esquina superior izquierda de un lienzo cuadrado de 448 x 448 con ceros en el resto. El decoder genera LaTeX token a token, con token de inicio 0, token de fin 2 y un vocabulario de 15.000 entradas tomado del `tokenizer.json` del repositorio original.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en el empaquetado. Los dos grafos del decoder original (el de primer paso sin cache y el de pasos posteriores con cache) se cuantizaron por separado y se fusionaron en un unico grafo que comparte pesos, evitando que el cuantizador de onnxruntime dejara las ramas `If` del decoder fusionado original sin cuantizar, lo que habria mantenido el archivo en 909 MB. No hubo reentrenamiento ni ajuste fino. La primera pasada del decoder se ejecuta con `use_cache_branch = false` y tensores de pasado a cero; las siguientes con `true`, un token y las claves y valores del paso anterior. Las 24 claves y valores de atencion a la imagen se calculan en el primer paso y se reutilizan; las 24 de los tokens van creciendo.

## Capacidades

- Reconocimiento optico de formulas matematicas impresas y manuscritas.
- Transcripcion a LaTeX, siempre delimitada entre `\[` y `\]` (hay que eliminar los delimitadores).
- Entrada de imagen en escala de grises a 448 x 448 px con relleno de ceros.
- Inferencia autoregresiva con cache de claves y valores para acelerar la generacion.
- Ejecucion en CPU mediante onnxruntime, sin necesidad de GPU.
- Integracion en aplicaciones Flutter a traves del plugin `flutter_onnxruntime`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de imagen a texto.
- No dispone de modo de pensamiento ni de etiquetas think.
- No procesa audio ni lenguaje natural como salida.

## Casos de uso

- Digitalizacion de apuntes manuscritos de matematicas: el modelo convierte fotos de formulas escritas a mano en LaTeX editable, con una tasa de coincidencia exacta del 74,1 % sobre 1.500 imagenes de MathWriting y del 80,8 % en etiquetas simples.
- Edicion de documentos cientificos: a partir de capturas de formulas impresas en PDF o papers se obtiene el codigo LaTeX para insertarlo en el manuscrito, evitando la transcripcion manual.
- Aplicaciones moviles y de tablet: al ocupar 317 MB y ejecutarse en CPU con onnxruntime, cabe en dispositivos con recursos limitados; el autor reporta 0,56 s de mediana por formula en cuatro hilos dentro de una app Flutter.
- Herramientas de accesibilidad para estudiantes: conversion de formulas escritas a mano en material digital compatible con lectores de pantalla y editores LaTeX.
- Correccion automatica de ejercicios: integracion en un pipeline que recibe la foto de la respuesta del alumno, extrae el LaTeX y lo compara con la solucion esperada.
- Digitalizacion masiva de archivos: procesamiento por lotes de imagenes de formulas en servidores sin GPU, con un coste de 0,6 s por formula en cuatro hilos de CPU de escritorio.
- Asistentes de toma de notas en clase: captura de formulas de la pizarra o del cuaderno y generacion de un borrador LaTeX para revisar despues.

## Benchmarks y rendimiento

Resultados medidos sobre las imagenes de test de MathWriting (manuscrito a partir de trazos de boligrafo dibujados como se describe). "Exacto" significa coincidencia total tras ignorar espaciado, llaves alrededor de caracteres sueltos, `\left`/`\right` y variantes equivalentes.

| Conjunto | Exacto | A 2 caracteres | Tasa de error de caracteres |
|---|---|---|---|
| 1.500 imagenes, estos archivos de 8 bits | 74,1 % | 84,7 % | 0,070 |
| Las 785 con etiquetas simples | 80,8 % | 93,9 % | 0,041 |
| Primeras 300 imagenes, originales float32 | 76,7 % | 85,3 % | 0,071 |
| Las mismas 300, estos archivos de 8 bits | 72,3 % | 84,0 % | 0,078 |

La cuantizacion a 8 bits cuesta aproximadamente 4 puntos de coincidencia exacta. El grosor del trazo influye mas: sobre 100 imagenes del conjunto de validacion leidas con la version PyTorch, un trazo del 2 % de la altura de una letra obtuvo un 76 % de aciertos exactos, uno del 10 % obtuvo un 39 % y uno del 16 % obtuvo un 25 %. El autor recomienda trazos de aproximadamente 1 px de ancho a 448 px.

Rendimiento de inferencia: unos 1,35 s por formula en un hilo de CPU de escritorio y 0,6 s en cuatro hilos con onnxruntime; 0,56 s de mediana por formula en cuatro hilos dentro de una app Flutter, una vez abiertas las sesiones.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; la inferencia se ejecuta en CPU con onnxruntime.
- GPU recomendadas: no disponibles; no se documenta ejecucion en GPU.
- Cabe en GPU de consumo: no se han publicado mediciones; el modelo completo ocupa 317 MB en disco, por lo que el requisito de memoria es reducido.
- Despliegue: onnxruntime (requiere `optimum==2.1.0` y `optimum-onnx==0.1.0` instalados con `--no-deps`), plugin `flutter_onnxruntime` para aplicaciones Flutter.
- Latencia: 1,35 s por formula en un hilo de CPU, 0,6 s en cuatro hilos; 0,56 s de mediana en Flutter con cuatro hilos.
- Throughput: no disponible.
- No se ha medido en telefono ni en tablet, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nfa04/texteller-onnx-8bit | no disponible | no disponible | ONNX 8 bits (317 MB) | Apache 2.0 | Conversion cuantizada de TexTeller 3.0; inferencia en CPU |
| OleehyO/TexTeller (3.0) | no disponible | no disponible | float32 (1,25 GB) | Apache 2.0 | Modelo original; misma tarea, mayor peso y precision ligeramente superior (76,7 % exacto frente a 72,3 % en la muestra de 300) |
| Otros modelos de OCR de formulas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 8 bits reduce la precision: unos 4 puntos de coincidencia exacta en la muestra comparada.
- El grosor del trazo afecta mucho al reconocimiento de manuscrito; trazos gruesos degradan gravemente el resultado (25 % exacto con trazo del 16 % de la altura de una letra).
- El modelo base TexTeller 3.0 incluye, segun su propio README, los conjuntos de test de los benchmarks de manuscrito que utilizo, sin especificar cuales; una comprobacion encontro un 3,8 % de solapamiento con las etiquetas de test de MathWriting, aunque el modelo no rindio mejor en esas muestras, por lo que no hay indicios de memorizacion, pero no puede descartarse.
- MathWriting contiene matematicas de nivel investigador, no deberes escolares; el rendimiento en formulas escolares no esta medido.
- La salida siempre viene envuelta entre `\[` y `\]`; hay que eliminarlos antes de usar el LaTeX.
- No se ha medido el rendimiento en telefono ni en tablet.
- Los datos de entrenamiento de TexTeller provienen de varias fuentes cuyos terminos no se reproducen; si se distribuyen estos archivos de forma amplia o comercial, deben revisarse por separado.
- Riesgo de alucinacion: no documentado de forma especifica, pero al ser un modelo generativo de LaTeX puede producir formulas sintacticamente validas pero incorrectas.
- Sesgos conocidos: no disponibles.
- Esta conversion no esta hecha ni respaldada por los autores originales de TexTeller.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nfa04/texteller-onnx-8bit
- Modelo base en Hugging Face: https://huggingface.co/OleehyO/TexTeller
- Repositorio original de TexTeller: https://github.com/OleehyO/TexTeller
- Conjunto de datos MathWriting: https://github.com/google-research/google-research/tree/master/mathwriting
