# Younicorn/opus-mt_tiny_fra-eng-ONNX

## Resumen

`Younicorn/opus-mt_tiny_fra-eng-ONNX` es un paquete de grafos ONNX derivado de `Helsinki-NLP/opus-mt_tiny_fra-eng`, un modelo de traduccion automatica neuronal de la familia Marian entrenado para traducir de frances a ingles. Lo publica el usuario de Hugging Face Younicorn el 12 de diciembre de 2026 y lo actualiza el 31 de diciembre de 2026, con licencia Apache 2.0 y una libreria declarada `onnx`.

El valor del repositorio no esta en el modelo base, sino en la conversion a ONNX y en la oferta de multiples precisiones en un unico repositorio: fp32, fp16, int16, int8, q8, q4 y mxfp4, con los pesos externos en ficheros `*.onnx_data`. Esto permite desplegar el traductor con ONNX Runtime en Python, C++, C#, en el navegador via onnxruntime-web (WebGPU o WASM), en TensorRT, NPU/WebNN, y en CPU o GPU sin reentrenar nada.

Es relevante ahora porque ofrece una via de inferencia local y ligera (el grafo cuantizado mas pequeno ocupa 34 MB) para un caso de uso muy concreto y acotado como es la traduccion frances-ingles, con datos medidos de fidelidad, velocidad y memoria sobre un RTX 4070 Ti y un Intel i7-8700K, lo que facilita evaluar rapidamente el compromiso entre calidad y recursos. El repositorio completo ocupa 1.8 GB porque agrupa todos los grafos y sus pesos externos en una sola publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (ONNX, exportado de Helsinki-NLP/opus-mt_tiny_fra-eng) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), q4 (4-bit weights + computo float32), mxfp4 (4-bit float, bloques de 32, MXFP4) |
| Idiomas soportados | frances e ingles (segun tags y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder estandar de traduccion automatica neuronal desarrollado por el proyecto Helsinki-NLP/OPUS. Tal como se exporta en este repositorio, cada componente del modelo se publica como un grafo ONNX independiente (`onnx/{component}_{precision}.onnx`) acompanado de sus pesos externos (`*.onnx_data`), de modo que el runtime carga el grafo y el fichero de pesos correspondiente; hay ademas un decodificador fusionado y una pareja decodificador-partido documentada como alternativa de carga.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, la aplicacion de RLHF/DPO ni innovaciones tecnicas del modelo base. La prensa de este repositorio es de conversion y cuantizacion: el autor elimina las variantes que perdieron calidad o no aportaron nada y publica tambien el grafo fp32 de referencia. Las precisiones estan documentadas con fidelidad medida como similitud coseno de las salidas respecto al grafo fp32 (1 = identico): fp16 con 1.000, int16 con 1.000, int8 con 0.997, q8 con 0.995, q4 con 0.951 y mxfp4 con 0.946.

## Capacidades

- Traduccion automatica frances a ingles, segun el pipeline `translation` y los idiomas declarados (en, fr).
- Inferencia en ONNX Runtime desde Python, C++, C#, y en el navegador via onnxruntime-web.
- Ejecucion en GPU (CUDA), CPU, WebGPU, WASM, NPU, WebNN y TensorRT segun la precision elegida.
- Soporte de cuantizacion mixta y dinamica: int8 estatico W8A8, q8 dinamico, q4 con computo float32, mxfp4 con bloques de 32 y float16 decodificado.
- Decodificacion con fidelidad documentada frente a la referencia fp32 para cada precision.
- Uso de decodificador fusionado o partido, segun el coste de memoria y el modo de carga.
- No se documentan capacidades de razonamiento, generacion de codigo, herramientas, agentes, vision ni audio; el modelo esta orientado exclusivamente a la traduccion.

## Casos de uso

- Traduccion local de textos franceses en aplicacion de escritorio: con la variante q8 (34 MB, 121 runs/s en CPU i7-8700K, 54 MB de memoria) o int8 (55 MB, 105.7 runs/s en CPU, 135 MB) se puede integrar un traductor frances-ingles en una app de escritorio sin GPU ni nube, cargando el grafo ONNX en ONNX Runtime.
- Traduccion en el navegador via WebGPU o WASM: exponiendo la variante fp16 (68 MB, fidelidad 1.000) o fp32 (135 MB) con onnxruntime-web 1.30 o posterior en WebGPU, el usuario puede traducir frances a ingles en cliente sin enviar el texto a un servidor.
- Preprocesado de corpus multilingues en pipelines de datos: la variante int8 o q8 permite normalizar al ingles grandes volumenes de texto frances a alta tasa (entre 105 y 121 runs/s en CPU) en un nodo de datos, con calidad coseno 0.995-0.997 respecto al modelo en fp32.
- Despliegue de bajo consumo en dispositivos con NPU o WebNN: la variante int16 (128 MB, fidelidad 1.000) esta pensada para NPU, CPU, WebNN y WASM, y la int8 para NPU y TensorRT, lo que encaja en flujos de traduccion en hardware restringido.
- Integracion en aplicaciones .NET o C++ con ONNX Runtime: al exportarse en ONNX, el modelo se carga sin dependencias de Python, por ejemplo para anadir traduccion frances-ingles a un servicio o plugin en C# o C++ con el decodificador fusionado.
- Traduccion en tiempo real de subtitulos o chat en un entorno local con GPU: la variante fp16 alcanza 81.6 runs/s en un RTX 4070 Ti con 329 MB de proceso, apta para traducir turnos cortos de conversacion ingles-frances a baja latencia.
- Evaluacion rapida de arquitecturas de cuantizacion: el paquete sirve como banco de pruebas para medir fidelidad (0.946-1.000) y velocidad de fp32, fp16, int16, int8, q8, q4 y mxfp4 en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (BLEU, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones propias de fidelidad, velocidad y memoria de las precisiones ONNX sobre un NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno frente a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 78.3 runs/s (GPU) | 393 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1.000 | 81.6 runs/s (GPU) | 329 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1.000 | no medido | no medido |
| int8 | 55 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.997 | 105.7 runs/s (CPU) | 135 MB |
| q8 | 34 MB | CPU, WASM | 0.995 | 121.0 runs/s | 54 MB |
| q4 | 76 MB | CPU, WASM | 0.951 | 73.7 runs/s | 94 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0.946 | no medido | no medido |

Notas del autor sobre estas mediciones: "una ejecucion" es una llamada a cada componente sobre entradas grabadas; la memoria es la que ocupa el proceso en carga ligera y puede crecer con lotes mayores o con el pool por defecto de ONNX Runtime; los huecos vacios indican que no se midio en las condiciones de esa precision. Para mxfp4, ONNX Runtime 1.29 no tiene kernel que compute float de 4 bits en la maquina de pruebas, por lo que la calidad se midio decodificando los mismos pesos a float16, sin datos de velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra de VRAM; la memoria de proceso medida es 393 MB en fp32, 329 MB en fp16, 135 MB en int8, 94 MB en q4 y 54 MB en q8 (en carga ligera).
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; no se documentan H100, A100 u otras GPU. mxfp4 esta pensado para GPU con computo FP4 y soporte en TensorRT.
- Cabe en GPU de consumo: si, el modelo base es pequeno (grafo fp32 de 135 MB y fp16 de 68 MB), por lo que cabe en cualquier GPU de consumo; las pruebas se hicieron en una RTX 4070 Ti.
- Ejecucion en CPU: las variantes int8, q8 y q4 se midieron en un Intel i7-8700K; q8 llega a 121.0 runs/s y int8 a 105.7 runs/s. int16 y q8/q4 estan indicadas para WASM, y int8/q4 para WebNN.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; onnxruntime-web 1.30 o posterior para WebGPU y WASM; TensorRT para int8 y mxfp4; NPU y WebNN (int16, int8).
- Latencia y throughput estimados: 78.3 runs/s (fp32, GPU), 81.6 runs/s (fp16, GPU), 105.7 runs/s (int8, CPU), 121.0 runs/s (q8, CPU) y 73.7 runs/s (q4, CPU), entendiendo "run" como una llamada a cada componente sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_fra-eng-ONNX | Marian fra->eng, ONNX con 7 precisiones | 34 MB (q8) a 135 MB (fp32) por grafo; repo de 1.8 GB | no disponible | apache-2.0 | Hugging Face, 113 descargas |
| Helsinki-NLP/opus-mt_tiny_fra-eng | Marian fra->eng original (pesos de referencia) | no disponible | no disponible | apache-2.0 | Hugging Face, modelo base |
| Otras variantes Marian/ONNX del proyecto OPUS | Marian fra->eng en otros repositorios | no disponible | no disponible | apache-2.0 | no disponible en esta informacion |

No se dispone de datos de rendimiento (BLEU u otros) del modelo base ni de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa de calidad no esta disponible.

## Limitaciones y advertencias

- El modelo traduce unicamente frances a ingles; no se documentan otros pares de idiomas ni traduccion inversa.
- No se han publicado metricas de calidad de traduccion (BLEU, COMET u otras); la fidelidad reportada mide solo la similitud de la salida cuantizada respecto a fp32, no la calidad respecto a traducciones humanas.
- La precision q4 presenta fidelidad 0.951 y mxfp4 0.946 frente a fp32, lo que implica una degradacion de calidad apreciable frente a fp16/int16 (1.000) e int8 (0.997).
- mxfp4 no tiene datos de velocidad ni memoria porque ONNX Runtime 1.29 no dispone de kernel de computo FP4 en la maquina de pruebas; su calidad se midio decodificando a float16.
- En el navegador, la importacion estandar `onnxruntime-web` usa un proveedor WebGPU antiguo donde algunos grafos fp16 producen salidas incorrectas; hay que importar `onnxruntime-web/webgpu` con version 1.30 o posterior.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos, riesgo de alucinacion, longitud de contexto ni limites de idioma concretos; estos datos no estan disponibles.
- La licencia apache-2.0 permite uso comercial, pero se debe respetar la licencia del modelo base Helsinki-NLP/opus-mt_tiny_fra-eng, tambien apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
- ONNX Runtime: no disponible en la informacion proporcionada
- onnxruntime-web: no disponible en la informacion proporcionada
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada
