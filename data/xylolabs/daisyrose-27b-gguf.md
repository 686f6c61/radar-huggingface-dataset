# Xylolabs/DaisyRose-27B-GGUF

## Resumen

DaisyRose-27B-GGUF es la versión cuantizada en formato GGUF del modelo RadixArk/DaisyRose-27B, un fine-tune de Qwen3.8-27B publicado por Xylolabs. El modelo original es multimodal (image-text-to-text), con 27.320.697.856 parámetros reales según safetensors, y esta versión está pensada para su ejecución en llama.cpp sobre CUDA, Metal o CPU, incluyendo el proyector de visión necesario para la entrada de imágenes.

Xylolabs no entrena el modelo: convierte los pesos a GGUF y los cuantiza, publicando una tabla de precisión (KL y top-1 frente a BF16) para cada nivel de cuantización. El repositorio incluye desde Q8_0 hasta Q2_K, además de un imatrix y dos variantes del proyector multimodal (F16 y Q8_0), lo que permite desplegar el modelo en hardware que va desde una RTX 4090 de 24 GB hasta aceleradores de datacenter con 288 GB de memoria.

La relevancia de esta ficha está en que ofrece una vía práctica para ejecutar un modelo multimodal de 27B en local con licencia Apache-2.0, algo poco habitual en esta franja de tamaño. El modelo piensa por defecto (etiquetas think) y admite desactivar ese modo mediante un parámetro de la plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base descrito como fine-tune de Qwen3.8-27B) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K según la tabla de hardware del autor; 32K en configuraciones de 24-32 GB |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, Q2_K |
| Idiomas soportados | inglés (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en F16 y Q8_0 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La model card indica únicamente que RadixArk/DaisyRose-27B es un fine-tune de Qwen3.8-27B y que el pipeline es image-text-to-text, lo que implica un transformer multimodal con proyector de visión. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica documentada en esta versión GGUF es el proceso de cuantización: Xylolabs emplea Full-Hessian Block-OBS combinado con Intra-Block GPTQ para generar los cuantizados, y publica métricas de divergencia KL y precisión top-1 frente al modelo BF16 en tres conjuntos (WikiText-2, chat y held-out). El repositorio incluye además un fichero imatrix, lo que sugiere el uso de matrices de importancia para mejorar la cuantización de baja precisión.

## Capacidades

- Generación de texto y conversación multi-turno, con modo de razonamiento activado por defecto (etiquetas think) y posibilidad de desactivarlo con `enable_thinking: false`.
- Entrada de imágenes: el pipeline es image-text-to-text y se incluye el proyector multimodal mmproj para llama.cpp, lo que permite describir imágenes, responder preguntas sobre ellas y tareas de comprensión visual.
- Soporte de plantilla de chat compatible con `--jinja`, lo que habilita el uso de plantillas conversacionales estándar en llama.cpp.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del modelo.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.
- Compatible con endpoints (`endpoints_compatible` en los tags), lo que facilita su integración en servicios de inferencia.

## Casos de uso

- Descripción y análisis de imágenes en local: usando `llama-mtmd-cli` con el fichero mmproj, el modelo puede procesar una imagen y generar una descripción o responder preguntas sobre su contenido sin depender de servicios en la nube.
- Asistentes conversacionales multilingües inglés-coreano: el modelo cubre ambos idiomas de forma nativa, adecuado para atención al cliente o soporte en empresas con operaciones en Corea del Sur y mercados angloparlantes.
- Despliegue en estaciones de trabajo con una sola GPU consumer: con el cuantizado Q4_K_M (16,6 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que permite prototipado y desarrollo sin infraestructura dedicada.
- Procesamiento de documentos con imágenes en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp, los datos no salen del equipo, útil en sectores regulados.
- Razonamiento con contexto largo: en configuraciones de 128-256K (Q8_0 en GPUs de 48 GB o más) puede emplearse para analizar conversaciones o documentos extensos manteniendo el hilo.
- Integración en pipelines de inferencia propios: la compatibilidad con endpoints y el formato GGUF permiten servirlo con `llama-server` y exponerlo como API compatible con clientes habituales.
- Experimentación en hardware Apple Silicon: la tabla del autor contempla Mac Studio con memoria unificada de 128 a 512 GB ejecutando Q8_0 con hasta 256K de contexto.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16 (KL y top-1), no benchmarks de tareas como MMLU o HumanEval:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,05 GB | 0,000878 | 98,64% | 0,001366 | 99,22% | 0,001049 | 98,92% |
| Q6_K | 22,43 GB | 0,002062 | 97,82% | 0,003335 | 98,27% | 0,003036 | 98,04% |
| Q5_K_M | 19,64 GB | 0,004663 | 96,89% | 0,008671 | 97,86% | 0,007632 | 96,83% |
| Q4_K_M | 16,65 GB | 0,010676 | 95,28% | 0,017040 | 97,04% | 0,020638 | 95,44% |
| IQ4_XS | 15,54 GB | 0,017650 | 94,11% | 0,022368 | 95,91% | 0,030512 | 94,15% |
| IQ3_M | 12,97 GB | 0,038040 | 91,00% | 0,049326 | 93,80% | 0,064674 | 91,31% |
| Q2_K | 9,92 GB | 0,108982 | 85,57% | 0,140202 | 88,38% | 0,195700 | 84,64% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K ~9,9 GB, IQ3_M ~13,0 GB, IQ4_XS ~15,5 GB, Q4_K_M ~16,6 GB, Q5_K_M ~19,6 GB, Q6_K ~22,4 GB, Q8_0 ~29,0 GB. Añadir ~0,6-0,9 GB para el proyector mmproj.
- GPU recomendadas por el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K; RTX 6000 Ada o 2 x 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB) con Q8_0 y 256K.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con Q4_K_M o inferiores; en RTX 5090 con Q6_K.
- Opciones de despliegue: llama.cpp (versión b12531 o posterior), con `llama-server` para API y `llama-mtmd-cli` para inferencia multimodal; soporte CUDA, Metal y CPU. El autor no menciona vLLM, TGI ni Ollama.
- Memoria unificada: Mac Studio M5 Max/Ultra y DGX Spark (128-512 GB) pueden ejecutar Q8_0 con hasta 256K de contexto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se sitúa en la franja de 27B multimodales con licencia permisiva, pero no se han publicado métricas que permitan contrastarlo con otros modelos de esa categoría.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DaisyRose-27B-GGUF | 27,3B | hasta 256K (según hardware) | Apache-2.0 | GGUF |
| Alternativas de 27B multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y coreano; no se documenta soporte de castellano, lo que puede degradar la calidad en español.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- El modo de razonamiento está activado por defecto (etiquetas think), lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_S, Q2_K) degradan notablemente la fidelidad: Q2_K cae a 85,57% de top-1 en WikiText-2, por lo que se recomiendan solo en entornos con memoria muy limitada.
- No se documentan sesgos conocidos del modelo base ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre los datos de entrenamiento del modelo base.
- El repositorio ocupa 184,9 GB, lo que requiere espacio de almacenamiento considerable si se descargan todas las variantes.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción sin validación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/DaisyRose-27B-GGUF/blob/main/LICENSE
