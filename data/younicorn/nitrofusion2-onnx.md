# Younicorn/nitrofusion2-ONNX

## Resumen

Nitrofusion2-ONNX es una conversión a formato ONNX del modelo de difusión ChenDY/NitroFusion2, publicada por el usuario Younicorn. Se trata de una familia de grafos ONNX (con pesos externos en ficheros `.onnx_data`) que cubren dos precisiones: `fp16` y `q4f16` (pesos de 4 bits con cómputo en float16). El modelo base pertenece a la categoría de destilación de difusión adversarial one-step/few-step, orientado a text-to-image con el objetivo de generar imágenes en uno o pocos pasos de denoising en lugar de decenas.

El repositorio ocupa 22,3 GB e incluye los grafos por componente (`onnx/{component}_{precision}.onnx`), de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch. La variante `q4f16` reduce el tamaño a 3.464 MB y permite ejecución en GPU de consumo (medido en una RTX 4070 Ti de 12 GB), lo que la hace relevante para despliegues locales y flujos de ComfyUI.

La ficha se centra en la conversión ONNX, no en el modelo original: los datos de arquitectura, entrenamiento y benchmarks del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (destilacion adversarial, one-step/few-step); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (modelo text-to-image, no LLM) |
| Tipos de cuantizacion | fp16 (pesos y computo float16); q4f16 (pesos 4 bits, computo float16) |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un fichero por componente y precision |
| Tamano del repositorio | 22,3 GB |
| Tamano por variante | fp16: 12.311 MB; q4f16: 3.464 MB |
| Libreria | onnx (ONNX Runtime) |
| Modelo base | ChenDY/NitroFusion2 |
| Pipeline | text-to-image |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ChenDY/NitroFusion2 en la informacion proporcionada. Los tags de la model card indican que se trata de un modelo de difusion con destilacion de difusion y destilacion adversarial, disenado para generacion one-step y few-step, y asociado a la familia z-image-turbo. La conversion ONNX expone grafos por componente, con pesos externos en ficheros `.onnx_data`, y ofrece dos precisiones: `fp16` (pesos y computo en float16) y `q4f16` (pesos cuantizados a 4 bits con computo en float16).

El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en ingles.
- Generacion en regimen one-step y few-step gracias a la destilacion de difusion y adversarial del modelo base.
- Ejecucion mediante ONNX Runtime en Python, C++, C# y transformers.js, sin dependencia de PyTorch.
- Compatibilidad con flujos de ComfyUI segun los tags del repositorio.
- Dos precisiones seleccionables: `fp16` para maxima fidelidad y `q4f16` para menor huella de memoria.
- Soporte de tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-step: no aplica.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion local de imagenes en GPU de consumo: la variante `q4f16` ocupa 3.464 MB y se ha medido en una RTX 4070 Ti de 12 GB con 8.445 MB de memoria de proceso, lo que permite ejecutar el modelo en equipos de gama media sin GPU de datacenter.
- Integracion en ComfyUI: los tags indican compatibilidad con ComfyUI, por lo que el modelo puede cargarse como nodo en flujos de generacion de imagenes existentes.
- Despliegue en aplicaciones no-Python: al estar en ONNX, puede cargarse desde C++, C# o transformers.js, lo que facilita su uso en aplicaciones de escritorio, moviles o entornos web sin stack de PyTorch.
- Prototipado rapido de pipelines text-to-image: la generacion one-step/few-step reduce el numero de pasos de denoising, adecuada para iteracion rapida en diseno y pruebas de concepto.
- Servicios de generacion de imagenes con requisitos de memoria ajustados: la variante `q4f16` mantiene una fidelidad de 80,26 frente a 80,33 de `fp16` (similitud coseno con el grafo float32 en prompts en ingles), por lo que es una opcion razonable cuando la memoria es la restriccion principal.
- Evaluacion comparativa de precisiones: el repositorio permite comparar `fp16` y `q4f16` en el mismo entorno de ONNX Runtime para decidir el compromiso entre calidad, velocidad y memoria.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La calidad se mide con prompts en ingles (agreement).

| Precision | Tamano | Ejecucion | Calidad (agreement) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 12.311 MB | GPU | 80,33 | no disponible | no disponible |
| q4f16 | 3.464 MB | GPU | 80,26 | 0,34 imagenes/s | 8.445 MB |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante `q4f16` requiere aproximadamente 8.445 MB de memoria de proceso en carga ligera; la variante `fp16` ocupa 12.311 MB de pesos y no se ha medido su memoria de proceso.
- GPU recomendadas: el autor ha medido en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. No se documentan mediciones en A100, H100 u otras GPU.
- GPU de consumo: `q4f16` cabe en una GPU de 12 GB como la RTX 4070 Ti; `fp16` con 12.311 MB de pesos excede esa capacidad si se anade el resto del proceso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) con CUDA para GPU; el autor menciona que las precisiones "hechas para CPU" se midieron en CPU, aunque no se listan en la tabla publicada.
- Latencia y throughput: 0,34 imagenes/s en `q4f16` sobre RTX 4070 Ti; no hay datos de latencia para `fp16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/nitrofusion2-ONNX (q4f16) | no disponible | no aplica | 0,34 imagenes/s en RTX 4070 Ti; calidad 80,26 | Apache-2.0 | ONNX en Hugging Face |
| ChenDY/NitroFusion2 | no disponible | no aplica | no disponible | Apache-2.0 | Modelo base en Hugging Face |
| z-image-turbo (familia referenciada en tags) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo se documenta soporte de ingles (`en`) en la model card; el comportamiento con prompts en otros idiomas no esta verificado.
- La fidelidad de `q4f16` (80,26) es ligeramente inferior a la de `fp16` (80,33) frente al grafo float32; en produccion conviene validar la calidad con prompts propios.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad sin el modelo base.
- La memoria medida (8.445 MB) corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- No hay datos de sesgos, riesgo de alucinacion visual ni comportamiento en dominios especificos.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ChenDY/NitroFusion2.
- El repositorio tiene 75 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.
- No se documentan requisitos de version de ONNX Runtime distintas de la 1.29 usada en las mediciones.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/nitrofusion2-ONNX
- Modelo base: https://huggingface.co/ChenDY/NitroFusion2
