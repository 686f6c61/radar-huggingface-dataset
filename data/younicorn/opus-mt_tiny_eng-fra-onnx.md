# Younicorn/opus-mt_tiny_eng-fra-ONNX

## Resumen

`Younicorn/opus-mt_tiny_eng-fra-ONNX` es una distribucion en formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt_tiny_eng-fra`, un modelo Marian de traduccion de ingles a frances. El repositorio agrupa en un solo paquete todas las precisiones convertidas (fp32, fp16, int16, int8, q8, q4 y mxfp4), junto con sus pesos externos, de modo que cualquier aplicacion cliente de ONNX Runtime puede cargarlas directamente en Python, C++, C#, en el navegador con WebGPU o WASM.

El modelo resuelve la tarea de traduccion neuronal ingles-frances en entornos con recursos limitados. Su interes practico esta en la variedad de precisiones: la version `q8` ocupa 34 MB y alcanza 107,7 ejecuciones por segundo en CPU, mientras que la version en coma flotante `fp32` ocupa 135 MB y obtiene 79,8 ejecuciones por segundo en GPU, con una fidelidad cosenoidal practicamente identica (1,000) en `fp16`, `int16` e `int8` respecto al grafo float32 de referencia.

El repositorio fue publicado por el usuario Younicorn bajo licencia Apache 2.0 y registra 113 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q4 (pesos 4 bits), mxfp4 (4 bits en bloques de 32) |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, una arquitectura encoder-decoder transformer orientada a traduccion automatica, migrada al formato ONNX por el autor. El repositorio no aporta detalles sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni sobre el corpus y el volumen de tokens de entrenamiento. Tampoco se documenta si el modelo original empleo tecnicas de alineacion por preferencias (RLHF o DPO).

La innovacion del paquete es la ingenieria de cuantizacion y despliegue: cada componente del grafo (encoder, decoder y el par bifurcado) se publica en siete precisiones con nombres estandarizados `onnx/{component}_{precision}.onnx`. El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. En el caso de `mxfp4`, los pesos emplean bloques de 32 con una escala compartida (OCP Microscaling) y estan pensados para GPUs con computo FP4 nativo.

## Capacidades

- Traduccion automatica de texto de ingles a frances mediante la tarea `translation`.
- Ejecucion en ONNX Runtime en Python, C++, C# y en el navegador a traves de onnxruntime-web 1.30 o posterior.
- Aceleracion por proveedor de ejecucion: CUDA en GPU, CPU, WebGPU (con `onnxruntime-web/webgpu`), WASM, WebNN, NPU y TensorRT segun la precision.
- Paquete multimodal de precisiones en un mismo repositorio para elegir por compromiso entre tamano, fidelidad y velocidad.
- No se documentan capacidades de generacion general de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Traduccion en el navegador sin backend: con `onnxruntime-web` 1.30 o superior y el proveedor WebGPU, la version `fp16` (68 MB) puede cargarse y ejecutarse en el cliente, sin enviar texto a un servidor externo.
- Servicio de traduccion de bajo consumo en CPU: la version `q8` (34 MB, 55 MB de memoria) rinde 107,7 ejecuciones por segundo, adecuada para aplicar cupones, notificaciones o tickets en ingles a idioma frances en varios hilos.
- Traduccion en dispositivos perimetrales: `int16` e `int8` estan orientados a NPU, WebNN y TensorRT, apropiados para telefonos, equipos de escritorio con NPU o sistemas embebidos.
- Procesamiento por lotes de textos breves: el grafo ONNX admite lotes configurables; procesar listas de titulos, productos o descripciones tecnicas en ingles recortando a la salida en frances.
- Traduccion en aplicaciones de escritorio o plugins de C#/C++: cualquiera de las precisiones puede incrustarse sin dependencias de frameworks de aprendizaje profundo, lo que simplifica la distribucion offline.
- Aplicaciones con requisitos de bajo consumo de memoria: `q8` y `mxfp4` ocuparon menos de 100 MB de memoria en las pruebas del autor, utiles para entornos con presupuesto de RAM restringido.
- Traduccion en flujos de microservicios: integrar el grafo en un proceso que reciba texto via HTTP y devuelva la traduccion con un unico bucle de inferencia en ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (BLEU, MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta metricas de despliegue medidas en una NVIDIA RTX 4070 Ti (12 GB) y en un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 79,8 ejec/s (GPU) | 393 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1,000 | 82,0 ejec/s (GPU) | 329 MB |
| int16 | 55 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 55 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 104,1 ejec/s (CPU) | 136 MB |
| q8 | 34 MB | CPU, WASM | 0,997 | 107,7 ejec/s | 55 MB |
| q4 | 76 MB | CPU, WASM | 0,968 | 65,8 ejec/s | 94 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0,964 | no medido | no medido |

Una "ejecucion" se define como una llamada a cada componente del grafo con entradas registradas. La fidelidad se calcula como similitud cosenoidal frente al grafo float32 en entradas reales. No hay datos de calidad traducida (BLEU o chrF).

## Requisitos de hardware

- VRAM estimada: el mayor consumo medido es 393 MB en `fp32` y 329 MB en `fp16` con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el uso.
- Memoria en CPU: entre 55 MB (`q8`) y 136 MB (`int8`) segun precision; los graficos `fp32` y `fp16` requieren tambien cientos de megabytes.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la placa de pruebas del autor; al ser modelos por debajo de 200 MB cualquier GPU consumer GTX o RTX, o incluso graficos integrados con WebGPU, deberia poder alojarlos. Los graficos `mxfp4` estan pensados para GPUs con computo FP4 nativo y `int8` para TensorRT o NPU.
- Cabe en GPU consumer: si, con cualquier GPU con CUDA o WebGPU. Tambien cabe en CPU y en ordenadores de escritorio con NPU mediante WebNN.
- Opciones de despliegue: ONNX Runtime 1.29 (C++, C#, Python y WebGPU) y onnxruntime-web 1.30 o posterior para WebGPU y WASM; TensorRT para `int8` y `mxfp4`; WebNN para `int16`.
- Latencia y throughput: en las pruebas del autor se obtienen entre 65,8 y 107,7 ejecuciones por segundo segun precision y ejecucion en GPU o CPU; el autor no publica latencias por token ni numero de tokens traducidos por ejecucion.
- En el navegador, el importe `onnxruntime-web/webgpu` (1.30+) es obligatorio para determinados grafos `fp16` en WebGPU; el importe antiguo `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_eng-fra-ONNX | no disponible | no disponible | sin BLEU publicado | Apache 2.0 | ONNX, 7 precisiones |
| Helsinki-NLP/opus-mt_tiny_eng-fra | no disponible | no disponible | modelo base del anterior | Apache 2.0 | pesos originales Marian, no ONNX |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | sin datos | Apache 2.0 | modelos Marian estandar de OPUS-MT, sin cuantizaciones ONNX |

