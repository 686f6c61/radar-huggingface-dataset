# zhagaramlabs/maatru-v1

## Resumen

Maatru v1 (மாற்று) es un modelo secuencia-a-secuencia de 300 millones de parámetros desarrollado por Zhagaram Labs, un laboratorio sin ánimo de lucro centrado en tecnologías del lenguaje para el tamil. Se construye sobre `google/byt5-small` y resuelve tres tareas de conversión de texto tamil en un único modelo: transliteración de tanglish (tamil romanizado) a escritura tamil, conversión inversa de escritura tamil a tanglish legible, y normalización de texto escrito con cifras, importes en rupias, fechas, horas, ordinales y unidades hacia palabras en tamil hablado.

La elección de ByT5 como base es determinante: al operar directamente sobre bytes UTF-8, el modelo no tiene tokens `<unk>` y tolera variantes ortográficas arbitrarias del tanglish (`vanakam`, `vannakkam`, `vanakkam`) sin corromper las letras tamil. Esto lo hace especialmente adecuado para entradas ruidosas generadas por usuarios reales, donde los tokenizadores basados en subpalabras suelen fallar.

El modelo es relevante porque cubre una laguna poco atendida en el ecosistema de modelos abiertos: el preprocesado y la normalización de texto tamil para pipelines de voz (TTS, ASR) y para sistemas de atención al cliente en entornos donde el tanglish es la forma habitual de escritura digital. Se distribuye con licencia Apache 2.0, con un dataset asociado bajo CC BY 4.0 y un coste de entrenamiento muy bajo (unos 15 minutos en una H100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | Tamil (ta), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Maatru v1 es un fine-tuning de `google/byt5-small`, un transformer encoder-decoder que procesa texto como secuencias de bytes UTF-8 en lugar de tokens subpalabra. Esta decision elimina el vocabulario fijo y el problema de los tokens desconocidos, lo que resulta critico en tanglish, donde la misma palabra puede aparecer con multiples grafias. El modelo se controla mediante prefijos de tarea en el prompt: `rom2ta:` para tanglish a tamil, `ta2rom:` para tamil a tanglish y `norm:` para normalizacion de texto escrito a tamil hablado.

El entrenamiento se realizo sobre el dataset `zhagaramlabs/maatru-tanglish-pairs`, con 58.000 pares de entrenamiento, 1.000 de validacion y 1.500 de test, compuesto a partir de Sangraha, Project Madurai, IndicTTS, Thirukkural y pares de normalizacion oral de `uraikal.tn`. Se aplico un filtro de fidelidad fonetica minima de 0,80 mediante `uraikal.phonetic` (media 0,954). La receta fue de 3 epocas con tamano de lote efectivo 64 (32 x 2), tasa de aprendizaje 3e-4 y `bf16` sobre una unica NVIDIA H100, con un tiempo aproximado de 15 minutos. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transliteracion tanglish a escritura tamil a nivel de frase, con tolerancia a variantes ortograficas informales.
- Transliteracion inversa de escritura tamil a tanglish legible.
- Normalizacion de texto escrito a tamil hablado: expansion de cifras, importes en rupias, fechas, horas, ordinales y unidades a palabras.
- Generacion de salida libre de digitos en la tarea de normalizacion (100,0 % de salida sin cifras en el conjunto de evaluacion).
- Procesamiento byte-level sin tokens desconocidos, robusto ante entradas con ruido ortografico.
- Soporte bilingue tamil-ingles en el sentido de que maneja texto romanizado de base inglesa mezclado con tamil.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Preprocesado para sintesis de voz en tamil: el modelo convierte texto escrito con cifras, fechas e importes en la forma hablada correcta antes de pasarlo a un motor TTS, evitando lecturas erroneas de numeros y simbolos monetarios.
- Normalizacion de entradas en asistentes conversacionales: los usuarios escriben en tanglish con grafias inconsistentes; el modelo las convierte a escritura tamil canonica para su procesamiento posterior en un pipeline de NLU.
- Generacion de subtitulos y transcripciones: a partir de audio transcrito en tanglish por un ASR, el modelo produce la version en escritura tamil para publicacion o archivo.
- Localizacion de contenido digital: conversion de mensajes, publicaciones y comentarios en tanglish a tamil formal para su indexacion, busqueda o moderacion.
- Accesibilidad y lectura asistida: conversion de texto tamil con abundantes cifras y abreviaturas a una forma oral comprensible para lectores de pantalla o sistemas de voz.
- Construccion de corpus paralelos: generacion de pares tanglish-tamil a partir de texto existente para entrenar otros modelos o para anotacion linguistica.
- Digitalizacion de documentacion administrativa: normalizacion de facturas, recibos y avisos con importes y fechas a texto hablado para sistemas de atencion telefonica automatizada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.500 frases de test estrictamente no vistas (0 % de solapamiento con el entrenamiento y conjunto D4 excluido):

| Tarea | Prefijo | Frases | CER | Coincidencia exacta de frase completa | Notas |
|---|---|---:|---:|---:|---|
| Tanglish a tamil | `rom2ta:` | 600 | 3,10 % | 29,5 % | ~96,9 % de precision a nivel de caracter |
| Tamil a tanglish | `ta2rom:` | 600 | 0,008 % | 99,33 % | Practicamente exacto |
| Escrito a hablado (TN) | `norm:` | 300 | 1,95 % | 87,33 % | 100,0 % de salida sin digitos |
| Conjunto completo | todos | 1.500 | 1,58 % | 69,0 % | 11,3 frases/segundo en H100 bf16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un modelo especializado en transliteracion y normalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en `bf16` los 300 M de parametros ocupan aproximadamente 0,6 GB; con overhead de activaciones y tokenizador, el consumo realista se situa en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. En entornos de servidor, A100 o H100 permiten procesar lotes grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`, `text-generation-inference` (el modelo esta marcado como compatible con endpoints), y exportacion a ONNX para inferencia optimizada. No se documenta soporte nativo en llama.cpp u Ollama.
- Latencia y throughput: el autor reporta 11,3 frases por segundo en una H100 con `bf16` procesando el conjunto de evaluacion; en GPU consumer el rendimiento sera inferior pero suficiente para la mayoria de aplicaciones interactivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maatru v1 | 300 M | No disponible | ByT5 byte-level, 3 tareas tamil | Apache 2.0 | Hugging Face |
| google/byt5-small | 300 M | No disponible | ByT5 generico multilingue | Apache 2.0 | Hugging Face |
| IndicBART / modelos Indic especializados | Variable | Variable | Seq2seq para lenguas indias | Variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos directos con otros modelos de transliteracion tamil, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en tamil y tanglish; no es un modelo de proposito general y no debe usarse para generacion de texto libre, codigo o razonamiento.
- La coincidencia exacta de frase completa en la tarea `rom2ta:` es del 29,5 %, lo que indica que, aunque la precision por caracter es alta, las frases completas rara vez coinciden de forma exacta; conviene validar la salida en aplicaciones sensibles.
- La ventana de contexto no esta documentada; no se recomienda introducir textos largos sin verificar el comportamiento.
- Riesgo de alucinacion en entradas muy alejadas de la distribucion de entrenamiento, especialmente en tanglish con mezcla intensa de ingles o jerga no vista.
- Posibles sesgos derivados del corpus de entrenamiento (fuentes literarias, TTS y datos de `uraikal.tn`), que pueden no representar todos los dialectos o registros del tamil.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el dataset asociado es CC BY 4.0 y requiere atribucion.
- No se documentan garantias de robustez ante entradas adversarias ni auditorias de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/maatru-v1
- Dataset: https://huggingface.co/datasets/zhagaramlabs/maatru-tanglish-pairs
- Codigo de entrenamiento: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_maatru_v1.py
- Web del modelo: https://zhagaramlabs.com/models/maatru/
- Web del laboratorio: https://zhagaramlabs.com
- Modelo base: https://huggingface.co/google/byt5-small
