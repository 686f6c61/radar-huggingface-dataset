# Suraponn/typhoon-ocr2-0.8b

## Resumen

Typhoon OCR V2 0.8B es un modelo de análisis de documentos (document parsing) especializado en tailandés e inglés, desarrollado por Opentyphoon (equipo detrás de la familia Typhoon). Dado una imagen de una página, devuelve una lista JSON de elementos de maquetación en orden de lectura, donde cada elemento incluye una categoría (13 tipos posibles: título, texto, tabla, fórmula, encabezado, pie de página, etc.), un cuadro delimitador (bounding box) y el texto reconocido. Las tablas se emiten como HTML, las fórmulas como LaTeX y el resto del texto en Markdown.

El modelo es un fine-tune de OvisOCR2 (ATH-MaaS/OvisOCR2), sobre una arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con hidden size de 1.024 y 852.985.920 parámetros reales en BF16. Se entrenó con supervisión fina (SFT) sobre datos tailandeses curados y datos públicos en inglés y chino, seguido de una fase de GRPO con un adaptador LoRA que se fusionó en los pesos en fp32 y se almacenó en bf16.

Su relevancia radica en que ofrece un análisis de página completo con posiciones (a diferencia de Typhoon OCR 1.5, que solo devolvía Markdown) en un tamaño reducido de 0,8B, lo que permite despliegue en hardware modesto. Mejora sustancialmente a su modelo base en tailandés (MDPBench tailandés de 14,7 a 77,2) y en páginas fotografiadas (de 45,5 a 75,9), aunque pierde algo de precisión en inglés y chino respecto al base. Está pensado exclusivamente como parser de página completa; para tareas de pregunta-respuesta sobre documentos se recomienda la variante de 2B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), hidden size 1.024 |
| Parámetros totales | 852.985.920 (0,8B) en BF16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, int8, int4 (tags de Ollama); GGUF (llama.cpp); MLX 8-bit, MLX 4-bit y MLX bf16 |
| Idiomas soportados | Tailandés (th) e inglés (en); los datos de entrenamiento incluyen chino, no evaluado por separado |
| Licencia | Apache 2.0 (sujeto a los Términos y Condiciones de OpenTyphoon) |
| Formato de pesos | safetensors (transformers); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo parte de OvisOCR2, un modelo multimodal de imagen a texto construido sobre la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con un tamaño oculto de 1.024 y 0,8B parámetros. La entrada es una única imagen de página (entrenado con imágenes de hasta 4 MP, aunque los benchmarks emplean hasta 16,7 MP) y la salida es una lista JSON de elementos de maquetación dentro de un bloque de código `json`. Cada elemento contiene categoría, bounding box y texto; las tablas se serializan como HTML y las fórmulas como LaTeX.

El entrenamiento consistió en un ajuste supervisado (SFT) sobre los mismos datos tailandeses curados y datos públicos en inglés y chino que el modelo de 2B, seguido de una fase de GRPO con un adaptador LoRA que posteriormente se fusionó en los pesos en fp32 y se almacenó en bf16. La recompensa de GRPO asigna cero a las salidas que alcanzan el límite de tokens, lo que redujo las páginas con bucles (looping) de 12 a 6 y elevó la puntuación en MDPBench de 75,8 a 77,4. El objetivo declarado fue partir de un parser ya fuerte en inglés, elevar la precisión en tailandés y conservar el conocimiento previo en inglés, aunque se produjo cierta pérdida en inglés y chino respecto al modelo base.

## Capacidades

