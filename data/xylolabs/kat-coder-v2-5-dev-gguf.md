# Xylolabs/KAT-Coder-V2.5-Dev-GGUF

## Resumen

KAT-Coder-V2.5-Dev-GGUF es la version cuantizada en formato GGUF del modelo KAT-Coder-V2.5-Dev de Kwaipilot, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B parametros activos por token, entrenado a partir de Qwen3.6-35B-A3B y especializado en generacion de codigo y tareas de agentic coding. La release es solo de texto: los componentes de vision y multimodalidad no estan incluidos.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 35B con solo 3B activos en hardware de consumo mediante cuantizacion GGUF con imatrix, manteniendo una fidelidad alta respecto al modelo BF16 original (KL media de 0.0055 en Q8_0 y 0.0183 en Q4_K_M). El repositorio ofrece multiples niveles de cuantizacion con tamanos desde 13.2 GB hasta 36.85 GB, cubriendo desde GPUs de 16 GB hasta configuraciones de 48 GB o mas.

El modelo esta disponible bajo licencia Apache-2.0, soporta ingles y chino, e incluye un modo de razonamiento interno mediante etiquetas think antes de generar la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 256K segun cuantizacion y memoria disponible (64K con IQ3_XXS, 32K con Q4_K_M, 128K con Q5_K_M, 256K con Q8_0) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (con imatrix) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base esta en formato Hugging Face Transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente al de un modelo denso de 3B mientras se mantiene la capacidad representacional de un modelo de 35B. Fue entrenado a partir de Qwen3.6-35B-A3B y posteriormente sometido a post-entrenamiento mediante SFT y RL, segun indica la model card del modelo base.

El entrenamiento con RL se utilizo, segun el autor, para optimizar comportamientos anomalos: las etiquetas de herramienta anomalas se redujeron 9 puntos porcentuales (de 9.34% a 0.28%) y la repeticion continua en un solo turno se redujo 0.34 puntos porcentuales (de 0.34% a 0%). El modelo emplea un modo de razonamiento interno mediante etiquetas think antes de emitir la respuesta. Esta version GGUF es solo de texto; los componentes de vision del modelo base no estan incluidos.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento interno mediante etiquetas think antes de responder.
- Agentic coding: disenado especificamente para tareas de programacion con agentes.
- Soporte de tool calling / function calling, con mejoras de RL que reducen las etiquetas de herramienta anomalas al 0.28%.
- Razonamiento multi-paso para tareas de agente.
- Capacidades multilingues limitadas a ingles y chino.
- No incluye vision ni capacidades multimodales (solo texto).
- Compatible con endpoints de llama.cpp y con el ecosistema de inferencia local.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con la cuantizacion Q4_K_M (22.1 GB) el modelo cabe en una GPU de 24 GB y permite autocompletado, refactorizacion y generacion de codigo sin enviar datos a la nube, con 32K de contexto.
- Agentes de codigo autonomos en CI/CD: el soporte de tool calling y el entrenamiento RL contra etiquetas de herramienta anomalas (0.28%) lo hacen adecuado para pipelines donde el agente invoca herramientas de build, test y despliegue de forma fiable.
- Revision de codigo automatizada: con Q5_K_M (26.5 GB) y 128K de contexto puede analizar ficheros y diffs extensos, detectar patrones problematicos y sugerir correcciones dentro de un flujo de pull requests.
- Generacion de tests unitarios: el modo de razonamiento interno con etiquetas think permite descomponer la logica de una funcion antes de emitir los casos de prueba, reduciendo la repeticion en un solo turno (0% tras RL).
- Despliegue en entornos con memoria limitada: con IQ3_XXS (13.2 GB) y 64K de contexto puede ejecutarse en GPUs de 16 GB para tareas de asistencia de codigo en equipos de desarrollo con hardware modesto.
- Migracion y traduccion de codigo entre lenguajes: el soporte de ingles y chino permite documentar y comentar codigo en ambos idiomas, util en equipos mixtos.
- Servidor de inferencia compartido: mediante llama-server con Q8_0 (36.85 GB) y 256K de contexto en GPUs de 48 GB o mas, para servir a varios desarrolladores con contextos largos de repositorio.

