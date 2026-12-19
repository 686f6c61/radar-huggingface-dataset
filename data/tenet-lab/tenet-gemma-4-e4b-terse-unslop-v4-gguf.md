# tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF es una cuantización GGUF publicada por tenet-lab sobre el modelo base google/gemma-4-E4B-it, orientada a despliegue en el borde (edge) y en equipos de consumo. No es un modelo entrenado desde cero: se trata de un derivado calibrado y "desenslopizado" del checkpoint oficial de Google, con pesos en formato GGUF listos para llama.cpp, Ollama, LM Studio y PocketPal. El autor declara una cirugía de subespacio ("Terse-Unslop", preset terse-think) con deriva nula en las proyecciones Per-Layer Embedding (PLE) de las 42 capas, más una matriz de importancia (imatrix) construida con 10 fragmentos multidisciplinares de prosa, matemáticas, AST de Python y diffs unificados.

El modelo conserva la modalidad imagen-texto del base (pipeline image-text-to-text) mediante un proyector de visión separado en F16 (mmproj-model-f16.gguf, 944,5 MiB), y se distribuye en tres niveles de cuantización con huellas de 4,72 a 7,45 GiB. La propuesta es relevante ahora porque apunta a un nicho concreto: despliegue local con licencia Apache-2.0 en portátiles de 6-8 GB, Macs con Apple Silicon y dispositivos móviles, con énfasis en casos de seguridad de aplicaciones (AppSec/DevSecOps) y en reducir rechazos falsos del modelo.

Los datos de rendimiento declarados por el autor son GSM8K 0-shot entre 83,33 % y 86,67 % y HumanEval pass@1 entre 91,67 % y 96,67 % según cuantización, con un throughput de 69,9-72,1 tok/s medido en una H200 con una sola ranura. Todos estos resultados están marcados como no verificados en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (con Per-Layer Embeddings, PLE, en 42 capas) y proyector de visión multimodal; detalles internos no disponibles |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | No disponible (el sufijo E4B del base sugiere diseño eficiente, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CKA-Q4_K_M (4,97 GiB), CKA-Q8_0 (7,45 GiB), CKA-IQ4_XS (4,72 GiB); proyector de visión en F16 (944,5 MiB) |
| Idiomas soportados | Inglés (en); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj-model-f16.gguf e imatrix.dat |

## Arquitectura y entrenamiento

El modelo es un fine-tune/cuantización de google/gemma-4-E4B-it. La arquitectura subyacente es la de Gemma 4, con Per-Layer Embeddings (PLE) en 42 capas; el autor indica que las proyecciones PLE (embed_tokens_per_layer, per_layer_input_gate, per_layer_projection), la cabeza de salida y los embeddings de tokens se protegen durante la cuantización con una imatrix de 10 fragmentos que combina prosa, matemáticas, código Python en forma de AST y diffs unificados. El proceso de "Terse-Unslop" se describe como una cirugía de subespacio en una etapa ("Stage-1 Lancet", preset terse-think) con deriva 0.0 en PLE, orientada a reducir la verbosidad y los rechazos falsos del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni sobre si se aplicaron técnicas de RLHF o DPO en esta variante. Tampoco se detalla si el ajuste afectó al proyector de visión, que se distribuye sin modificar en F16. La cuantización emplea el formato CKA-GGUF propio del autor, con niveles Q4_K_M, Q8_0 e IQ4_XS.

## Capacidades

- Generación de texto conversacional en inglés, con ajuste orientado a respuestas concisas ("terse").
- Razonamiento matemático y resolución de problemas tipo GSM8K (83,33-86,67 % declarado en 0-shot).
- Generación de código, con HumanEval pass@1 declarado de 91,67-96,67 % según cuantización.
- Capacidad multimodal imagen-texto heredada del base, mediante el proyector mmproj-model-f16.gguf.
- Enfoque en seguridad de aplicaciones (tags appsec, devsecops) y calibración de rechazos falsos (low-overrefusal, false-refusal-calibration).
- Compatibilidad con llama.cpp, Ollama, LM Studio y PocketPal.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.
- Modo de razonamiento: los benchmarks se midieron con "--reasoning off"; el preset terse-think sugiere la existencia de un modo de pensamiento, pero no se detalla su funcionamiento.

## Casos de uso

- Asistente local en portátil de 6-8 GB: con la variante Q4_K_M (4,97 GiB) el modelo cabe en GPUs de consumo y Macs con memoria unificada, permitiendo un asistente conversacional sin conexión con licencia Apache-2.0.
- Revisión de código y parches en pipelines de CI/CD: el alto pass@1 declarado en HumanEval y el ajuste con diffs unificados lo hacen adecuado para generar y revisar cambios de código en entornos de desarrollo.
- Auditoría de seguridad de aplicaciones (AppSec): los tags devsecops y appsec indican un ajuste orientado a tareas de análisis de seguridad; puede usarse como primer filtro local en revisiones de repositorios antes de escalar a herramientas especializadas.
- Despliegue en móvil con PocketPal: la variante IQ4_XS (4,72 GiB) está pensada para dispositivos con 6 GB de memoria, permitiendo inferencia en el dispositivo sin depender de la nube.
- Procesamiento de documentos con imagen: gracias al proyector de visión F16, puede describir o extraer información de capturas e imágenes en flujos locales de gestión documental.
- Chat de soporte técnico con respuestas concisas: el ajuste "terse" reduce la verbosidad, lo que encaja en interfaces de chat donde se prioriza la brevedad y se quiere evitar que el modelo rechace peticiones legítimas.
- Evaluación comparativa en investigación: al publicarse con imatrix y tres niveles de cuantización, sirve para estudiar el impacto de la cuantización en modelos Gemma 4 pequeños en tareas de matemáticas y código.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), medidos con llama.cpp CUDA, temperatura 0 y razonamiento desactivado:

