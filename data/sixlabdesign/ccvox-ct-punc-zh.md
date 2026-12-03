# SIXlabdesign/ccvox-ct-punc-zh

## Resumen

ccvox-ct-punc-zh es una conversion a Core ML del modelo de puntuacion CT-Transformer de FunASR, desarrollado originalmente por Tongyi Lab (Alibaba). Su funcion es anadir signos de puntuacion (coma, punto, interrogacion y enumeracion) a texto chino que carece de ellos, permitiendo tambien palabras en ingles intercaladas. El modelo base es `iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch`, distribuido a traves de ModelScope.

La relevancia de esta ficha radica en que no se trata de un modelo generativo, sino de un clasificador de tokens (token-classification) especializado en la tarea de restauracion de puntuacion, empaquetado en formato Core ML para ejecucion nativa en macOS. Forma parte del ecosistema de la aplicacion de dictado ccVox, donde actua como complemento del reconocedor de voz `ccvox-seaco-paraformer-zh`.

El repositorio ofrece dos variantes de pesos: FP32 (unos 280 MB) y 8 bits con cuantizacion lineal simetrica (unos 71 MB), ambas con computo en FP32 y verificadas contra la salida oficial de FunASR con resultados identicos en los textos de referencia. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CT-Transformer (transformer para clasificacion de tokens) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (L ≤ 512) |
| Tipos de cuantizacion | FP32 y 8 bits (cuantizacion lineal simetrica de pesos, computo FP32) |
| Idiomas soportados | chino (zh) e ingles (en, palabras intercaladas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`Punctuator.mlpackage`) |

## Arquitectura y entrenamiento

El modelo es un CT-Transformer, una arquitectura transformer disenada especificamente para la tarea de clasificacion de tokens orientada a la restauracion de puntuacion. Recibe una secuencia de identificadores de token de forma `[1, L]` con L ≤ 512 y devuelve una clase por token de la misma forma `[1, L]`. Las clases posibles son seis: 0 para `<unk>`, 1 para ausencia de puntuacion, 2 para coma china (，), 3 para punto (。), 4 para interrogacion (？) y 5 para enumeracion (、).

El vocabulario (`tokens.json`) es identico al de FunASR e incluye palabras en ingles en minusculas y caracteres chinos. La tokenizacion sigue el esquema de FunASR sin jieba: las secuencias contiguas de caracteres ASCII se tratan como una palabra y cada caracter restante como una palabra independiente. La inferencia se realiza clasificando 20 palabras por ventana y arrastrando la frase incompleta a la ventana siguiente, tal como implementa `CTTransformer.inference` de FunASR o la clase Swift `Punctuator` de `ccVoxCore`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El modelo base fue entrenado por Tongyi Lab; este repositorio unicamente realiza la conversion de formato a Core ML.

## Capacidades

- Restauracion de puntuacion en texto chino sin puntuar, insertando comas, puntos, interrogaciones y enumeraciones.
- Procesamiento de texto con palabras en ingles intercaladas entre caracteres chinos.
- Clasificacion de tokens a nivel de palabra con seis clases de salida.
- Ejecucion nativa en macOS mediante Core ML, con variante de 8 bits para reducir huella de memoria.
- Integracion como componente de un pipeline de reconocimiento de voz (companero de `ccvox-seaco-paraformer-zh`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un clasificador especializado de una unica tarea.

## Casos de uso

- Puntuacion de transcripciones de dictado en macOS: integrado en la aplicacion ccVox, recibe la salida del reconocedor Paraformer y anade puntuacion a la transcripcion en tiempo real, aprovechando la ejecucion nativa Core ML y la variante de 8 bits para minimizar el consumo de memoria.
- Post-procesado de subtitulos automaticos: los sistemas de ASR suelen producir texto sin puntuar; este modelo restaura comas y puntos para mejorar la legibilidad de subtitulos en chino antes de su publicacion.
- Preparacion de corpus para NLP: texto extraido de transcripciones o fuentes sin puntuacion puede normalizarse antes de alimentar modelos de traduccion, resumen o analisis sintactico.
- Limpieza de datos en pipelines de datos: insercion de puntuacion en grandes volumenes de texto chino sin estructura para mejorar la calidad de datasets de entrenamiento.
- Transcripcion de reuniones y notas de voz: conversion de audio transcrito a texto legible con puntuacion para actas o documentacion interna en entornos macOS.
- Accesibilidad: generacion de texto puntuado para lectores de pantalla o sistemas de sintesis de voz que requieren pausas naturales marcadas por signos de puntuacion.
- Procesamiento local sin conexion: al ser un modelo Core ML de 71 MB en 8 bits, puede desplegarse en aplicaciones de escritorio que requieren privacidad y funcionamiento offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que ambas variantes (FP32 y 8 bits) fueron verificadas contra la puntuacion oficial de FunASR, con salida identica en los textos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 0,4 GB y la variante de 8 bits ocupa unos 71 MB en disco.
- Al ser un modelo Core ML, esta orientado a ejecucion en Apple Silicon (CPU, GPU o Neural Engine) mediante el framework Core ML de macOS.
- No se especifican GPU CUDA recomendadas; el formato `.mlpackage` no es directamente compatible con A100, H100 o RTX 4090 sin conversion adicional.
- Cabe en cualquier Mac moderno con Apple Silicon dada la reducida huella de la variante de 8 bits.
- Opciones de despliegue: Core ML en macOS (integracion nativa); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ccvox-ct-punc-zh | CT-Transformer (Core ML) | 512 tokens | zh, en | Apache 2.0 | Core ML |
| iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch (modelo base) | CT-Transformer (PyTorch) | no disponible | zh, en | Apache 2.0 | PyTorch |
| Modelos de puntuacion de FunASR (otras variantes) | CT-Transformer | no disponible | zh | Apache 2.0 | PyTorch |

La comparativa se limita al modelo base y a otras variantes de FunASR, ya que no se dispone de informacion sobre alternativas equivalentes en formato Core ML en la documentacion proporcionada. La diferencia principal frente al modelo base es el formato de despliegue (Core ML frente a PyTorch) y la disponibilidad de una variante cuantizada a 8 bits.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en puntuacion; no genera texto ni realiza otras tareas de NLP.
- Solo soporta chino e ingles intercalado; no esta disenado para otros idiomas.
- La ventana de entrada esta limitada a 512 tokens y la inferencia procesa 20 palabras por vez, lo que requiere gestion de solapamiento entre ventanas.
- Riesgo de errores en la puntuacion de textos con estructuras gramaticales atipicas o vocabulario fuera del dominio de entrenamiento.
- La tokenizacion debe replicarse exactamente como en FunASR (sin jieba) para obtener resultados correctos; desviaciones pueden degradar la calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo original es obra de Tongyi Lab / FunASR y este repositorio solo realiza la conversion; conviene conservar la atribucion.
- El formato Core ML limita su uso a plataformas Apple; para otros entornos seria necesario recurrir al modelo base en PyTorch.
- No se dispone de informacion sobre sesgos especificos del modelo en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-ct-punc-zh
- Modelo base en ModelScope: https://modelscope.cn/models/iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch
- Reconocedor complementario: https://huggingface.co/SIXlabdesign/ccvox-seaco-paraformer-zh
- Repositorio ccVox (scripts de conversion en `Tools/punctuation`): no disponible como URL directa en la informacion proporcionada
