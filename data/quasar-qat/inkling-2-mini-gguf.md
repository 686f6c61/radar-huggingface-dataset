# QUASAR-QAT/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es el paquete de cuantizaciones GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por thinkingmachines y cuantizado por QUASAR-QAT. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 26.070.385.152 parámetros totales en pesos completos, orientado a tareas de vision-lenguaje (pipeline `image-text-to-text`) y conversación multimodal. La ficha se actualizó el 1 de enero de 2027 y el repositorio acumula 15.932 descargas.

La relevancia del paquete radica en que ofrece 12 variantes de cuantización entre 7,76 GB y 27,82 GB, todas ejecutables íntegramente en GPU con llama.cpp a partir del build b12600, incluidos equipos Apple Silicon con Metal. Según la model card, las cuantizaciones emplean tipos GGUF clásicos (K-quants e I-quants, sin NVFP4), de modo que ningún tensor cae a CPU en builds antiguos.

El modelo base incluye un proyector de visión separado (`mmproj`) y una plantilla de chat con control del esfuerzo de razonamiento ("Thinking effort level: 0-1"). La cuantización predeterminada es Q4_K_M (16,61 GB), y la variante IQ3_XXS (11,66 GB) alcanza 96,8 en GSM8K, prácticamente igual que Q8_0 (96,9) con 2,4 veces más tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con proyector de visión; etiqueta `inkling2_loop` |
| Parámetros totales | 26.070.385.152 (pesos completos, metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 (K-quants e I-quants) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión mmproj en Q8_0 y F16 |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo MoE multimodal: el repositorio de cuantización lo etiqueta como `moe` e `inkling2_loop`, e incluye un proyector de visión que permite entrada de imagen junto con texto. El paquete distribuye el modelo en 12 archivos GGUF con tipos de cuantización clásicos de llama.cpp (K-quants e I-quants), sin NVFP4, de forma que todos los tensores permanecen en GPU incluso en builds antiguos. El proyector de visión se ofrece como archivo separado (`mmproj-Inkling-2-Mini-Q8_0.gguf`, 0,35 GB, y `mmproj-Inkling-2-Mini-F16.gguf`, 0,64 GB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO al modelo base. La model card indica que el modelo base utiliza temperatura 1.0 y que el esfuerzo de razonamiento se configura en la plantilla de chat con un nivel de 0 a 1, lo que sugiere un modo de razonamiento controlable. QUASAR-QAT afirma que, a igual tamaño, sus archivos presentan menor divergencia KL que los de otros publicadores (Atomic Chat, bartowski, mudler, ISTA-DASLab, entre otros) y que la velocidad es equivalente (dentro del 3 % de los archivos de bartowski en cada par comparable).

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat con etiquetas think y control del esfuerzo de razonamiento (0-1).
- Comprensión de imágenes y diálogo image-text-to-text mediante el proyector de visión mmproj.
- Razonamiento matemático: GSM8K entre 96,4 y 97,3 en 7 tamaños de 11,7 a 21,8 GB.
- Generación de código: evaluado en HumanEval+ y MBPP+ (resultados parcialmente publicados).
- Evaluación de instrucciones: IFEval (prompt strict) y MMLU-Pro incluidos en la batería de benchmarks.
- Capacidad de razonamiento científico: GPQA-D (promediado sobre 5 semillas).
- Modo de razonamiento configurable mediante etiquetas think en la plantilla de chat.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte multilingüe ni idiomas concretos.

## Casos de uso

- Asistente visual local en Apple Silicon: con Q4_K_M (16,61 GB) y el proyector Q8_0 cabe en un Mac de 32 GB y funciona íntegramente en Metal, permitiendo describir y razonar sobre imágenes sin enviar datos a la nube.
- Atención al cliente multimodal: conversaciones multi-turno con adjuntos de imagen (capturas de error, fotos de producto) usando llama-server o Ollama con `--jinja`.
- Automatización de extracción de datos de documentos escaneados: la combinación texto+imagen y el modo de razonamiento configurable permite procesar recibos o formularios con un modelo de 11,7 GB (IQ3_XXS) en GPUs de 16 GB.
- Verificación matemática y tutoría educativa: IQ3_XXS (11,66 GB) mantiene 96,8 en GSM8K, apto para desplegarse en estaciones de trabajo modestas con calidad próxima a fp16.
- Evaluación de código asistida en entornos sin conexión: HumanEval+ y MBPP+ se incluyen en la batería de evaluación, y el formato GGUF se integra en herramientas locales de desarrollo.
- Despliegue en CI/CD con llama.cpp: la compatibilidad con builds b12600+ y Ollama 0.40.18+ permite encapsular el modelo en un contenedor GPU para tareas de razonamiento por lotes.
- Investigación reproducible de cuantización: los 12 tamaños con métricas de divergencia KL frente a wikitext y chats permiten analizar el compromiso calidad/tamaño en modelos MoE multimodales.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot, plantilla de chat, esfuerzo de razonamiento 0,7, hasta 8.192 tokens por pregunta, misma semilla por pregunta para todos los archivos):

| Archivo | Tamaño | GSM8K | MMLU-Pro | IFEval (strict) | HumanEval+ | MBPP+ | GPQA-D (5 semillas) |
|---|---|---|---|---|---|---|---|
| IQ3_XXS | 11,66 GB | 96,8 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Q8_0 | 27,82 GB | 96,9 | no disponible | no disponible | no disponible | no disponible | no disponible |
| 7 tamaños (11,7–21,8 GB) | — | 96,4–97,3 | no disponible | no disponible | no disponible | no disponible | no disponible |

Las columnas MMLU-Pro, IFEval, HumanEval+, MBPP+ y GPQA-D aparecen en el encabezado de la tabla de la model card, pero sus valores concretos no estaban presentes en la información proporcionada.

Métricas de fidelidad de cuantización (divergencia KL) y velocidad de decodificación en RTX A6000:

| Archivo | Tamaño | KLD wikitext | KLD chat | Same top-1 | tok/s en A6000 |
|---|---|---|---|---|---|
| IQ1_S | 7,76 GB | 0,1199 | 0,0965 | 86,2 % | 62,4 |
| IQ1_M | 8,02 GB | 0,1102 | 0,0891 | 86,5 % | 62,7 |
| IQ2_XXS | 8,49 GB | 0,0938 | 0,0815 | 87,4 % | 62,1 |
| Q2_K | 9,14 GB | 0,0719 | 0,0670 | 89,0 % | 61,5 |
| IQ3_XXS | 11,66 GB | 0,0271 | 0,0410 | 93,1 % | 59,3 |
| Q3_K_M | 13,63 GB | 0,0159 | 0,0267 | 94,5 % | 59,1 |
| IQ4_XS | 15,68 GB | 0,0095 | 0,0212 | 95,7 % | 57,2 |
| Q4_K_M | 16,61 GB | 0,0079 | 0,0201 | 96,2 % | 56,7 |
| Q4_K_XL | 17,63 GB | 0,0071 | 0,0179 | 96,5 % | 56,5 |
| Q5_K_M | 19,37 GB | 0,0050 | 0,0168 | 96,9 % | 55,4 |
| Q6_K | 21,83 GB | 0,0043 | 0,0153 | 97,4 % | 53,9 |
| Q8_0 | 27,82 GB | 0,0033 | 0,0154 | 97,5 % | 50,5 |

## Requisitos de hardware

- VRAM según la model card: IQ1_S cabe en GPU de 10 GB o Mac de 16 GB; IQ2_XXS y Q2_K en GPU de 12 GB o Mac de 16 GB; IQ3_XXS y Q3_K_M en GPU de 16 GB o Mac de 24 GB; IQ4_XS, Q4_K_M y Q4_K_XL en GPU de 20 GB o Mac de 32 GB; Q5_K_M y Q6_K en GPU de 24 GB o Mac de 32–36 GB; Q8_0 en GPU de 32 GB o Mac de 48 GB.
- Añadir el proyector de visión mmproj Q8_0 (0,35 GB) o F16 (0,64 GB) al presupuesto de memoria cuando se use entrada de imagen.
- Throughput medido en RTX A6000: de 50,5 tok/s con Q8_0 a 62,7 tok/s con IQ1_M, según la tabla de la model card.
- GPU consumer: las variantes de 7,76 a 8,49 GB encajan en GPUs de 8–12 GB de VRAM; las de 9,14 GB requieren al menos 12 GB; las de 11,66 y 13,63 GB encajan en 16 GB. No se cita ningún modelo concreto (RTX 4090, etc.) en la información disponible.
- Despliegue: llama.cpp (b12600 o superior), llama-server con `--jinja`, Ollama 0.40.18+, LM Studio con runtime llama.cpp b12600+, y cualquier build stock de llama.cpp en Metal, CUDA, Vulkan o CPU. No se documenta vLLM ni TGI para este repositorio.
- Despegue rápido: `llama serve -hf QUASAR-QAT/Inkling-2-Mini-GGUF:Q4_K_M` o `ollama run hf.co/QUASAR-QAT/Inkling-2-Mini-GGUF:Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Inkling-2-Mini-GGUF (QUASAR-QAT) | 26,07 B totales (MoE) | no disponible | Apache 2.0 | GGUF (12 cuantizaciones) | GSM8K 96,4–97,3; KLD y tok/s según tabla |
| thinkingmachines/Inkling-2-Mini | 26,07 B totales (MoE) | no disponible | no disponible | pesos originales | no disponible |
| Otros publicadores GGUF del mismo modelo (bartowski, mudler, Atomic Chat, etc.) | 26,07 B totales | no disponible | Apache 2.0 (derivada) | GGUF | La model card afirma menor KLD (6–82 %) y misma velocidad (dentro del 3 %) |

No se han identificado en la información disponible otros modelos MoE multimodales de 26 B con los que comparar objetivamente.

## Limitaciones y advertencias

- No se documentan idiomas soportados; se desconoce la cobertura multilingüe del modelo.
- No se documenta la longitud de contexto, por lo que no puede verificarse su idoneidad para ventanas largas.
- Riesgo de alucinación inherente a modelos generativos; no se documentan filtros ni técnicas de mitigación.
- Los benchmarks publicados están limitados a GSM8K y a la fidelidad de cuantización (KLD, top-1, tok/s); MMLU-Pro, IFEval, HumanEval+, MBPP+ y GPQA-D aparecen en la cabecera de la tabla pero sin valores publicados en la información disponible.
- Las cuantizaciones por debajo de IQ3_XXS presentan pérdidas notables: IQ1_S tiene solo 86,2 % de coincidencia top-1 y KLD de 0,1199 en wikitext, por lo que no son adecuadas para tareas sensibles.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución del modelo base `thinkingmachines/Inkling-2-Mini` deben verificarse en su propia licencia, no disponible.
- La model card recomienda fijar un límite de tokens de salida porque el modelo base así lo sugiere; de lo contrario puede producirse una generación desbordada o innecesariamente larga.
- El control del esfuerzo de razonamiento reside en la plantilla de chat (0-1); es necesario utilizar `--jinja` o una plantilla compatible para que funcione correctamente.
- El repositorio ocupa 212,1 GB en total, por lo que descargar todas las variantes es inviable en entornos con poco almacenamiento.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en agentes con herramientas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Instalador de llama.app: https://llama.app/install.sh
- Colección QUASAR-QAT Qwen4-35B-A3B: https://huggingface.co/collections/QUASAR-QAT/qwen4-35b-a3b-gguf-quasar-qat-6b1c74d3317a016b75dc527d
- Archivo IQ3_XXS: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-IQ3_XXS.gguf
- Archivo Q4_K_M (predeterminado): https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-Q4_K_M.gguf
