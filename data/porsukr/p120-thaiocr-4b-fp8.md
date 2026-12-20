# PorsukR/P120-ThaiOCR-4B-FP8

## Resumen
P120-ThaiOCR-4B-FP8 es la variante cuantizada en FP8 dinámico del modelo P120-ThaiOCR-4B, un modelo de visión-lenguaje de 4.000 millones de parámetros desarrollado por Porsuk Rungarunsrisuk y especializado en OCR de documentos tailandeses: texto impreso y manuscrito, tablas, formularios, recibos, PDF gubernamentales y escaneos. Convierte páginas en texto plano, Markdown o tablas HTML, y responde preguntas sobre el documento sin reglas específicas por plantilla.

El modelo parte del base Qwen/Qwen3.5-4B (licencia Apache-2.0) y ha sido afinado con una receta llamada Read -> Reject -> Reward: ajuste fino híbrido multi-etapa con LoRA en capas seleccionadas, aprendizaje con pares de lecturas casi correctas (near-miss) y refuerzo GRPO. Según el autor, supera en tareas globales de OCR al modelo P220-ThaiOCR-9B y a otros modelos abiertos probados, con mejor lectura de manuscrito que sus predecesores P110 y P220.

Esta variante FP8 está pensada para despliegue en vLLM en GPUs NVIDIA Ada y Hopper, con pesos en formato compressed-tensors y un tamaño de repositorio de 5,8 GB. Es relevante porque permite ejecutar un OCR específico de tailandés con calidad cercana a modelos de mayor tamaño en hardware de gama media-alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en transformer (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (según nombre y model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de vLLM con --max-model-len 32768) |
| Tipos de cuantizacion | FP8 dinámico (esta variante); el proyecto ofrece además BF16, W4A16, NVFP4 y GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (FP8) |

## Arquitectura y entrenamiento
El modelo es un vision-language de 4B parámetros construido sobre Qwen/Qwen3.5-4B, un backbone de tipo transformer adaptado para entrada image-text-to-text. El entrenamiento siguió la receta del autor denominada Read -> Reject -> Reward: ajuste fino híbrido multi-etapa con LoRA aplicado en capas seleccionadas, seguido de una fase de aprendizaje con pares de lecturas erróneas casi correctas (near-miss) y una etapa final de refuerzo mediante GRPO, con posterior fusión de los adaptadores.

El modelo fue entrenado y evaluado sin modo de razonamiento (thinking off), y la plantilla de chat incluida desactiva el pensamiento por defecto. Las cuantizaciones del proyecto se generaron desde los pesos BF16 con el objetivo de preservar la calidad de OCR en tailandés: los ficheros GGUF de 4, 3 y 2 bits usan una matriz de importancia (imatrix) construida con texto de OCR tailandés, y W4A16/NVFP4 se calibraron con el mismo texto; FP8 y GGUF Q8_0 no requieren calibración. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades
- Transcripción OCR de texto impreso y manuscrito en tailandés, con salida en texto plano, Markdown o tablas HTML.
- Comprensión de documentos: tablas, formularios, recibos, PDF gubernamentales y escaneos.
- Respuesta a preguntas sobre el contenido de un documento (extracción de información clave, clasificación, lectura de gráficos y diagramas).
- Procesamiento de documentos sin reglas específicas por plantilla.
- Soporte bilingüe tailandés-inglés.
- Modo conversacional (pipeline image-text-to-text) con plantilla de chat incluida.
- Compatible con endpoints estilo OpenAI a través de vLLM.
- Modo de razonamiento (thinking) desactivado por defecto y no entrenado; puede desactivarse explícitamente con `enable_thinking: False`.
- No se documentan en la información disponible capacidades de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso
- Digitalización de archivos gubernamentales tailandeses: el modelo convierte PDF escaneados y páginas de documentos oficiales en texto estructurado (Markdown o JSON con bloques de texto, encabezados y tablas), lo que facilita la indexación posterior en sistemas de búsqueda documental.
- Extracción de datos de recibos y formularios: a partir de una imagen de recibo o formulario, el modelo puede responder preguntas concretas sobre importes, fechas o campos, integrándose en flujos de contabilidad o gestión de gastos.
- Reconocimiento de manuscrito en tailandés: su ventaja declarada en lectura de manuscrito (79% menos errores de carácter que P110 en manuscrito) lo hace adecuado para digitalizar notas y documentos escritos a mano.
- Atención al cliente con documentos adjuntos: al soportar conversación multi-turno y un contexto de 32.768 tokens, puede gestionar consultas en las que el usuario adjunta una imagen de documento y pregunta por su contenido.
- Conversión de tablas a HTML o Markdown: útil en pipelines de publicación de datos o en la migración de documentos impresos a formatos estructurados para wikis o bases de conocimiento.
- Procesamiento por lotes en servidor con vLLM: el formato FP8 y la compatibilidad con endpoints OpenAI permiten desplegar el modelo como servicio interno de OCR para digitalización masiva en GPUs Ada o Hopper.
- Clasificación y resumen de documentos: el modelo puede clasificar documentos y extraer información clave sin necesidad de plantillas específicas, útil en triaje documental.

## Benchmarks y rendimiento
La model card incluye afirmaciones comparativas del autor, pero no se ha proporcionado la tabla completa de resultados en la información disponible. Los datos citados textualmente son:

| Metrica / comparacion | Valor declarado |
|---|---|
| Mejora frente a P110-ThaiOCR-4B (manuscrito) | 79% menos errores de carácter |
| Mejora frente a P110-ThaiOCR-4B (texto impreso) | 76% menos errores de carácter |
| Mejora frente a P110-ThaiOCR-4B (test openthaigpt) | 84% menos errores de carácter |
| Mejora frente a P110-ThaiOCR-4B (media ThaiOCRBench) | +24% |
| CER en openthaigpt/thai-ocr-evaluation (Q4_K_M vs Typhoon OCR 2 2B) | 1,07% vs 3,33% a precisión completa |
| Tiempo por imagen (Q4_K_M en llama.cpp) | 0,13 s vs 0,26 s de Typhoon OCR 2 2B |
| Tamaño GGUF Q4_K_M | 3,4 GB (frente a 6,7 GB de P220-ThaiOCR-9B Q4_K_M) |

El autor afirma que P120-ThaiOCR-4B supera al 9B P220-ThaiOCR-9B y a otros modelos abiertos probados (Qwen3.6-35B-A3B, OpenThai 2.0 27B, Typhoon OCR 2) en tareas globales de OCR, y que en las cinco tareas de transcripción su media supera a GPT-6.1 Sol. Estas cifras no se han podido verificar con la tabla completa de benchmarks, que no está incluida en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio FP8 ocupa 5,8 GB, por lo que se necesita aproximadamente esa cantidad de VRAM más overhead de activaciones y KV cache; con contexto de 32.768 tokens el consumo adicional puede ser significativo.
- GPU recomendadas: NVIDIA Ada o Hopper para esta variante FP8 (según la guía del autor); NVIDIA Blackwell para la variante NVFP4; NVIDIA Ampere para W4A16.
- Cabe en GPU de consumo: no se confirma explícitamente en la información disponible, pero una GPU consumer con 8-12 GB de VRAM podría ejecutar las variantes GGUF Q4_K_M (3,4 GB) o Q3_K_M/Q2_K en llama.cpp u Ollama.
- Opciones de despliegue: vLLM (probado con vLLM 0.33.0 y transformers 5.17.0), llama.cpp y Ollama mediante los ficheros GGUF.
- Latencia y throughput: según el autor, 0,13 s por imagen con GGUF Q4_K_M en llama.cpp en el test openthaigpt (frente a 0,26 s de Typhoon OCR 2 2B). No se proporcionan cifras de throughput para la variante FP8 en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| P120-ThaiOCR-4B-FP8 | 4B | 32.768 tokens | Apache-2.0 | OCR tailandés; FP8 para vLLM; thinking off |
| P220-ThaiOCR-9B | 9B | No disponible | No disponible | Según el autor, P120 lo supera en OCR global pese a ser la mitad de tamaño |
| Typhoon OCR 2 2B | 2B | No disponible | No disponible | Requiere ampliar imagen; CER 3,33% frente a 1,07% de P120 en openthaigpt |
| P110-ThaiOCR-4B | 4B | No disponible | No disponible | Predecesor; P120 reduce errores de carácter entre 76% y 84% según tarea |
| OpenThai 2.0 27B | 27B | No disponible | No disponible | Modelo abierto tailandés; citado como comparación por el autor |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar especializado en tailandés e inglés, su rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido al transcribir o responder preguntas; el autor recomienda temperatura 0 y un prompt explícito que prohíba resumir, omitir o añadir explicaciones para transcripción fiel.
- Limitaciones de contexto o idioma: contexto de 32.768 tokens; solo tailandés e inglés; el modo de razonamiento (thinking) no está entrenado y debe permanecer desactivado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y el modelo base Qwen/Qwen3.5-4B.
- Caveats para producción: el recuento de parámetros no está verificado; las cifras comparativas proceden del propio autor y no se ha incluido la tabla completa de benchmarks; la variante FP8 requiere GPUs Ada/Hopper para aprovechar el formato; el modelo está entrenado sin thinking, por lo que activar etiquetas think podría degradar la calidad.

## Enlaces
- Repositorio Hugging Face (FP8): https://huggingface.co/PorsukR/P120-ThaiOCR-4B-FP8
- Modelo base BF16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B
- Variante W4A16: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-W4A16
- Variante NVFP4: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-NVFP4
- Variante GGUF: https://huggingface.co/PorsukR/P120-ThaiOCR-4B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluación citado: openthaigpt/thai-ocr-evaluation (referenciado en la model card)
