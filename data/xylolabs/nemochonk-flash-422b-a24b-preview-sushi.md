# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Sushi es una cuantización empaquetada del modelo multimodal mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 422,1B de parámetros totales y 24,1B activos, pensado para cargas de trabajo agénticas y de programación, con una ventana de contexto de 1M de tokens y entrada multimodal de texto e imagen.

El paquete Sushi está optimizado para Macs Apple Silicon de 256 GB, con un peso de 192,95 GB (179,70 GiB) en safetensors y 193,01 GB para el paquete completo. Conserva los expertos enrutados nativos MXFP4 podados, el borrador MTP (multi-token prediction) para decodificación especulativa y el codificador de visión Pixtral de 30 capas.

Su relevancia radica en que permite ejecutar localmente en hardware Apple Silicon un modelo frontera de 422B parámetros con cuantización agresiva, manteniendo una fidelidad medida frente al checkpoint original (KL de 0,004433 en WikiText-2 y 97,45 % de top-1). La licencia es la Mistral 5 Ecosystem Open-Weight License, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal con codificador de visión Pixtral de 30 capas |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (paquete Sushi); variantes GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi-STQ-2.0bpw |
| Idiomas soportados | No disponible (la model card no detalla la lista; se mencionan pruebas en inglés y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (192,95 GB / 179,70 GiB) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware objetivo del paquete | Apple Silicon de 256 GB (macOS 26.2 o posterior) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 422,1B parámetros totales con 24,1B activos, preentrenado conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. La arquitectura combina un transformer con enrutamiento MoE, un codificador de visión Pixtral de 30 capas para entradas de imagen y un borrador MTP (multi-token prediction) que habilita decodificación especulativa. El tokenizer n4-v6 maneja un vocabulario de aproximadamente 262k tokens.

La cuantización Sushi de Xylolabs no reentrena el modelo: parte del checkpoint upstream MXFP4 + BF16 y conserva los expertos enrutados en MXFP4 nativo podado, manteniendo el borrador MTP y el codificador de visión intactos. La fidelidad se midió en NVIDIA H200 frente al checkpoint original con ventanas de 512 tokens y 12 prompts greedy, obteniendo KL de 0,004433 en WikiText-2, 0,002126 en chat Mistral v15 y 0,005091 en texto retenido en inglés y coreano. No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables por petición (Low, High, Max).
- Programación y tareas agénticas de largo horizonte, con uso de herramientas multi-paso.
- Entrada multimodal: procesa texto e imágenes y produce texto.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte de tool calling y function calling orientado a flujos agénticos.
- Razonamiento multi-paso con descomposición explícita de tareas.
- Decodificación especulativa mediante el borrador MTP incluido en el paquete.
- Capacidades multilingües: la model card menciona pruebas en inglés y coreano, pero no publica la lista completa de idiomas.

## Casos de uso

- Copilotos de programación en local: el modelo puede atender autocompletado y refactorización sobre repositorios extensos gracias a su ventana de 1M tokens, ejecutándose en un Mac de 256 GB sin depender de la nube.
- Flujos agénticos multi-paso: con tool calling y esfuerzo de razonamiento configurable, es adecuado para agentes que descomponen tareas largas y llaman a herramientas externas de forma iterativa.
- Análisis de documentos extensos con imágenes: la combinación de 1M de contexto y entrada visual permite procesar informes, contratos o documentación técnica con figuras y tablas en una sola pasada.
- Asistencia en investigación local: investigadores que necesitan un modelo frontera en hardware propio para experimentos con datos sensibles, aprovechando la cuantización MXFP4 para reducir requisitos de memoria.
- Automatización de tareas de oficina con capturas de pantalla: la entrada de imagen permite interpretar interfaces o diagramas y generar texto estructurado a partir de ellos.
- Evaluación y benchmarking de cuantizaciones: el paquete incluye métricas de fidelidad (KL, top-1) frente al checkpoint original, útil para comparar formatos (GGUF, NVFP4, MLX) en un mismo entorno.
- Prototipado de agentes de código en CI/CD: el soporte de tool calling y la ventana larga permiten integrarlo en pipelines que analizan cambios y proponen parches con contexto de todo el repositorio.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización medidas en NVIDIA H200 frente al checkpoint upstream MXFP4 + BF16 (ventanas de 512 tokens, 12 prompts greedy):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Sushi | 192,95 GB | 0,004433 | 97,45 % | 0,002126 | 98,28 % | 0,005091 | 97,74 % | 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete Sushi ocupa 192,95 GB en safetensors (193,01 GB completo), por lo que requiere un Mac Apple Silicon de 256 GB de memoria unificada.
- GPU recomendadas para el modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300 según la model card original.
- En GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de gama alta con menos de 192 GB de VRAM; las variantes MLX-2bit y Sushi-STQ-2.0bpw reducen el tamaño pero no se detallan sus requisitos exactos.
- Opciones de despliegue: servidor `sushi` (v1.11+ en Apple Silicon, macOS 26.2 o posterior) mediante `sushi serve`; también existen variantes GGUF (compatible con llama.cpp/Ollama), NVFP4 y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Sushi | 422,1B totales / 24,1B activos | 1M tokens | Texto e imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | 1M tokens | Texto e imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Mistral) |
| NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1B totales / 24,1B activos | 1M tokens | Texto e imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |
| NemoChonk-Flash-422B-A24B-Preview-MLX-2bit | 422,1B totales / 24,1B activos | 1M tokens | Texto e imagen | Mistral 5 Ecosystem Open-Weight License | Hugging Face (Xylolabs) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, salvo la tabla de fidelidad del paquete Sushi.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; la model card advierte que no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M tokens, no se detalla la lista completa de idiomas soportados; las pruebas de fidelidad solo cubren inglés y coreano.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones de atribución (NOTICE) y puede restringir usos comerciales; es necesario revisar LICENSE.md antes de desplegar en producción.
- Caveat de hardware: el paquete Sushi está diseñado específicamente para Apple Silicon de 256 GB con macOS 26.2 o posterior; no es portable a otras plataformas sin usar las variantes GGUF, NVFP4 o MLX.
- La cuantización MXFP4 introduce pérdida de precisión frente al modelo en BF16, aunque las métricas publicadas muestran una fidelidad alta (top-1 superior al 97 % en las tres pruebas).
- El modelo base es una versión Preview, por lo que puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face (paquete Sushi): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Variante Sushi-STQ-2.0bpw: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-sushi/
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/LICENSE.md
- Benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi/blob/main/BENCHMARKS.md
