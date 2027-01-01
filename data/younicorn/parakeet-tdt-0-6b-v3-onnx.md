# Younicorn/parakeet-tdt-0.6b-v3-ONNX

## Resumen

`Younicorn/parakeet-tdt-0.6b-v3-ONNX` es la conversion a formato ONNX del modelo de reconocimiento automatico del habla `nvidia/parakeet-tdt-0.6b-v3`, elaborada por el usuario Younicorn. Se trata de un modelo de tipo Transducer (TDT, Token-and-Duration Transducer) con encoder FastConformer de aproximadamente 0,6 mil millones de parametros, orientado a transcripcion de audio en 25 idiomas europeos.

El repositorio publica todos los grafos ONNX organizados como `onnx/{componente}_{precision}.onnx`, con pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime —Python, C++, C#, transformers.js— puede cargarlos directamente, incluido el navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o superior.

Su relevancia practica reside en la bateria de precisiones cuantizadas: fp16, q8f16, int16, int8, q4f16 y q4, con tamanos desde 488 MB (q4f16) hasta 1.255 MB (fp16) y fidelidad frente al grafo float32 de referencia entre 0,950 y 1,000. Esto permite desplegar ASR de calidad en portatiles, moviles, NPUs y navegadores sin GPU dedicada. El repositorio ocupa 8,1 GB porque contiene todas las variantes y componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT con encoder FastConformer (Conformer) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8-bit pesos, computo fp16), int16 (A16W8), int8 (W8A8 estatico), q4f16 (4-bit pesos, computo fp16), q4 (4-bit pesos, computo fp32) |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Plataformas | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.255 MB | GPU, CPU, WebGPU, WASM | 1,000 | 3,4 runs/s (GPU) | 1.681 MB |
| q8f16 | 755 MB | GPU, CPU, WebGPU, WASM | 0,999 | 3,4 runs/s (GPU) | 1.203 MB |
| int16 | 895 MB | NPU, CPU, WebNN, WASM | 0,998 | no disponible | no disponible |
| int8 | 895 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,975 | 2,8 runs/s (CPU) | 932 MB |
| q4f16 | 488 MB | GPU, CPU, WebGPU, WASM | 0,964 | 3,5 runs/s (GPU) | 949 MB |
| q4 | 657 MB | CPU, WASM | 0,950 | 2,2 runs/s | 691 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `nvidia/parakeet-tdt-0.6b-v3`, un sistema de reconocimiento del habla de la familia Parakeet de NVIDIA NeMo. Combina un encoder FastConformer (una variante de Conformer con downsampleo de la secuencia de entrada, lo que reduce el coste de atencion) con un decodificador de tipo Transducer TDT, que predice conjuntamente tokens y su duracion. Este esquema elimina la necesidad de decodificacion con modelo de lenguaje externo y suele ofrecer buen rendimiento en inferencia en streaming o por lotes.

