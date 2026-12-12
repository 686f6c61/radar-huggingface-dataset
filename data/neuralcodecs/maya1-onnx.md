# NeuralCodecs/maya1-ONNX

## Resumen

Maya1 ONNX es la exportación a formato ONNX Runtime GenAI del modelo maya-research/maya1, un sistema de texto a voz (TTS) de 3.000 millones de parámetros con arquitectura Llama. Lo desarrolla NeuralCodecs y está pensado para ejecutarse sobre el execution provider CUDA con pesos en fp16. El modelo recibe una descripción en lenguaje natural de la voz deseada (edad, sexo, acento, timbre, ritmo) junto con el texto a sintetizar, y opcionalmente etiquetas de emoción en línea como risa, suspiro o susurro. La salida son tokens de audio SNAC que se decodifican a voz de 24 kHz mediante un decodificador SNAC externo.

La relevancia de esta exportación radica en que traslada un modelo TTS generativo de 3B a un runtime portable y de alto rendimiento (ONNX Runtime GenAI), con velocidades superiores al tiempo real en una RTX 3090 (88-92 tokens/s frente a los 82 tokens/s que marca el tiempo real). Frente al checkpoint original de Hugging Face, ofrece un grafo optimizado con GroupQueryAttention fusionada y SkipSimplifiedLayerNormalization, además de integración con C# mediante la librería NeuralCodecs.

