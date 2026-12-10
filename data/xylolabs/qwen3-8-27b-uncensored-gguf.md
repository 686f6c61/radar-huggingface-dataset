# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una redistribución cuantizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs (con artefactos heredados del usuario hletrd, según se desprende de la model card). Se trata de un ajuste fino del modelo base de Qwen en el que se ha eliminado la "dirección de rechazo" de los pesos, una técnica conocida como abliteration, de modo que el modelo responde a solicitudes que el original declina. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, con once niveles de cuantización y dos proyectores multimodales.

El modelo conserva la arquitectura del Qwen3.8-27B original (27.320.697.856 parámetros, pipeline image-text-to-text), por lo que mantiene capacidades de visión y de generación de texto. El repositorio ocupa 168,2 GB e incluye pesos desde Q8_0 (29,0 GB) hasta Q2_K (9,9 GB), además de un importance matrix de 512 tokens empleado para calibrar las cuantizaciones de menor precisión.

Su relevancia es doble: por un lado, ofrece una vía práctica de ejecutar un modelo de 27B con visión en hardware de consumo (una RTX 4090 puede cargar el Q4_K_M de 16,6 GB con 32K de contexto); por otro, el proceso de abliteration altera el comportamiento de seguridad del modelo original, lo que exige una evaluación cuidadosa antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen/Qwen3.8-27B); no se detalla en la model card |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | hasta 256K según la tabla de hardware de la model card (32K en 24 GB, 128K en 48 GB, 256K en 80 GB o más) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko (según los metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye importance matrix `.imatrix` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de su identificador y su naturaleza multimodal (image-text-to-text). Lo que sí se documenta con precisión es el proceso de modificación: se parte de los pesos de Qwen/Qwen3.8-27B, se elimina de ellos la dirección de rechazo (abliteration) y el resultado se convierte a GGUF y se cuantiza. No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica destacable está en el pipeline de cuantización: las cinco nuevas cuantizaciones (Q2_K, IQ3_S, IQ3_M, Q4_K_S y Q5_K_M) emplean mapas de tipos por tensor derivados de una escalera de precisión mixta buscada específicamente para Qwen3.8-27B, calibrada con el importance matrix publicado de 512 tokens. Los pesos MTP (multi-token prediction) quedan sin calibrar, por lo que la model card recomienda decodificación simple con MTP desactivado. Se requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` de llama.cpp o posterior.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con `--jinja`.
- Entrada de imágenes mediante los proyectores `mmproj` en F16 (0,928 GB) o Q8_0 (0,629 GB).
- Modo de razonamiento activable por defecto; puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas sin pase de razonamiento.
- Respuestas a solicitudes que el modelo base rechaza, gracias a la eliminación de la dirección de rechazo en los pesos.
- Soporte de decodificación especulativa MTP en el modelo base, aunque los pesos MTP de esta versión no están calibrados y la model card recomienda desactivarlos.
- Idiomas: inglés y coreano según los metadatos; no se garantiza un rendimiento equivalente en castellano.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente conversacional local con visión: cargando el Q4_K_M (16,6 GB) en una RTX 4090 con 32K de contexto, el modelo puede mantener diálogos multi-turno sobre imágenes sin depender de APIs externas.
- Procesamiento de documentación técnica con imágenes: el proyector multimodal permite extraer y razonar sobre diagramas, capturas de pantalla o figuras incluidas en manuales, con contexto suficiente para documentos extensos en configuraciones de 128K o 256K.
- Investigación sobre alineación y seguridad: el contraste entre este modelo abliterated y el Qwen3.8-27B original sirve para estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento y a las capacidades generales.
- Generación de contenido creativo sin restricciones de filtrado: escritura de ficción, guiones o material narrativo que el modelo base podría declinar, ejecutada en local sobre hardware de consumo.
- Despliegue en estaciones de trabajo con memoria unificada: en un Mac Studio M5 Max o Ultra (128-512 GB), el Q8_0 (29,0 GB) permite servir el modelo con 256K de contexto y visión activada.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16, lo que permite medir el impacto de cada nivel de cuantización en un pipeline de investigación.
- Inferencia por lotes en servidor: con una H100 o H200 y `llama-server`, el Q8_0 ofrece la máxima fidelidad disponible en GGUF para tareas de generación a gran escala.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1 frente a los pesos BF16 del propio modelo), no benchmarks de capacidades como MMLU o HumanEval. Los valores de las cinco nuevas cuantizaciones están pendientes.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 9,9 GB (Q2_K) hasta 29,0 GB (Q8_0); añadir 0,6-0,9 GB si se activa la entrada de imágenes con el proyector mmproj.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K de contexto.
- GPU profesional: RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y 128K de contexto; H100, H200, B200 o B300 con Q8_0 y 256K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256-512 GB) con Q8_0 y 256K de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en el commit indicado; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored (este) | 27,3B | hasta 256K | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Si | Apache 2.0 | safetensors (y otras conversiones) |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada; la referencia más directa es el modelo base, del que este se diferencia únicamente por la eliminación de la dirección de rechazo y la cuantización a GGUF.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo de los pesos: el modelo responderá a solicitudes que el original declina, lo que puede incluir contenido dañino, ilegal o inseguro. No se ha publicado ninguna evaluación de seguridad de esta variante.
- No se han publicado benchmarks de capacidades; solo se conoce la fidelidad de cuantización frente a los pesos BF16. Se desconoce si la abliteration degrada razonamiento, código o matemáticas.
- Los pesos MTP no están calibrados: la decodificación especulativa debe desactivarse según la model card.
- Idiomas documentados limitados a inglés y coreano; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de 27B, agravado por la ausencia de evaluaciones publicadas tras la modificación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; conviene revisar el archivo `NOTICE` del repositorio.
- El repositorio ocupa 168,2 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue una cuantización.
- La model card enlaza a una licencia bajo el usuario `hletrd`, no `Xylolabs`, lo que sugiere una procedencia de artefactos que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp (commit requerido): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE
