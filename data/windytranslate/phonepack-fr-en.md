# WindyTranslate/phonepack-fr-en

## Resumen

phonepack-fr-en es un paquete de traduccion frances-ingles en formato ONNX cuantizado a int8, derivado del modelo WindyTranslate/translate-tc-big-fr-en (revision `4df75aa`) y publicado por WindyTranslate, la division de Windstorm Labs. El modelo subyacente es una adaptacion del modelo OPUS-MT `Helsinki-NLP/opus-mt-tc-big-fr-en` de la Universidad de Helsinki. El objetivo es ofrecer traduccion frances a ingles completamente en dispositivo ("on-device") y sin conexion, pensada para el modo offline de una aplicacion de viaje (Windy Traveler).

Lo relevante de este paquete es su huella de almacenamiento: 243,4 MB, con los pesos convertidos a ONNX, cuantizados a int8 y con la matriz de embedding compartida almacenada una sola vez en `embed.bin`. Todo lo necesario para el despliegue (rutas de ficheros, sha256, regla del tokenizer y ajustes de decodificacion) se concentra en `pack.json`, lo que facilita portar el modelo a un runtime propio. El repositorio incluye tambien `test_vectors.json`, con 20 frases de devtest junto a sus IDs de token y salidas esperadas, para validar cualquier port.

Rendimiento medido de forma explicita: sobre las 1.012 frases del devtest de FLORES-200 con beam 4, el paquete obtiene chrF++ 67,44 (frente a 67,53 del mismo modelo convertido a CTranslate2 int8) y spBLEU 49,39. Se trata de una traduccion neuronal estandar, no de un LLM generativo: no hay razonamiento, tool calling ni conversacion, solo traduccion fr→en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de secuencia a secuencia (OPUS-MT, adaptada); en este paquete, grafo ONNX |
| Parametros totales | no disponible (el repo ocupa 0,2 GB puremente en formato int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica version publicada en este pack) |
| Idiomas soportados | frances (fr) como origen, ingles (en) como destino |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8, con embedding compartido en `embed.bin`; configuracion en `pack.json` |

## Arquitectura y entrenamiento

El modelo de partida es `Helsinki-NLP/opus-mt-tc-big-fr-en`, un modelo de traduccion neuronal de secuencia a secuencia basado en transformer y entrenado por el grupo Helsinki-NLP (Language Technology Research Group, Universidad de Helsinki) dentro del ecosistema OPUS-MT y de la familia de modelos "tc-big" multilingues. WindyTranslate lo redistribuye como `translate-tc-big-fr-en` y Windstorm Labs lo ha modificado para este paquete: conversion a ONNX, cuantizacion a int8 y fusion del almacenamiento de la matriz de embedding en un unico fichero (`embed.bin`).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni las tecnicas de alineacion (RLHF, DPO, etc.); se limita a indicar la procedencia OPUS-MT y la licencia. La innovacion principal de este pack es puramente de despliegue: un grafo ONNX compacto de 243,4 MB con material de verificacion (`pack.json` y `test_vectors.json`) para que un runtime movil o embebido reproduzca la salida del modelo de referencia sin dependencias del ecosistema PyTorch.

## Capacidades

- Traduccion de texto de frances a ingles, en un unico sentido.
- Inferencia completamente local y sin conexion, apta para aplicaciones moviles o embebidas.
- Decodificacion configurable (beam search; las mediciones usan beam 4) con ajustes declarados en `pack.json`.
- Verificacion de portabilidad mediante vectores de prueba con IDs de token y salidas esperadas.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.
- No hay modo "thinking" ni etiquetas think.

## Casos de uso

