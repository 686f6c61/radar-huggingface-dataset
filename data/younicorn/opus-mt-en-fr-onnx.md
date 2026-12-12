# Younicorn/opus-mt-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-en-fr-ONNX` es una redistribución en formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-fr`, desarrollado originalmente por el grupo Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS. Este repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: su aportación es empaquetar los grafos ONNX del modelo Marian en siete precisiones distintas (fp16, fp8, int16, int8, mxfp4, q8 y q8f16) dentro de un único repositorio, de modo que cualquier runtime de ONNX Runtime pueda cargarlos directamente desde Python, C++, C#, WebGPU o transformers.js.

El modelo subyacente es un transformer encoder-decoder de tipo Marian, la arquitectura de traducción neuronal desarrollada por Microsoft Research y adoptada masivamente por el proyecto OPUS. La tarea concreta es traducción inglés-francés. El interés práctico del repositorio reside en la variedad de precisiones cuantizadas y en las métricas de fidelidad y calidad reportadas por el autor, que permiten elegir el equilibrio entre tamaño, velocidad y VRAM en función del hardware de destino (GPU, NPU, CPU o WebGPU).

Es relevante para desarrolladores que necesiten desplegar traducción EN-FR en entornos con restricciones de memoria o sin soporte de PyTorch, ya que ofrece variantes desde 163 MB (fp8) hasta 438 MB (int16), con calidad medida sobre el test de WMT inglés-francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (4-bit float, bloques de 32), q8 (int8 dinamico), q8f16 (pesos 8-bit, computo fp16) |
| Idiomas soportados | ingles y frances (par EN-FR) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-fr` es un transformer encoder-decoder de la familia Marian, entrenado por el proyecto OPUS sobre corpus paralelos multilingües. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio de Younicorn no reentrena ni modifica los pesos: genera grafos ONNX en distintas precisiones a partir de los pesos originales en float32 (que actuan como referencia y no se publican).

La innovacion tecnica del repositorio es la cobertura sistematica de precisiones de cuantizacion, cada una orientada a un backend distinto: fp16 para GPU y WebGPU, fp8 para CUDA y TensorRT, int16 e int8 para NPU y TensorRT, mxfp4 para GPUs con soporte FP4, q8 para CPU y q8f16 para GPU y wasm. El autor reporta metricas de fidelidad (similitud coseno de las salidas frente al grafo float32) y de calidad de traduccion (chrF sobre WMT EN-FR) para cada variante, y elimina las variantes que perdian calidad en lugar de listarlas.

## Capacidades

- Traduccion automatica de texto de ingles a frances.
- Generacion de texto condicionada a la tarea de traduccion (seq2seq).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, WebGPU, wasm y transformers.js.
- Despliegue en GPU (fp16, fp8, q8f16), NPU (int16, int8), CPU (q8, int8) y compiladores/TensorRT (mxfp4, fp8, int8).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al par EN-FR.

## Casos de uso

- Traduccion de documentacion tecnica EN-FR en pipelines de CI/CD: la variante q8 (248 MB) puede ejecutarse en CPU dentro de un contenedor sin GPU y procesar ficheros Markdown o HTML por lotes, integrándose en un paso de build que genere las versiones francesas de la documentacion.
- Traduccion en el navegador con transformers.js: la variante fp16 (430 MB) o q8f16 (410 MB) puede cargarse en WebGPU para traducir contenido de forma local sin enviar texto a un servidor, util en aplicaciones de privacidad estricta.
- Servicio de traduccion de baja latencia en GPU de consumo: fp16 alcanza 35,5 items/s y q8f16 38,7 items/s en una RTX 4070 Ti con 1.148 MB y 943 MB de VRAM respectivamente, suficiente para atender peticiones interactivas en una aplicacion web.
- Preprocesamiento de corpus para investigacion: traduccion masiva de textos ingleses a frances para construir datasets paralelos o aumentar datos de entrenamiento, usando q8 en CPU para abaratar costes.
- Traduccion embebida en dispositivos con NPU: la variante int8 (437 MB) o int16 (438 MB) esta pensada para aceleradores neuronales en equipos de borde, donde no hay GPU dedicada.
- Traduccion de correos y mensajes en aplicaciones de mensajeria: el modelo puede integrarse como microservicio ONNX en un backend C# o C++ para traducir mensajes entrantes en tiempo real, con la variante q8f16 si hay GPU o q8 si solo hay CPU.
- Traduccion de subtitulos y transcripciones: procesamiento por lotes de segmentos cortos de texto con fp16 en GPU, con calidad chrF 62,06 sobre WMT EN-FR.

## Benchmarks y rendimiento

Metricas reportadas por el autor para cada precision sobre el test de WMT ingles-frances (chrF, mayor es mejor) y fidelidad al grafo float32 (similitud coseno, 1 = identico). Medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU.

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 430 MB | chrF 62,06 (WMT EN-FR) | 35,5 items/s | 1.148 MB |
| fp8 | 163 MB | fidelidad 0,998 | no disponible | no disponible |
| int16 | 438 MB | fidelidad 1,000 | no disponible | no disponible |
| int8 | 437 MB | fidelidad 0,976 | no disponible | no disponible |
| mxfp4 | 297 MB | chrF 62,32 (WMT EN-FR) | no disponible | no disponible |
| q8 | 248 MB | chrF 62,12 (WMT EN-FR) | no disponible | no disponible |
| q8f16 | 410 MB | chrF 62,00 (WMT EN-FR) | 38,7 items/s | 943 MB |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1.148 MB para fp16 y 943 MB para q8f16 en una RTX 4070 Ti; el resto de precisiones no reporta VRAM medida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; GPUs con soporte FP8 o FP4 (TensorRT) para las variantes fp8 y mxfp4; NPUs para int8 e int16.
- Cabe en GPUs de consumo: si, en cualquier GPU moderna con 2 GB o mas de VRAM; tambien en CPU con las variantes q8 e int8.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, wasm), transformers.js, TensorRT.
- Latencia y throughput: 35,5 items/s (fp16) y 38,7 items/s (q8f16) medidos en RTX 4070 Ti; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad EN-FR | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-ONNX | no disponible | no disponible | chrF 62,06 (fp16) | apache-2.0 | ONNX (7 precisiones) |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch/safetensors |
| Otros modelos Marian OPUS EN-FR | no disponible | no disponible | no disponible | apache-2.0 | variable |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo traduce ingles a frances; no soporta otros pares de idiomas ni traduccion inversa.
- Es un modelo de traduccion, no un asistente conversacional: no tiene tool calling, agentes ni razonamiento multi-paso.
- No se dispone de informacion sobre sesgos del modelo base ni sobre evaluaciones de robustez en dominios especializados (medico, legal, tecnico).
- Riesgo de alucinacion y de traducciones incorrectas en textos ambiguos, jerga o dominios fuera del corpus de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base Helsinki-NLP; conviene verificar las condiciones del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de las metricas reportadas.
- Las metricas de velocidad y VRAM solo se midieron en una RTX 4070 Ti; el rendimiento en otro hardware puede diferir.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las metricas de fidelidad sin generarlos.
- El repositorio ocupa 2,4 GB por incluir todas las precisiones; en produccion conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Proyecto OPUS (University of Helsinki): https://opus.nlpl.eu/
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
