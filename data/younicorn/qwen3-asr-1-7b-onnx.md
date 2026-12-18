# Younicorn/Qwen3-ASR-1.7B-ONNX

## Resumen

Younicorn/Qwen3-ASR-1.7B-ONNX es una coleccion de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B-hf, publicado por el usuario Younicorn. El repositorio empaqueta varias precisiones (fp16, yd-q8mf16, q8f16 y q4f16) en un unico espacio, con pesos externos en archivos `*.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base es un ASR de 1.7B parametros de la familia Qwen3, orientado a transcripcion multilingue en 30 idiomas, incluyendo castellano, ingles, chino, arabe, hindi, japones, coreano y variantes como el cantonés. La relevancia de esta variante ONNX radica en que permite ejecutar el modelo en GPU, CPU y navegador (WebGPU y WASM) con ONNX Runtime 1.30 o superior, reduciendo el peso de 4,7 GB en fp16 a 2,2 GB en q4f16 con una fidelidad de 0,904 respecto al grafo float32 de referencia.

El repositorio ocupa 18,7 GB e incluye todas las precisiones y componentes, lo que facilita el despliegue en entornos sin PyTorch y en aplicaciones web del lado del cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3, orientado a ASR) |
| Parametros totales | 1.7B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8mf16 (8.4 bits de media), q8f16 (8 bits), q4f16 (4 bits) |
| Idiomas soportados | 30: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card de esta variante no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Lo unico que se indica es que se trata de grafos ONNX exportados de Qwen/Qwen3-ASR-1.7B-hf, con un grafo float32 de referencia (no publicado) a partir del cual se generan las precisiones cuantizadas.

La innovacion principal de esta publicacion es la cuantizacion "Youni Dynamic" (`yd-q8mf16`), que promedia 8,4 bits con computo en float16 y alcanza una fidelidad de 0,999 respecto al float32, con un tamano de 2.534 MB. Las variantes q8f16 y q4f16 emplean pesos de 8 y 4 bits con computo float16 y fidelidades de 0,998 y 0,904 respectivamente. Las variantes que perdian calidad o no aportaban ventaja fueron eliminadas y no aparecen listadas. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 30 idiomas, con soporte de castellano, ingles, chino, cantonés, arabe, hindi, japones, coreano, ruso, tailandes, vietnamita, turco, entre otros.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior, con proveedores WebGPU y WASM.
- Cuantizacion flexible con cuatro niveles de precision que permiten ajustar el equilibrio entre tamano, velocidad y calidad.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo casi real: con 17,3 a 18,6 ejecuciones por segundo en una RTX 4070 Ti, el modelo en q8f16 o q4f16 permite transcribir flujos de audio en directo con latencia baja y consumo de memoria inferior a 4 GB.
- Subtitulado multilingue en aplicaciones web: los grafos q8f16 y q4f16 funcionan en WebGPU y WASM con onnxruntime-web 1.30, lo que permite ofrecer transcripcion en el navegador sin enviar audio a un servidor.
- Procesado por lotes en CPU: la variante yd-q8mf16 y q8f16 se ejecutan tambien en CPU, adecuadas para pipelines de transcripcion diferida en servidores sin GPU.
- Integracion en aplicaciones de escritorio en C# o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime nativo sin dependencias de Python ni PyTorch.
- Sistemas de atencion al cliente con transcripcion de llamadas: el soporte de 30 idiomas, incluido castellano, permite transcribir conversaciones telefonicas y alimentar analitica o busqueda sobre el texto resultante.
- Accesibilidad y dictado por voz: en q4f16 (2.215 MB) el modelo cabe en dispositivos con recursos limitados y puede integrarse en herramientas de dictado o lectura de subtitulos.
- Investigacion en ASR comparativa: las cuatro precisiones publicadas con metricas de fidelidad y velocidad permiten estudiar el impacto de la cuantizacion en tareas de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, MMLU u otros) en la informacion disponible. La model card solo aporta metricas de fidelidad, velocidad y memoria de las precisiones ONNX respecto al grafo float32, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp16 | 4.700 MB | GPU, CPU | 1.000 | 17,3 runs/s | 5.179 MB |
| yd-q8mf16 | 2.534 MB | GPU, CPU, WebGPU, WASM | 0,999 | 17,8 runs/s | 3.803 MB |
| q8f16 | 3.079 MB | GPU, CPU, WebGPU, WASM | 0,998 | 17,9 runs/s | 3.719 MB |
| q4f16 | 2.215 MB | GPU, CPU, WebGPU, WASM | 0,904 | 18,6 runs/s | 2.895 MB |

Una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: 2,9 GB en q4f16, 3,7 GB en q8f16, 3,8 GB en yd-q8mf16 y 5,2 GB en fp16, segun las mediciones del autor en carga ligera.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; no se publican mediciones con A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, las cuatro precisiones caben en tarjetas con 6 GB o mas de VRAM; q4f16 y q8f16 son las opciones mas ajustadas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js y onnxruntime-web 1.30 o superior para navegador con WebGPU y WASM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,3 a 18,6 ejecuciones por segundo en GPU con la RTX 4070 Ti; no se publican cifras de latencia ni throughput en CPU.
- Nota: la variante yd-q8mf16 no incluye `embed_tokens`; debe tomarse el de fp16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ASR ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa con otros modelos de reconocimiento del habla queda como no disponible. Como referencia interna, las cuatro precisiones del propio repositorio se comparan en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- La fidelidad de q4f16 respecto al float32 es 0,904, notablemente inferior a la de q8f16 (0,998) y yd-q8mf16 (0,999); para produccion con requisitos de calidad conviene validar q4f16 frente a las variantes de 8 bits.
- No se publican metricas de calidad ASR (WER) en ningun idioma, por lo que el rendimiento real en transcripcion no esta verificado en la informacion disponible.
- La variante yd-q8mf16 no incluye `embed_tokens` y requiere tomar esa parte del grafo fp16, lo que anade complejidad de despliegue.
- En navegador, las capas de 8 bits (yd-q8mf16, q8f16) no cargan con el import `onnxruntime-web` antiguo; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las mediciones de fidelidad.
- No se documentan sesgos, riesgos de alucinacion en transcripcion ni limitaciones de contexto o de duracion de audio.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen/Qwen3-ASR-1.7B-hf y conviene revisar las condiciones de ese repositorio.
- El repositorio ocupa 18,7 GB por incluir todas las precisiones y componentes; en despliegues reales solo se cargan los archivos de la precision elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ASR-1.7B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