- Traduccion de texto en aplicaciones de viaje sin cobertura de red: el paquete cabe en 243,4 MB y se ejecuta enteramente en el dispositivo, lo que permite ofrecer traduccion fr→en en trenes, aviones o zonas sin senal.
- Traduccion de documentos personales sin salida de datos: al no requerir servidor, el contenido sensible (correspondencia, formularios) no abandona el dispositivo.
- Traduccion asistida de navegacion y menus en telefono: integrable en un runtime ONNX movil para traducir texto corto con baja latencia y sin coste de API.
- Procesos por lotes en un portatil: 1.012 frases traducidas en formato ONNX int8 en un CPU moderno ofrecen un rendimiento suficiente para preprocesar corpus pequenos sin GPU, con cuantificacion de 4 bits no incluida en este paquete.
- Preprocesado en pipelines de publicacion: traduccion de metadatos, titulares y descripciones del frances al ingles antes de indexar en un buscador interno.
- Evaluacion y benchmark de runtimes: las salidas de referencia de `test_vectors.json` y los resultados medidos (chrF++ 67,44, spBLEU 49,39) sirven para comparar el comportamiento de motores ONNX, CTranslate2 u otros en un mismo modelo.
- Traduccion de transcripciones cortas en aplicaciones de accesibilidad: el modelo es SmallTool de fuente abierta y cabe en un APK, por lo que puede acompañar a un sistema de reconocimiento de voz para traducir lo capturado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLORES-200 devtest (1.012 frases), chrF++ beam 4, ONNX int8 | 67,44 |
| FLORES-200 devtest, chrF++ beam 4, CTranslate2 int8 (referencia) | 67,53 |
| FLORES-200 devtest, spBLEU, ONNX int8 | 49,39 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generativos, ya que el modelo solo traduce. No hay otras comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se maneja memoria de GPU en la inferencia ONNX int8 en CPU; para GPU se estima un consumo muy pequeño (por debajo de 1 GB en fp16), aunque el autor no lo especifica.
- GPU recomendadas: no disponible; el paquete esta disenado para CPU y dispositivos moviles, y puede ejecutarse en cualquier GPU compatible con ONNX Runtime (RTX 4090, A100, H100 o GPUs integradas) sin requisitos especiales.
- Cabe en GPUs de consumo: si, siempre que se disponga de un runtime ONNX; en CPU es donde esta pensado.
- Opciones de despliegue: ONNX Runtime (Python, C++, Android, iOS), CTranslate2 con el modelo base (`WindyTranslate/translate-tc-big-fr-en`), y despliegue autoalojado en general; no hay artefactos publicados para vLLM, llama.cpp ni Ollama, que no estan orientados a traduccion secuencia a secuencia.
- Latencia y throughput: no disponibles; la model card no los documenta.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WindyTranslate/phonepack-fr-en | ONNX int8, 243,4 MB | fr→en | no disponible | chrF++ 67,44 (FLORES-200 devtest) | CC BY 4.0 | Pack on-device |
| WindyTranslate/translate-tc-big-fr-en | OPUS-MT (base) | fr→en | no disponible | chrF++ 67,53 en CTranslate2 int8 (medido en el pack) | CC BY 4.0 | Pesos completos |
| Helsinki-NLP/opus-mt-tc-big-fr-en | OPUS-MT original | fr y en | no disponible | no disponible | CC BY 4.0 | Modelo de referencia de Helsinki-NLP |
| Helsinki-NLP/opus-mt-fr-en (variante estandar) | OPUS-MT | fr→en | no disponible | no disponible | CC BY 4.0 | Ampliamente usado |

## Limitaciones y advertencias

- Traduccion unidireccional: solo frances a ingles; no traduce ingles a frances.
- Ambito linguistico limitado a fr y en; no cubre otros idiomas.
- La model card advierte de que la traduccion automatica requiere revision humana en cualquier uso relevante.
- Posibles sesgos de los datos OPUS-MT subyacentes (dominio Wikipedia/Tatoeba) y riesgo de alucinacion linguistica en nombres propios, siglas y terminos tecnicos; no se documenta ningun analisis de sesgo.
- La licencia CC BY 4.0 exige atribucion; la model card incluye un texto de atribucion obligatorio que menciona a WindyTranslate, Windstorm Labs y Helsinki-NLP.
- No se publican datos sobre longitud de contexto; frases y parrafos muy largos pueden truncarse segun la configuracion del runtime.
- La cuantizacion int8 supone una perdida minima de calidad (0,09 puntos de chrF++ en la comparacion con CTranslate2 int8 del mismo modelo), pero cualquier comparativa frente al modelo en fp16 original no se detalla.
- Para uso en produccion conviene fijar la version con el sha256 de `pack.json` y validar con `test_vectors.json`.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/phonepack-fr-en
- Modelo base: https://huggingface.co/WindyTranslate/translate-tc-big-fr-en
- Documentacion del modelo: https://windytranslate.com/models/translate-tc-big-fr-en
- Windstorm Labs: https://windstormlabs.com
- Helsinki-NLP OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
