# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una cuantización en formato GGUF del modelo de texto extraído de nvidia/Cosmos3-Nano, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base procede de NVIDIA, y según la model card del autor de la cuantización, el componente de texto parte de Qwen3-VL-8B, del que se extrajo la torre de texto, se convirtió a GGUF y se cuantizó. El repositorio contiene pesos de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) y ocupa 25,9 GB en total, distribuyendo varias cuantizaciones.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local y ligera para un modelo de la familia Cosmos 3 de NVIDIA, con cuantizaciones calibradas mediante imatrix y métricas de fidelidad frente a BF16 (KL y coincidencia top-1) publicadas para inglés y coreano. El contexto operativo recomendado en la model card alcanza hasta 64K tokens en GPUs de 24 GB o superiores y en Apple Silicon, lo que lo sitúa en la categoría de modelos de 8B utilizables en hardware de consumo.

La licencia es OpenMDW-1.1, con la licencia Apache 2.0 de Qwen incluida en el repositorio. El modelo está etiquetado para generación de texto conversacional en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base deriva de la torre de texto de Qwen3-VL-8B según la model card) |
| Parametros totales | 8.190.735.360 (~8,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 64K tokens según la model card (ejemplo de ejecución con `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS (con imatrix) |
| Idiomas soportados | en, ko |
| Licencia | openmdw-1.1 (incluye Apache 2.0 de Qwen en `APACHE_LICENSE`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura, datos de entrenamiento ni proceso de alineación (RLHF/DPO) en la información proporcionada. La model card indica que el modelo base es nvidia/Cosmos3-Nano y que el componente de texto se extrajo de Qwen3-VL-8B, se convirtió a GGUF y se cuantizó. El proceso de cuantización emplea imatrix y publica métricas de fidelidad frente a BF16 en inglés y coreano.

Las cuantizaciones disponibles y sus métricas declaradas son:

| Cuantizacion | Tamano | KL medio vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| IQ4_XS | 4,56 GB | 0,0222 | 92,26% |

No se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Ejecución mediante llama.cpp (`llama-cli` y `llama-server`) con soporte de plantilla Jinja (`--jinja`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o visión: no disponibles en la información proporcionada para esta cuantización de texto.
- No se indica soporte de modo pensamiento ni etiquetas think.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: usar Q8_0 (8,71 GB) para obtener la mayor fidelidad frente a BF16 (KL 0,0013) en tareas de generación de texto en inglés y coreano.
- Servidor de inferencia ligero con `llama-server`: exponer el modelo con la misma interfaz que llama.cpp para integrarlo en aplicaciones internas con contexto de hasta 8K o más según hardware.
- Ejecución en Apple Silicon: aprovechar el soporte Metal de llama.cpp para correr Q5_K_M o IQ4_XS en Macs con memoria unificada, priorizando velocidad y huella reducida.
- Prototipado de asistentes conversacionales bilingües inglés-coreano: el modelo está etiquetado para ambos idiomas y la model card reporta métricas de fidelidad evaluadas en esos dos idiomas.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 publicadas para seleccionar el equilibrio entre tamaño y calidad según el presupuesto de VRAM.
- Integración en pipelines de CI/CD para pruebas de regresión de texto: al ser un GGUF ejecutable en CPU, permite validar respuestas en entornos sin GPU.
- Investigación sobre cuantización con imatrix: el repositorio sirve como referencia reproducible de cuantizaciones calibradas con métricas de degradación publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | KL medio vs BF16 | Coincidencia top-1 vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| IQ4_XS | 4,56 GB | 0,0222 | 92,26% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,56 GB (IQ4_XS) y 8,71 GB (Q8_0) solo para pesos; hay que añadir el coste del contexto KV.
- GPU recomendadas: la model card indica que cabe en GPUs de 24 GB o superiores (por ejemplo, RTX 3090, RTX 4090, A5000) y en Apple Silicon Macs, hasta 64K de contexto con Q8_0.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más; con cuantizaciones IQ4_XS o Q5_K_M es viable en GPUs de 8-12 GB para contextos moderados, aunque la model card no detalla cifras para esos casos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con CUDA, Metal o CPU. Se requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base declarado es nvidia/Cosmos3-Nano y el componente de texto parte de Qwen3-VL-8B, pero no se han facilitado métricas que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF (esta ficha) | ~8,2B | hasta 64K | openmdw-1.1 | GGUF en Hugging Face |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-VL-8B (origen de la torre de texto) | no disponible | no disponible | Apache 2.0 (según model card) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de texto, debe validarse en producción.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés y coreano; no se garantiza calidad en otros idiomas. El contexto máximo declarado es de hasta 64K tokens con Q8_0 en hardware adecuado.
- Restricciones de licencia: OpenMDW-1.1 es la licencia del repositorio; se incluye además la Apache 2.0 de Qwen en `APACHE_LICENSE`. Deben revisarse los términos de OpenMDW-1.1 antes de uso comercial.
- Es una cuantización: las métricas KL y top-1 muestran degradación creciente al bajar de Q8_0 a IQ4_XS (de 0,0013 a 0,0222 de KL medio), por lo que conviene seleccionar la cuantización en función de la tolerancia a errores.
- Requiere una versión concreta o posterior de llama.cpp (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones antiguas pueden no cargar el modelo correctamente.
- No se documentan capacidades de visión, tool calling ni agentes para esta cuantización de texto; no deben asumirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Benchmarks del repositorio: ./BENCHMARKS.md (referenciado en la model card)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
