# radbrad86/Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri

## Resumen

`Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri` es una cuantización de alta fidelidad del modelo MoE Qwen4-35B-A3B, publicada por el usuario radbrad86 sobre el formato FITQ v1.0.3 (trellis quantization) con 4,20 bits por peso. El objetivo declarado es preservar la precisión del modelo original en BF16 (delta de perplejidad de +0,023 %) manteniendo la ventana de contexto nativa completa de 256K tokens en una única GPU de 24 GB (RTX 3090, 4090 o 5090), algo que el modelo en BF16 no permite.

El checkpoint incluye la torre de visión y un drafter MTP, por lo que el pipeline es image-text-to-text y admite entradas multimodales además de texto. Según la model card, la cuantización se complementa con destilación KL post-cuantización y activaciones rotadas de 8 bits (A8), y se evalúa sobre un conjunto de 84 documentos con 201.036 tokens puntuados, alcanzando una divergencia KL media de 0,019416.

Es relevante ahora porque demuestra que es posible servir un MoE de 35B parámetros totales con contexto de 256K en hardware de consumo, con pérdida de calidad prácticamente nula frente al original, y con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con torre de visión y drafter MTP incluidos |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | 3B (A3B, según el nombre del modelo base) |
| Longitud de contexto | 256K nativo (sin escalado YaRN) |
| Tipos de cuantizacion | FITQ 1.0.3 trellis a 4,20 bpw, activaciones de 8 bits (A8), KV cache INT8 |
| Idiomas soportados | Inglés, chino y multilingüe (según etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ (fichero único `.fitq`); no se indica disponibilidad de GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos por token, con ventana de contexto nativa de 256K tokens. El checkpoint cuantizado conserva la torre de visión y el drafter MTP (multi-token prediction) del original, lo que permite decodificación especulativa y entrada de imágenes.

El proceso de cuantización emplea FITQ v1.0.3 de Morrowmake: cuantización trellis con asignación dinámica de sensibilidad en 7 dominios, modo `--pack-mode single-doc` para calibración con documentos no fragmentados y destilación KL post-cuantización simétrica y suave. Las activaciones se rotan y cuantizan a 8 bits (A8) para acelerar la inferencia con kernels CUDA específicos de FITQ. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 256K tokens.
- Generación y edición de código (etiquetas `coding`, `agentic`; el dominio `code_edit` obtiene 99,18 % de acuerdo Top-1 en la evaluación).
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Entrada multimodal imagen-texto gracias a la torre de visión incluida (pipeline `image-text-to-text`).
- Capacidades multilingües en inglés, chino y otros idiomas.
- Decodificación especulativa mediante el drafter MTP incluido (referido en la model card como DFlash2 en el contexto de despliegue).
- No se confirma en la información disponible soporte explícito de tool calling ni de modo de razonamiento extendido.

## Casos de uso

- Asistente de código en local: el modelo puede servir autocompletado, generación y edición de código en una estación de trabajo con una sola RTX 4090, manteniendo fidelidad casi BF16 (KL de código 0,00889) y sin enviar código a servicios externos.
- Agentes autónomos de larga duración: con 256K tokens de contexto nativo y buen rendimiento en el dominio agéntico (mejora del 18,9 % en KL frente al checkpoint de 4,00 bpw), puede mantener el estado de tareas multi-paso extensas en memoria.
- Análisis de documentos extensos: resúmenes, extracción de información y preguntas sobre contratos, informes o bases de código de cientos de miles de tokens, aprovechando la ventana completa sin escalado YaRN.
- Atención al cliente multilingüe: conversaciones multi-turno en inglés, chino y otros idiomas con historial largo, desplegado en una GPU de 24 GB.
- Procesamiento de documentos con imágenes: extracción de datos de facturas, formularios o capturas mediante la torre de visión incluida.
- Investigación reproducible en cuantización: el repositorio incluye el JSON de evaluación, el sidecar SHA-256 y el comando `fitq verify`, lo que permite reproducir y auditar los resultados de KL y perplejidad.
- Despliegue en entornos con restricciones de privacidad: al ser Apache-2.0 y ejecutarse íntegramente en local, encaja en sectores con requisitos de soberanía de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto oficial de 84 documentos (201.036 tokens puntuados, `--kl-mask auto`):

| Metrica | AlphaCentauri 4.20 bpw | FITQ 4.00 bpw (aktor-lab) | AlphaCentauri 3.50 bpw | BF16 original |
|---|---:|---:|---:|---:|
| KL media (84 docs) | 0,019416 | 0,022619 | 0,031568 | referencia |
| KL inversa | 0,019542 | no disponible | no disponible | referencia |
| Mediana por documento | 0,015962 | no disponible | no disponible | referencia |
| KL en código | 0,00889 | no disponible | 0,01219 | referencia |
| Acuerdo Top-1 | 95,61 % | no disponible | no disponible | referencia |
| Acuerdo Top-5 | 99,93 % | no disponible | no disponible | referencia |
| Flips confiados | 0,039 % (43) | no disponible (63) | 0,092 % (102) | referencia |
| Perplejidad | 2,993 | no disponible | no disponible | 2,993 (+0,023 %) |

Mejoras declaradas: -14,16 % de KL global frente al checkpoint de 4,00 bpw (mejor en los 7 dominios evaluados) y -38,49 % frente al hermano de 3,50 bpw. En posiciones de contexto largo (8K-16K) la KL es de 0,01617 con 4 flips confiados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,68 GiB para el modelo completo en GPU (17,86 GiB para el LM), según la model card.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB) para contexto completo de 256K con KV cache INT8 y DFlash2.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; el hermano de 3,50 bpw (15,93 GiB) está pensado para contextos de hasta 512K o para más margen de VRAM.
- Opciones de despliegue: motor Strata (fork `radbrad86/Strata`, rama `fitq-all-in-one`) con kernels CUDA de FITQ y modo `--ple-io direct`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL (84 docs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaCentauri 4.20 bpw (este) | 35B totales / 3B activos | 256K | 0,019416 | Apache-2.0 | Hugging Face, formato FITQ |
| AlphaCentauri 3.50 bpw | 35B totales / 3B activos | hasta 512K en 24 GB | 0,031568 | Apache-2.0 | Hugging Face, formato FITQ |
| aktor-lab FITQ 4.00 bpw | 35B totales / 3B activos | no disponible | 0,022619 | no disponible | Hugging Face, formato FITQ |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 256K | referencia | Apache-2.0 | Hugging Face |

La comparación se limita a checkpoints de la misma familia y al modelo base; no se dispone de datos frente a modelos de otras familias.

## Limitaciones y advertencias

- La evaluación se basa en métricas de divergencia KL y perplejidad frente al BF16; no sustituye a benchmarks de tareas (MMLU, HumanEval, GSM8K), que no se han publicado.
- El formato FITQ es propietario del ecosistema FITQ: requiere el motor Strata con kernels específicos, lo que reduce la portabilidad frente a GGUF o safetensors.
- El repositorio ocupa 81,8 GB, muy por encima del tamaño del checkpoint cuantizado; conviene revisar el contenido antes de descargarlo completo.
- El modelo hereda los sesgos y el riesgo de alucinación del base Qwen4-35B-A3B; no se documentan mitigaciones específicas.
- La cuantización a 4,20 bpw introduce pequeñas desviaciones (43 flips confiados sobre 110.376 tokens de alta confianza); en aplicaciones críticas conviene validar con datos propios.
- Aunque la licencia es Apache-2.0, el uso comercial está sujeto a los términos del modelo base y de las herramientas FITQ.
- El autor es un particular (radbrad86) y el checkpoint tiene 75 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es limitado.
- El contexto de 256K en 24 GB depende de KV cache INT8 y del drafter DFlash2; sin esas optimizaciones la ventana efectiva se reduce.

## Enlaces

- Hugging Face: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri
- Checkpoint hermano 3.50 bpw: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-3.50bpw-AlphaCentauri
- Modelo base: https://huggingface.co/Qwen
- FITQ (Morrowmake, GitHub): https://github.com/Morrowmake/fitq
- FITQ (Morrowmake, Hugging Face): https://huggingface.co/Morrowmake
- FITQ (Morrowmake, X): https://x.com/Morrowmake
- Motor Strata: https://github.com/Niko1221/Strata
- Fork Strata con soporte FITQ: https://github.com/radbrad86/Strata/tree/fitq-all-in-one
- GPTware: https://github.com/GPTwareAiTeam
- Perfil del autor: https://x.com/BradRothman
