# Younicorn/opus-mt_tiny_eng-fra-ONNX

## Resumen

Younicorn/opus-mt_tiny_eng-fra-ONNX es una distribucion en formato ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt_tiny_eng-fra, desarrollado por el usuario Younicorn. El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder), y esta especializado en la traduccion de ingles a frances. Esta version empaqueta el modelo en grafos ONNX con multiples precisiones de cuantizacion en un unico repositorio, lo que facilita su despliegue en distintos entornos de inferencia sin necesidad de conversion adicional.

La relevancia de esta ficha radica en que el repositorio ofrece una matriz de variantes de precision (desde fp16 hasta cuantizaciones dinamicas propias de 4 y 8 bits) con tamanos que van de los 54 MB a los 154 MB, lo que permite ejecutar traduccion ingles-frances en CPU, GPU, WebGPU, NPU y wasm. El modelo es de licencia Apache 2.0 y el repositorio ocupa 1,3 GB en total. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados mas alla del par ingles-frances implicito en el nombre.

El modelo resuelve el problema de la traduccion automatica neuronal en escenarios donde el tamano y la portabilidad son criticos, como aplicaciones web en el navegador o dispositivos con recursos limitados. Al estar basado en un modelo "tiny", prioriza la eficiencia sobre la calidad maxima, y las metricas de fidelidad respecto a float32 permiten elegir el compromiso entre tamano y precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | ingles y frances (par de traduccion implicito en el nombre) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Helsinki-NLP/opus-mt_tiny_eng-fra emplea la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica neuronal. Esta version ONNX no reentrena el modelo, sino que exporta los grafos a formato ONNX en distintas precisiones. Segun la model card, los grafos float32 son la referencia a partir de la cual se construyen las demas variantes y no se publican.

Las precisiones disponibles incluyen opciones de pesos y computo en float16, FP8 E4M3 (W8A8), int16 con activaciones int16 y pesos int8 (A16W8), int8 estatico (W8A8), MXFP4 con bloques de 32, cuantizacion de 4 bits con computo float32 y float16, int8 dinamico, y las variantes propias "Youni Dynamic" con medias de 4,5 a 9,0 bits y computo float16. La model card indica que las variantes que perdian calidad fueron eliminadas. La calidad se mide como fidelidad a float32 mediante similitud coseno sobre entradas reales, con valores entre 0,964 (mxfp4) y 1,000 (fp16, int16, q8f16, yd-q8mf16, yd-q8xf16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Traduccion automatica de ingles a frances.
- Ejecucion en multiples entornos mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en CPU, GPU, WebGPU, NPU, TensorRT y wasm segun la precision elegida.
- Variantes de cuantizacion que permiten ajustar el compromiso entre tamano, velocidad y fidelidad a float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion en el navegador: las variantes q4f16 (89 MB) y yd-q4mf16 (66 MB) pueden ejecutarse en WebGPU o wasm, permitiendo traducir texto en cliente sin enviar datos a un servidor.
- Traduccion en dispositivos de borde: las variantes int8 (128 MB) e int16 (128 MB) estan pensadas para NPU, adecuadas para dispositivos con aceleradores de inferencia de bajo consumo.
- Servicios de traduccion en CPU: las variantes q4 (154 MB) y q8 (73 MB) funcionan en CPU, utiles para microservicios sin GPU donde el volumen no justifica hardware dedicado.
- Traduccion por lotes de documentos: el modelo puede procesar grandes volumenes de texto ingles a frances en pipelines offline, con la precision elegida segun la tolerancia a perdida de fidelidad.
- Integracion en aplicaciones moviles o de escritorio: el formato ONNX con pesos externos permite empaquetar el modelo en aplicaciones C++ o C# sin dependencias de frameworks de deep learning completos.
- Prototipado rapido de sistemas de traduccion: al ofrecer todas las precisiones en un unico repositorio, se puede comparar el rendimiento y la calidad de cada variante sin convertir el modelo manualmente.
- Traduccion en entornos con GPU de consumo: la variante fp16 (144 MB) o q8f16 (108 MB) cabe en cualquier GPU moderna y permite baja latencia en RTX 4070 Ti y similares.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad a float32 (similitud coseno, 1 = identico) y tamanos, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. No se proporcionan cifras de velocidad ni VRAM para la mayoria de variantes.

| Precision | Tamano | Fidelidad a float32 | Entorno |
|---|---|---|---|
| fp16 | 144 MB | 1.000 | GPU, WebGPU |
| fp8 | 54 MB | 0.989 | CUDA, TensorRT |
| int16 | 128 MB | 1.000 | NPU |
| int8 | 128 MB | 0.988 | NPU, TensorRT, CPU |
| mxfp4 | 87 MB | 0.964 | TensorRT (FP4 GPUs), compiladores |
| q4 | 154 MB | 0.968 | CPU |
| q4f16 | 89 MB | 0.979 | GPU, WebGPU |
| q8 | 73 MB | 0.997 | CPU |
| q8f16 | 108 MB | 1.000 | GPU, wasm |
| yd-q4mf16 | 66 MB | 0.990 | GPU, CPU, wasm |
| yd-q4sf16 | 63 MB | 0.987 | GPU, CPU, wasm |
| yd-q4xf16 | 68 MB | 0.993 | GPU, CPU, wasm |
| yd-q8mf16 | 89 MB | 1.000 | GPU, CPU, wasm |
| yd-q8xf16 | 93 MB | 1.000 | GPU, CPU, wasm |

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, METEOR, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tamanos de los grafos van de 54 MB a 154 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB). Las variantes fp8 y mxfp4 requieren hardware compatible con FP8 o FP4 (TensorRT).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo, dado el tamano reducido del modelo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, wasm y NPU.
- Latencia y throughput: no disponibles; la model card no proporciona cifras de velocidad medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_eng-fra-ONNX | no disponible | no disponible | apache-2.0 | ONNX | Multiples precisiones, enfoque en portabilidad |
| Helsinki-NLP/opus-mt_tiny_eng-fra | no disponible | no disponible | apache-2.0 | safetensors/PyTorch | Modelo base original |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | apache-2.0 | safetensors/PyTorch | Version estandar (no tiny) de OPUS-MT en-fr |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "tiny": la calidad de traduccion es inferior a la de modelos OPUS-MT de mayor tamano o a sistemas neuronales comerciales.
- Solo cubre el par ingles-frances; no es un modelo multilingue general.
- Las cuantizaciones agresivas (mxfp4 con fidelidad 0,964, q4 con 0,968) pueden degradar la calidad de traduccion en entradas dificiles.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion y errores en frases idiomaticas, terminologia especializada o texto con ruido, comun en modelos de traduccion de tamano reducido.
- No se especifica la longitud de contexto maxima; entradas largas pueden truncarse o degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original.
- El repositorio tiene muy pocas descargas (9) y ningun "like", por lo que no cuenta con validacion comunitaria amplia.
- Los grafos float32 de referencia no se publican, lo que limita la verificacion independiente de las fidelidades declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
- Organizacion Helsinki-NLP: https://huggingface.co/Helsinki-NLP
