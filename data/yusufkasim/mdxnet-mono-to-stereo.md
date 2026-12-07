# yusufkasim/mdxnet-mono-to-stereo

## Resumen

MDXNet Mono-to-Stereo es un modelo de audio-to-audio desarrollado por yusufkasim que convierte musica mono en estereo ancho y natural. Se basa en la arquitectura MDXNet (ConvTDFNet, una TFC-TDF U-Net de 11 bloques) y opera en el dominio espectral mediante STFT, recibiendo la parte real e imaginaria de la senal mono y prediciendo las componentes de los canales izquierdo y derecho. Con aproximadamente 10,92 millones de parametros, es un modelo muy ligero orientado a inferencia local y en navegador.

Su propuesta tecnica es el "panning consciente de la mezcla": en lugar de repartir frecuencias de forma agresiva entre canales, el modelo ancla voces principales, bombo y bajo en el centro y distribuye reverberacion, ambiente espacial, coros, sintetizadores y percusion hacia los laterales. Esto busca preservar la compatibilidad mono sin cancelacion de fase, algo critico en produccion musical y difusion.

La relevancia actual reside en su empaquetado ONNX (FP16 de 21,9 MB y FP32 de 43,7 MB) con soporte para CPU, WASM, WebGPU, DirectML, CUDA y CoreML, lo que permite ejecutarlo tanto en servidores como directamente en el navegador. Se publica bajo licencia MIT y esta etiquetado para el idioma ingles, aunque al ser un modelo de audio su dependencia idiomatica es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MonoToStereoConvTDFNet (TFC-TDF U-Net, 11 bloques) |
| Parametros totales | 10.916.226 (aprox. 10,92 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa fragmentos de 261.120 muestras (aprox. 5,92 s) |
| Tipos de cuantizacion | FP16 y FP32 (ONNX, Opset 17) |
| Idiomas soportados | en (etiqueta de la model card; el modelo es de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP16 y FP32); config.yaml e infer.py incluidos |

Especificaciones adicionales de senal:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 44.100 Hz |
| Configuracion STFT | n_fft = 6144, hop_length = 1024, ventana Hann periodica |
| Bins de frecuencia (dim_f) | 3.072 |
| Tramas temporales (dim_t) | 256 |
| Tensor de entrada | [1, 2, 3072, 256] (parte real e imaginaria del mono) |
| Tensor de salida | [1, 4, 3072, 256] (real e imaginaria de L y R) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea una U-Net TFC-TDF (time-frequency convolutional con bloques TDF) de 11 bloques, denominada MonoToStereoConvTDFNet, que opera sobre representaciones STFT. La entrada es un tensor de dos canales (real e imaginaria de la senal mono) con dimensiones 3072 x 256, y la salida es un tensor de cuatro canales que corresponde a las partes real e imaginaria de los canales izquierdo y derecho. El procesamiento se realiza por fragmentos de 261.120 muestras, aproximadamente 5,92 segundos a 44,1 kHz.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de audio de este tipo). La innovacion destacada por el autor es el enfoque de mezcla consciente, que prioriza la colocacion central de elementos criticos (voz principal, bombo, bajo) y la apertura estereo de elementos ambientales, buscando un resultado natural y compatible en mono. El modelo se distribuye exclusivamente en ONNX, lo que elimina la dependencia de PyTorch en inferencia.

## Capacidades

- Conversion mono a estereo de musica con panning consciente de la mezcla.
- Anclaje central de voz principal, bombo y bajo; apertura lateral de reverberacion, ambiente, coros, sintetizadores y ritmo.
- Mantenimiento de compatibilidad mono sin cancelacion de fase.
- Procesamiento por fragmentos de aproximadamente 5,92 segundos con STFT de alta resolucion (n_fft = 6144).
- Acepta entradas WAV, FLAC, MP3 y otros formatos; las entradas estereo se promedian a mono antes del procesamiento.
- Inferencia en CPU, GPU (CUDA, DirectML, CoreML) y navegador (WebGPU y WASM).
- Script de inferencia independiente en NumPy/ONNX Runtime sin PyTorch.
- No soporta tool calling, agentes, vision ni audio de entrada distinto de la propia senal mono.

## Casos de uso