## Benchmarks y rendimiento

La model card del modelo base menciona resultados SOTA en agentic coding entre modelos de escala similar, pero los datos numericos de benchmarks aparecen unicamente en una imagen (KAT-Coder-V2.5-Dev-Benchmarks.png) y no como tabla de texto en la informacion disponible. No se han podido extraer cifras concretas de MMLU, HumanEval, GSM8K u otros benchmarks.

Los datos de fidelidad de cuantizacion respecto al modelo BF16 (KL media y acuerdo top-1, medidos en WikiText-2, chat en formato del modelo, texto coreano reservado y codigo, con llama.cpp sobre NVIDIA H200) son:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 36.85 GB | 0.0055 | 97.46% |
| Q5_K_M | 26.46 GB | 0.0110 | 96.19% |
| Q4_K_M | 22.12 GB | 0.0183 | 95.21% |
| IQ4_XS | 19.54 GB | 0.0261 | 94.21% |
| Q3_K_M | 16.84 GB | 0.0509 | 91.62% |
| IQ3_XXS | 13.21 GB | 0.1133 | 87.56% |

El autor indica que un cambio de batch size por si solo produce en BF16 una KL media de aproximadamente 0.003, por lo que las cuantizaciones con una brecha menor que ese valor se consideran equivalentes al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la tabla de hardware del autor, incluyendo KV cache y 1 GB de buffers):
  - 16 GB: IQ3_XXS (13.2 GB), contexto de 64K.
  - 24 GB: Q4_K_M (22.1 GB), contexto de 32K.
  - 32 GB: Q5_K_M (26.5 GB), contexto de 128K.
  - 48 GB o mas: Q8_0 (36.8 GB), contexto de 256K.
- GPU recomendadas: NVIDIA H200 para las mediciones de fidelidad del autor; en general, GPUs con 16 GB o mas de VRAM (RTX 4090 de 24 GB, A100 de 40/80 GB, H100 de 80 GB).
- Cabe en GPU de consumo: si, desde una GPU de 16 GB con IQ3_XXS hasta una RTX 4090 de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (version b13435 del 17 de diciembre de 2026 o posterior), llama-server, y el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-Dev-GGUF (este) | 35B totales / 3B activos (MoE) | Hasta 256K segun cuantizacion | Apache-2.0 | GGUF | Derivado de Qwen3.6-35B-A3B; solo texto |
| KAT-Coder-V2.5-Dev (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face Transformers | Version BF16 sin cuantizar; solo texto |
| Qwen3.6-35B-A3B (modelo origen) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo del que deriva KAT-Coder-V2.5-Dev |

No hay datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: los componentes de vision y multimodalidad del modelo base no estan incluidos y no estan disponibles en esta release.
- Idiomas limitados: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible; como modelo de codigo, puede generar APIs o funciones inexistentes.
- Sesgos conocidos: no disponible.
- Las cuantizaciones de baja precision (Q3_K_M e IQ3_XXS, por debajo de 4.5 bpw) degradan notablemente la fidelidad: KL media de 0.0509 y 0.1133 respectivamente, con acuerdo top-1 del 91.62% y 87.56%, por lo que se recomiendan solo para entornos con memoria limitada.
- El contexto maximo depende de la cuantizacion elegida: con Q4_K_M en 24 GB solo se dispone de 32K de contexto.
- Requiere llama.cpp b13435 (17 de diciembre de 2026) o posterior, lo que puede limitar la compatibilidad con versiones antiguas del ecosistema.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; consultar NOTICE del repositorio.
- El modelo emplea etiquetas think para razonamiento interno; los consumidores de la salida deben gestionar correctamente estas etiquetas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Informe tecnico (arXiv): https://huggingface.co/papers/2607.05471
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kat-coder-v2.5-dev-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/KAT-Coder-V2.5-Dev-GGUF/blob/main/NOTICE
