# nikolaus714/Molmo3-8B-NF4

## Resumen

Molmo3-8B-NF4 es una cuantización no oficial del modelo multimodal Molmo3-8B desarrollado por el Allen Institute for AI (Ai2). La publica el usuario nikolaus714 y su objetivo es reducir el coste de memoria del decodificador de lenguaje mediante cuantización de 4 bits en formato NF4 (NormalFloat4) con bitsandbytes, manteniendo el cómputo en BF16. Los componentes de visión y de grounding (localización de objetos) permanecen sin cuantizar para preservar la precisión en tareas de percepción visual.

El modelo base es un transformer multimodal de tipo image-text-to-text con 8.695.178.240 parámetros totales, orientado a conversación sobre imágenes, descripción de escenas, lectura de documentos y grounding estructurado. Esta variante cuantizada ocupa 7,4 GB en el repositorio y se carga de forma nativa con Transformers 5.26.0 sin necesidad de código Python personalizado del checkpoint.

Es relevante para desarrolladores que quieran desplegar un modelo multimodal de 8B en GPUs con VRAM limitada sin renunciar al pipeline estándar de Transformers. No obstante, se trata de una conversión de terceros, sin fine-tuning y con validación limitada a pruebas de humo, no a benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de lenguaje y torre de visión; no se detalla la variante interna |
| Parametros totales | 8.695.178.240 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes) en proyecciones de atención y MLP del decodificador; visión y grounding sin cuantizar; cómputo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (export nativo de Transformers, sin custom code) |

## Arquitectura y entrenamiento

El modelo base Molmo3-8B sigue un diseño multimodal compuesto por una torre de visión y un decodificador de lenguaje tipo transformer, con un módulo específico de grounding para tareas de localización visual. Esta variante NF4 cuantiza únicamente las proyecciones de atención y MLP del decodificador de lenguaje a 4 bits con bitsandbytes, dejando la visión y el grounding en precisión completa. El cómputo se realiza en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La cuantización no incluye fine-tuning: es una conversión directa del checkpoint original de Ai2.

## Capacidades

- Generación de texto conversacional a partir de imágenes y prompts multimodales.
- Descripción de escenas, lectura de documentos y extracción de información visual.
- Grounding estructurado: localización de objetos o regiones mediante coordenadas, con ejemplos disponibles en la model card de Ai2.
- Razonamiento visual multi-turno en formato conversacional.
- Integración con el pipeline `image-text-to-text` de Transformers mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Descripción automática de imágenes en pipelines de accesibilidad: el modelo recibe una imagen y un prompt y genera texto alternativo descriptivo, aprovechando el pipeline conversacional de Transformers.
- Extracción de información de documentos escaneados: lectura de facturas, formularios o capturas y respuesta a preguntas sobre su contenido visual.
- Grounding visual para anotación de datasets: localización de objetos o regiones mediante salidas estructuradas, útil para preetiquetar datos de entrenamiento.
- Asistente conversacional multimodal en entornos con VRAM limitada: la cuantización NF4 reduce el peso del decodificador y permite desplegar el modelo en GPUs de consumo con suficiente memoria.
- Moderación de contenido visual asistida: clasificación y descripción de imágenes con un modelo de 8B ejecutable en infraestructura moderada.
- Prototipado rápido de aplicaciones VQA (visual question answering): carga nativa con Transformers 5.26.0 sin código personalizado, lo que simplifica la integración en notebooks y servicios.
- Investigación en cuantización: referencia para comparar el impacto de NF4 en un modelo multimodal frente al checkpoint original de Ai2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye informes de humo (smoke tests) en Linux CUDA y Windows CPU, que no constituyen evidencia de calidad ni una especificación mínima de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,4 GB en safetensors; con overhead de activaciones y cómputo BF16 se recomienda al menos 10-12 GB de VRAM, aunque no hay cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajan GPUs con 12-16 GB o más.
- GPU de consumo: probablemente cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 Ti Super, RTX 4080 y RTX 4090; requiere verificación empírica.
- Opciones de despliegue: Transformers 5.26.0 con bitsandbytes, Accelerate y PyTorch con CUDA. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Molmo3-8B-NF4 (esta ficha) | 8,7B | no disponible | apache-2.0 | Hugging Face, cuantizacion no oficial |
| allenai/Molmo3-8B | 8,7B | no disponible | apache-2.0 | Hugging Face, checkpoint oficial |
| Alternativas multimodales de 7-9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Cuantización no oficial: no está publicada por Ai2 y no ha pasado por un proceso de validación de calidad más allá de pruebas de humo.
- Sin fine-tuning: los posibles degradados de precisión por NF4 no se han corregido con entrenamiento posterior.
- La validación incluida (informes CUDA y CPU) es evidencia de que el modelo carga y ejecuta, no un benchmark de calidad ni una especificación de VRAM.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas para esta variante.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base de Ai2.
- Requiere Transformers 5.26.0, bitsandbytes y una instalación de PyTorch con CUDA; versiones anteriores pueden no cargar el export nativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikolaus714/Molmo3-8B-NF4
- Modelo base oficial: https://huggingface.co/allenai/Molmo3-8B
- Repositorio de variantes del autor: https://huggingface.co/nikolaus714/molmo3
- Export nativo original: https://huggingface.co/nikolaus714/molmo3/tree/91b3f397a7824be022f75c646b65fd5df874d8c1/8b-nf4-transformers-5.26
- Informe de humo Linux CUDA: https://huggingface.co/nikolaus714/Molmo3-8B-NF4/blob/main/validation-cuda.json
- Informe de humo Windows CPU: https://huggingface.co/nikolaus714/Molmo3-8B-NF4/blob/main/validation.json
- Checksums de pesos: https://huggingface.co/nikolaus714/Molmo3-8B-NF4/blob/main/SHA256SUMS