- Restauracion de grabaciones mono para publicacion: convertir maquetas o archivos historicos mono en versiones estereo sin perder el centro de la mezcla, adecuado por su bajo coste computacional y su preservacion de la compatibilidad mono.
- Produccion musical en local: un ingeniero puede procesar una pista mono en su portatil con DirectML o CUDA a velocidades de 56-60x tiempo real en una RX 6600, integrando el modelo en su flujo de trabajo sin depender de la nube.
- Herramientas web de audio: al ejecutarse en WebGPU/WASM en el navegador, permite ofrecer conversion mono a estereo directamente en una pagina sin subir el audio a un servidor, lo que reduce latencia y mejora la privacidad.
- Preprocesado para pipelines de streaming o podcast: ampliar la imagen estereo de contenido hablado o musical grabado en mono antes de la emision, manteniendo la inteligibilidad de la voz al centrarla.
- Aplicaciones moviles: el paquete FP16 de 21,9 MB y su soporte CoreML permiten integrar la conversion en apps de edicion de audio en dispositivos, con velocidades de 2,9-4,2x tiempo real en un movil de gama media.
- Archivo y digitalizacion: procesar lotes de grabaciones mono en servidores CPU (3,6x tiempo real en un i5-12400) para generar versiones estereo de catalogos musicales o fonotecas.
- Videojuegos y realidad virtual: generar contenido estereo a partir de fuentes mono en tiempo de ejecucion o en el pipeline de assets, gracias al modelo ligero y a la inferencia rapida en GPU.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad objetiva (como metricas MUSHRA, PEAQ o MOS). Si publica mediciones de velocidad sobre una cancion de 4 minutos (244 s):

| Runtime | Dispositivo | Precision | Velocidad | Tiempo |
|---|---|---|---|---|
| Python - DirectML GPU | AMD RX 6600 | FP16 | aprox. 56-60x tiempo real | aprox. 4,1-4,3 s |
| Python - CPU | Intel i5-12400 | FP16 | aprox. 3,6x tiempo real | aprox. 67 s |
| Navegador - WebGPU | AMD RX 6600 (escritorio) | FP16 | aprox. 19-21x tiempo real | aprox. 11,5-14 s |
| Navegador - WebGPU | Oppo K13 Turbo (movil) | FP16 | aprox. 4,2x tiempo real | aprox. 58 s |
| Navegador - WebGPU | Oppo K13 Turbo (movil) | FP32 | aprox. 2,9x tiempo real | aprox. 85 s |

No se han publicado resultados de benchmarks de calidad de audio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo FP16 ocupa 21,9 MB y el FP32 43,7 MB, por lo que cualquier GPU con unos pocos cientos de MB libres es suficiente.
- GPU recomendadas: cualquier GPU moderna; el autor ha probado una AMD RX 6600 con DirectML. Tambien son validas GPUs NVIDIA con CUDA, Apple con CoreML e Intel con DirectML.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en CPU sin problema; el cuello de botella es el procesamiento STFT, no la memoria.
- Opciones de despliegue: onnxruntime (CPU), onnxruntime-gpu (CUDA), onnxruntime-directml (Windows), CoreML y WebGPU/WASM en navegador. Incluye infer.py como script de referencia.
- Latencia y throughput: medidos en la tabla anterior; en GPU de escritorio por encima de 50x tiempo real en Python y cerca de 20x en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDXNet Mono-to-Stereo (este) | 10,92 M | U-Net TFC-TDF sobre STFT, panning consciente | ONNX FP16/FP32 | MIT | Hugging Face, Space web |
| Modelos de separacion MDXNet | no disponible | Separacion de fuentes (stems) | ONNX/PyTorch | variable | Comunidad |
| Herramientas DAW de upmixing estereo | no disponible | Procesado DSP heuristico | plugin | comercial | Comercial |

No se dispone en la informacion proporcionada de resultados comparativos con alternativas de mono a estereo basadas en aprendizaje profundo, por lo que la comparacion cuantitativa de calidad no esta disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones subjetivas (MOS, MUSHRA) ni objetivas de calidad estereo; el rendimiento percibido no esta validado de forma independiente.
- El modelo esta entrenado y etiquetado para ingles, aunque al operar sobre audio la dependencia idiomatica es limitada; no se documenta el comportamiento con voces en otros idiomas.
- Riesgo de artefactos en material con contenido espectral extremo o transitorios muy marcados; no se documentan casos de fallo.
- La entrada estereo se promedia a mono, por lo que no conserva informacion estereo original.
- Procesa por fragmentos de aproximadamente 5,92 segundos; posibles discontinuidades en las uniones no estan documentadas.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el resultado en el dominio de aplicacion antes de produccion.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufkasim/mdxnet-mono-to-stereo
- Demo en el navegador (Space): https://huggingface.co/spaces/yusufkasim/mdxnet-mono-to-stereo
