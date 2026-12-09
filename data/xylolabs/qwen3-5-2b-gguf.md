# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una colección de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs para su uso con llama.cpp. El paquete incluye 22 variantes de cuantización (desde BF16 hasta IQ2_XXS), ficheros imatrix para cuantización selectiva y dos proyectores multimodales (mmproj) que habilitan entrada de visión, aunque el bloque MTP y la torre de visión original no forman parte del decodificador de texto empaquetado.

El modelo base es un transformer denso de 1.881.825.088 parámetros (~1,88 mil millones) orientado a generación de texto conversacional, con licencia Apache 2.0. Esta versión GGUF resuelve el problema de despliegue en hardware modesto: la variante Q4_K_M ocupa 1,34 GB y cabe en cualquier GPU de consumo moderna, manteniendo un 95% de acuerdo top-1 con BF16 en WikiText-2.

La relevancia actual reside en la combinación de tamaño reducido, licencia permisiva, soporte multimodal mediante mmproj y una tabla de precisión publicada por cuantización (KL divergence y top-1 frente a BF16), lo que permite elegir el compromiso tamaño/calidad con datos concretos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto Qwen3.5); el paquete GGUF excluye torre de vision y bloque MTP del modelo original |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama-server con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; imatrix para IQ4_XS, Q2_K, Q4_K_S, Q5_K_M, Q6_K, Q8_0, IQ2_M, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales en GGUF BF16 y Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer denso de tipo decodificador con aproximadamente 1,88 mil millones de parámetros. El empaquetado GGUF de Xylolabs conserva únicamente el decodificador de texto: según la model card, «the Qwen3.5-2B text decoder runs in llama.cpp on CUDA, Metal or CPU without the vision tower and MTP block». La funcionalidad multimodal se recupera cargando por separado los ficheros `mmproj-Qwen3.5-2B-BF16.gguf` (0,671 GB) o `mmproj-Qwen3.5-2B-Q8_0.gguf` (0,365 GB) con `llama-mtmd-cli`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3.5-2B, no incluida en la información proporcionada. La innovación técnica destacable de esta publicación es la evaluación de cuantización publicada: divergencia KL y acuerdo top-1 medidos frente a BF16 sobre WikiText-2, un corpus de chat y texto reservado, con resultados por fichero (por ejemplo, Q4_K_M: KL 0,008638 y top-1 95,000% en WikiText-2; Q8_0: KL 0,001003 y top-1 98,201%). Requiere llama.cpp build b12343 o posterior.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Entrada multimodal (visión) mediante los ficheros mmproj y `llama-mtmd-cli`; el decodificador de texto por sí solo no procesa imágenes.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración tras una API compatible con OpenAI.
- Uso de plantillas de chat Jinja mediante el flag `--jinja` de llama-server.
- Ejecución en CUDA, Metal y CPU a través de llama.cpp.
- Capacidades de tool calling, razonamiento multi-paso, matemáticas o modo thinking: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con la variante Q4_K_M (1,34 GB) y 32K de contexto, se puede servir un chatbot multi-turno en una GPU de consumo o incluso en CPU, sin dependencia de la nube.
- Clasificación y etiquetado de texto a gran escala: el reducido tamaño permite procesar lotes elevados por GPU; la variante Q8_0 (2,01 GB) ofrece un 98,2% de acuerdo top-1 con BF16, adecuado cuando la fidelidad importa más que el throughput.
- Procesamiento de documentos con imagen: cargando `mmproj-Qwen3.5-2B-Q8_0.gguf` con `llama-mtmd-cli`, el modelo puede recibir capturas, formularios escaneados o diagramas junto a texto para tareas de extracción y descripción.
- Despliegue en dispositivos de borde: las variantes IQ2_XXS (0,77 GB) e IQ3_XXS (0,93 GB) permiten ejecución en hardware con menos de 1 GB de memoria, a costa de una caída notable de calidad (top-1 del 71,97% y 85,00% respectivamente en WikiText-2).
- Generación aumentada por recuperación (RAG) ligera: los 32K tokens de contexto admiten insertar varios fragmentos recuperados; conviene usar Q5_K_M o superior para preservar la fidelidad en respuestas extractivas.
- Prototipado e investigación de cuantización: la tabla de KL/top-1 por fichero y los imatrix incluidos permiten reproducir experimentos de compresión y comparar estrategias (K-quants frente a I-quants) con métricas publicadas.
- Servicio interno de bajo coste con API compatible: al estar marcado como `endpoints_compatible`, puede desplegarse tras un gateway tipo OpenAI en llama-server y sustituir llamadas a APIs externas en tareas simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,012 GB | 0,001003 | 98,201% | 0,001141 | 98,676% | 0,001221 | 97,804% |
| Q6_K | 1,575 GB | 0,003011 | 96,922% | 0,003318 | 97,657% | 0,003675 | 96,775% |
| Q5_K_M | 1,435 GB | 0,004360 | 96,142% | 0,005393 | 97,010% | 0,005634 | 95,990% |
| Q4_K_M | 1,340 GB | 0,008638 | 95,000% | 0,010258 | 95,931% | 0,010763 | 94,382% |
| Q3_K_M | 1,111 GB | 0,040729 | 89,637% | 0,058417 | 90,275% | 0,057588 | 88,225% |
| Q2_K | 1,005 GB | 0,083120 | 85,740% | 0,113319 | 87,324% | 0,108705 | 84,294% |
| IQ2_XXS | 0,772 GB | 0,344426 | 71,966% | 0,491696 | 72,716% | 0,497966 | 66,716% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,8 GB (IQ2_XXS) hasta ~3,8 GB (BF16), pasando por 1,34 GB (Q4_K_M) y 2,01 GB (Q8_0). Hay que sumar la memoria del contexto KV para 32K tokens, no cuantificada en la model card.
- GPU recomendadas según la model card: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB) y DGX Spark (128 GB), todas con BF16 y contexto de 32K.
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más puede ejecutar BF16; con 1,5 GB basta para Q4_K_M. También es viable en CPU.
- Opciones de despliegue: llama.cpp build b12343 o posterior (`llama-server`, `llama-mtmd-cli` para multimodal). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de tareas ni referencias a modelos comparables de la misma categoría, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El paquete GGUF no incluye la torre de visión ni el bloque MTP del modelo original; la multimodalidad exige cargar los ficheros mmproj por separado y usar `llama-mtmd-cli`.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma acusada: IQ2_S, IQ2_XS e IQ2_XXS caen por debajo del 77% de acuerdo top-1 con BF16 en chat, lo que las hace inadecuadas para tareas sensibles a la fidelidad.
- Riesgo de alucinación inherente a un modelo de ~1,88 B parámetros; no se han publicado evaluaciones de veracidad en la información disponible.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá de lo que ofrezca el modelo base.
- No se documentan capacidades de tool calling, agentes o modo thinking; asumir su ausencia salvo verificación empírica.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-2B por si añade condiciones adicionales.
- Requiere una versión concreta de llama.cpp (b12343 o superior); versiones anteriores pueden no cargar correctamente la arquitectura qwen35.
- El repositorio ocupa 29,1 GB por la acumulación de todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/LICENSE
- Código de llama.cpp (build b12343, implementación qwen35): https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Repositorio de herramientas Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
