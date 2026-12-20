# PorsukR/P120-ThaiOCR-4B-NVFP4

## Resumen

P120-ThaiOCR-4B-NVFP4 es la variante cuantizada en NVFP4 de P120-ThaiOCR-4B, un modelo vision-lenguaje de 4.000 millones de parametros especializado en OCR de documentos tailandeses (texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos). Lo desarrolla Porsuk Rungarunsrisuk y parte del modelo base Qwen/Qwen3.5-4B (Apache-2.0), sobre el que se aplico un ajuste fino hibrido con LoRA, aprendizaje por refuerzo GRPO y fusion posterior.

La relevancia de esta variante concreta es de despliegue: los pesos NVFP4 (MLP en NVFP4, atencion en FP8) en formato compressed-tensors permiten servir el modelo con vLLM sobre GPU NVIDIA Blackwell con un consumo de memoria muy reducido, manteniendo el objetivo de calidad OCR en tailandes. Segun la model card, el modelo base supera en tareas globales de OCR a P220-ThaiOCR-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2, y su media en cinco tareas de transcripcion queda por encima de GPT-6.1 Sol.

El modelo trabaja con tailandes e ingles, con el modo de razonamiento (etiquetas think) desactivado por defecto en la plantilla de chat incluida, y esta pensado para transcripcion literal de paginas a texto plano, Markdown o tablas HTML, asi como para preguntas sobre el contenido del documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-4B (transformers, tipo qwen3_5, image-text-to-text) |
| Parametros totales | 4B (segun la model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `vllm serve --max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (MLP NVFP4, atencion FP8) en formato compressed-tensors; el proyecto ofrece ademas BF16, FP8, W4A16 y GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); tamano del repo 4,8 GB |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje construido sobre Qwen/Qwen3.5-4B (Apache-2.0), con el pipeline image-text-to-text de transformers. La model card describe el entrenamiento como una receta "Read -> Reject -> Reward": ajuste fino hibrido multi-etapa con LoRA en capas seleccionadas, seguido de UL (aprendizaje por preferencia) frente a lecturas erroneas proximas a la correcta, y finalmente aprendizaje por refuerzo GRPO, con fusion de pesos al terminar. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La variante NVFP4 se genero a partir de los pesos BF16 con la calidad OCR en tailandes como criterio: NVFP4 y W4A16 se calibraron sobre texto OCR tailandes, mientras que FP8 y GGUF Q8_0 no requieren calibracion. Los GGUF de 4, 3 y 2 bits usan una matriz de importancia (imatrix) construida con texto OCR tailandes. La model card indica que todas las variantes publicadas se evaluaron sobre los conjuntos de test completos. El modo de razonamiento esta desactivado: el modelo se entreno y evaluo sin thinking y la plantilla de chat incluida lo desactiva por defecto.

## Capacidades

- Transcripcion OCR de texto impreso y manuscrito en tailandes y en ingles.
- Extraccion estructurada de tablas, formularios, recibos, PDF gubernamentales y escaneos, con salida en texto plano, Markdown o tablas HTML.
- Comprension de documentos: respuesta a preguntas sobre el contenido (informacion clave, clasificacion, graficos, diagramas) sin reglas por plantilla.
- Conversacion multi-turno sobre la imagen o el documento aportado (pipeline image-text-to-text, tag `conversational`).
- Capacidad multilingue limitada a tailandes e ingles.
- Modo de razonamiento (etiquetas think) disponible pero desactivado por defecto.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio o generacion de codigo.

## Casos de uso

- Digitalizacion de PDF gubernamentales y escaneos tailandeses: el modelo convierte paginas completas a texto o JSON con bloques de texto, encabezados y tablas, usando el prompt de pagina a JSON descrito en la model card, sin necesidad de plantillas por tipo de documento.
- Procesamiento de recibos y formularios: extraccion literal de numeros, campos y tablas con `temperature=0` y el prompt de transcripcion recomendado, orientado a pipelines contables donde la fidelidad al original importa mas que el resumen.
- Lectura de manuscritos tailandeses: segun la model card, la version P120 reduce un 79 % los errores de caracter en manuscritos frente a P110-ThaiOCR-4B, lo que la hace adecuada para archivos historicos o notas manuscritas.
- Atencion al cliente y back office documental: clasificacion de documentos y respuesta a preguntas sobre su contenido (informacion clave, graficos, diagramas) en conversaciones multi-turno con hasta 32.768 tokens de contexto.
- Despliegue en produccion sobre GPU Blackwell: con vLLM y el endpoint compatible con OpenAI (`vllm serve PorsukR/P120-ThaiOCR-4B-NVFP4 --max-model-len 32768`) se integra en servicios existentes con el cliente `openai` de Python.
- Procesamiento por lotes en hardware modesto: la variante GGUF Q4_K_M del proyecto (3,4 GB) permite ejecutar el modelo en CPU, Mac u Ollama; la model card reporta 0,13 s por imagen frente a 0,26 s de Typhoon OCR 2 2B en el test publico openthaigpt/thai-ocr-evaluation.
- Analisis de documentos con graficos y diagramas: el modelo responde preguntas sobre elementos visuales del documento, util para informes tecnicos y financieros.

## Benchmarks y rendimiento

La model card no incluye la tabla numerica completa de resultados en la informacion disponible, pero si afirmaciones concretas del autor:

| Afirmacion | Dato |
|---|---|
| Rendimiento OCR global | Por encima de P220-ThaiOCR-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 en los modelos abiertos probados |
| Media en 5 tareas de transcripcion | Por encima de GPT-6.1 Sol (modelo cerrado, thinking en low) |
| Mejora frente a P110-ThaiOCR-4B | 79 % menos errores de caracter en manuscrito, 76 % en texto impreso, 84 % en el test openthaigpt, +24 % de media en ThaiOCRBench |
| Comparativa con Typhoon OCR 2 2B | CER 1,07 % frente a 3,33 % a plena precision; 0,13 s frente a 0,26 s por imagen (ambos Q4_K_M en llama.cpp) |
| GGUF Q4_K_M (3,4 GB) | Mas preciso que P220-ThaiOCR-9B en BF16 completo en manuscrito y texto impreso |

Evaluacion: todos los modelos abiertos se ejecutaron en el mismo hardware con el mismo codigo de puntuacion; en ThaiOCRBench se filtraron 15 de 2.808 items por la API de GPT-6 Luna sin respuesta (puntuados como 0). Las cifras de GPT-6.1 Sol y GPT-6 Luna se obtuvieron via API con las mismas imagenes, prompts y codigo de puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo NVFP4 ocupa 4,8 GB en disco, y la model card recomienda este formato para GPU NVIDIA Blackwell.
- GPU recomendadas por variante segun la model card: NVIDIA Blackwell para NVFP4; NVIDIA Ada/Hopper para FP8; NVIDIA Ampere para W4A16; CPU, Mac u Ollama para GGUF.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras GPU consumer; la variante NVFP4 esta orientada a Blackwell y las alternativas cuantizadas del proyecto cubren Ampere y CPU.
- Opciones de despliegue: vLLM (probado con vLLM 0.33.0, endpoint compatible con OpenAI), transformers (probado con transformers 5.17.0), llama.cpp y Ollama mediante los GGUF del proyecto.
- Latencia y throughput: la model card reporta 0,13 s por imagen para el GGUF Q4_K_M en llama.cpp sobre el test openthaigpt/thai-ocr-evaluation; no hay datos de throughput para la variante NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P120-ThaiOCR-4B-NVFP4 | 4B | 32.768 tokens | Supera a P220-9B, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 en OCR global | Apache-2.0 | Hugging Face, vLLM (Blackwell) |
| P220-ThaiOCR-9B | 9B | no disponible | Inferior a P120 en OCR global segun la model card | no disponible | Hugging Face (proyecto Porsuk) |
| Typhoon OCR 2 2B | 2B | no disponible | CER 3,33 % frente a 1,07 % de P120; 0,26 s frente a 0,13 s por imagen | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | Modelo base del que parte P120; inferior en OCR tailandes | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Idiomas limitados a tailandes e ingles; no hay evidencia de rendimiento en otros idiomas.
- El modo de razonamiento esta desactivado por defecto y el modelo se entreno y evaluo sin thinking; activarlo puede degradar el comportamiento esperado.
- La variante NVFP4 esta pensada para GPU Blackwell con vLLM; en otro hardware debe usarse otra variante del proyecto (FP8, W4A16, GGUF).
- Las afirmaciones de superioridad frente a modelos cerrados como GPT-6.1 Sol provienen del autor y no se acompanan de la tabla completa de resultados en la informacion disponible.
- Riesgo de alucinacion en transcripcion: la model card recomienda prompts explicitos de transcripcion literal ("no resumir, no omitir, no anadir explicaciones") y `temperature=0`; sin ellos el modelo podria resumir o interpretar el documento.
- El recuento de parametros de Hugging Face esta sin verificar; el tamano de 4B proviene de la model card.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia del modelo base Qwen3.5-4B.
- El modelo tiene muy pocas descargas (10) y 0 likes en el momento de la consulta: ecosistema de usuarios y soporte comunitario muy limitado.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/PorsukR/P120-ThaiOCR-4B-NVFP4
- Modelo base BF16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B
- Variante FP8: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-W4A16
- Variante GGUF: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de evaluacion publico: openthaigpt/thai-ocr-evaluation (referenciado en la model card; sin URL directa en la informacion disponible)
