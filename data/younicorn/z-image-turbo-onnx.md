# Younicorn/z-image-turbo-ONNX

## Resumen

Z-Image-Turbo-ONNX es una redistribución en formato ONNX del modelo de generación de imágenes Z-Image-Turbo, publicada por el usuario Younicorn a partir del repositorio base cretz/Z-Image-Turbo-ONNX-sharded. El repositorio empaqueta los grafos ONNX de todos los componentes del pipeline en distintas precisiones (q4f16 y q8f16), con los pesos externos almacenados junto a cada grafo en ficheros `*.onnx_data`. No se trata de un modelo nuevo entrenado por el autor, sino de una conversión y cuantización del modelo original para su ejecución con ONNX Runtime en Python, C++, C#, transformers.js y otros entornos compatibles.

La relevancia de esta publicación radica en la portabilidad: al ofrecer grafos ONNX cuantizados a 4 y 8 bits con cómputo en float16, permite ejecutar un modelo de generación de imágenes en GPUs de consumo y en entornos WebGPU o wasm sin depender de un stack de PyTorch. Según las mediciones incluidas en la model card, la variante q4f16 ocupa 6.338 MB y consume 8.275 MB de VRAM en una RTX 4070 Ti, mientras que q8f16 ocupa 11.182 MB y requiere 10.005 MB.

El repositorio tiene un tamaño total de 17,5 GB y se distribuye bajo licencia Apache-2.0, heredada del modelo base. La información pública disponible es muy limitada: no se detallan la arquitectura interna del modelo original, el volumen de datos de entrenamiento ni los idiomas soportados, y no hay resultados de benchmarks estándar más allá de la métrica de "agreement" reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de imágenes; arquitectura interna no especificada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (pesos 4 bits, cómputo float16) y q8f16 (pesos 8 bits, cómputo float16) |
| Idiomas soportados | no disponible (la evaluación de prompts se etiqueta como "prompts-en") |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos en ficheros `*.onnx_data` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo original Z-Image-Turbo. Lo que sí se documenta es el proceso de conversión: el repositorio contiene grafos ONNX organizados como `onnx/{componente}_{precision}.onnx`, con los pesos externos almacenados al lado en ficheros `*.onnx_data`. Se publican dos precisiones, q4f16 y q8f16, construidas a partir de los grafos float32 de referencia, que no se publican. Según el autor, las variantes que perdían calidad fueron eliminadas y no se listan; tampoco se ofrecen cifras de velocidad ni VRAM para las precisiones mxfp4, fp8 e int16, que requieren hardware FP4/FP8 o NPU.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card se limita a documentar las precisiones, sus requisitos y una métrica de fidelidad respecto al grafo float32.

## Capacidades

- Generación de imágenes a partir de prompts de texto: la métrica reportada se etiqueta como "image generation prompts-en", lo que indica evaluación sobre prompts en inglés.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y otros programas compatibles con ONNX.
- Ejecución en GPU y WebGPU (q4f16) y en GPU y wasm (q8f16), según la tabla de precisiones.
- Cuantización a 4 y 8 bits con cómputo float16 para reducir huella de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento; se trata de un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en aplicaciones de escritorio: los grafos ONNX pueden cargarse desde C++ o C# con ONNX Runtime, lo que permite integrar generación de imágenes en aplicaciones nativas sin depender de PyTorch.
- Generación de imágenes en el navegador: la variante q4f16 está marcada como compatible con WebGPU y q8f16 con wasm, lo que habilita demos y herramientas de generación de imágenes del lado del cliente.
- Prototipado rápido en Python: cualquier programa que use ONNX Runtime puede cargar los grafos directamente, lo que simplifica la experimentación frente a un stack de inferencia completo.
- Despliegue en GPUs de consumo: con 8.275 MB de VRAM para q4f16 en una RTX 4070 Ti, es viable en equipos de gama media-alta sin GPU de datacenter.
- Evaluación de cuantización: el repositorio permite comparar q4f16 y q8f16 en términos de calidad (agreement 79,57 frente a 80,10) y coste de VRAM, útil para decidir el compromiso en producción.
- Integración en pipelines de CI/CD para generación de assets: al ser grafos ONNX autocontenidos con pesos externos, se pueden versionar y desplegar como artefactos en entornos con ONNX Runtime preinstalado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad (agreement, prompts-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| q4f16 | 6.338 MB | GPU, WebGPU | 79,57 | 0,2 items/s | 8.275 MB |
| q8f16 | 11.182 MB | GPU, wasm | 80,10 | 0,1 items/s | 10.005 MB |

La métrica "agreement" se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo de generación de imágenes.

## Requisitos de hardware

- VRAM estimada: 8.275 MB para q4f16 y 10.005 MB para q8f16, medidas en una RTX 4070 Ti de 12 GB.
- GPU recomendadas: RTX 4070 Ti (medición de referencia); cualquier GPU con al menos 12 GB de VRAM para q8f16 y alrededor de 10 GB para q4f16. No se documentan pruebas en A100 ni H100.
- GPU de consumo: sí cabe en GPUs de consumo de gama alta con 12 GB o más; q4f16 deja margen en tarjetas de 10-12 GB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; WebGPU para q4f16 y wasm para q8f16.
- Latencia y throughput: 0,2 items/s para q4f16 y 0,1 items/s para q8f16 en la RTX 4070 Ti de referencia, es decir, aproximadamente 5 y 10 segundos por elemento respectivamente.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio base cretz/Z-Image-Turbo-ONNX-sharded es la referencia directa, del que esta publicación es una redistribución por precisiones. No se han publicado datos de otros modelos de generación de imágenes en ONNX en la información disponible para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/z-image-turbo-ONNX | no disponible | no disponible | Apache-2.0 | ONNX en Hugging Face |
| cretz/Z-Image-Turbo-ONNX-sharded | no disponible | no disponible | Apache-2.0 | ONNX en Hugging Face |
| Otros modelos de generación de imágenes | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública es muy escasa: no se documentan arquitectura, parámetros, datos de entrenamiento ni idiomas, lo que dificulta evaluar el modelo más allá de las cifras de cuantización.
- La evaluación de calidad se limita a prompts en inglés ("prompts-en"); no hay evidencia sobre rendimiento en castellano u otros idiomas.
- La métrica de calidad es "agreement" respecto al float32, no una métrica absoluta de calidad de imagen; un agreement de 79,57 no equivale a una valoración de calidad subjetiva.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la comparación directamente desde este repositorio.
- La velocidad reportada (0,1-0,2 items/s) es baja para producción de alto volumen y se midió en una única GPU.
- No se ofrecen cifras de VRAM ni velocidad para las precisiones mxfp4, fp8 e int16, que dependen de hardware específico (FP4/FP8, NPU).
- Riesgo de sesgos y alucinaciones: no evaluado en la información disponible; al ser un modelo de generación de imágenes, los sesgos se manifestarían en el contenido visual generado.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base cretz/Z-Image-Turbo-ONNX-sharded y del modelo original Z-Image-Turbo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/z-image-turbo-ONNX
- Modelo base: https://huggingface.co/cretz/Z-Image-Turbo-ONNX-sharded
- ONNX Runtime: https://onnxruntime.ai/
- Documentación de ONNX: https://onnx.ai/
