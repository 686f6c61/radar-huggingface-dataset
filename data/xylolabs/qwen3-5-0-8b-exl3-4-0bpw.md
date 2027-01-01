# Xylolabs/Qwen3.5-0.8B-EXL3-4.0bpw

## Resumen
Xylolabs/Qwen3.5-0.8B-EXL3-4.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 4,0 bits por peso del modelo base Qwen/Qwen3.5-0.8B, publicado por Xylolabs con licencia Apache-2.0. Su propósito es reducir el peso en disco y el consumo de VRAM del modelo original manteniendo la mayor fidelidad posible respecto a los pesos BF16, algo crítico en un modelo de menos de mil millones de parámetros donde cada degradación de precisión puede afectar de forma notable al razonamiento y a la coherencia.

El checkpoint ocupa aproximadamente 1,084 GB en `model.safetensors`, con capas de visión cuantizadas a 6 bpw cuando aplican. Está pensado para ejecutarse con ExLlamaV3 y servidores compatibles como TabbyAPI, lo que permite desplegar el modelo en GPU de consumo con una huella de memoria muy reducida. Es relevante ahora porque los modelos pequeños con ventana de contexto amplia y capacidades multimodales se han convertido en la opción preferida para inferencia local y en el borde, y las cuantizaciones de alta calidad son la vía práctica para llevarlos a hardware modesto.

La ficha se limita a los datos publicados por el autor: no hay información sobre longitud de contexto, idiomas ni benchmarks estándar (MMLU, HumanEval, GSM8K) en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia directa de Qwen/Qwen3.5-0.8B; detalles de arquitectura no disponibles) |
| Parametros totales | 542.094.912 (metadatos del Hub para los pesos cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso; capas de visión elegibles a 6 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento
El artefacto es una cuantización post-entrenamiento (PTQ) del modelo Qwen3.5-0.8B, reconocido como `base_model_relation: quantized`. No se ha reentrenado ni ajustado: los pesos se han convertido a la representación EXL3 de ExLlamaV3 con un objetivo de 4,0 bits por peso, aplicando 6 bpw a las capas de visión que lo admiten. El autor identifica el commit base `2fc0636471` en el repositorio de Qwen.

La cuantización se ha evaluado en ExLlamaV3 1.7.5 sobre una NVIDIA H200 con 80 ventanas de WikiText-2, 40 de chat y 40 de validación reservada, midiendo divergencia KL y acuerdo top-1 frente a los pesos BF16. No se documentan detalles del preentrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) ni innovaciones arquitectónicas específicas del original más allá de lo que indique la model card de Qwen.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades multimodales heredadas del modelo base: la model card menciona capas de visión, por lo que se asume soporte de entrada visual en el modelo original.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, sin medición publicada en esta ficha.
- Generación de código: heredada del modelo base, sin evaluación publicada aquí.
- Tool calling y function calling: no documentado en la información disponible.
- Uso como agente y razonamiento multi-paso: no documentado.
- Multilingüismo: no documentado (idiomas no disponibles en los metadatos).
- Modo de razonamiento con etiquetas think: no documentado en la model card; no se confirma.

## Casos de uso
- Inferencia local en GPU de consumo para prototipado de asistentes conversacionales: con 1,08 GB de pesos en EXL3 4,0 bpw, el modelo cabe holgadamente en GPU con 8 GB o menos, permitiendo iterar sobre prompts y formatos de chat sin alquilar hardware.
- Asistente de chat en aplicaciones de escritorio o plugins tipo autocompletado: el bajo consumo de VRAM permite dejarlo cargado en segundo plano junto a otras tareas del sistema.
- Extracción y clasificación de texto en pipelines ligeros: modelos por debajo de 1B con cuantización de 4 bits procesan lotes de documentos cortos con latencia baja y costo energético reducido, adecuado para tareas de etiquetado y resumen.
- Enrutamiento y preprocesado de consultas en arquitecturas multi-modelo: usar el modelo como primera etapa para clasificar intenciones o filtrar solicitudes antes de enviarlas a un modelo mayor.
- Procesamiento de capturas y documentos con componente visual (si se confirma el soporte multimodal del base): interpretación de pantallas, OCR asistido o descripción de imágenes en aplicaciones de accesibilidad o soporte.
- Evaluación de cuantizaciones en investigación: su tabla de KL y acuerdo top-1 frente a BF16 sirve como punto de referencia reproducible para estudiar el impacto del 4,0 bpw en un modelo pequeño antes de cuantizar modelos mayores.
- Despliegue en servidores TabbyAPI/ExLlamaV3 para pruebas de API compatible con OpenAI: permite integrar el modelo en entornos que consumen un endpoint de texto sin adaptar la aplicación.

