# shekharsuman460/qwen3-vl-2b-chartqa

## Resumen

Qwen3-VL-2B ChartQA es un ajuste fino del modelo vision-lenguaje Qwen/Qwen3-VL-2B-Instruct, desarrollado por el usuario shekharsuman460 y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en responder preguntas cortas y factuales sobre gráficos de barras, líneas y similares: valores, años, categorías y comparaciones de tipo sí/no. Resuelve el problema de que el modelo base tiende a responder con explicaciones largas cuando ChartQA exige respuestas concisas (etiquetas, números o frases breves).

El ajuste se realizó con QLoRA en 4 bits (NF4 con doble cuantización) sobre las proyecciones de atención y MLP del modelo de lenguaje, manteniendo congelado el torreón de visión. Los adaptadores se fusionaron posteriormente en los pesos base, por lo que el repositorio contiene el modelo completo listo para inferencia con transformers. Cuenta con 2.127.532.032 parámetros y un tamaño de repositorio de 4,3 GB.

La relevancia de esta ficha es doble: por un lado, demuestra que un ajuste fino ligero (apenas el 0,81 % de parámetros entrenables) puede transformar el comportamiento de un VLM de 2B en una tarea concreta; por otro, sirve como caso práctico de evaluación honesta, ya que el autor declara explícitamente que las cifras proceden de una porción de 100 ejemplos de validación y no de un test oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (vision-lenguaje, transformer multimodal) |
| Parámetros totales | 2.127.532.032 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Entrenamiento en 4-bit NF4 con doble cuantización; pesos publicados en safetensors (bf16); cuantización de inferencia no especificada en la información disponible |
| Idiomas soportados | inglés (preguntas y respuestas sobre gráficos) |
| Licencia | Apache 2.0 (heredada del modelo base Qwen3-VL) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un vision-lenguaje transformer con un torreón de visión y un modelo de lenguaje. El ajuste fino empleó QLoRA con rango r=16, alpha=32, dropout de 0,05 y sin sesgo, apuntando exclusivamente a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y MLP (gate_proj, up_proj, down_proj) del modelo de lenguaje; el torreón visual y el lm_head se mantuvieron en mayor precisión mediante llm_int8_skip_modules. Los parámetros entrenables fueron 17.432.576, un 0,81 % del total.

El entrenamiento usó el split de entrenamiento de HuggingFaceM4/ChartQA, limitado a los primeros 2.000 ejemplos, con una única época de 125 pasos, batch efectivo de 16 (batch 2 × acumulación 8), tasa de aprendizaje 2e-4 con scheduler coseno y optimizador paged_adamw_8bit. La pérdida se aplicó solo a los tokens de respuesta (prompt y padding enmascarados a -100). Las imágenes se convirtieron a RGB y se redimensionaron para que el lado más largo no superase los 512 px. El entrenamiento se ejecutó en una GPU NVIDIA A100-SXM4-40GB con partición MIG de 5 GB, en 887,9 segundos (unos 14,8 minutos) a 2,25 muestras por segundo. Los adaptadores se fusionaron con merge_and_unload() para publicar los pesos completos.

## Capacidades

- Respuesta a preguntas factuales cortas sobre gráficos de barras, líneas y similares: valores máximos, años, categorías y comparaciones sí/no.
- Generación de respuestas en formato corto (etiquetas, números, frases breves) adaptado a la convención de ChartQA, en lugar de explicaciones largas.
- Procesamiento de imagen y texto conjuntamente (image-text-to-text) mediante el procesador de Qwen3-VL.
- Inferencia determinista recomendada con decodificación greedy (do_sample=False) para reproducir las métricas declaradas.
- Capacidad multilingüe limitada al inglés en el dominio de gráficos; no se declaran capacidades multilingües adicionales.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se declaran capacidades de audio ni modo thinking en la información disponible.

## Casos de uso

