# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

`Xylolabs/gemma-4-31B-it-GGUF` es una conversión a formato GGUF y posterior cuantización del modelo multimodal `google/gemma-4-31B-it`, publicada por Xylolabs. El modelo base es un modelo de tipo image-text-to-text (acepta texto e imagen como entrada y genera texto), con 30.697.345.596 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de 31B. La conversión está pensada para ejecutarse con `llama.cpp` en CUDA, Metal o CPU, y el repositorio incluye 18 ficheros cuantizados en distintos niveles de precisión, además de los sidecars necesarios para la parte de visión.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 31B en hardware de consumo o en GPUs de gama profesional con VRAM limitada, a cambio de una pérdida de precisión medible y documentada. El autor publica métricas de divergencia KL y de acuerdo top-1 frente a la referencia BF16 en GPU completa, lo que permite elegir el nivel de cuantización en función del presupuesto de memoria y de la tolerancia a la degradación.

El modelo está etiquetado con licencia Apache 2.0 y soporte declarado de inglés y coreano. La model card indica que la conversión y cuantización fueron realizadas por Xylolabs a partir de los pesos originales de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es multimodal image-text-to-text; no se detalla la arquitectura interna en la información proporcionada) |
| Parametros totales | 30.697.345.596 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 64K según la tabla de hardware del autor (32K en configuraciones de 24 GB y 32 GB; 64K en 48 GB) |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, Q3_K_M, IQ4_XS-imat, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 ficheros en total) |
| Idiomas soportados | inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más sidecars `mmproj` en F16 y Q8_0 para la parte de visión, e `imatrix` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `google/gemma-4-31B-it`: no se especifica si es un transformer denso, un modelo híbrido ni el detalle de sus capas de atención. Lo que sí se indica es que el pipeline es `image-text-to-text`, es decir, que el modelo procesa imágenes y texto conjuntamente, y que la parte visual se sirve mediante ficheros `mmproj` separados (`mmproj-gemma-4-31B-it-F16.gguf` de 1.199 GB y `mmproj-gemma-4-31B-it-Q8_0.gguf` de 0.810 GB), un patrón habitual en las conversiones GGUF de modelos multimodales para `llama.cpp`.