## Benchmarks y rendimiento
El autor publica la siguiente tabla de fidelidad de la cuantización frente a BF16 (ExLlamaV3 1.7.5 sobre NVIDIA H200; 80 ventanas de WikiText-2, 40 de chat y 40 de validación reservada). No son benchmarks de capacidad (MMLU, HumanEval, GSM8K), sino métricas de degradación por cuantización:

| Variante | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4.0 bpw | `model.safetensors` | 1,084345 GB | 0,025349768 | 0,040169544 | 0,036772803 | 0,034097372 | 90,1050% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,1 GB para los pesos en EXL3 4,0 bpw, más overhead de caché KV y buffers de ExLlamaV3 (dependiente de la longitud de contexto, que no está documentada).
- GPU recomendadas: la evaluación del autor se ha realizado sobre NVIDIA H200; el modelo puede ejecutarse en cualquier GPU con soporte CUDA y ExLlamaV3.
- Cabe en GPU de consumo: previsiblemente en cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB, RTX 4090 24 GB), aunque no hay pruebas de compatibilidad publicadas por el autor.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son los caminos documentados explícitamente en la model card. No se mencionan llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-EXL3-4.0bpw | 542.094.912 (pesos cuantizados) | EXL3 4,0 bpw (safetensors) | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base BF16) | No disponible en la ficha | BF16 (safetensors) | No disponible | Apache-2.0 | Hugging Face |
| Otras cuantizaciones EXL3 4,0 bpw de modelos Qwen sub-1B | No disponible | EXL3 4,0 bpw | No disponible | Apache-2.0 | No disponible |

No hay datos suficientes en la información proporcionada para una comparativa con modelos de la misma categoría más allá del modelo base.

## Limitaciones y advertencias
- La cuantización introduce una degradación medible: Mean KL ≈ 0,034 y acuerdo top-1 del 90,1 % frente a BF16; en tareas sensibles a pequeñas diferencias de probabilidad (razonamiento matemático, código) la caída puede ser mayor que la indicada por KL.
- El modelo base es de 0,8B (542 M parámetros en los pesos del Hub), por lo que su capacidad absoluta de razonamiento, contexto y conocimiento factual está limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación inherente a modelos pequeños de su categoría; no se han publicado evaluaciones de factibilidad ni de sesgo.
- No hay información sobre idiomas soportados ni sobre longitud de contexto; no se puede garantizar cobertura multilingüe ni un máximo de tokens concreto.
- Licencia Apache-2.0: permite uso comercial con las condiciones estándar de atribución del NOTICE; el autor incluye NOTICE y LICENSE en el repositorio, por lo que conviene revisar los avisos antes de redistribuir.
- Compatibilidad práctica restringida: el formato EXL3 sólo funciona con ExLlamaV3 / TabbyAPI; no es cargable con llama.cpp, Ollama u otros runtimes sin conversión adicional.
- El tamaño en disco (1,1 GB) corresponde a los pesos; el consumo real en ejecución depende de la longitud de contexto y del batching, que el autor no documenta.
- Modelo con 0 descargas y 0 likes en el momento de la captura: no hay evidencia de comunidad que valide el checkpoint más allá de la tabla KL publicada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Commit del modelo base referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del autor (assets y utilidades): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Evaluación de la cuantización: `BENCHMARKS.md` y `accuracy-by-size.csv` en el propio repositorio del modelo
