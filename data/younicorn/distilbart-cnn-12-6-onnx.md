# Younicorn/distilbart-cnn-12-6-ONNX

## Resumen

`Younicorn/distilbart-cnn-12-6-ONNX` es una conversion a formato ONNX del modelo `sshleifer/distilbart-cnn-12-6`, un modelo de resumen abstractivo en ingles derivado de BART-large mediante destilacion (arquitectura encoder-decoder de tipo transformer). El repositorio publica grafos ONNX en varias precisiones (`fp16`, `fp8`, `int16` y `q4f16`) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch.

Su relevancia practica esta en la portabilidad y el despliegue ligero: la variante `q4f16` ocupa 382 MB y la `fp16` 817 MB, lo que permite ejecutar resumen en GPU de consumo, CPU, WebGPU y WASM, con una fidelidad respecto al grafo float32 de referencia de 0,994 en `fp8` y 0,998 en `int16`. El modelo base esta bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

El repositorio tiene un tamano total de 5,7 GB porque agrupa todas las precisiones en un unico lugar; el autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y que los grafos float32 de referencia no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART destilado, distilbart-cnn-12-6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4 bits, computo float16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Modelo base | sshleifer/distilbart-cnn-12-6 |
| Pipeline | summarization (text2text-generation) |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es una destilacion de BART-large (distilbart-cnn-12-6) con arquitectura transformer encoder-decoder, pensada para generacion de texto condicionada y, en particular, para resumen abstractivo. La ficha del autor no detalla el numero de parametros, la composicion del dataset de destilacion ni el proceso de entrenamiento (no se indica RLHF, DPO ni datos de preentrenamiento); esos datos corresponden al modelo base `sshleifer/distilbart-cnn-12-6` y no se reproducen aqui.

La innovacion tecnica del repositorio es la publicacion de grafos ONNX en cuatro precisiones en un mismo lugar, con pesos externos al lado de cada grafo. El autor mide la fidelidad como similitud coseno de las salidas frente al grafo float32 sobre entradas reales: 0,994 para `fp8` y 0,998 para `int16`. Las precisiones `fp16` y `q4f16` se evaluan con ROUGE-L sobre cnn-dailymail (32,04 % y 32,08 % respectivamente). Para navegador, el autor advierte que WebGPU requiere `onnxruntime-web` 1.30 o superior importando `onnxruntime-web/webgpu`; con el import plano de `onnxruntime-web` algunos grafos `fp16` dan salidas incorrectas.

## Capacidades

- Generacion de texto y resumen abstractivo en ingles (pipeline `summarization`).
- Salida de resumenes condicionada a un texto de entrada largo (text2text-generation).
- Ejecucion en multiples backends: Python, C++, C#, transformers.js, WebGPU y WASM via ONNX Runtime.
- Soporte de cuantizacion a 4 y 8 bits para despliegue en entornos con memoria limitada.
- Capacidades multilingues: no disponibles; solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Resumen de articulos de noticias en un servicio web: el modelo base esta ajustado sobre cnn-dailymail y la variante `fp16` procesa 2,2 articulos/s en una RTX 4070 Ti, adecuado para un endpoint de resumen por lotes.
- Resumen en el navegador sin backend: la variante `q4f16` (382 MB) puede ejecutarse con `onnxruntime-web` y WebGPU, permitiendo resumir texto en cliente sin enviar datos a un servidor.
- Resumen en dispositivos de borde o CPU: la variante `int16` (1.077 MB) esta pensada para NPU, CPU, WebNN y WASM, util en entornos sin GPU.
- Integracion en pipelines C++ o C#: al ser grafos ONNX con pesos externos, se cargan directamente en aplicaciones de escritorio o servicios nativos sin dependencia de PyTorch.
- Resumen de documentos largos en procesos por lotes: el modelo encoder-decoder acepta entradas de texto y genera resumenes; el throughput medido (2,2 a 2,6 articulos/s en GPU) permite procesar volumenes moderados en una sola GPU de consumo.
- Prototipado rapido de funcionalidades de resumen: el repo agrupa todas las precisiones, lo que facilita comparar calidad y velocidad (`fp16` frente a `q4f16`) antes de fijar una variante en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 817 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail ROUGE-L 32,04 % | 2,2 articulos/s (GPU) | 1.061 MB |
| fp8 | 615 MB | TensorRT, CUDA | fidelidad a float32: 0,994 | 2,2 articulos/s | 869 MB |
| int16 | 1.077 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,998 | no disponible | no disponible |
| q4f16 | 382 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail ROUGE-L 32,08 % | 2,6 articulos/s (GPU) | 841 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; las celdas vacias no se midieron en las condiciones de esa precision. La memoria es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 841 MB para `q4f16`, 869 MB para `fp8` y 1.061 MB para `fp16` en carga ligera (medido en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con CUDA para `fp16`/`fp8` (TensorRT para `fp8`); el autor midio en RTX 4070 Ti de 12 GB.
- GPU de consumo: si, cabe holgadamente en tarjetas de 8 GB o menos; la variante `q4f16` es la mas ligera.
- CPU: `fp16`, `int16` y `q4f16` pueden ejecutarse en CPU; `int16` esta orientada a NPU, CPU, WebNN y WASM.
- Navegador: WebGPU y WASM con `onnxruntime-web` 1.30 o superior.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para `fp8`.
- Latencia y throughput: 2,2 articulos/s en GPU para `fp16` y `fp8`; 2,6 articulos/s para `q4f16` (RTX 4070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-cnn-12-6-ONNX | no disponible | no disponible | ROUGE-L 32,04 % (fp16, cnn-dailymail) | Apache 2.0 | ONNX, 4 precisiones |
| sshleifer/distilbart-cnn-12-6 | no disponible | no disponible | referencia del anterior | Apache 2.0 | PyTorch/transformers |
| Otros modelos de resumen en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Es un modelo de resumen: no esta disenado para tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion inherente a los modelos generativos de resumen abstractivo; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto: no disponible; el modelo base tiene un limite de entrada que no se detalla en la ficha.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base.
- En navegador, con el import plano de `onnxruntime-web` algunos grafos `fp16` producen salidas incorrectas; es necesario `onnxruntime-web` 1.30 o superior con `onnxruntime-web/webgpu`.
- Los grafos float32 de referencia no se publican; la fidelidad de las variantes cuantizadas se mide frente a ellos pero no son reproducibles por el usuario.
- El repo ocupa 5,7 GB por agrupar todas las precisiones; en produccion conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbart-cnn-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