El modelo está orientado exclusivamente al inglés, usa licencia Apache 2.0 y un vocabulario de 156.960 entradas derivado de Llama 3 más tokens de audio y control propios. El repositorio ocupa 6,7 GB, de los cuales 6,6 GB corresponden a los pesos fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (28 capas), decoder autoregresivo de tokens de audio |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; la exportacion limita `max_length` a 4096 en `genai_config.json` |
| Tipos de cuantizacion | fp16 (unica incluida en este repositorio); el modelo base puede cuantizarse a otros formatos, pero no se documentan aqui |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data` en fp16); tokenizer en JSON |
| Vocabulario | 156.960 entradas (Llama 3 + tokens de audio y control Maya1) |
| Frecuencia de audio de salida | 24 kHz (via decodificador SNAC) |
| Tokens de audio | 128.266 a 156.937 (codigos SNAC, `code = (token - 128266) % 4096`) |
| Tamano del repositorio | 6,7 GB |

## Arquitectura y entrenamiento

La exportacion mantiene la arquitectura del modelo base maya-research/maya1: un transformer decoder de tipo Llama con 28 capas, GroupQueryAttention fusionada y SkipSimplifiedLayerNormalization en el grafo ONNX. El modelo genera tokens de audio SNAC de forma autoregresiva; cada 7 tokens forman una trama que se decodifica a 2.048 muestras (unos 85 ms a 24 kHz) y se reparte entre tres niveles SNAC (`audio_codes.0` con 1 codigo, `audio_codes.1` con 2 codigos y `audio_codes.2` con 4 codigos por trama). La generacion se detiene al alcanzar el token CODE_END (128.258).

El prompt debe construirse manualmente a partir de IDs de token, sin plantilla de chat: `<|begin_of_text|> SOH <|begin_of_text|> <description="{descripcion}"> {texto} <|eot_id|> EOH SOA CODE_START`. Los IDs clave son BOS 128.000, SOH 128.259, EOT 128.009, EOH 128.260, SOA 128.261, CODE_START 128.257, CODE_END 128.258 y Pad 128.263. La exportacion se realizo con el model builder de ONNX Runtime GenAI 0.20.0 a partir del checkpoint original. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Sintesis de voz a partir de texto con control de estilo mediante descripcion en lenguaje natural (edad, sexo, acento, tono, timbre, ritmo).
- Etiquetas de emocion en linea dentro del texto: `<laugh>` (risa), `<sigh>` (suspiro), `<whisper>` (susurro), entre otras.
- Generacion de audio a 24 kHz mediante decodificacion SNAC en tres niveles.
- Salida mas rapida que el tiempo real en GPU de gama alta (RTF inferior a 1 en RTX 3090).
- Integracion con ONNX Runtime GenAI, que gestiona KV cache, muestreo y tokenizer.
- API de alto nivel en C# mediante la libreria NeuralCodecs 0.5.0 (`OnnxModels.CreateMaya1Async`).
- Soporte de semilla (`--seed`) para reproducibilidad del muestreo.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente TTS texto a voz.

## Casos de uso

- Generacion de voces sinteticas para audiolibros y narracion: el modelo acepta una descripcion de voz para mantener un timbre consistente entre fragmentos; conviene dividir el texto en frases porque la ventana practica de generacion es de unos 24 segundos de audio por pasada.
- Doblaje y locucion publicitaria: las etiquetas de emocion permiten insertar risas, suspiros o susurros en puntos concretos del guion sin postprocesado adicional.
- Asistentes de voz en aplicaciones de escritorio: la integracion en C# con NeuralCodecs permite incrustar TTS en aplicaciones .NET sobre GPU CUDA con una API de una sola llamada.
- Prototipado rapido de personajes para videojuegos: la descripcion de voz en lenguaje natural facilita generar variantes de personaje (edad, acento, timbre) sin entrenar modelos nuevos.
- Accesibilidad y lectura de contenido: conversion de articulos o documentos a voz con control de ritmo y tono, ejecutandose en hardware de consumo con GPU NVIDIA.
- Investigacion en TTS generativo: al ser una exportacion ONNX de un modelo Llama de 3B, sirve como banco de pruebas para estudiar decodificacion autoregresiva de tokens SNAC y comparar runtimes (GenAI frente a PyTorch).
- Generacion de datos de audio sintetico para entrenamiento de sistemas ASR o de deteccion de voz sintetica, con semilla fija para reproducibilidad.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son mediciones de velocidad de inferencia en una RTX 3090 con un prompt de 140 caracteres, excluyendo el tiempo de carga del modelo.

| Runtime | Velocidad de generacion | RTF |
|---|---|---|
| NeuralCodecs (C#, GenAI 0.20, SNAC en CUDA) | 91-92 tokens/s | 0,87 (mediana en caliente) |
| `inference_example.py` (SNAC en CPU) | 88 tokens/s | 1,02 |

El tiempo real de referencia es de 82 tokens/s. En CPU la exportacion alcanza un RTF de aproximadamente 17, es decir, 17 veces mas lenta que el tiempo real, por lo que no esta pensada para inferencia en CPU. No se han publicado resultados de benchmarks de calidad (MOS, similitud de hablante, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,6 GB para los pesos fp16 mas el KV cache; a 4.096 tokens el cache anade unos 0,5 GB, lo que situa el total en torno a 7,1 GB.
- GPU recomendadas: RTX 3090 (medicion oficial), asi como A100, H100 y RTX 4090 por encima de ese umbral de memoria; cualquier GPU NVIDIA con al menos 8 GB libres y soporte de CUDA 13 y cuDNN 9.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y modelos con 8 GB o mas de VRAM.
- Software: `onnxruntime-genai-cuda` (probado con 0.20.0 sobre onnxruntime 1.32.0), CUDA 13 y cuDNN 9; el decodificador SNAC 24 kHz (`onnx-community/snac_24khz-ONNX`) es pequeno y puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime GenAI con execution provider CUDA; libreria NeuralCodecs 0.5.0 para C#; script `inference_example.py` para Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 88-92 tokens/s en RTX 3090, con RTF de 0,87 a 1,02 segun si el decodificador SNAC corre en CUDA o en CPU.
- Limitacion practica: el KV cache se asigna para el `max_length` completo; con 131.072 tokens requeriria unos 15 GB, por lo que se recomienda mantener 4.096 y trocear textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Maya1 ONNX (este) | 3B | 131.072 (limitado a 4.096 en la exportacion) | Ingles | Apache 2.0 | ONNX Runtime GenAI, fp16, CUDA | Control de voz por descripcion y etiquetas de emocion; RTF 0,87 en RTX 3090 |
| maya-research/maya1 | 3B | 131.072 | Ingles | Apache 2.0 | Checkpoint Hugging Face (PyTorch) | Modelo base del que deriva esta exportacion; sin datos de rendimiento en la informacion disponible |
| Alternativas TTS open source de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilinguismo.
- La exportacion esta pensada exclusivamente para GPU NVIDIA con CUDA; en CPU el RTF de aproximadamente 17 la hace inviable para uso interactivo.
- El prompt debe construirse manualmente con IDs de token; no admite plantilla de chat y un formato incorrecto degrada o rompe la generacion.
- Requiere un decodificador SNAC 24 kHz externo que no se incluye en el repositorio.
- La ventana practica de generacion es de unos 24 segundos de audio por pasada (2.048 tokens nuevos); los textos largos deben dividirse en frases, lo que puede introducir discontinuidades entre fragmentos.
- El KV cache se asigna segun `max_length`; configurar el contexto completo de 131.072 tokens consumiria unos 15 GB adicionales.
- No se han publicado en la informacion disponible datos de sesgos, tasas de alucinacion ni evaluaciones de calidad de voz (MOS); al ser un modelo generativo de audio, existe riesgo de artefactos, pronunciacion incorrecta y alucinacion de contenido sonoro.
- Riesgo de uso indebido para suplantacion de voz: la capacidad de disenar voces por descripcion facilita la creacion de voces sinteticas realistas; conviene aplicar medidas de consentimiento y marcado de audio sintetico en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y los terminos del modelo base maya-research/maya1 y del decodificador SNAC empleado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de adopcion muy limitado y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/maya1-ONNX
- Modelo base: https://huggingface.co/maya-research/maya1
- Decodificador SNAC 24 kHz: https://huggingface.co/onnx-community/snac_24khz-ONNX
- Libreria NeuralCodecs (C#): https://github.com/DillionLowry/NeuralCodecs
- Script de exportacion `export_maya1_to_genai.py`: https://github.com/DillionLowr (enlace truncado en la model card; no disponible la ruta completa)
