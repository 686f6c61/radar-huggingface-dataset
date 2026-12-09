# TiGa-RCE/orpheus-3b-0.1-ft-oQ8e

## Resumen

Orpheus-3b-0.1-ft-oQ8e es una cuantización en 8 bits del modelo Orpheus 3B, un modelo de lenguaje basado en la arquitectura Llama con 3.300.867.072 parámetros. El checkpoint ha sido publicado por el usuario TiGa-RCE en Hugging Face y está específicamente formateado para la librería MLX, el framework de Apple para ejecutar modelos en silicio de la compañía (chips M1/M2/M3/M4). La model card indica que la cuantización se ha realizado con la herramienta oQ de oMLX (versión v0.8.6rc1), empleando cuantización de precisión mixta.

El modelo base, Orpheus 3B, no se describe en la información disponible; la model card del checkpoint cuantizado no incluye detalles sobre el entrenamiento, los datos utilizados ni las capacidades del modelo original. El sufijo "ft" sugiere un ajuste fino sobre una base previa, pero no se confirma en la documentación. El checkpoint ocupa 3.507 GB (3.266 GiB) en disco, con un promedio efectivo de 8,500 bits por peso.

La relevancia de esta ficha es limitada por la escasez de información: se trata de un artefacto de cuantización para MLX, no de un modelo con documentación propia. Aun así, resulta útil para desarrolladores que trabajen en Mac con Apple Silicon y necesiten ejecutar un modelo de 3B parámetros en 8 bits con un consumo de almacenamiento reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (según tag de Hugging Face); detalles no disponibles |
| Parámetros totales | 3.300.867.072 (3,301B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Affine 8-bit con grupo de 64 (99,995% de los pesos); BF16 (0,005%) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, MLX (librería mlx) |
| Bits efectivos por peso | 8,500 |
| Tamaño del repo | 3,5 GB (3.507 GB / 3.266 GiB) |

## Arquitectura y entrenamiento

La información disponible solo confirma que el modelo se etiqueta como "llama" en Hugging Face, lo que sugiere una arquitectura transformer decoder-only con atención multi-cabeza estándar. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la función de activación. Tampoco se documenta si emplea atención con ventana deslizante, GQA (grouped-query attention) u otras variantes.

Respecto al entrenamiento, la model card no proporciona ningún dato: no se indica el número de tokens, la composición del dataset, la existencia de RLHF, DPO o ajuste fino supervisado. El sufijo "ft" en el nombre podría indicar un ajuste fino, pero no se detalla sobre qué base ni con qué objetivos. La única información técnica concreta es el proceso de cuantización: oMLX v0.8.6rc1 aplicó cuantización afín de 8 bits con tamaño de grupo 64 a prácticamente todos los pesos (99,995%), dejando un 0,005% en BF16, lo que resulta en 8,500 bits efectivos por peso. No se documentan innovaciones como decodificación especulativa, atención lineal o modos de razonamiento.

## Capacidades

- Generación de texto: capacidad esperable en un modelo Llama de 3B, pero no confirmada en la documentación.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon mediante MLX: confirmada por la librería y el formato del checkpoint.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está empaquetado para MLX, por lo que se puede cargar directamente en un Mac con chip M1/M2/M3/M4 y ejecutar sin GPU dedicada, aprovechando la memoria unificada.
- Prototipado rápido en portátil: con 3,5 GB en disco y 8 bits por peso, cabe en equipos con 8 GB o 16 GB de RAM unificada, lo que permite experimentar con generación de texto sin infraestructura de servidor.
- Evaluación de la cuantización oQ: investigadores que quieran comparar la calidad de la cuantización mixta de oMLX frente a otras alternativas (GGUF Q8_0, AWQ, etc.) pueden usar este checkpoint como referencia.
- Aplicaciones de escritorio offline: al no requerir conexión ni servidores externos, encaja en herramientas de escritorio para Mac que necesiten generación de texto privada.
- Fine-tuning ligero sobre MLX: al estar en formato MLX y safetensors, puede servir como punto de partida para ajustes con LoRA en Apple Silicon, siempre que se confirme la licencia.
- Docencia y demostraciones: un modelo de 3B en 8 bits es manejable para talleres sobre cuantización y despliegue local en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,3–3,5 GB para los pesos en 8 bits, más overhead de activaciones y caché KV (no cuantificado). En la práctica, se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está pensado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- ¿Cabe en GPU de consumo? No se documenta soporte para CUDA ni para GPUs NVIDIA/AMD; el checkpoint es específico de MLX.
- Opciones de despliegue: MLX (librería mlx), oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia estructural, el checkpoint se podría contrastar con otras cuantizaciones del mismo modelo base Orpheus 3B (por ejemplo, versiones GGUF), pero no se dispone de datos de esas alternativas en la información consultada.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta arquitectura detallada, entrenamiento, idiomas ni capacidades, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Orpheus 3B antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos sobre mitigaciones.
- Sesgos: no documentados; se desconoce la composición del dataset de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; no se puede asumir un contexto largo ni soporte multilingüe.
- Especificidad de plataforma: el checkpoint está cuantizado para MLX y no es directamente utilizable en CUDA, ROCm ni en la mayoría de frameworks de servidor.
- Repo sin descargas ni likes: no hay evidencia de validación por parte de la comunidad; conviene tratar el artefacto con cautela y verificar la integridad de los pesos.
- Cuantización de precisión mixta: aunque el 99,995% de los pesos está en 8 bits, el 0,005% en BF16 puede introducir heterogeneidad; la calidad final frente al modelo original no está medida en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ8e
- Repositorio de oMLX/oQ (referenciado en la model card): https://github.com/jundot/omlx
