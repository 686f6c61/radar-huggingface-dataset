# Younicorn/bart-large-xsum-ONNX

## Resumen

`bart-large-xsum-ONNX` es un repositorio de grafos ONNX del modelo `facebook/bart-large-xsum`, orientado a resumen abstractivo de documentos en ingles. Lo publica el usuario Younicorn y agrupa en un unico repositorio cinco precisiones distintas (`fp16`, `q8f16`, `fp8`, `int16` y `q4f16`), lo que permite ejecutar el mismo modelo en GPU, CPU, NPU, WebGPU y WASM sin convertir manualmente los pesos.

El modelo base es BART-large entrenado con el objetivo XSum, un encoder-decoder transformer de aproximadamente 400 millones de parametros especializado en generar resumenes de una sola frase a partir de articulos de noticias. La propuesta de este repositorio no es un modelo nuevo, sino un empaquetado listo para produccion con ONNX Runtime, pensado para integraciones en Rust, Python, C++, C# o navegador.

Su relevancia practica radica en la combinacion de tamano reducido (la variante `q4f16` ocupa 411 MB y la `q8f16` 587 MB) y despliegue universal: el autor reporta 3,3 a 3,6 articulos por segundo en una RTX 4070 Ti y fidelidad practicamente identica a float32 en las precisiones de 8 bits, lo que facilita ejecutar resumen en local o en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder) |
| Parametros totales | no disponible en la model card (el modelo base BART-large tiene del orden de 400 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8 bits, computo fp16), fp8 (W8A8 E4M3), int16 (A16W8), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (pesos externos `*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es `facebook/bart-large-xsum`, un transformer encoder-decoder de la familia BART ajustado sobre el conjunto XSum para resumen abstractivo extremadamente conciso. El repositorio no contiene informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales; la model card solo describe el proceso de exportacion y cuantizacion a ONNX.

La exportacion separa los grafos por componente y precision (`onnx/{component}_{precision}.onnx`) con pesos externos en ficheros `*.onnx_data` adyacentes. El autor indica que los grafos float32 son la referencia a partir de la cual se generan las demas precisiones y no se publican. La precision `fp8` (pesos y activaciones en FP8 E4M3, W8A8) esta pensada para TensorRT y CUDA; `int16` (activaciones int16, pesos int8, A16W8) para NPU, CPU, WebNN y WASM; `q8f16` y `q4f16` usan pesos cuantizados con computo en float16. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Resumen abstractivo de articulos en ingles, entrenado con el objetivo XSum (resumenes de una frase).
- Inferencia ejecutable mediante cualquier programa ONNX Runtime: Python, C++, C#, `transformers.js`, Rust, y en navegador via `onnxruntime-web`.
- Soporte de WebGPU mediante `onnxruntime-web/webgpu` 1.30 o superior y de WASM con cualquier importacion de `onnxruntime-web`.
- Precisiones seleccionables segun hardware (GPU, CPU, NPU, WebGPU, WASM, TensorRT).
- Capacidades multilingues: no disponibles; el modelo declarado es solo ingles.
- Tool calling, function calling, agentes, vision o audio: no disponibles.

## Casos de uso

- Resumen de noticias en backend: el modelo genera resumenes de una frase sobre articulos en ingles mediante un grafo `q8f16` o `fp16`, integrable en un servicio ONNX Runtime en Python o Rust con throughput de varios articulos por segundo en GPU consumer.
- Ejecucion en navegador: la variante `q8f16` (587 MB) o `q4f16` (411 MB) puede cargarse con `onnxruntime-web` y ejecutarse en WebGPU o WASM para resumir contenido sin salir del cliente.
- Aplicacion de escritorio en Rust: el tag `rust` y el formato ONNX permiten incrustar el modelo en un binario o libreria de escritorio para resumir articulos localmente sin dependencias de Python.
- Servicio en CPU sin GPU: `int16` (A16W8) esta destinado a CPU, NPU, WebNN y WASM, util para entornos donde no hay acelerador CUDA disponible.
- Despliegue con TensorRT en produccion: la variante `fp8` (W8A8) esta pensada para TensorRT y CUDA, con una ganancia reportada sobre `fp16` en velocidad y memoria (1024 MB frente a 1399 MB en `fp16`).
- Prototipado de pipelines de resumen en un fabricante de aplicaciones web: al incluir todas las precisiones en un mismo repositorio, se puede experimentar con calidad frente a coste (por ejemplo, comparar ROUGE-L de `q4f16`, 22,96 %, frente a `q8f16`, 23,81 %) sin buscar artefactos adicionales.
- Preprocesado de documentos en local con portatil: con 903 MB de memoria en `q4f16` y 1071 MB en `q8f16` (medidos en carga ligera), cabe en equipos con GPU de gama media.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, con ONNX Runtime 1.29. La metrica de calidad es ROUGE-L sobre `cnn-dailymail` (no sobre XSum) y la "fidelidad" es la similitud coseno frente al grafo float32 de referencia.

| Precision | Tamano | Ejecucion | Calidad (ROUGE-L cnn-dailymail) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 917 MB | GPU, CPU, WebGPU, WASM | 23,75 % | 1,000 | 3,3 articulos/s (GPU) | 1.399 MB |
| q8f16 | 587 MB | GPU, CPU, WebGPU, WASM | 23,81 % | 1,000 | 3,6 articulos/s (GPU) | 1.071 MB |
| fp8 | 724 MB | TensorRT, CUDA | no disponible | 0,993 | 3,3 articulos/s | 1.017 MB |
| int16 | 1.166 MB | NPU, CPU, WebNN, WASM | no disponible | 0,998 | no disponible | no disponible |
| q4f16 | 411 MB | GPU, CPU, WebGPU, WASM | 22,96 % | 0,949 | 3,5 articulos/s (GPU) | 903 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia frente a `fp16` en TensorRT aplicada a la fila de `fp16`; las celdas vacias no se midieron en las condiciones propias de esa precision; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas memoria. No se han publicado resultados de benchmarks del modelo base en XSum en la informacion disponible.

## Requisitos de hardware

- Memoria estimada en carga ligera (proceso completo, segun el autor): 903 MB en `q4f16`, 1071 MB en `q8f16`, 1399 MB en `fp16`, 1017 MB en `fp8`. Mayor con batches grandes o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendada: la medicion de referencia se hizo en una RTX 4070 Ti (12 GB), con throughput de 3,3 a 3,6 articulos por segundo. No hay mediciones publicadas para A100, H100 u otras GPU.
- GPU consumer: las variantes cuantizadas caben en GPU consumer con holgura; el consumo de proceso medido es inferior a 1,5 GB.
- CPU, NPU y navegador: `int16` esta disenado para NPU, CPU, WebNN y WASM; `fp16`, `q8f16` y `q4f16` corren tambien en CPU, WebGPU y WASM; `fp8` requiere TensorRT y CUDA.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, Rust y `transformers.js`; en navegador, `onnxruntime-web` 1.30 o superior (import `onnxruntime-web/webgpu`, con `executionProviders: ["webgpu"]`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para estos grafos.
- Latencia y throughput: 3,3 articulos/s (`fp16`), 3,6 articulos/s (`q8f16`), 3,5 articulos/s (`q4f16`) en RTX 4070 Ti; no se reportan datos de latencia individual ni mediciones en CPU.
- Requisito de version importante para navegador: `onnxruntime-web` 1.30 o superior; el import `onnxruntime-web` antiguo no carga las capas de 8 bits (`q8f16`) y algunos grafos `fp16` dan salidas incorrectas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Idiomas |
|---|---|---|---|---|---|
| bart-large-xsum-ONNX (este) | no disponible (base BART-large) | no disponible | ONNX; fp16, q8f16, fp8, int16, q4f16 | MIT | en |
| facebook/bart-large-xsum | del orden de 400 millones (BART-large) | no disponible en los datos | PyTorch / safetensors (no confirmado en los datos) | MIT | en |
| Alternativas de resumen en ONNX de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado, `facebook/bart-large-xsum`, del cual este repositorio es una exportacion a ONNX con varias precisiones. No se dispone en la informacion proporcionada de otros modelos de resumen traducidos a ONNX para comparar directamente. No se incluyen numeros de rendimiento del modelo base en XSum porque no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Idioma: solo ingles; no se declara soporte ni evaluacion en otros idiomas.
- El objetivo de entrenamiento es XSum (resumenes de una frase, muy abstractivos); el comportamiento en resumenes largos o documentales no esta evaluado en la model card.
- Riesgo de alucinacion: propio de modelos abstractivos como BART; la model card no reporta metrıcas de factibilidad en XSum, solo ROUGE-L sobre `cnn-dailymail`.
- Fidelidad de `q4f16`: similitud coseno de 0,949 frente a float32 y caida de calidad a 22,96 % de ROUGE-L, la mas baja de las precisiones con medicion; util cuando pesa mas el tamano que la calidad.
- `fp8` solo es valido en TensorRT y CUDA; no hay soporte documentado en el resto de proveedores.
- En navegador, la version de `onnxruntime-web` es critica: por debajo de 1.30 o usando el import antiguo, `q8f16` no carga y determinados grafos `fp16` producen salidas incorrectas.
- La memoria medida corresponde a carga ligera del proceso; los despliegues con batch grande o el pool de memoria por defecto de ONNX Runtime consumen mas.
- `int16` no tiene valores medidos de velocidad ni memoria en la model card.
- Restricciones de licencia: MIT, igual que el modelo base; no se indican restricciones adicionales para uso comercial.
- El repositorio ocupa 6,7 GB, ya que incluye todas las precisiones; en produccion conviene descargar solo el grafo y pesos necesarios.
- No se publica el grafo float32 que sirve de referencia, por lo que no es posible auditar la exportacion original desde este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-ONNX
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
