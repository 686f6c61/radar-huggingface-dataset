# Younicorn/voice-isolator-ONNX

## Resumen

voice-isolator-ONNX es una exportación a formato ONNX del modelo inworld/voice-isolator, desarrollado originalmente por Inworld AI y redistribuido por el usuario Younicorn. Se trata de un modelo de audio-a-audio especializado en aislamiento de voz y supresión de ruido, capaz de procesar audio a 48 kHz en banda completa y en modo streaming, lo que lo hace apto para aplicaciones en tiempo real.

El modelo no es un modelo de lenguaje, sino un sistema de mejora de habla (speech enhancement) que separa la voz del ruido de fondo en una señal de audio. La versión publicada en este repositorio ofrece únicamente los grafos ONNX en precisión fp32 (257 MB), con pesos externos en archivos `*.onnx_data`, lo que permite su carga directa desde cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web con WebGPU o WASM).

Su relevancia actual radica en la portabilidad: al estar en ONNX, puede desplegarse tanto en servidores con GPU como en navegador o dispositivos de borde sin depender del framework original. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-a-audio para aislamiento de voz; arquitectura interna del modelo base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa audio a 48 kHz en banda completa, en modo streaming) |
| Tipos de cuantizacion | unicamente fp32 (float32); el autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base inworld/voice-isolator ni los datos de entrenamiento utilizados. Lo que si se especifica es que el modelo opera sobre audio a 48 kHz en banda completa y soporta procesamiento en streaming, lo que implica una arquitectura capaz de procesar tramas de audio de forma incremental con latencia controlada.

La exportación a ONNX mantiene la fidelidad del grafo fp32 como referencia (similitud coseno = 1 respecto a si mismo). El autor indica que se midieron otras precisiones y se descartaron las que perdian calidad o no ofrecian ventajas, por lo que solo se publica fp32. No se proporciona informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino o refuerzo.

## Capacidades

- Aislamiento de voz: separa la voz humana del ruido de fondo en una senal de audio.
- Supresion de ruido (noise suppression) y denoising de habla.
- Mejora de habla (speech enhancement) a 48 kHz en banda completa.
- Procesamiento en streaming: apto para audio en tiempo real.
- Ejecucion en multiples entornos: Python, C++, C#, transformers.js, navegador con onnxruntime-web (WebGPU y WASM, version 1.30 o superior).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Videollamadas y conferencias en tiempo real: el modelo puede integrarse en el pipeline de audio del cliente para eliminar ruido ambiental (teclados, ventiladores, trafico) antes de enviar la senal al servidor, gracias a su modo streaming y a 48 kHz de banda completa.
- Edicion de podcast y grabacion: limpieza de pistas de voz grabadas en entornos no controlados, eliminando ruido de fondo sin degradar la calidad de la voz.
- Asistentes de voz y agentes conversacionales: preprocesado del audio de entrada del microfono para mejorar la relacion senal-ruido antes de pasarlo a un sistema de reconocimiento automatico del habla (ASR).
- Aplicaciones web en el navegador: al disponer de grafos ONNX compatibles con onnxruntime-web (WebGPU/WASM), puede ejecutarse en el cliente sin enviar audio a un servidor, lo que reduce latencia y mejora la privacidad.
- Telefonia VoIP y atencion al cliente: mejora de la calidad de llamadas en entornos ruidosos, integrable en pipelines de audio en C++ o C#.
- Dispositivos de borde y sistemas embebidos: la precision fp32 de 257 MB y la portabilidad de ONNX permiten desplegarlo en hardware variado, aunque el consumo de memoria (7.751 MB en el proceso medido con ONNX Runtime 1.29) debe tenerse en cuenta.
- Grabacion de campo y periodismo: limpieza de entrevistas grabadas en exteriores con ruido de viento o trafico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como PESQ, STOI o DNSMOS) en la informacion disponible. Los unicos datos de rendimiento proporcionados son los de la exportacion ONNX en precision fp32, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (fidelidad a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 257 MB | GPU, CPU, WebGPU, WASM | referencia (similitud coseno = 1) | 0,12 runs/s (GPU) | 7.751 MB |

Nota: una "run" equivale a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la que consume el proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el autor reporta 7.751 MB de memoria de proceso en carga ligera con fp32 en GPU (RTX 4070 Ti).
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun la medicion en RTX 4070 Ti (12 GB); no se confirma para GPU con menos VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Latencia y throughput estimados: 0,12 runs/s en GPU (RTX 4070 Ti) para fp32; no se reportan datos de CPU ni de WASM/WebGPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base es inworld/voice-isolator, del que esta ficha es una exportacion ONNX; no se han incluido metricas de otros sistemas de aislamiento de voz (como Demucs, RNNoise o DeepFilterNet) para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voice-isolator-ONNX | no disponible | no aplica (audio) | 0,12 runs/s en RTX 4070 Ti (fp32) | Apache 2.0 | ONNX en Hugging Face |
| inworld/voice-isolator | no disponible | no aplica (audio) | no disponible | Apache 2.0 | modelo base en Hugging Face |
| Otros modelos de aislamiento de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se publica precision fp32: no hay versiones cuantizadas (int8, fp16) en este repositorio, lo que limita el ahorro de memoria y el rendimiento en hardware con recursos reducidos.
- Consumo de memoria elevado: 7.751 MB de proceso en carga ligera con ONNX Runtime 1.29; en entornos con poca RAM o VRAM puede ser un cuello de botella.
- Velocidad baja en GPU: 0,12 runs/s en RTX 4070 Ti para fp32; no se garantiza procesamiento en tiempo real en todos los hardware.
- Calidad del aislamiento no verificada: no se publican metricas objetivas (PESQ, STOI, DNSMOS) en la informacion disponible, por lo que el rendimiento real en condiciones ruidosas no puede evaluarse a partir de esta ficha.
- Arquitectura y datos de entrenamiento no documentados: se desconoce el tamano del modelo, el dataset y posibles sesgos en el tipo de ruido o de voz tratados.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente; el modelo base es de Inworld AI.
- Compatibilidad de navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o superior; versiones anteriores no son compatibles.
- No apto para tareas de texto: es un modelo de audio-a-audio, no un modelo de lenguaje; no debe esperarse generacion de texto ni razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/voice-isolator-ONNX
- Modelo base: https://huggingface.co/inworld/voice-isolator
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- transformers.js: https://github.com/huggingface/transformers.js
