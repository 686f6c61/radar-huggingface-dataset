# Younicorn/wav2vec2-emotion-recognition-ONNX

## Resumen

`Younicorn/wav2vec2-emotion-recognition-ONNX` es un repositorio de grafos ONNX derivados de `onnx-community/wav2vec2-emotion-recognition-ONNX`, un modelo de reconocimiento de emociones en audio basado en la arquitectura wav2vec2. Lo publica el usuario Younicorn con licencia MIT y su proposito es ofrecer el modelo en multiples precisiones (fp16, fp8, int16 y q4f16) dentro de un unico repositorio, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin conversion previa.

El modelo resuelve la tarea de clasificacion de emociones a partir de clips de voz, con evaluaciones reportadas sobre dos conjuntos: emodb-de (aleman) y jl-en (ingles). La relevancia practica esta en el empaquetado: los grafos van acompanados de pesos externos (`*.onnx_data`) y cubren desde GPU con CUDA y TensorRT hasta CPU, NPU, WebNN, WASM y WebGPU, con tamanos que van de 67 MB a 189 MB.

El repositorio ocupa 0,7 GB en total y no incluye los grafos float32 de referencia, que el autor indica que no se publican. No se dispone de informacion sobre parametros, longitud de contexto ni idiomas soportados mas alla de lo que sugieren los conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (modelo base: onnx-community/wav2vec2-emotion-recognition-ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos de 4 bits, computo fp16) |
| Idiomas soportados | no disponible (evaluado en emodb-de y jl-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repositorio | 0,7 GB |
| Descargas | 35 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un transformer preentrenado de forma auto-supervisada sobre audio y adaptado aqui a clasificacion de emociones. El repositorio no documenta el proceso de entrenamiento, el numero de tokens de audio, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO; toda esa informacion figura como no disponible.

Lo destacable del repositorio es el trabajo de exportacion y cuantizacion: se publican cuatro precisiones en formato `onnx/{componente}_{precision}.onnx` con sus pesos externos, y el autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas. La fidelidad se mide como similitud coseno frente al grafo float32 de referencia sobre entradas reales. Los grafos float32 no se publican.

## Capacidades

- Clasificacion de emociones en audio: el modelo predice la emocion dominante de un clip de voz.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de aceleracion en GPU (CUDA, TensorRT), CPU, NPU, WebNN, WASM y WebGPU segun la precision elegida.
- Precisiones optimizadas para distintos entornos: fp16 para proposito general, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM y q4f16 para entornos con poca memoria.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio generativo: es un modelo discriminativo de clasificacion, no un modelo generativo.

## Casos de uso

- Analisis de sentimiento en llamadas de atencion al cliente: el modelo clasifica la emocion de cada segmento de audio y permite generar metricas agregadas de satisfaccion sin almacenar transcripciones.
- Moderacion de contenido en plataformas de audio: deteccion de clips con carga emocional negativa o agresiva en pipelines de revision automatica, ejecutando la variante q4f16 (67 MB) en CPU o WebGPU.
- Investigacion en psicologia y ciencias sociales: etiquetado automatico de corpus de voz en estudios de emociones, usando la variante fp16 (189 MB) y los conjuntos emodb-de y jl-en como referencia de calibracion.
- Integracion en aplicaciones web mediante transformers.js: la variante fp16 o q4f16 puede cargarse en el navegador con WASM/WebGPU para analisis de voz local sin enviar audio a servidores.
- Sistemas de interaccion por voz en tiempo real: con 44,7 clips/s en GPU (fp16) o 54,6 clips/s con fp8 en TensorRT, es adecuado para clasificar turnos de conversacion en un asistente de voz.
- Despliegue en dispositivos con NPU: la variante int16 (123 MB) esta pensada para NPU, CPU, WebNN y WASM, lo que permite llevar la clasificacion de emociones a hardware de bajo consumo.
- Analisis de grabaciones en lote en entornos sin GPU: la variante q4f16 o int16 reduce el consumo de memoria a 361 MB en el caso de q4f16, viable en servidores CPU modestos.

## Benchmarks y rendimiento

El autor publica metricas de calidad (exactitud de clasificacion) y de rendimiento de inferencia medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | emodb-de (exactitud) | jl-en (exactitud) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 189 MB | GPU, CPU, WebGPU, WASM | 64,62 % | 71,50 % | 44,7 clips/s (GPU) | 581 MB |
| fp8 | 100 MB | TensorRT, CUDA | 64,10 % | 73,00 % | 54,6 clips/s | 453 MB |
| int16 | 123 MB | NPU, CPU, WebNN, WASM | 64,62 % | 71,50 % | no disponible | no disponible |
| q4f16 | 67 MB | GPU, CPU, WebGPU, WASM | 65,64 % | 70,50 % | 43,3 clips/s (GPU) | 361 MB |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; la memoria corresponde al proceso en carga ligera, y un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas vacias no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 361 MB (q4f16) y 581 MB (fp16) de memoria de proceso en carga ligera; un batch mayor incrementa el consumo.
- GPU recomendadas: el autor valida en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA es apta para fp16, y TensorRT/CUDA para fp8.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 4 GB o superiores; fp8 requiere soporte de FP8 en TensorRT/CUDA.
- CPU: validado en un Intel i7-8700K; las variantes int16 y q4f16 estan orientadas tambien a CPU.
- Otras plataformas: NPU, WebNN, WASM y WebGPU segun la precision.
- Opciones de despliegue: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44,7 clips/s con fp16 en GPU, 54,6 clips/s con fp8 en TensorRT y 43,3 clips/s con q4f16 en GPU; no hay datos de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-emotion-recognition-ONNX | no disponible | no disponible | 64,62 % emodb-de / 71,50 % jl-en (fp16) | MIT | Hugging Face, ONNX |
| onnx-community/wav2vec2-emotion-recognition-ONNX (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face, ONNX |

No se dispone de datos de otros modelos comparables de reconocimiento de emociones en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos por idioma, acento, genero o edad.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea: la exactitud reportada ronda el 64-73 %, lo que implica un porcentaje significativo de errores en produccion.
- Los idiomas soportados no estan declarados; las unicas evaluaciones son sobre emodb-de (aleman) y jl-en (ingles), y no hay garantia de generalizacion a otros idiomas o acentos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el modelo base ni sobre los datos de entrenamiento originales.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medicion de fidelidad coseno declarada.
- Las metricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) con ONNX Runtime 1.29; otros entornos pueden variar.
- El repositorio tiene 35 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/wav2vec2-emotion-recognition-ONNX
- Modelo base: https://huggingface.co/onnx-community/wav2vec2-emotion-recognition-ONNX
