# Younicorn/nitrofusion2-ONNX

## Resumen

Nitrofusion2-ONNX es la conversión a formato ONNX del modelo de difusión de texto a imagen ChenDY/NitroFusion2, publicada por el usuario Younicorn. Se trata de una familia de grafos ONNX que cubren distintas precisiones numéricas (fp16 y q4f16), diseñada para ejecutarse directamente con ONNX Runtime desde Python, C++, C#, transformers.js o nodos compatibles con ComfyUI, sin necesidad de cargar pesos de PyTorch.

El modelo subyacente emplea técnicas de destilación de difusión y destilación adversarial para funcionar en modo one-step o few-step, lo que reduce drásticamente el número de evaluaciones de red por imagen frente a un modelo de difusión convencional, a costa de una arquitectura de inferencia específica. La cuantización q4f16 reduce el tamaño en disco de unos 12,3 GB (fp16) a unos 3,5 GB, permitiendo ejecución realista en una GPU de consumo de 12 GB como la RTX 4070 Ti.

Es relevante ahora porque ofrece una vía de despliegue portable y cuantizada (ONNX Runtime + q4f16) para un modelo de generación rápida de imágenes, con datos de velocidad y memoria medidos por el autor. La licencia Apache-2.0 y la Naturaleza de la conversión lo hacen apto para integrarlo en pipelines de producción con dependencia mínima de librerías Python específicas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de texto a imagen con destilación de difusión y destilación adversarial (one-step / few-step); detalles internos del backbone no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a pipeline text-to-image; tamaño de prompt no especificado) |
| Tipos de cuantizacion | fp16 (pesos y cómputo en float16) y q4f16 (pesos en 4 bits, cómputo en float16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos en archivos `*.onnx_data`; nomenclatura `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es ChenDY/NitroFusion2, un generador de imagen texto a imagen orientado a inferencia de pocos pasos (one-step o few-step) mediante destilación de difusión y destilación adversarial. La conversión ONNX distribuye cada componente en archivos independientes por precisión, de modo que un programador de ONNX Runtime carga los grafos que necesita (decoder fusionado o la pareja separada, no ambos) según el grafo `{component}_{precision}.onnx`. Los grafos float32 son la referencia a partir de la cual se construyen las variantes publicadas, pero no se distribuyen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, al no estar esos datos en la model card. Las variantes cuantizadas que perdieron calidad o no aportaron ventaja fueron retiradas de la publicación y no se listan.

## Capacidades

- Generación de imágenes a partir de descripciones de texto en inglés.
- Inferencia en modo one-step y few-step gracias a la destilación de difusión y adversarial del modelo base.
- Ejecución con ONNX Runtime en múltiples lenguajes y entornos: Python, C++, C#, transformers.js.
- Integración con ComfyUI mediante los grafos ONNX y la etiqueta `comfyui` del repositorio.
- Grafos separados por componente y precisión, lo que permite elegir entre fp16 (mayor fidelidad) y q4f16 (menor memoria y tamaño).
- Soporte de carga directa en procesos con ONNX Runtime (CUDA para GPU, CPU para precisiones pensadas para CPU).

## Casos de uso

- Generación rápida de conceptos en herramientas de diseño: el modo one-step/few-step reduce el coste por imagen, útil en flujos donde se generan muchas variaciones para explorar ideas y luego se refinad las elegidas.
- Integración en ComfyUI para prototipado visual: el formato ONNX y las etiquetas `comfyui` permiten construir flujos de trabajo que cargan los grafos sin dependencias de PyTorch.
- Aplicaciones de escritorio en C++ o C#: los grafos ONNX se cargan desde ONNX Runtime nativo, evitando empaquetar un entorno Python completo.
- Inferencia en el navegador o en Node con transformers.js: la publicación de grafos ONNX por componente facilita cargarlos en entornos JavaScript cuando el tamaño cuantizado (q4f16, 3,5 GB) es admisible.
- Prototipado en cloud con GPU de 12 GB: la variante q4f16 ocupa 8.445 MB en un proceso con carga ligera y rinde 0,34 imágenes/s en una RTX 4070 Ti, lo que permite validar el modelo en hardware de consumo antes de escalar a GPU de datacenter.
- Pruebas de regresión y evaluación de fidelidad: al publicar fp16 y q4f16 frente a la referencia float32 no publicada, el autor proporciona métricas de calidad sobre el subset image generation prompts-en y la similitud coseno frente a float32, útiles para validar una conversión en integrales internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K u otros de imagen como FID/CLIP score) en la información disponible. La model card sí reporta métricas propias del autor medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano cargado | Ejecucion | Calidad (image generation prompts-en, agreement) | Fidelidad (coseno frente a float32) | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|---|
| fp16 | 12.311 MB | GPU | 80.33 | no disponible | no disponible | no disponible |
| q4f16 | 3.464 MB | GPU | 80,26 | no disponible | 0,34 imagenes/s | 8.445 MB |

Los huecos de velocidad y memoria no se midieron en las condiciones propias de esa precisión. La memoria indicada corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: la variante q4f16 ocupa 8.445 MB de memoria del proceso en carga ligera sobre una RTX 4070 Ti con ONNX Runtime 1.29 (CUDA). La variante fp16 carga 12.311 MB de pesos, por lo que no cabe en 12 GB junto a la memoria de trabajo; se necesita una GPU con más de 12 GB (por ejemplo, 16 GB o 24 GB) para mantenerla holgada.
- GPU recomendadas: la q4f16 cabe en GPU de consumo con 12 GB (RTX 4070 Ti, RTX 3060 12 GB en función del pool de memoria). La fp16 requiere GPU de 16 GB o superiores; para uso profesional, GPU de 24 GB o de datacenter (A100, H100) son seguras.
- Cabe en consumer GPU: sí, la variante q4f16 en GPU de 12 GB (medido en RTX 4070 Ti). La fp16 no cabe en 12 GB con el cabecero de pesos reportado.
- Despliegue: ONNX Runtime (CUDA para GPU, CPU para precisiones pensadas para CPU), desde Python, C++, C#, transformers.js o ComfyUI. Nomenclatura de carga: `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`; usar el decoder fusionado o la pareja separada, no ambos.
- Latencia y throughput: 0,34 imágenes/s en q4f16 sobre RTX 4070 Ti (12 GB) + i7-8700K con ONNX Runtime 1.29. El resto de precisiones no publica velocidad ni memoria.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es la propia familia de precisiones del repositorio:

| Version | Tamano de pesos | Calidad (agreement) | Velocidad | Memoria | Licencia |
|---|---|---|---|---|---|
| fp16 | 12.311 MB | 80,33 | no disponible | no disponible | Apache-2.0 |
| q4f16 | 3.464 MB | 80,26 | 0,34 imagenes/s | 8.445 MB | Apache-2.0 |
| float32 (referencia no publicada) | no disponible | 1,0 (referencia) | no disponible | no disponible | no disponible |

Comparativa frente a otros modelos de la misma categoría (modelos de difusión one-step/few-step o text-to-image cuantizados): no disponible.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés (`en`); la calidad de prompts en otros idiomas no está garantizada.
- Sin benchmarks estándar: las métricas publicadas son internas del autor (agreement con prompts-en y similitud coseno frente a float32), sin FID, CLIP score ni comparativas publicadas frente a otros modelos; no son directamente comparables con la literatura.
- Fidelidad numérica: no se comunican valores de similitud coseno frente a float32 para fp16 ni q4f16 en la tabla, pese a que la fidelidad está definida como medida en la propia card; conviene validar en el caso de uso concreto.
- Pérdida de variantes: las variantes que perdieron calidad o no aportaron ventaja fueron retiradas, de modo que el repositorio no ofrece una escalera completa de precisión. Los grafos float32 no se publican.
- Memoria real: los 8.445 MB de q4f16 corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime elevan el consumo y pueden provocar OOM en GPU de 12 GB.
- Tamaño del repositorio: 22,3 GB en total; el despliegue debe prever almacenamiento para los grafos junto a sus pesos externos `*.onnx_data`.
- Licencia: Apache-2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial en la información disponible, pero conviene revisar la licencia del modelo base ChenDY/NitroFusion2 y la procedencia de los datos de entrenamiento antes de uso comercial.
- Destilación adversarial: el modo one-step/few-step puede degradar la composición o el detalle de escenas complejas; no se publican evaluaciones específicas para evaluar esa degradación.
- Alucinación y sesgos: no se proporciona documentación sobre sesgos del modelo ni sobre tasas de fallo en prompts adversos; no hay información disponible para cuantificarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nitrofusion2-ONNX
- Modelo base: https://huggingface.co/ChenDY/NitroFusion2
- ONNX Runtime: https://onnxruntime.ai/
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- transformers.js: https://github.com/huggingface/transformers.js
