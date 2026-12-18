# Younicorn/z-image-turbo-ONNX

## Resumen

Younicorn/z-image-turbo-ONNX es una conversión a ONNX Runtime de un modelo de difusión texto-a-imagen denominado Z-Image-Turbo, derivado del repositorio cretz/Z-Image-Turbo-ONNX-sharded. El autor empaqueta en un único repositorio todos los grafos ONNX por precisión (`onnx/{componente}_{precisión}.onnx` con pesos externos `.onnx_data`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch.

El modelo emplea una arquitectura de difusión basada en transformer (etiquetada como `s3-dit` en los tags), optimizada para ejecución en navegador vía WebGPU y en dispositivos móviles. La ficha publica dos precisiones: `fp16` (20,3 GB, solo GPU) y `q4f16` (6,3 GB, pesos de 4 bits con cómputo fp16), esta última con una fidelidad de 79,57 frente a 80,07 de fp16 en similitud coseno sobre prompts en inglés, y un rendimiento medido de 0,24 imágenes/s con 8,3 GB de memoria en una RTX 4070 Ti.

Es relevante porque demuestra que un modelo de difusión de gran tamaño puede cuantizarse a 4 bits con pérdida mínima de calidad y ejecutarse en GPUs de consumo o entornos web, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión basada en transformer (tags: `s3-dit`, `diffusion`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no de contexto textual) |
| Tipos de cuantizacion | fp16 (20.264 MB), q4f16 (6.338 MB, pesos 4 bits y computo fp16) |
| Idiomas soportados | no disponible (evaluado con prompts en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

## Arquitectura y entrenamiento

La arquitectura es un modelo de difusión de tipo DiT (diffusion transformer), etiquetado en los tags como `s3-dit`, con componentes separados exportados a ONNX: decodificador (fusionado o en par dividido), `scheduler_step` y `vae_pre_process`. El repositorio no detalla el número de parámetros, la composición del dataset de entrenamiento ni si se aplicó RLHF/DPO o destilación por destilación de pasos; el sufijo "Turbo" sugiere una variante optimizada para pocos pasos de muestreo, pero no se aporta confirmación técnica en la información disponible.

La innovación destacable es la doble precisión exportada: `fp16` como referencia de calidad (similitud coseno 80,07) y `q4f16` con pesos cuantizados a 4 bits (similitud 79,57, una pérdida de 0,5 puntos), lo que reduce el tamaño de 20,3 GB a 6,3 GB. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Generación de texto-a-imagen mediante difusión (pipeline `text-to-image`).
- Ejecución en navegador mediante WebGPU y en dispositivos móviles (tags `webgpu`, `browser`, `mobile`).
- Carga directa desde cualquier runtime de ONNX Runtime: Python, C++, C#, transformers.js.
- Componentes separados por precisión (`onnx/{componente}_{precisión}.onnx`), con decodificador fusionado o en par dividido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni multilingüismo.

## Casos de uso

- Generación de imágenes en navegador sin backend: el grafo `q4f16` de 6,3 GB se carga con transformers.js y WebGPU para crear imágenes directamente en el cliente, evitando costes de servidor.
- Aplicaciones móviles de edición creativa: la cuantización a 4 bits y la memoria medida de 8,3 GB permiten integrar generación de imágenes en apps de escritorio o móviles de gama alta con GPU.
- Prototipado rápido en Python con ONNX Runtime: cualquier script puede cargar los grafos y generar imágenes sin instalar PyTorch ni el stack de difusión completo.
- Servicios de generación de imágenes en GPU de consumo: con 0,24 imágenes/s en una RTX 4070 Ti, es viable para demos, pruebas A/B y generación por lotes de baja concurrencia.
- Integración en pipelines C++/C# de escritorio: el formato ONNX permite incrustar el modelo en aplicaciones nativas sin dependencias de Python.
- Evaluación de cuantización de modelos de difusión: la comparación fp16 frente a q4f16 con similitud coseno sirve como referencia para estudiar el impacto de la cuantización a 4 bits en DiT.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad (similitud coseno, prompts en ingles) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 20.264 MB | GPU | 80,07 | no disponible | no disponible |
| q4f16 | 6.338 MB | GPU | 79,57 | 0,24 imagenes/s | 8.275 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La calidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). No se publican resultados de benchmarks estándar (FID, CLIP score, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8.275 MB medidos para `q4f16` en carga ligera; `fp16` requiere cargar 20.264 MB de pesos, por lo que excede los 12 GB de una RTX 4070 Ti en su totalidad y necesita GPU de mayor memoria o descarga por capas.
- GPU recomendadas: RTX 4070 Ti (12 GB) para `q4f16`; para `fp16` se requiere una GPU con más de 20 GB (A100, H100, RTX 4090 de 24 GB).
- Cabe en GPU de consumo: sí, `q4f16` en GPUs de 12 GB o superiores; `fp16` no cabe en la mayoría de GPUs de consumo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión ONNX).
- Latencia y throughput: 0,24 imágenes/s en `q4f16` sobre RTX 4070 Ti; no se reporta latencia para `fp16` ni para CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia es el modelo base `cretz/Z-Image-Turbo-ONNX-sharded`, del que esta ficha es una conversión con múltiples precisiones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/z-image-turbo-ONNX | no disponible | no disponible | 0,24 img/s (q4f16, RTX 4070 Ti) | Apache-2.0 | ONNX multi-precision |
| cretz/Z-Image-Turbo-ONNX-sharded | no disponible | no disponible | no disponible | Apache-2.0 | ONNX fragmentado |

## Limitaciones y advertencias

- Idiomas: la evaluación de calidad se realizó con prompts en inglés; el rendimiento con otros idiomas no está documentado.
- Riesgo de alucinación visual y sesgos: no se documentan sesgos conocidos ni análisis de sesgo del modelo base.
- Componentes ausentes en `q4f16`: el autor advierte que `scheduler_step` y `vae_pre_process` no están incluidos en `q4f16` y deben tomarse de la variante `fp16`, lo que complica el despliegue exclusivamente en 4 bits.
- Licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original.
- Memoria: los 8.275 MB medidos corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Tamaño del repositorio: 37,8 GB, lo que dificulta su descarga y almacenamiento en entornos con espacio limitado.
- Sin datos de parámetros, contexto ni benchmarks estándar: no es posible comparar objetivamente con otros modelos de difusión sin información adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/z-image-turbo-ONNX
- Modelo base: https://huggingface.co/cretz/Z-Image-Turbo-ONNX-sharded
