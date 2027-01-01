# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Xylolabs/gemma-4-E4B-GGUF es una conversión a formato GGUF y cuantización del modelo google/gemma-4-E4B, desarrollado originalmente por Google DeepMind. Esta ficha distribuye los pesos listos para inferencia con llama.cpp, incluyendo cuantizaciones del modelo principal y proyectores multimodales (Q8_0 y BF16), lo que permite ejecutar un modelo multimodal sobre GPU de consumo.

El modelo base Gemma 4 E4B pertenece a la familia Gemma 4, que incluye variantes densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B). Los modelos pequeños (E2B y E4B) están optimizados para ejecución local en portátiles y dispositivos móviles, con ventana de contexto de 128K y soporte multimodal de texto, imagen, vídeo y audio (audio nativo en E2B, E4B y 12B).

La relevancia de esta conversión concreta está en su eficiencia: la cuantización Xylolabs Q4_K_M-proj8 ocupa 5,33 GB y cabe en una GPU de 8 GB con contexto de 32K, manteniendo un KL medio de 0,01895 frente a los pesos BF16 en WikiText-2 y un 93,77% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; variante E4B); el modelo base admite variantes densas y MoE |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens en el modelo base segun family overview; la cuantizacion Q4_K_M-proj8 cabe en 8 GB con 32K de contexto |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M-proj8 (F32 per-layer embeddings), proyectores multimodal Q8_0 y BF16, BF16 GGUF de referencia; sidecar `.imatrix` (3.95 MB) |
| Idiomas soportados | en, ko (segun model card de la derivacion); el modelo base declara soporte multilingue en mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B forma parte de la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts. La variante E4B pertenece al bloque de modelos pequenos optimizados para ejecución local. El family overview declara soporte nativo de sistema prompt, modos de razonamiento configurables (etiquetas think) y entrada multimodal de texto, imagen con soporte de relacion de aspecto y resolución variables, vídeo y audio nativo en E2B, E4B y 12B.

Esta derivación de Xylolabs se limita a convertir los pesos originales a GGUF y cuantizarlos. Segun la model card, el proceso emplea una matriz de importancia (`imatrix`) y, en la revisión del 7 de diciembre de 2026, se reconstruyó Q4_K_M-proj8 con embeddings por capa en F32 y una matriz de importancia actualizada. Los detalles de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) del modelo base no están incluidos en la información disponible y se remiten al informe técnico arXiv:2607.02770.

## Capacidades

- Generación de texto y razonamiento con modos configurables (etiquetas think).
- Entrada multimodal: texto, imagen con soporte de relación de aspecto y resolución variables, vídeo y audio (audio nativo en el modelo base E4B).
- Soporte de coding y capacidades agénticas mejoradas frente a la generación anterior, con soporte nativo de function calling.
- Soporte nativo del rol `system` en conversaciones.
- Multilingüismo: el modelo base declara más de 140 idiomas; la derivación etiqueta en y ko.
- Cuantizaciones Q4_K_M y Q4_K_M-proj8 para llama.cpp, con proyecto multimodal Q8_0/BF16.
- Uso en modo no conversacional (`-no-cnv`) y conversacional con plantilla Jinja personalizada para el modelo base.

## Casos de uso