- Extracción automática de valores en informes financieros: el modelo responde preguntas como "¿cuál es el valor máximo del gráfico?" sobre capturas de gráficos de barras, devolviendo un número corto que puede parsearse directamente en un pipeline de datos.
- Enriquecimiento de dashboards con preguntas en lenguaje natural: un usuario pregunta por el año con mayor crecimiento en una gráfica de líneas y el modelo devuelve una etiqueta concisa, adecuada para mostrarse como respuesta directa en la interfaz.
- Evaluación de calidad de visualizaciones: en un pipeline de QA de gráficos generados automáticamente, el modelo comprueba si los valores representados coinciden con los datos de origen mediante preguntas de comparación sí/no.
- Procesamiento por lotes de gráficos en artículos o informes: al aceptar imágenes redimensionadas a 512 px, permite clasificar y etiquetar grandes volúmenes de gráficos con un coste computacional bajo gracias a sus 2B de parámetros.
- Asistente de accesibilidad para gráficos: convierte preguntas sobre el contenido de una gráfica en respuestas breves que pueden leerse en voz alta o mostrarse como texto alternativo estructurado.
- Base para ajustes finos adicionales en dominios específicos: al ser un modelo pequeño con licencia Apache 2.0 y pesos safetensors, sirve como punto de partida para especializar aún más la respuesta sobre gráficos en sectores como energía, sanidad o logística.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index, no verificados de forma independiente. La evaluación se realizó sobre los primeros 100 ejemplos del split de validación de ChartQA con decodificación greedy.

| Modelo / checkpoint | Métrica | Valor | Conjunto |
|---|---|---|---|
| qwen3-vl-2b-chartqa (tras ajuste) | Exact Match (normalizado) | 45 % (45/100) | ChartQA val[:100] |
| Baseline 4-bit con LoRA fresca (antes del ajuste) | Exact Match (normalizado) | 1 % (1/100) | ChartQA val[:100] |

El autor advierte explícitamente de que no se trata de una puntuación oficial del test de ChartQA, sino de una porción de validación de 100 ejemplos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,3 GB solo para los pesos, más overhead de activaciones y del procesador de imagen; en la práctica, entre 6 y 8 GB según la resolución de entrada y la longitud de la secuencia.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,5 a 3 GB para los pesos; en 4 bits, en torno a 1,5 GB, aunque estas cuantizaciones no se han publicado en el repositorio y requerirían conversión propia.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bf16; en 4 u 8 bits cabría en GPUs de 4 a 6 GB.
- Opciones de despliegue: transformers (probado por el autor), vLLM y TGI para servir a escala si se confirma compatibilidad con la arquitectura Qwen3-VL; llama.cpp y Ollama solo si se generan pesos GGUF, no incluidos en el repositorio.
- Latencia y throughput: no se han publicado mediciones de latencia o throughput de inferencia en la información disponible. El entrenamiento reportó 2,25 muestras por segundo en una MIG de 5 GB, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shekharsuman460/qwen3-vl-2b-chartqa | 2,13B | no disponible | ChartQA (ajuste QLoRA) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2,13B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Otros VLM de 2B para gráficos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base Qwen3-VL-2B-Instruct, del que hereda arquitectura y licencia. La diferencia medida por el autor en la porción de validación es de 1 % a 45 % en exact match, a costa de perder generalidad conversacional. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las métricas declaradas proceden de solo 100 ejemplos de validación y no están verificadas de forma independiente; no deben interpretarse como una puntuación oficial de ChartQA.
- El modelo está entrenado únicamente con los primeros 2.000 ejemplos del split de entrenamiento y una sola época, por lo que puede no generalizar a tipos de gráficos poco representados.
- Fuera de su dominio: no está pensado para OCR de documentos completos, comprensión de PDF ni chat abierto general; en esos casos responderá peor que el modelo base.
- Precisión numérica no garantizada: el autor advierte de que no se debe confiar en una exactitud numérica estricta en producción sin validación adicional.
- Limitación de resolución: las imágenes se redimensionan a 512 px en el lado más largo, lo que degrada la lectura de gráficos con texto muy pequeño.
- Idioma: solo se declara inglés para preguntas y respuestas; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Configuración de generación: el generation_config.json incluido usa muestreo (temperature=0,7, top_p=0,8, top_k=20), mientras que las métricas se obtuvieron con decodificación greedy; para reproducir resultados hay que forzar do_sample=False.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al derivar de un modelo base entrenado con datos web puede heredar sesgos de representación en gráficos y vocabulario.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL y de los datos de ChartQA antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shekharsuman460/qwen3-vl-2b-chartqa
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Perfil del autor: https://huggingface.co/shekharsuman460
