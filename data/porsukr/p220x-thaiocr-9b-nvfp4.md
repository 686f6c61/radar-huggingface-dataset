# PorsukR/P220X-ThaiOCR-9B-NVFP4

## Resumen
P220X-ThaiOCR-9B-NVFP4 es la variante cuantizada en NVFP4 de P220X-ThaiOCR-9B, un modelo vision-lenguaje de 9.000 millones de parámetros desarrollado por Porsuk Rungarunsrisuk (cuenta de Hugging Face PorsukR) para OCR de documentos en tailandés. Elaborado a partir de Qwen/Qwen3.5-9B (licencia Apache-2.0), lee páginas impresas y manuscritas, formularios, tablas, recibos, PDF gubernamentales y escaneados, y los convierte en texto plano, Markdown o tablas HTML, además de responder preguntas sobre el contenido de la página sin reglas específicas por plantilla.

La versión NVFP4 está pensada para servir el modelo con vLLM sobre GPU NVIDIA Blackwell y usa el formato compressed-tensors, con capas MLP en NVFP4 y atención en FP8. El repositorio ocupa aproximadamente 10,3 GB y su pipeline declarado es image-text-to-text. Es relevante porque el autor publica cargas de 4 bits calibradas específicamente con texto OCR tailandés, manteniendo un error de caracteres bajo en escritura a mano (CER 5,73 % en BF16 y 6,13 % en GGUF Q4_K_M, según el autor) frente a alternativas cerradas como GPT-6.1 Sol.

