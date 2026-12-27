# PorsukR/P220X-ThaiOCR-9B-FP8

## Resumen

P220X-ThaiOCR-9B-FP8 es la variante cuantizada en FP8 dinámico del modelo P220X-ThaiOCR-9B, un modelo visión-lenguaje de 9B parámetros desarrollado por Porsuk Rungarunsrisuk para OCR de documentos tailandeses: texto impreso y manuscrito, tablas, formularios, recibos, PDFs oficiales y escaneos. El modelo lee páginas y las convierte en texto plano, Markdown o tablas HTML, además de responder preguntas sobre el contenido (información clave, clasificación, gráficos, diagramas) sin reglas por plantilla.

Parte del modelo base Qwen/Qwen3.5-9B (Apache-2.0) y ha sido entrenado con una receta propia denominada Read -> Reject -> Reward: ajuste fino híbrido multi-etapa con LoRA sobre capas seleccionadas, aprendizaje con "unlikelihood" frente a lecturas erróneas cercanas y, por último, RL con GRPO, fusionando los pesos finales. Según la model card, en ThaiOCRBench alcanza 0.733 frente a 0.738 de GPT-6.1 Sol, por encima de otros modelos abiertos como Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2.

Esta versión FP8 (formato compressed-tensors) está pensada para despliegue en vLLM sobre GPU NVIDIA Ada u Hopper, manteniendo la calidad OCR del BF16 con menor huella de memoria. Soporta tailandés e inglés y opera sin modo de razonamiento (etiquetas think desactivadas por defecto en la plantilla de chat).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-9B (transformers, image-text-to-text) |
| Parametros totales | 9B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32 768 tokens (valor usado en el ejemplo de `vllm serve --max-model-len 32768`) |
| Tipos de cuantizacion | FP8 dinámico (compressed-tensors); el autor publica además BF16, W4A16, NVFP4 y GGUF (BF16 / Q8_0 / Q4_K_M / Q3_K_M / Q2_K) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (quantizado FP8, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un backbone de 9B parámetros con capacidad de visión para tareas image-text-to-text. La model card no detalla la arquitectura interna del backbone (número de capas, tipo de atención, resolución de visión), por lo que esos datos no están disponibles. La cuantización a FP8 se aplica de forma dinámica con el formato compressed-tensors, soportado por vLLM. Según el autor, la FP8 no requiere calibración y conserva la calidad OCR del BF16.

El entrenamiento sigue la receta "Read -> Reject -> Reward": ajuste fino híbrido multi-etapa con LoRA en capas seleccionadas, una fase de aprendizaje tipo unlikelihood sobre confusiones de lectura cercanas ("near-miss misreadings") y una fase final de refuerzo con GRPO, tras la cual los pesos se fusionan. Las variantes de 4, 3 y 2 bits en GGUF emplean un imatrix construido con texto OCR en tailandés; W4A16 y NVFP4 se calibraron con el mismo texto. El modelo se entrenó y evaluó sin modo de razonamiento. No se especifica la composición del dataset de entrenamiento ni el número de tokens utilizados.

## Capacidades

- Transcripción OCR de documentos tailandeses impresos y manuscritos, incluyendo manuscritos con calidad notablemente superior al modelo anterior P220-ThaiOCR-9B.
- Extracción estructurada: salida en texto plano, Markdown o tablas HTML.
- Comprensión de formularios, recibos, PDFs gubernamentales y escaneos sin reglas por plantilla.
- Respuesta a preguntas sobre documentos (preguntas y respuestas sobre información clave, clasificación, gráficos y diagramas).
- Soporte conversacional (tag `conversational`) y de instrucciones en tailandés e inglés.
- Sin modo de pensamiento: el template de chat desactiva las etiquetas think por defecto y el modelo fue entrenado y evaluado sin thinking.
- Integración con vLLM mediante API compatible con OpenAI (endpoints compatibles).
- No se documentan capacidades de tool calling, function calling, agentes, audio u otras modalidades en la información disponible.

## Casos de uso

- Digitalización de archivos de la administración pública tailandesa: procesar PDFs gubernamentales y escaneos en lote con vLLM, generando texto plano o Markdown con contexto de 32 768 tokens para páginas densas en tablas y encabezados.
- Procesamiento de formularios y solicitudes: extracción de campos clave y clasificación del tipo de documento mediante preguntas directas al modelo, sin definir reglas por plantilla.
- Lectura de manuscritos: transcripción de notas, cartas y registros escritos a mano con una tasa de error de caracteres mucho menor que el modelo anterior de la misma familia y que GPT-6.1 Sol en el modo evaluado.
- Automatización contable: extracción de líneas y totales de recibos y facturas en tablas Markdown o HTML que luego se validan en un pipeline posterior.
- Gestión documental con búsqueda semántica: chunking y generación de JSON por página para indexar en un sistema RAG bilingüe tailandés/inglés.
- Clasificación documental a gran escala: uso de la ventana de 32K y el formato FP8 para servir el modelo en una GPU Hopper/Ada y clasificar miles de páginas en paralelo con vLLM.
- Asistencia a operadores humanos: interfaz conversacional donde el modelo responde preguntas sobre un documento cargado (datos clave, importes, fechas) en lugar de devolver solo el texto completo.
- Extracción de información de gráficos y diagramas: preguntando directamente por valores o tendencias en documentos técnicos o informes.

## Benchmarks y rendimiento

La model card reporta resultados de ThaiOCRBench y de CER (character error rate) en seis conjuntos de prueba, pero la tabla completa no está incluida en la información proporcionada. Los datos disponibles son los siguientes:

| Métrica | Valor |
|---|---|
| ThaiOCRBench (media, 13 tareas) | 0.733 para P220X; 0.738 para GPT-6.1 Sol |
| CER manuscrito, BF16 | 5.73 % (GPT-6.1 Sol: 9.76 %) |
| CER texto impreso, BF16 | 0.28 % (GPT-6.1 Sol: 0.31 %) |
| CER manuscrito, GGUF Q4_K_M | 6.13 % |
| CER texto impreso, GGUF Q4_K_M | 0.33 % |

Afirmaciones del autor sin cifras detalladas en la información disponible: P220X queda por encima de Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 en ThaiOCRBench; supera a GPT-6.1 Sol en 4 de las 5 tareas de transcripción; mejora en un 66 % los errores de carácter en manuscrito, un 61 % en texto impreso y un 61 % en el conjunto de prueba openthaigpt respecto a P220-ThaiOCR-9B; y obtiene un 5 % más en la media de ThaiOCRBench. Nota metodológica de la model card: GPT-6.1 Sol se ejecutó con thinking en nivel bajo; el resto de modelos, incluido P220X, con thinking desactivado; 15 de los 2 808 ítems de ThaiOCRBench fueron filtrados por la API de Luna. Los resultados FP8 concretos no aparecen en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 12.4 GB, orientativo para la variante FP8 (el recuento de parámetros no está verificado; el tamaño del repo no debe usarse como cifra exacta de VRAM). Ese tamaño encaja en GPU con 16 GB o más, con margen para el KV cache según la longitud de contexto configurada.
- GPU recomendadas por el autor: NVIDIA Ada u Hopper para esta variante FP8; Blackwell para NVFP4; Ampere para W4A16; CPU, Mac u Ollama para GGUF (Q4_K_M de 6.7 GB, con Q3_K_M / Q2_K para menos memoria).
- Uso en GPU de consumo: la variante FP8 requiere soporte nativo FP8, por lo que no está pensada para GPUs consumer habituales (RTX 4090 es Ada pero el autor recomienda FP8 para Ada/Hopper de centro de datos; no se detalla compatibilidad consumer). La variante GGUF Q4_K_M (6.7 GB) sí cabe en GPUs consumer de 8–12 GB o más.
- Despliegue: vLLM 0.33.0 (probado) con `vllm serve PorsukR/P220X-ThaiOCR-9B-FP8 --max-model-len 32768` y endpoint compatible con OpenAI; transformers 5.17.0 (probado); llama.cpp y Ollama mediante la variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | ThaiOCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|
| P220X-ThaiOCR-9B-FP8 | 9B | 0.733 | Apache-2.0 | Hugging Face (vLLM, FP8) |
| P220-ThaiOCR-9B | 9B | inferior en un 5 % según el autor | no disponible en la información | Hugging Face |
| GPT-6.1 Sol (cerrado) | no disponible | 0.738 | propietaria | API |
| Qwen3.6-35B-A3B | 35B (MoE) | por debajo de P220X según el autor | no disponible | no disponible |
| OpenThai 2.0 27B | 27B | por debajo de P220X según el autor | no disponible | no disponible |
| Typhoon OCR 2 | no disponible | por debajo de P220X según el autor | no disponible | no disponible |

Los valores numéricos de la comparativa con Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 no aparecen en la información disponible; solo la afirmación cualitativa del autor de que P220X queda por encima.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado: la model card no publica tasas de alucinación ni evaluaciones de fidelidad en tareas de preguntas y respuestas sobre documentos.
- Idiomas limitados a tailandés e inglés: no hay datos sobre el comportamiento en otros idiomas.
- Sin modo de razonamiento: aunque el backbone Qwen3.5 soporta thinking, este modelo se entrenó y evaluó sin él y su plantilla lo desactiva por defecto; forzar thinking puede degradar la calidad.
- La model card recomienda un prompt específico en tailandés para transcripción literal (sin resumir ni omitir); usarlo en inglés u otro formato puede alterar los resultados.
- Las cifras comparativas con GPT-6.1 Sol, Qwen3.6-35B-A3B, OpenThai 2.0 27B y Typhoon OCR 2 son afirmaciones del autor en su model card; la tabla completa de evaluación no está disponible para verificarlas de forma independiente.
- La cuantización FP8 se publica para Adam/Hopper; en GPUs sin soporte FP8 nativo el rendimiento puede degradarse. Existen variantes alternativas (W4A16, NVFP4, GGUF) para otros entornos.
- Al ser una cuantización de un modelo de terceros, no hay documentación sobre sesgos específicos más allá de los heredados del base Qwen3.5-9B y del dataset de entrenamiento OCR, cuya composición no se detalla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B (Apache-2.0) por si el autor añade términos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-FP8
- Variante BF16: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B
- Variante W4A16: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P220X-ThaiOCR-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- ThaiOCRBench (referencia citada en la model card): https://huggingface.co/data
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
