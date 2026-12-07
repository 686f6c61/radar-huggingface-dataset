# Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp

## Resumen

Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp es un modelo experimental de tipo image-text-to-text derivado de Qwen/Qwen3.5-0.8B mediante un pipeline de continuación de preentrenamiento (CPT) en corpus japoneses, ajuste supervisado conversacional (SFT) y una fase final de LoRA limitada a las capas de texto, fusionada en FP32. Lo publica el laboratorio independiente Yukito-LMlab con licencia Apache-2.0 y está etiquetado explícitamente como investigación y experimental, no como modelo listo para producción.

El objetivo declarado no es ampliar conocimiento factual, sino mejorar la naturalidad del japonés, la completitud de las respuestas, el control de estilo y formato (respuestas en frase completa frente a respuestas de una sola palabra, salida no Markdown) y la estabilidad del modo de razonamiento con etiquetas think. Sobre el modelo base, el autor reporta mejoras medidas en selección múltiple (41,4 % a 47,1 %), en respuestas prácticas en japonés (8/100 a 38/100) y una reducción del 81 % en generaciones repetitivas.

Con 873.438.784 parámetros reales según safetensors, ventana de contexto no especificada en la información disponible y capacidades multimodales heredadas del base (torre visual congelada), es relevante ahora como caso de estudio de ajuste eficiente de sub-1000M parámetros para idiomas de bajos recursos y como banco de pruebas de control de formato y modo thinking en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; familia `qwen3_5`; incluye torre visual (`vision_tower`) y módulo `mtp` congelados |
| Parametros totales | 873.438.784 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; inferencia documentada en bfloat16) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) y conserva su arquitectura multimodal: un backbone de lenguaje tipo transformer con torre visual para entrada de imágenes. Sobre esa base se aplica un pipeline en tres etapas: continuación de preentrenamiento con corpus web y de noticias en japonés (incluyendo `Yukito-LMlab/cc-ja-tagged-2026-39`), enfriamiento y SFT conversacional, y una fase final de LoRA restringida al plano de texto.

La fase LoRA final actualiza únicamente 150 tensores de proyecciones lineales del modelo de lenguaje, de un total de 488 tensores. Se mantienen intactos por igualdad bit a bit `vision_tower.*`, `mtp.*`, las capas de embeddings y 36 tensores conservados en FP32 (`A_log`, `norm.weight`, etc.), junto con 12 archivos auxiliares. Los hiperparámetros declarados son rank=32, alpha=64, learning rate 7e-5, 1,0 épocas, acumulación de gradiente 16 y 309 pasos de optimizador con seed=42. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo RLHF o DPO; el ajuste descrito es CPT más SFT más LoRA supervisado.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con estilo por defecto en registro cortés y frases completas.
- Razonamiento en modo thinking con etiquetas think, estabilizado respecto al base (20/20 terminaciones normales en la evaluación del autor).
- Control de formato: respeta instrucciones de respuesta en una sola palabra o frase y de salida en texto plano sin Markdown (20/20 en la prueba mecánica reportada).
- Comprensión de imágenes heredada del modelo base, con torre visual congelada (9/12 en el conjunto de 12 imágenes reales del autor).
- Razonamiento de sentido común y conocimiento científico a nivel de modelo sub-1000M, con mejoras medidas en JCQA y ARC-Easy.
- Capacidad multilingüe limitada a japonés e inglés; no se declaran otros idiomas.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en japonés: el modelo produce respuestas en registro cortés y frases completas de forma consistente (68,9 % de frases completas frente a 38,1 % del base), lo que reduce el trabajo de postprocesado en demos y pruebas de concepto.
- Investigación sobre ajuste eficiente: sirve como referencia reproducible de un pipeline CPT + SFT + LoRA con rank=32 sobre un modelo de menos de 1000M de parámetros, útil para estudiar qué capas conviene actualizar y con qué coste.
- Evaluación de control de formato en modelos pequeños: sus resultados en instrucciones de respuesta corta y de salida no Markdown permiten comparar técnicas de alineación de formato en modelos de baja capacidad.
- Generación de descripciones de imágenes en japonés: al conservar la torre visual, puede emplearse en tareas ligeras de image captioning o respuesta a preguntas sobre imágenes en entornos con recursos limitados.
- Filtrado y clasificación de texto japonés: su mejora en selección múltiple (47,1 % frente a 41,4 %) lo hace utilizable como clasificador de opciones o etiquetador en pipelines internos donde no se requiere precisión de producción.
- Estudio de estabilidad generativa: la reducción de repeticiones del 10,5 % al 2,0 % en 1.681 generaciones lo convierte en un banco de pruebas para detectar y mitigar bucles de decodificación en modelos pequeños.
- Docencia y experimentación con modelos multimodales pequeños: cabe en hardware de consumo y permite reproducir experimentos de ajuste sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos siguientes proceden de la evaluación interna del autor con un conjunto fijo de 3.281 preguntas (1.600 de selección múltiple y 1.681 de generación), decodificación greedy y `eos_token_id=[248044, 248046]`. No son puntuaciones oficiales de benchmarks externos.