- Análisis de maquetación de página completa con bounding boxes: devuelve 13 categorías de elementos (título, texto, tabla, fórmula, encabezado, pie de página, etc.) en orden de lectura.
- Reconocimiento de tablas con salida en HTML.
- Reconocimiento de fórmulas matemáticas con salida en LaTeX.
- Extracción de texto en Markdown (conversión desde JSON, con o sin encabezados y pies de página, mediante unas pocas líneas de código).
- Procesamiento de páginas digitales y de páginas fotografiadas (mejora notable en estas últimas: MDPBench fotografiadas de 45,5 a 75,9 frente al base).
- Capacidades multilingües limitadas a tailandés e inglés (con presencia de chino en entrenamiento no evaluada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado como parser de página, no como agente.
- Modo thinking: no disponible.
- Visión: sí, como entrada de imagen de página (image-text-to-text).
- Audio: no disponible.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte imágenes de páginas escaneadas en JSON estructurado con posiciones, lo que permite reconstruir el documento y alimentar sistemas de gestión documental; su alta puntuación en MDPBench tailandés (77,2) lo hace adecuado para este escenario.
- Extracción de tablas financieras: al emitir tablas en HTML, se puede integrar en pipelines que parsean estados de cuenta, facturas o informes y las convierten a dataframes; útil en back-office contable.
- Procesamiento de documentos fotografiados con móvil: gracias a su mejora en páginas fotografiadas (MDPBench fotografiadas 75,9), sirve para aplicaciones de captura de documentos en campo, como inspecciones o recepción de facturas.
- Conversión de PDFs a Markdown para RAG: el JSON de salida se transforma en Markdown (con o sin encabezados y pies), lo que facilita la indexación de documentos en sistemas de recuperación aumentada.
- Reconocimiento de fórmulas en material académico: la salida en LaTeX permite extraer ecuaciones de apuntes o artículos escaneados para su uso en editores científicos.
- Despliegue en dispositivos con recursos limitados: con 0,8B parámetros y versiones GGUF, int8 e int4, cabe en GPUs de consumo y en entornos edge; útil para OCR local sin enviar documentos a la nube.
- Análisis de maquetación para preservar estructura: al devolver bounding boxes y categorías, permite reconstruir el layout de periódicos, revistas o formularios y alimentar visores o sistemas de accesibilidad.

## Benchmarks y rendimiento

| Benchmark | OvisOCR2 (base) | Typhoon OCR V2 0.8B | Cambio |
|---|---:|---:|---:|
| MDPBench, páginas tailandesas ↑ | 14,7 | 77,2 | +62,5 |
| MDPBench, páginas inglesas ↑ | 79,9 | 77,7 | −2,2 |
| MDPBench, páginas fotografiadas ↑ | 45,5 | 75,9 | +30,4 |
| MDPBench, páginas digitales ↑ | 54,3 | 82,0 | +27,7 |
| MDPBench, global ↑ | 47,7 | 77,4 | +29,7 |
| ThaiOCRBench ↑ | 10,2 | 36,4 | +26,2 |
| SEA-DocBench, tailandés NED ↓ | 0,6683 | 0,1081 | mejora (menor es mejor) |
| olmOCR-bench (solo inglés) ↑ | no disponible | 81,7 | — |
| OmniDocBench v1.6 ↑ | no disponible | 89,37 | — |

Datos adicionales de la model card: frente a Typhoon OCR 1.5, MDPBench pasa de 66,0 a 77,4 (páginas tailandesas de 68,9 a 77,2), olmOCR-bench de 62,0 a 81,7 y OmniDocBench v1.6 de 70,97 a 89,37. En el modelo de 2B, olmOCR-bench alcanza 84,7 frente a 81,7 de esta variante de 0,8B. En tareas de pregunta-respuesta sobre documentos, el 0,8B obtiene 36,4 en ThaiOCRBench frente a 40,5 de Typhoon OCR 1.5, por lo que se recomienda el 2B para esos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1,7 GB de pesos más overhead de activaciones y visión; en int8 alrededor de 0,9 GB y en int4 alrededor de 0,5 GB, sin contar el coste de procesar imágenes de hasta 16,7 MP.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16 con imágenes moderadas; A100, H100 o L40S para lotes grandes y páginas de alta resolución.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con cuantización int8 o int4.
- Opciones de despliegue: vLLM 0.30.0 o superior (requisito explícito de la model card), llama.cpp (GGUF), Ollama (`ollama run SuraponOCR/typhoon-ocr2-0.8b`, con tags `bf16`, `int8` e `int4`), MLX (8-bit, 4-bit y bf16) y el paquete Python `typhoon-ocr2`.
- Latencia y throughput: no disponible en la información proporcionada.
- Nota operativa: es obligatorio ampliar toda imagen cuyo lado largo sea inferior a 1.600 px hasta 1.600 px antes de enviarla; el paquete `typhoon-ocr2` lo hace automáticamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MDPBench (global) | olmOCR-bench | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Typhoon OCR V2 0.8B | 0,8B | no disponible | 77,4 | 81,7 | Apache 2.0 | HF, GGUF, MLX, Ollama, API |
| Typhoon OCR V2 2B | 2B | no disponible | no disponible | 84,7 | Apache 2.0 (según model card del 2B) | HF, API |
| OvisOCR2 (base) | 0,8B | no disponible | 47,7 | no disponible | no disponible | HF |
| Typhoon OCR 1.5 2B | 2B | no disponible | 66,0 | 62,0 | no disponible | HF |

El modelo de 0,8B sacrifica precisión frente al de 2B (olmOCR-bench 81,7 frente a 84,7) y frente a Typhoon OCR 1.5 en tareas de pregunta-respuesta (ThaiOCRBench 36,4 frente a 40,5), pero supera ampliamente a ambos en tareas de parsing de página y ofrece un tamaño mucho menor para despliegue.

## Limitaciones y advertencias

- Diseñado exclusivamente como parser de página completa; es mucho más débil en otras tareas (pregunta-respuesta sobre documentos, etc.) que el modelo de 2B.
- Pérdida de precisión en inglés y chino respecto al modelo base OvisOCR2 (MDPBench inglés baja de 79,9 a 77,7).
- Idiomas limitados a tailandés e inglés; el chino está presente en entrenamiento pero no se evaluó por separado.
- Riesgo de bucles (looping) en páginas largas: GRPO lo redujo de 12 a 6 páginas en MDPBench, pero no lo elimina por completo; conviene monitorizar la longitud de salida.
- Requiere ampliar imágenes con lado largo inferior a 1.600 px; omitir este paso degrada los resultados.
- Requiere vLLM 0.30.0 o superior; versiones anteriores pueden no funcionar correctamente.
- Licencia Apache 2.0, pero el uso está sujeto a los Términos y Condiciones de OpenTyphoon; conviene revisarlos antes de un despliegue comercial.
- Riesgo de alucinación en texto poco legible o imágenes de baja calidad: no disponible en la información proporcionada, aunque es un riesgo inherente a los modelos OCR.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraponn/typhoon-ocr2-0.8b
- Modelo de 2B: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Modelo base OvisOCR2: https://huggingface.co/ATH-MaaS/OvisOCR2
- GGUF (llama.cpp): https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-GGUF
- MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit
- Ollama: https://ollama.com/SuraponOCR/typhoon-ocr2-0.8b
- Paquete Python: https://pypi.org/project/typhoon-ocr2/
- Código del paquete: https://github.com/srn-source/typhoon-ocr2
- Código de evaluación: https://github.com/srn-source/evaluation_thai_ocr
- Informe técnico: https://arxiv.org/abs/2611.27494
- Paper adicional: https://arxiv.org/abs/2601.14722
- Demo: https://playground.opentyphoon.ai/ocr
- API: https://docs.opentyphoon.ai/
- Web oficial: https://opentyphoon.ai
- Términos y condiciones: https://opentyphoon.ai/tac
- Versión anterior: https://huggingface.co/typhoon-ai/typhoon-ocr1.5-2b
