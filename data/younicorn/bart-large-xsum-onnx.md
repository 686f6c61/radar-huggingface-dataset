# Younicorn/bart-large-xsum-ONNX

## Resumen

`Younicorn/bart-large-xsum-ONNX` es un repositorio de grafos ONNX derivados de `facebook/bart-large-xsum`, el modelo BART grande ajustado por Meta para resumen abstractivo de tipo XSum. El autor, Younicorn, publica en un unico repositorio varias precisiones (fp16, fp8, int16, q4f16 y q8f16) con pesos externos en ficheros `.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. No es un modelo nuevo: es una redistribucion optimizada del checkpoint original con licencia MIT.

El interes practico esta en la variedad de precisiones y en las mediciones publicadas por el autor sobre una RTX 4070 Ti de 12 GB: la variante q4f16 ocupa 411 MB y alcanza 3,5 articulos por segundo en GPU con un ROUGE-L de 22,96 % en cnn-dailymail, mientras que q8f16 sube a 23,81 % con 587 MB y 3,6 articulos por segundo. El repo completo pesa 6,0 GB porque incluye todas las precisiones y sus pesos externos, aunque cada programa solo carga la variante que necesita.

Es relevante para despliegues de resumen en entornos con recursos limitados (GPU consumer, CPU, WebGPU, WASM o NPU), donde no interesa cargar el modelo en PyTorch sino un grafo ONNX portable con cuantizacion agresiva y calidad medida frente al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder) |
| Parametros totales | no disponible (modelo base BART-large, ~406 M en el checkpoint original; el repo no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4 bits, computo fp16), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

## Arquitectura y entrenamiento

El modelo subyacente es `facebook/bart-large-xsum`, un transformer encoder-decoder de la familia BART ajustado para resumen abstractivo en el estilo del dataset XSum (resumenes de una sola frase, muy extractivos y concisos). El repositorio no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos detalles corresponden al checkpoint original de Meta y no se reproducen en la model card.

La innovacion de este repositorio es la conversion a ONNX y la cuantizacion en varias precisiones, todas derivadas de un grafo float32 de referencia que el autor no publica. Cada variante se describe por su esquema de pesos y activaciones: fp16 con pesos y computo en float16; fp8 con pesos y activaciones FP8 E4M3 (W8A8); int16 con activaciones int16 y pesos int8 (A16W8); q4f16 con pesos de 4 bits y computo float16; y q8f16 con pesos de 8 bits y computo float16. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan.

## Capacidades

- Resumen abstractivo de texto, orientado a resumenes cortos de una frase (estilo XSum).
- Generacion de texto condicionada a un documento de entrada mediante el decoder de BART.
- Ejecucion en multiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de GPU con CUDA, CPU, WebGPU, WASM, TensorRT (fp8), NPU y WebNN (int16).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el modelo base esta orientado a ingles.

## Casos de uso

- Resumen de articulos de noticias en un pipeline de ingestion: el modelo produce resumenes de una frase con 3,5 articulos por segundo en GPU (q4f16) o 3,6 en q8f16, adecuado para procesar lotes de noticias en tiempo casi real.
- Servicio de resumen en el navegador con transformers.js y WebGPU: las variantes fp16, q4f16 y q8f16 corren en WebGPU y WASM, lo que permite resumir texto en cliente sin enviar datos al servidor.
- Resumen en dispositivos de borde o NPU: la variante int16 (A16W8) esta pensada para NPU, CPU, WebNN y WASM, con fidelidad de 0,998 frente al grafo float32.
- Despliegue en servidor con TensorRT y fp8: la variante fp8 (W8A8) ocupa 724 MB y esta orientada a TensorRT y CUDA, con fidelidad de 0,993 frente al float32.
- Integracion en aplicaciones C# o C++ sin dependencia de PyTorch: al ser grafos ONNX estandar, se cargan directamente desde ONNX Runtime en esos lenguajes.
- Generacion de titulares y sumarios para boletines o alertas: el estilo XSum (resumenes muy concisos) encaja con titulares y resumenes de una linea en sistemas de monitorizacion de noticias.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir en un mismo entorno la relacion calidad/tamano/velocidad entre fp16, q4f16 y q8f16 usando las cifras de ROUGE-L publicadas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29; la calidad es similitud coseno frente al grafo float32 en entradas reales, o ROUGE-L en cnn-dailymail cuando se indica):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 917 MB | GPU, CPU, WebGPU, WASM | ROUGE-L 23,75 % (cnn-dailymail) | 3,3 articulos/s (GPU) | 1.399 MB |
| fp8 | 724 MB | TensorRT, CUDA | fidelidad 0,993 | no disponible | no disponible |
| int16 | 1.166 MB | NPU, CPU, WebNN, WASM | fidelidad 0,998 | no disponible | no disponible |
| q4f16 | 411 MB | GPU, CPU, WebGPU, WASM | ROUGE-L 22,96 % (cnn-dailymail) | 3,5 articulos/s (GPU) | 903 MB |
| q8f16 | 587 MB | GPU, CPU, WASM | ROUGE-L 23,81 % (cnn-dailymail) | 3,6 articulos/s (GPU) | 1.071 MB |

El autor advierte que la memoria medida es la del proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano indicado es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada en inferencia: 903 MB para q4f16, 1.071 MB para q8f16, 1.399 MB para fp16, segun las mediciones del autor en carga ligera.
- GPU recomendadas: el autor midio en una RTX 4070 Ti de 12 GB; por el consumo de memoria, cualquier GPU consumer con 2 GB o mas deberia poder cargar las variantes cuantizadas.
- Cabe en GPU consumer: si, con amplio margen en q4f16 y q8f16; fp16 requiere alrededor de 1,4 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) en CUDA, CPU, WebGPU, WASM, WebNN y NPU; TensorRT para la variante fp8.
- Latencia y throughput: 3,3 articulos/s en fp16, 3,5 en q4f16 y 3,6 en q8f16 en GPU (RTX 4070 Ti); no se publican cifras de CPU ni de otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de resumen | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/bart-large-xsum-ONNX (q8f16) | no disponible (~406 M en BART-large) | no disponible | ROUGE-L 23,81 % (cnn-dailymail) | MIT | ONNX |
| facebook/bart-large-xsum | ~406 M | no disponible | no disponible en esta ficha | MIT | PyTorch/safetensors |
| Otras variantes del mismo repo (q4f16, fp16, fp8, int16) | mismas | no disponible | 22,96 % a 23,75 % (ROUGE-L) o fidelidad 0,993-0,998 | MIT | ONNX |

No se dispone en la informacion proporcionada de comparativas con otros modelos de resumen (por ejemplo, T5 o Pegasus) en cuanto a parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es una redistribucion cuantizada de `facebook/bart-large-xsum`; la calidad final depende de la precision elegida y de la fidelidad medida frente al grafo float32 (0,993 en fp8, 0,998 en int16).
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad desde el repositorio.
- No se documentan idiomas soportados; el modelo base esta orientado a ingles y su uso en castellano no esta validado.
- No se documenta la longitud de contexto; el uso con documentos muy largos puede requerir truncado.
- Riesgo de alucinacion propio de los modelos de resumen abstractivo: el estilo XSum tiende a resumenes muy concisos que pueden omitir matices o introducir contenido no presente en el original.
- Las mediciones de velocidad y memoria corresponden a una configuracion concreta (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29, carga ligera); lotes mayores o pools de memoria por defecto incrementan el consumo.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar las condiciones del modelo base.
- El repositorio pesa 6,0 GB por incluir todas las precisiones; en produccion conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-ONNX
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