El modelo se entrena y evalúa con las etiquetas think desactivadas, y la plantilla de chat incluida las apaga por defecto. Soporta tailandés e inglés como idiomas declarados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje de arquitectura qwen3_5 (transformers), MLP en NVFP4 y atención en FP8 en esta variante |
| Parametros totales | 9B según el nombre del modelo (recuento de parámetros sin verificar en la información disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información de la ficha; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (variante principal); la familia incluye BF16, FP8, W4A16 y GGUF Q8_0, Q4_K_M, Q3_K_M y Q2_K |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato compressed-tensors (NVFP4) |

## Arquitectura y entrenamiento
P220X-ThaiOCR-9B es un ajuste fino del modelo base Qwen/Qwen3.5-9B, de arquitectura qwen3_5 y capacidades image-text-to-text. El autor describe el proceso de entrenamiento mediante la receta "Read -> Reject -> Reward": ajuste fino híbrido en varias etapas con LoRA sobre capas seleccionadas, aprendizaje por unlearning (UL) frente a lecturas erróneas próximas al acierto y, después, aprendizaje por refuerzo con GRPO y fusión de pesos. Las evaluaciones indicadas se realizaron sin razonamiento explícito (etiquetas think desactivadas) y la plantilla de chat incluida apaga ese modo por defecto.

La variante NVFP4 se hizo partiendo de los pesos BF16 y calibrada con texto de OCR tailandés, según la model card. La familia cuantizada emplea además imatrix construido a partir de texto OCR tailandés para los GGUF de 4, 3 y 2 bits. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO fuera del GRPO descrito.

## Capacidades
- Transcripción OCR de documentos tailandeses impresos y manuscritos, con salida en texto plano, Markdown o tablas HTML.
- Conversión de páginas de PDF a JSON con bloques de texto, encabezados y tablas.
- Respuesta a preguntas sobre documentos: extracción de información clave, clasificación, gráficos y diagramas, sin reglas por plantilla.
- Soporte de conversación multi-turno (etiqueta "conversational" y pipeline image-text-to-text).
- Capacidades bilingües tailandés-inglés.
- Detección de lecturas cercanas al error (near-miss) adquirida durante la etapa de entrenamiento con UL frente a lecturas erróneas próximas al acierto, según la descripción del método.
- No hay soporte de tool calling, function calling ni modo de razonamiento explícito declarado; las etiquetas think están desactivadas por defecto.

## Casos de uso
- Digitalización de archivos gubernamentales tailandeses: procesar lotes de PDF escaneados y obtener texto o JSON estructurado con encabezados y tablas para indexar en buscadores internos.
- Extracción de datos de formularios y recibos: convertir recibos y formularios en tablas HTML o Markdown que alimenten un ERP o un sistema de contabilidad sin desarrollar reglas por plantilla.
- Lectura de caligrafía en contextos administrativos: transcribir anotaciones manuscritas en actas, cartas o solicitudes, aprovechando el CER de 5,73 % declarado por el autor en escritura a mano.
- Atención al cliente con documentos adjuntos: responder preguntas sobre facturas, contratos o capturas en tailandés en un chat multi-turno mediante la API compatible con OpenAI que expone vLLM.
- Clasificación documental a escala: usar el modelo para clasificar documentos y resumir su información clave en un pipeline de archivo electrónico.
- Lectura de gráficos y diagramas: extraer información de páginas con gráficas e infografías para informes de análisis interno, una capacidad incluida en la descripción del modelo.
- Servicio en producción con vLLM sobre Blackwell: desplegar una única instancia con NVFP4 y `--max-model-len 32768` para servir transcripciones concurrentes con menor huella de memoria que BF16.

## Benchmarks y rendimiento
El autor publica resultados en ThaiOCRBench y en conjuntos de CER, pero la información suministrada solo incluye una parte textual sin la tabla numérica completa. Datos concretos citados en el texto:

| Metrica | P220X-ThaiOCR-9B | GPT-6.1 Sol | Notas |
|---|---|---|---|
| ThaiOCRBench (media) | 0,733 | 0,738 | P220X con think desactivado; GPT-6.1 Sol con think en nivel bajo |
| CER escritura a mano | 5,73 % (BF16) / 6,13 % (GGUF Q4_K_M) | 9,76 % | Según el autor, sobre conjuntos retenidos |
| CER texto impreso | 0,28 % (BF16) / 0,33 % (GGUF Q4_K_M) | 0,31 % | Según el autor, sobre conjuntos retenidos |

El autor indica además una reducción del 66 % de errores de caracteres en escritura a mano, 61 % en texto impreso y 61 % en el conjunto de prueba openthaigpt frente a P220-ThaiOCR-9B, y una mejora del 5 % en la media de ThaiOCRBench. No se han publicado en la información disponible las tablas numéricas completas del resto de tareas ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible en la información de la ficha; el repositorio ocupa 10,3 GB y la cuantización NVFP4 reduce la huella respecto a BF16, pero no se publican cifras de memoria en inferencia.
- GPU indicadas por el autor según variante: NVIDIA Blackwell para NVFP4 (esta ficha); Ada/Hopper para FP8; Ampere para W4A16; CPU, Mac u Ollama para GGUF.
- Cabe en GPU de consumo: la variante GGUF Q4_K_M (6,7 GB) está pensada para GPU de consumo y CPU; para esta variante NVFP4 no se indica compatibilidad con GPU de consumo.
- Despliegue: vLLM (probado con la versión 0.33.0) con `--max-model-len 32768`; transformers 5.17.0; para otras plataformas, llama.cpp u Ollama mediante los archivos GGUF de la familia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P220X-ThaiOCR-9B-NVFP4 | 9B (sin verificar) | No disponible | ThaiOCRBench 0,733; CER manuscrito 5,73 % (BF16) | Apache-2.0 | Hugging Face, variantes BF16/FP8/W4A16/NVFP4/GGUF |
| Qwen3.5-9B | 9B | No disponible | Modelo base; el autor indica que P220X lo supera en OCR tailandés | Apache-2.0 (según la card del autor) | Hugging Face |
| Typhoon OCR 2 | No disponible (la card nombra una versión de 2B y Typhoon OCR 7B) | No disponible | P220X se declara por encima en ThaiOCRBench | No disponible | No disponible |
| OpenThai 2.0 27B | 27B | No disponible | P220X se declara por encima en ThaiOCRBench | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | No disponible | P220X se declara por encima en ThaiOCRBench | No disponible | No disponible |
| GPT-6.1 Sol | Cerrado | No disponible | ThaiOCRBench 0,738; CER manuscrito 9,76 % | Propietaria | API |

## Limitaciones y advertencias
- El modelo está especializado en OCR de documentos tailandeses; su uso fuera de esa tarea o en otros idiomas distintos del tailandés y el inglés no está documentado.
- Las etiquetas think están desactivadas por defecto; no se ha entrenado ni evaluado con razonamiento explícito, por lo que el rendimiento en tareas de razonamiento complejo más allá del OCR no está respaldado por las evaluaciones publicadas.
- Riesgo de alucinación en contenido no visible o de baja calidad de imagen: aunque el entrenamiento incluye UL frente a lecturas erróneas próximas al acierto, la model card no documenta tasas de invención de texto ni verificación adversarial.
- Los benchmarks comparan contra modelos cerrados (GPT-6.1 Sol y GPT-6 Luna) mediante API con prompts y código de puntuación propios del autor; 15 de los 2.808 ítems de ThaiOCRBench fueron filtrados por la API de Luna y puntuaron 0, lo que afecta a la comparación.
- El recuento de parámetros (9B) proviene del nombre del modelo y no está verificado; no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La variante NVFP4 está orientada a vLLM sobre GPU Blackwell; en hardware Adam/Ampere u otro hardware debe elegirse otra variante de la familia.
- La licencia Apache-2.0 permite uso comercial, pero no se documento en la información disponible una declaración explícita sobre responsabilidad o sesgos específicos del corpus tailandés.

## Enlaces
- Hugging Face (esta variante): https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-NVFP4
- Modelo base BF16: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B
- Variante FP8: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-FP8
- Variante W4A16: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-W4A16
- Variante GGUF: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-GGUF
- Modelo base subyacente: https://huggingface.co/Qwen/Qwen3.5-9B