No se dispone de datos cuantitativos de calidad para una comparativa mas detallada entre estas opciones.

## Limitaciones y advertencias

- La model card no aporta datos de sesgos; al ser un modelo OPUS-MT entrenado mayoritariamente con corpus paralelos, es previsible sesgo de genero y de dominio propio de los datos de origen. No hay validacion publicada en este repositorio.
- Riesgo de alucinacion en traduccion descuidada o de baja calidad: no hay evaluacion BLEU ni revision humana publicada para estas cuantizaciones.
- Solo soporta la direccion ingles a frances; no documenta capacidad multilingue adicional.
- La cuantizacion `q4` (fidelidad 0,968) y `mxfp4` (0,964) introducen degradacion observable respecto al grafo float32; se recomienda medir la calidad antes de usarlas en produccion.
- `mxfp4` dejo de medirse en velocidad y memoria con ONNX Runtime 1.29 por falta de kernel de computo FP4 en la maquina de pruebas; la fidelidad se evaluo decodificando los mismos pesos a float16.
- La licencia Apache 2.0 del paquete corresponde a la del modelo de Helsinki-NLP; conviene revisar condiciones adicionales si el uso comercial es masivo y se necesita atribucion.
- Como modelo originalmente publico, el uso de la version `int8` en TensorRT y la de `mxfp4` en GPU FP4 requieren hardware y versiones de runtime especificos.
- La libreria `onnxruntime-web` anterior al proveedor WebGPU nuevo puede producir salidas incorrectas con algunos grafos `fp16`; es una advertencia explicita del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU y WASM): https://www.npmjs.com/package/onnxruntime-web