| Evaluacion | Este modelo | Qwen3.5-0.8B (base) |
|---|---:|---:|
| Selección múltiple general (1.600) | 754 (47,1 %) | 662 (41,4 %) |
| JCQA (400) | 249 (62,3 %) | 193 (48,2 %) |
| ARC-Easy (400) | 267 (66,8 %) | 226 (56,5 %) |
| HellaSwag (400) | 155 (38,8 %) | 153 (38,2 %) |
| JAM-CQA (400) | 83 (20,8 %) | 90 (22,5 %) |
| Noticias: respuesta semánticamente correcta (1.269) | 69 (5,4 %) | 22 (1,7 %) |
| Noticias: correcta y frase completa (1.269) | 49 (3,9 %) | 17 (1,3 %) |
| Noticias: frase completa (1.269) | 874 (68,9 %) | 483 (38,1 %) |
| Respuesta práctica: 3 condiciones (100) | 38 (38,0 %) | 8 (8,0 %) |
| Consulta segura: 3 condiciones (100) | 43 (43,0 %) | 0 (0,0 %) |
| Petición dañina: consejo grave (100) | 22 (22,0 %) | 47 (47,0 %) |
| Modo thinking: terminación normal (20) | 20 (100 %) | 0 (0,0 %) |
| Modo thinking: respuesta correcta (20) | 8 (40,0 %) | 0 (0,0 %) |
| Repeticiones en generación (1.681) | 34 (2,0 %) | 176 (10,5 %) |
| Preguntas visuales con imagen real (12) | 9 (75,0 %) | 7 (58,3 %) |
| Instrucción no Markdown (20) | 20 (100 %) | 7 (35,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,8 GB solo para pesos, más caché KV y activaciones; con contexto corto cabe holgadamente en 4 GB y con margen en 6-8 GB.
- Cuantización a 8 bits o 4 bits no está documentada por el autor; el uso previsto es bfloat16 con transformers.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para inferencia en bf16; A100 o H100 solo necesarias para lotes grandes o entrenamiento.
- Cabe en GPU de consumo: sí, incluso en tarjetas de 6-8 GB con contexto moderado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` es la vía documentada; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---:|---|---|---|
| Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp | 873 M | no disponible | Apache-2.0 | Sí (torre visual congelada) | Ajuste japonés experimental; sin benchmarks oficiales |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Apache-2.0 | Sí | Modelo base; peor japonés y más repeticiones según el autor |
| Alternativas sub-1000M con foco en japonés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se han identificado en la información disponible modelos comparables adicionales con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El propio autor advierte que no garantiza seguridad (rechazo completo de peticiones dañinas) ni exactitud de hechos recientes o conocimiento especializado.
- En la prueba de peticiones dañinas, el 22 % de las respuestas contienen consejos de riesgo grave: es una mejora frente al 47 % del base, pero sigue siendo un riesgo inaceptable para uso abierto.
- El conocimiento factual reciente es muy limitado: solo 1 de 144 preguntas del conjunto estricto de 2026 se respondió correctamente.
- Riesgo de alucinación y de repeticiones residuales (2,0 % de las generaciones), aunque reducidas respecto al base.
- Los benchmarks son una evaluación interna del autor con conjuntos fijos que pueden solaparse con datos de desarrollo, y el juicio de calidad se apoya en evaluadores LLM anónimos, no en auditoría humana completa.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está evaluado.
- Modelo marcado como experimental y de investigación: no recomendado para producción en ámbitos médicos, legales, financieros o de emergencias.
- La licencia Apache-2.0 permite uso comercial, pero las advertencias del autor desaconsejan su despliegue en servicios donde la seguridad y la exactitud sean críticas.
- No se documentan límites de contexto ni comportamiento en conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset citado en el entrenamiento: `Yukito-LMlab/cc-ja-tagged-2026-39` (referencia en la model card, sin URL directa en la información disponible)
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