- Ejecución local en GPU de consumo: la variante Q4_K_M-proj8 (5,33 GB) permite cargar el modelo en una GPU de 8 GB con 32K de contexto, lo que la hace adecuada para estaciones de trabajo con RTX 4060, RTX 3070 o superiores.
- Análisis de imágenes y vídeo en el borde: el proyect multimodal Q8_0 permite pasar imágenes y fotogramas de vídeo a `llama-mtmd-cli` sin salir del dispositivo, u[til para clasificación de contenido o extracción de descripciones.
- Transcripción y comprensión de audio local: el modelo base E4B admite audio nativo, de modo que pipelines de reuniones o dictados pueden ejecutarse en local sin enviar datos a terceros.
- Agentes de código con function calling: el modelo base incorpora soporte nativo de llamada a funciones, y la derivación GGUF puede integrarse en un servidor llama.cpp expuesto a un agente para automatizar tareas como consultar repositorios o ejecutar scripts.
- Atención al cliente multilingüe: el modelo base soporta más de 140 idiomas y la variante etiquetada cubre en y ko, lo que permite desplegar un asistente conversacional en coreano e inglés con contexto largo (128K en el modelo base).
- Documentación y extracción de datos: con 32K de contexto en 8 GB, el modelo puede procesar contratos, partes médicos o artículos largos en local para resumen y extracción estructurada sin depender de la nube.
- Prototipado de IA en portátil: el tamaño del repo (12 GB) y las cuantizaciones Q4_K_M facilitan la evaluación rápida de un modelo multimodal por parte de desarrolladores que no dispongan de GPU de servidor.

## Benchmarks y rendimiento

La model card recoge métricas de fidelidad de la cuantización frente a los pesos BF16 en WikiText-2 (KL medio y acuerdo top-1). No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | En la GPU | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-proj8 | 5,33 GB | 3,38 GB | 0,01895 | 93,77% | 0,01744 | 94,50% |
| Xylolabs Q4_K_M | 5,13 GB | 3,17 GB | 0,02717 | 92,51% | 0,02412 | 93,58% |

## Requisitos de hardware

- VRAM estimada: Q4_K_M-proj8 ocupa 5,33 GB en disco y 3,38 GB en GPU con `-ngl 99`; Q4_K_M ocupa 5,13 GB en disco y 3,17 GB en GPU.
- GPU recomendadas: la model card indica que Q4_K_M-proj8 cabe en una GPU de 8 GB con contexto de 32K. No se indican modelos concretos de GPU en la información disponible.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (según la model card).
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-mtmd-cli`), compatible con endpoints según las etiquetas del Hub; no se mencionan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/gemma-4-E4B-GGUF (esta ficha) | 7.518.069.290 | 128K en modelo base; 32K verificado en 8 GB con Q4_K_M-proj8 | KL 0,01895 frente a BF16 (Q4_K_M-proj8), top-1 93,77% en WikiText-2 | apache-2.0 | Hugging Face, llama.cpp |
| google/gemma-4-E4B (modelo base) | no disponible | 128K | poids BF16 de referencia; sin benchmarks estándar en la información | apache-2.0 | Hugging Face |
| Xylolabs Q4_K_M (misma familia) | 7.518.069.290 | 128K base | KL 0,02717, top-1 92,51% | apache-2.0 | incluido en el mismo repo |

No se dispone en la información de modelos comparables de otras familias con los que contrastar parámetros y rendimiento.

## Limitaciones y advertencias

- Es una cuantización: la precisión se degrada respecto a BF16 (KL 0,01895 en Q4_K_M-proj8; 0,02717 en Q4_K_M) y puede afectar a tareas sensibles a la fidelidad numérica.
- El modelo base E4B es una variante pequeña y, aunque el family overview declara buen rendimiento en coding y razonamiento, no se aportan benchmarks estándar que lo respalden en esta ficha.
- Idiomas: la derivación solo declara en y ko; aunque el modelo base menciona más de 140 idiomas, la calidad fuera de esos idiomas no está verificada en la información disponible.
- Riesgo de alucinación inherente a modelos generativos; no se documenta en la model card ninguna mitigación específica.
- Uso comercial: licencia Apache 2.0, sin restricciones conocidas de uso comercial en la información disponible.
- Para multimodal hay que descargar también el proyecto (`mmproj-gemma-4-E4B-Q8_0.gguf`) y usar `llama-mtmd-cli`; sin él, solo hay soporte de texto.
- Se requiere una build de llama.cpp concreta (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior) según la model card.
- No se detallan sesgos conocidos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card del modelo base (commit fijado): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- GitHub Gemma: https://github.com/google-gemma
- llama.cpp (build recomendada): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-gguf/
- Benchmark detallado (BENCHMARKS.md): https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
