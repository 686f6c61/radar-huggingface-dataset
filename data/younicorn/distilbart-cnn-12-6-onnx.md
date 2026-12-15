# Younicorn/distilbart-cnn-12-6-ONNX

## Resumen

`Younicorn/distilbart-cnn-12-6-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de resumen `sshleifer/distilbart-cnn-12-6`, un DistilBART de 12 capas en el encoder y 6 en el decoder. El autor, Younicorn, publica en un unico repositorio cuatro precisiones (`fp16`, `fp8`, `int16` y `q4f16`) con pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) puede cargarlos directamente sin depender de PyTorch.

La relevancia practica esta en el despliegue en entornos ligeros: la variante `q4f16` ocupa 382 MB y consume 841 MB de memoria en carga ligera, con una fidelidad medida de rougeL 32,08 % en CNN/DailyMail, practicamente identica al `fp16` (32,04 %) que ocupa 817 MB. Esto permite ejecutar resumen abstractivo en portatiles, navegadores o dispositivos con NPU sin GPU dedicada.

El repositorio tiene 32 descargas y 0 likes, con licencia Apache 2.0 heredada del modelo base. No se dispone de informacion sobre el pipeline declarado ni sobre los idiomas soportados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART destilado, DistilBART 12-6) |
| Parametros totales | no disponible (el modelo base `sshleifer/distilbart-cnn-12-6` ronda los 306 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BART usa 1024 tokens, dato no confirmado aqui) |
| Tipos de cuantizacion | `fp16`, `fp8` (E4M3, W8A8), `int16` (A16W8), `q4f16` (pesos 4 bits, computo float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no se publican los grafos float32 de referencia |

## Arquitectura y entrenamiento

El modelo subyacente es un DistilBART con 12 capas de encoder y 6 de decoder, destilado a partir de BART y ajustado para resumen abstractivo sobre el corpus CNN/DailyMail. El repositorio no documenta el proceso de entrenamiento, el numero de tokens ni si hubo tecnicas de alineacion como RLHF o DPO; esa informacion corresponde al modelo base `sshleifer/distilbart-cnn-12-6` y no se detalla aqui.

La innovacion del repositorio es de despliegue, no de arquitectura: se publican grafos ONNX por componente y precision (`onnx/{component}_{precision}.onnx`) con pesos externos, y se han eliminado las variantes que perdian calidad o no aportaban ganancia. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la fidelidad se expresa como similitud coseno frente al grafo float32 sobre entradas reales.

## Capacidades

- Resumen abstractivo de articulos y documentos en ingles (entrenado sobre CNN/DailyMail).
- Generacion de texto condicionada a una entrada larga mediante el decoder autorregresivo.
- Ejecucion en ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en NPU y CPU con las precisiones `int16` y `q4f16`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Resumen de noticias en backend: el grafo `q4f16` (382 MB, 841 MB de memoria) permite generar resumenes de articulos en un servidor sin GPU dedicada, con rougeL 32,08 % en CNN/DailyMail.
- Procesamiento por lotes en CPU: la precision `int16` (1.077 MB, fidelidad 0,998 frente a float32) es adecuada para pipelines de resumen masivo en servidores con Intel o ARM sin acelerador.
- Extension de navegador: los grafos `fp16` y `q4f16` corren en WebGPU y WASM, lo que permite resumir la pagina activa en cliente sin enviar el texto a un servidor.
- Resumen en dispositivos con NPU: la variante `int16` esta pensada para NPU y WebNN, util en portatiles y moviles con acelerador neuronal.
- Servicio de resumen de baja latencia en GPU: `q4f16` procesa 2,6 articulos por segundo en una RTX 4070 Ti, suficiente para un servicio interactivo de resumen de correos o informes.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, se cargan desde ONNX Runtime en C# o C++ sin dependencia de Python, lo que facilita su inclusion en productos de escritorio.
- Resumen de documentacion tecnica en pipelines de CI: el modelo puede condensar changelogs o informes de build antes de publicarlos, siempre que el texto este en ingles.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 817 MB | rougeL 32,04 % en CNN/DailyMail | 2,2 articulos/s (GPU) | 1.061 MB |
| `fp8` | 615 MB | fidelidad 0,994 frente a float32 | no medida | no medida |
| `int16` | 1.077 MB | fidelidad 0,998 frente a float32 | no medida | no medida |
| `q4f16` | 382 MB | rougeL 32,08 % en CNN/DailyMail | 2,6 articulos/s (GPU) | 841 MB |

Las mediciones se tomaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano indicado es el de un programa que carga un decoder fusionado o su par dividido, no ambos.

## Requisitos de hardware

- VRAM estimada: 841 MB en `q4f16`, 1.061 MB en `fp16` en carga ligera; `int16` y `fp8` no tienen medicion de memoria publicada.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`, `fp8` y `q4f16`; TensorRT para `fp8`; NPU o CPU para `int16`.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM; el autor midio en una RTX 4070 Ti (12 GB).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y WebNN.
- Latencia y throughput: 2,2 articulos/s en `fp16` y 2,6 articulos/s en `q4f16` sobre RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/distilbart-cnn-12-6-ONNX` | no disponible (base ~306 M) | no disponible | rougeL 32,08 % (`q4f16`) | Apache 2.0 | ONNX en HF |
| `sshleifer/distilbart-cnn-12-6` | ~306 M (no confirmado) | no disponible | rougeL ~32 % (referencia del autor) | Apache 2.0 | PyTorch en HF |
| `facebook/bart-large-cnn` | ~400 M (no confirmado) | no disponible | no disponible en esta ficha | MIT (no confirmado) | PyTorch en HF |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha validado el resumen en ingles sobre CNN/DailyMail; el rendimiento en otros idiomas o dominios no esta documentado.
- Riesgo de alucinacion propio de los modelos abstractivos: puede introducir datos no presentes en el texto fuente.
- La longitud de contexto no se especifica en la ficha; el modelo base BART esta limitado a ventanas cortas, lo que restringe documentos largos.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin reconstruirlos.
- Las precisiones `fp8` e `int16` no tienen mediciones de velocidad ni de memoria publicadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `sshleifer/distilbart-cnn-12-6`.
- El repositorio tiene 32 descargas y 0 likes, sin evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbart-cnn-12-6-ONNX
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