| Cuantización | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Throughput (H200, 1 slot) |
|---|---|---|---|---|---|
| CKA-Q4_K_M | 4,97 GiB | 83,33 % | 91,67 % | 87,50 % | 72,1 tok/s |
| CKA-Q8_0 | 7,45 GiB | 86,67 % | 91,67 % | 89,17 % | 72,1 tok/s |
| CKA-IQ4_XS | 4,72 GiB | 85,00 % | 96,67 % | 90,83 % | 69,9 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,72-4,97 GiB para IQ4_XS y Q4_K_M; 7,45 GiB para Q8_0. Añadir unos 944,5 MiB si se usa el proyector de visión F16.
- GPU recomendadas: el autor indica portátiles de 6-8 GB y Macs con Apple Silicon para Q4_K_M; 10-16 GB para Q8_0; 6 GB para IQ4_XS en móvil. El throughput se midió en una NVIDIA H200, pero no se especifican requisitos mínimos de GPU dedicada.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB para las variantes de 4 bits; Q8_0 requiere 10-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y PocketPal (según los tags del repositorio).
- Latencia y throughput: 69,9-72,1 tok/s en H200 con una ranura; no hay datos para GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | 7,52 B (metadatos) | No disponible | GSM8K 83,33-86,67 %; HumanEval 91,67-96,67 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | No disponible en esta ficha | Apache-2.0 (según el autor) | Hugging Face |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF (misma familia) | No disponible | No disponible | No disponible | No disponible | GGUF, 9,7 GiB |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF (misma familia) | No disponible | No disponible | No disponible | No disponible | GGUF, 2,6 GiB |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse.

## Limitaciones y advertencias

- Los benchmarks declarados están marcados como no verificados en el model-index; deben tratarse como cifras del autor, no como resultados independientes.
- El modelo está ajustado principalmente en inglés; el soporte multilingüe no está documentado.
- La longitud de contexto no está especificada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La cirugía "Terse-Unslop" modifica el comportamiento del base para reducir rechazos; en aplicaciones sensibles conviene validar que no aumente la generación de contenido inapropiado.
- El proyector de visión se distribuye en F16 y añade ~944,5 MiB; sin él, el modelo no es multimodal.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Google y conviene verificar los términos del checkpoint original.
- El formato CKA-GGUF y la imatrix son específicos del autor; la reproducibilidad de las cifras depende de usar exactamente esos artefactos.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GitHub de tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Foundry: https://foundry.tenet-lab.org