Tampoco se proporcionan datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card únicamente documenta el proceso de conversión y cuantización: los pesos originales de Google se transformaron a GGUF y se cuantizaron con una matriz de importancia (`gemma-4-31B-it.imatrix`, 27.52 MB) que guía la cuantización de los niveles IQ. El autor recomienda usar `llama.cpp` en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, y menciona que el modelo admite un modo de razonamiento que puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat gestionada por `llama.cpp` mediante `--jinja`.
- Procesamiento de imagen y texto combinados (`image-text-to-text`), mediante los sidecars `mmproj` en F16 o Q8_0.
- Modo de razonamiento opcional: la model card menciona la posibilidad de activar o desactivar el pensamiento interno mediante el parámetro `enable_thinking`; cuando está activo, el modelo emplea etiquetas think.
- Capacidad multilingüe limitada a inglés y coreano según las etiquetas del Hub.
- Ejecución en CUDA, Metal y CPU a través de `llama.cpp` (`llama-cli` y `llama-server`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, audio ni otras modalidades distintas de texto e imagen.

## Casos de uso

- Asistente conversacional local con entrada de imágenes: el modelo puede recibir una captura o una fotografía junto con una pregunta en texto y responder en inglés o coreano. Es adecuado porque el pipeline `image-text-to-text` está soportado de forma nativa mediante los ficheros `mmproj` y se ejecuta con `llama-server` en una máquina con GPU de 24 GB o más.
- Despliegue en estaciones de trabajo con GPU de consumo: con la cuantización Q3_K_M (15.3 GB) el modelo cabe en una GPU de 24 GB con contexto de 32K, lo que permite uso interactivo local sin depender de la nube.
- Procesamiento por lotes de documentos con imágenes en servidor: usando Q8_0 (32.6 GB) en una GPU de 48 GB y contexto de 64K, el modelo puede atender conversaciones largas o documentos extensos con una degradación mínima frente a BF16 (KL media de 0.0015).
- Servicio de API compatible con OpenAI: la etiqueta `endpoints_compatible` y el soporte de `llama-server` permiten exponer el modelo como endpoint HTTP para integrarlo en aplicaciones existentes.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de KL y top-1 para 18 ficheros, lo que lo convierte en un caso práctico para estudiar el compromiso entre tamaño, memoria y fidelidad de la cuantización.
- Investigación sobre modelos multimodales en entornos sin acceso a GPUs de datacenter: la conversión a GGUF permite reproducir experimentos con un modelo de 31B en hardware modesto, a costa de aceptar la pérdida de precisión documentada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 en GPU completa (`-ngl 99`, 8x1024 chunks de plantilla de chat). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| IQ2_M | 10.749 GB | 0.3654 | 79.60% |
| IQ3_XXS | 11.831 GB | 0.2274 | 84.64% |
| Q3_K_M | 15.287 GB | 0.1059 | 89.26% |
| IQ4_XS-imat | 16.736 GB | 0.0497 | 93.03% |
| Q4_K_M | 18.308 GB | 0.0353 | 93.69% |
| Q5_K_M | 21.846 GB | 0.0114 | 96.75% |
| Q6_K | 25.201 GB | 0.0044 | 97.97% |
| Q8_0 | 32.636 GB | 0.0015 | 98.78% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 11 GB en IQ2_M hasta 32.6 GB en Q8_0, según el tamaño de cada fichero GGUF.
- Configuraciones recomendadas por el autor:
  - 24 GB de memoria: `Q3_K_M` (15.3 GB) con contexto de 32K.
  - 32 GB de memoria: `Q5_K_M` (21.8 GB) con contexto de 32K.
  - 48 GB de memoria: `Q8_0` (32.6 GB) con contexto de 64K.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; las configuraciones de 24, 32 y 48 GB de VRAM son compatibles con GPUs profesionales de gama alta (por ejemplo, series A100, H100 o RTX 4090 según el caso) y con GPUs de consumo de 24 GB en la configuración Q3_K_M.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con la cuantización Q3_K_M y contexto de 32K.
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-server`) en CUDA, Metal o CPU, con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. También es compatible con endpoints según la etiqueta del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en benchmarks de tareas para este modelo ni para alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-GGUF | 30.697.345.596 | hasta 64K (según configuración de memoria) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-31B-it | no disponible | no disponible | no disponible en la información | modelo base en Hugging Face |
| Alternativas de ~30B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: incluso en Q8_0 el acuerdo top-1 con BF16 es del 98.78%, y en los niveles bajos (IQ2_M) baja al 79.60% con una KL media de 0.3654. Para tareas sensibles a la precisión conviene usar Q5_K_M o superior.
- Los idiomas soportados según las etiquetas son inglés y coreano; no hay evidencia de soporte de español ni de otros idiomas en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- La arquitectura interna, los datos de entrenamiento y las etapas de alineación del modelo base no están documentados en esta ficha; para evaluar riesgos de sesgo o alucinación conviene consultar la model card de `google/gemma-4-31B-it`.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el fichero `LICENSE` del repositorio y las condiciones del modelo base de Google.
- Requiere una versión concreta de `llama.cpp` (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no cargar correctamente los ficheros o el modo de razonamiento.
- El modo de razonamiento (etiquetas think) está activado por defecto según la model card; para respuestas directas debe desactivarse explícitamente con `enable_thinking`.
- El repositorio ocupa 272.5 GB en total, por lo que la descarga completa de los 18 ficheros no es práctica; conviene descargar solo la cuantización y los sidecars necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-gguf/
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` dentro del repositorio de Hugging Face
