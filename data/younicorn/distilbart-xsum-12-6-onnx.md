# Younicorn/distilbart-xsum-12-6-ONNX

## Resumen

`Younicorn/distilbart-xsum-12-6-ONNX` es un paquete de grafos ONNX cuantizados del modelo `sshleifer/distilbart-xsum-12-6`, un DistilBART de 12 capas en el codificador y 6 en el decodificador, afinado para resumen extractivo/abstractivo en ingles sobre el corpus XSum. Lo publica el usuario Younicorn con el objetivo de ofrecer todas las precisiones de inferencia en un unico repositorio (`onnx/{componente}_{precision}.onnx`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

El modelo resuelve la tarea de `summarization` sobre texto en ingles y es relevante porque permite desplegar un resumidor compacto en entornos sin GPU dedicada o incluso en navegador: incluye variantes para GPU (fp16, fp8, q4f16), CPU y WASM (q8, int16) y WebGPU. El repositorio ocupa 5.4 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo.

La informacion disponible no detalla el numero exacto de parametros del modelo base ni la longitud de contexto; se indica como "no disponible" en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART destilado (DistilBART), transformer encoder-decoder, 12 capas encoder / 6 capas decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), q4f16 (pesos 4-bit, computo fp16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `sshleifer/distilbart-xsum-12-6`, un DistilBART derivado de BART mediante destilacion, con 12 capas en el codificador y 6 en el decodificador, afinado sobre el dataset XSum para generar resumenes de una frase. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos figuran como no disponibles.

La innovacion de este repositorio no esta en el modelo sino en el empaquetado: se publican grafos ONNX por componente y por precision, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se reporta como similitud coseno frente al grafo float32 de referencia (1 = identico). Las variantes que perdian calidad o no aportaban mejora fueron eliminadas; los grafos float32 de referencia no se publican.

## Capacidades

- Generacion de resumenes en ingles (pipeline `summarization`), orientado a resumenes cortos estilo XSum.
- Generacion de texto encoder-decoder (`text2text-generation`).
- Ejecucion en multiples backends: ONNX Runtime en Python, C++, C#, y en navegador mediante `onnxruntime-web` (WebGPU y WASM, requiere version 1.30 o superior para WebGPU).
- Soporte de precisiones mixtas: fp16 y q4f16 para GPU/WebGPU/WASM, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM, q8 para CPU/WASM.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Resumen de articulos de prensa en ingles: el modelo esta afinado en XSum, que contiene noticias de la BBC, por lo que es adecuado para generar titulares o resumenes de una frase a partir de noticias.
- Resumen en navegador sin servidor: las variantes q8, q4f16 y fp16 se pueden cargar con `onnxruntime-web` en WebGPU o WASM, lo que permite resumir texto en cliente sin enviar datos a un backend.
- Procesamiento por lotes en CPU: la variante q8 ocupa 359 MB y consume 700 MB de memoria, lo que la hace viable en servidores sin GPU para resumir volumenes moderados de documentos.
- Despliegue en edge o NPU: la variante int16 (975 MB) esta pensada para NPU, CPU, WebNN y WASM, util en dispositivos con acelerador neuronal.
- Integracion en pipelines de C# o C++: al ser grafos ONNX estandar, se pueden cargar desde aplicaciones de escritorio o servicios .NET sin dependencias de Python.
- Servicio de resumen de baja latencia en GPU: las variantes fp16 y q4f16 procesan en torno a 5.4-5.7 articulos por segundo en una RTX 4070 Ti, adecuado para resumen en tiempo casi real.
- Generacion de resumenes en herramientas de productividad (correo, notas, documentacion) donde el texto esta en ingles y se requiere un modelo pequeno y desplegable localmente.

## Benchmarks y rendimiento

Datos medidos por el autor sobre RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 715 MB | GPU, CPU, WebGPU, WASM | rougeL 22.14 % en cnn-dailymail | 5.4 articulos/s (GPU) | 1.179 MB |
| fp8 | 513 MB | TensorRT, CUDA | fidelidad a float32: 0.996 | 5.4 articulos/s | 842 MB |
| int16 | 975 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0.998 | no disponible | no disponible |
| q8 | 359 MB | CPU, WASM | rougeL 22.35 % en cnn-dailymail | 0.42 articulos/s | 700 MB |
| q4f16 | 353 MB | GPU, CPU, WebGPU, WASM | rougeL 23.49 % en cnn-dailymail | 5.7 articulos/s (GPU) | 835 MB |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; los valores vacios no se midieron en esas condiciones. La memoria corresponde a una carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: entre 700 MB y 1.179 MB segun precision (q8 700 MB, q4f16 835 MB, fp8 842 MB, fp16 1.179 MB).
- GPU recomendadas: cualquier GPU con CUDA para fp16, fp8 y q4f16; el autor midio sobre una RTX 4070 Ti (12 GB). fp8 requiere TensorRT o CUDA.
- Cabe en GPU de consumo: si, con menos de 1.2 GB de memoria por proceso en todas las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU y WASM, version 1.30 o superior para WebGPU), TensorRT para fp8, WebNN para int16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.4 articulos/s en GPU con fp16, 5.7 articulos/s en GPU con q4f16, 0.42 articulos/s en CPU con q8 (medidos por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbart-xsum-12-6-ONNX | no disponible | no disponible | rougeL 22.14-23.49 % (cnn-dailymail) | Apache 2.0 | ONNX en HF |
| sshleifer/distilbart-xsum-12-6 | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | PyTorch en HF |
| sshleifer/distilbart-cnn-12-6 | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | PyTorch en HF |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia y formato de distribucion.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta comportamiento en otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de robustez en la model card.
- La longitud de contexto no esta especificada; no se debe asumir una ventana concreta sin consultar el modelo base.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad reportada sin reconstruirlos.
- La variante fp16 en WebGPU con el import `onnxruntime-web` antiguo (anterior a 1.30) puede dar salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base `sshleifer/distilbart-xsum-12-6` mantiene la misma licencia (la model card indica que si).
- El repositorio ocupa 5.4 GB por incluir todas las precisiones; en despliegue conviene descargar solo los ficheros de la precision elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbart-xsum-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-xsum-12-6