La conversion a ONNX separa el modelo en componentes independientes (encoder, predictor y joiner, con decodificador unificado o en par separado) y los exporta en cada precision. El autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas, y que los grafos float32, usados como referencia, no se publican. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni otros detalles de entrenamiento en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos (incluidos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, checo, russo y ucraniano).
- Transcripcion de audio mediante pipeline `automatic-speech-recognition` con salida de tokens y duraciones (TDT).
- Extraccion de caracteristicas de audio (`feature-extraction`, etiqueta declarada en el repositorio).
- Ejecucion en multiples entornos: Python, C++, C#, transformers.js, navegador (WebGPU y WASM) y aceleradores NPU con ONNX Runtime.
- Cuantizacion seleccionable segun el compromiso entre fidelidad (hasta 1,000 con fp16) y tamano (hasta 488 MB con q4f16).
- No se mencionan soporte de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en multiples idiomas: el modelo transcribe audio en cualquiera de sus 25 idiomas con un unico grafo, lo que simplifica el pipeline frente a mantener un modelo por idioma.
- Subtitulado y doblaje de video: la variante fp16 o q8f16 (fidelidad 1,000 y 0,999) permite generar transcripciones de alta fidelidad en local con GPU de gama media.
- Asistentes de voz en el navegador: la variante q4f16 (488 MB) o fp16 pueden ejecutarse con onnxruntime-web 1.30+ en WebGPU o WASM, habilitando transcripcion sin enviar audio a la nube.
- Aplicaciones de escritorio sin conexion: q4 (657 MB, 2,2 runs/s) o int8 (932 MB de memoria, 2,8 runs/s en CPU) permiten ASR en portatiles sin GPU dedicada.
- Despliegue en dispositivos con NPU: las variantes int16 (A16W8) e int8 (W8A8) estan pensadas para NPU, WebNN y TensorRT, utiles en moviles y edge computing.
- Procesamiento por lotes de archivos de audio en servidores CPU: la variante q4 con 691 MB de memoria y 2,2 runs/s sirve para transcripcion asincrona de archivos encolados.
- Accesibilidad y transcripcion de contenidos educativos: al cubrir espanol, ingles, frances, aleman, italiano, polaco, rumano y otros 18 idiomas, puede emplearse como motor unico en plataformas multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica metricas de fidelidad y velocidad de las conversiones ONNX (ver tabla en especificaciones tecnicas), que reflejan la perdida de calidad respecto al grafo float32 y el rendimiento en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM estimada: segun el autor, el proceso emplea 1.681 MB de memoria con fp16, 1.203 MB con q8f16, 949 MB con q4f16, 932 MB con int8 y 691 MB con q4 en carga ligera; memorias mayores con lotes grandes o el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor valida con una NVIDIA RTX 4070 Ti (12 GB); no indica modelos A100, H100 ni otros.
- Cabe en GPU de consumo: si, con holgura, incluso en tarjetas con 2-4 GB de VRAM en las variantes q4f16, q4 o int8.
- CPU: validado con Intel i7-8700K; las variantes int8 y q4 estan optimizadas para CPU (2,8 y 2,2 runs/s respectivamente).
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; onnxruntime-web 1.30 o superior para WebGPU y WASM; NPU y WebNN con int16 e int8; TensorRT con int8.
- Latencia y throughput: 3,4 runs/s en GPU con fp16 y q8f16, 3,5 runs/s con q4f16, 2,8 runs/s en CPU con int8 y 2,2 runs/s con q4 (una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| `Younicorn/parakeet-tdt-0.6b-v3-ONNX` | 0,6 B | 25 | ONNX (fp16, q8f16, int16, int8, q4f16, q4) | cc-by-4.0 | Conversion cuantizada con resultados comparados por precision |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | 25 | NeMo / PyTorch (pesos originales) | cc-by-4.0 | Modelo base sin conversion ONNX; requiere NeMo o transformers segun soporte |
| `openai/whisper-large-v3` | 1,55 B | ~99 | Safetensors, CTranslate2, GGUF (comunidad) | MIT | Alternativa ampliamente extendida; no se dispone de metricas comparativas en esta ficha |
| `openai/whisper-base` / `whisper-small` | 74 M / 244 M | ~99 | Safetensors, CTranslate2 | MIT | Modelos mucho mas pequenos y con menor precision tipica; no se dispone de metricas comparativas en esta ficha |

No se dispone de datos de benchmarks comparativos oficiales en la informacion proporcionada; la comparativa se limita a parametros, idiomas, formatos y licencia.

## Limitaciones y advertencias

- Fidelidad reducida en las variantes mas agresivas: q4 baja a 0,950 y q4f16 a 0,964 respecto al grafo float32; en aplicaciones sensibles a errores de transcripcion conviene usar fp16 o q8f16 (0,999-1,000).
- Los grafos float32 no estan publicados, por lo que no existe una variante exacta de referencia en el repositorio.
- Sin datos de sesgo, tasa de error por idioma ni rendimiento en audio con ruido, acentos o dominios tecnicos.
- El modelo cubre 25 idiomas europeos; no se indica soporte para otros idiomas ni capacidad de cambio de idioma en el mismo audio.
- En el navegador, la importacion simple de `onnxruntime-web` emplea el proveedor WebGPU antiguo: las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- El repositorio pesa 8,1 GB porque incluye todas las precisiones; en produccion conviene descargar unicamente los archivos de la variante elegida.
- Licencia cc-by-4.0: permite uso comercial con atribucion al autor del modelo base (NVIDIA) y al autor de la conversion, pero no es una licencia de dominio publico ni MIT; revisar los terminos antes de redistribuir en productos empaquetados.
- El rendimiento medido corresponde a un hardware concreto (RTX 4070 Ti y i7-8700K); puede variar en otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-tdt-0.6b-v3-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
