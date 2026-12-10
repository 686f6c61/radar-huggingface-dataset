# paperinstruments/Ultramarine-1-Flash

## Resumen

Ultramarine-1-Flash es un modelo multimodal de tipo image-text-to-text desarrollado por paperinstruments, obtenido mediante fine-tuning del modelo zai-org/GLM-5.3-Flash. Con 321.323.031.390 parámetros totales (unos 321.300 millones) según los pesos en safetensors, se posiciona en la gama de modelos de gran escala orientados a conversación y razonamiento sobre entradas que combinan imagen y texto. El repositorio ocupa 331 GB y se distribuye en formato safetensors con pesos en fp8.

El modelo se publica bajo una licencia propia denominada ultramarine-1-flash-license, marcada como "other" en Hugging Face, y el acceso está restringido (gated): es necesario aceptar las condiciones en la plataforma antes de descargar los pesos. La ficha oficial no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni los idiomas soportados, por lo que buena parte de las especificaciones técnicas debe considerarse no disponible a partir de la información pública.

Su relevancia actual radica en que parte de una base reciente de la familia GLM (GLM-5.3-Flash) y añade un ajuste específico orientado a conversación multimodal, con compatibilidad declarada con endpoints y pesos en fp8, lo que facilita su despliegue en infraestructuras de inferencia existentes. No obstante, la ausencia de benchmarks publicados y de documentación detallada limita su evaluación rigurosa sin pruebas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta glm5_next; transformer multimodal presumiblemente, sin confirmar) |
| Parámetros totales | 321.323.031.390 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos en fp8; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | ultramarine-1-flash-license (marcada como "other"); acceso gated |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información pública solo indica que el modelo deriva de zai-org/GLM-5.3-Flash mediante fine-tuning y que la etiqueta de arquitectura es glm5_next. No se especifica si se trata de un transformer denso, un modelo MoE, un híbrido o una arquitectura con atención lineal; tampoco se detalla el número de parámetros activos ni la longitud de contexto nativa. El pipeline declarado es image-text-to-text, lo que confirma la capacidad de procesar imágenes junto con texto, aunque no se documenta el codificador visual ni el mecanismo de fusión multimodal.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa. Los pesos se distribuyen en fp8, lo que sugiere una orientación a inferencia eficiente en memoria, pero se desconoce si el entrenamiento se realizó en esa precisión o si es una conversión posterior. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational.
- Procesamiento de entradas image-text-to-text: el modelo acepta imágenes junto con texto, lo que permite tareas de descripción, respuesta a preguntas visuales y diálogo sobre contenido gráfico.
- Compatibilidad declarada con endpoints (endpoints_compatible), lo que facilita su integración en servicios de inferencia estándar.
- Pesos en fp8, orientados a reducir el consumo de memoria en despliegue.
- Capacidades de tool calling, agentes, razonamiento matemático o modo thinking: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede mantener diálogos multi-turno en los que el usuario adjunta imágenes (capturas, diagramas, fotografías) y solicita explicaciones o análisis, aprovechando su pipeline image-text-to-text.
- Análisis de documentación visual: extracción de información de gráficos, tablas escaneadas o interfaces de usuario para generar resúmenes textuales, adecuado por su naturaleza multimodal.
- Soporte técnico con evidencia visual: un usuario envía una captura de error y el modelo interpreta la pantalla y propone pasos de resolución dentro de una conversación.
- Moderación y descripción de contenido gráfico: generación de descripciones automáticas de imágenes para accesibilidad o catalogación, usando el modelo como componente de un pipeline mayor.
- Prototipado de asistentes sobre endpoints: gracias a la compatibilidad con endpoints y a los pesos en fp8, puede desplegarse como servicio de inferencia para validar productos conversacionales multimodales antes de escalar.
- Investigación en fine-tuning multimodal: al ser un ajuste de GLM-5.3-Flash, sirve como punto de partida para estudiar el efecto del fine-tuning sobre una base reciente en tareas de diálogo con imagen.
- Evaluación comparativa de modelos de gran escala: útil en entornos de investigación que necesitan un modelo de más de 300.000 millones de parámetros con entrada visual para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321.323 millones de parámetros en fp8 (aproximadamente 1 byte por parámetro), los pesos ocuparían del orden de 321 GB, a lo que hay que sumar la caché KV y los buffers de activación; se requiere por tanto un nodo multi-GPU de gran capacidad.
- GPU recomendadas: no hay recomendaciones oficiales publicadas; por el tamaño, se necesitarían clústeres con GPUs de memoria alta (por ejemplo, A100 80 GB, H100 80 GB o H200) en configuraciones de varios dispositivos.
- ¿Cabe en GPU de consumo? No, con los datos disponibles no es viable en GPUs de consumo (RTX 4090, 3090, etc.) sin cuantizaciones agresivas no documentadas.
- Opciones de despliegue: la librería declarada es transformers; la compatibilidad con endpoints sugiere integración en plataformas de inferencia gestionada. Soporte para vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Ultramarine-1-Flash | 321.323.031.390 | no disponible | ultramarine-1-flash-license | gated | Fine-tuning de GLM-5.3-Flash; multimodal |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otras alternativas multimodales de escala similar | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar la evaluación.
- Licencia "other" (ultramarine-1-flash-license): las condiciones exactas de uso comercial no se detallan en la información disponible; es imprescindible revisar el texto de la licencia antes de un uso en producción.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Idiomas soportados no documentados: no puede garantizarse un comportamiento adecuado en castellano u otras lenguas sin pruebas.
- Longitud de contexto desconocida: limita la planificación de casos de uso con documentos largos o conversaciones extensas.
- Riesgo de alucinación: inherente a los modelos generativos de gran escala; no hay documentación sobre mitigaciones específicas.
- Sesgos: no se ha publicado información sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que impide evaluar su impacto.
- Tamaño muy elevado: 331 GB de repositorio y más de 321.000 millones de parámetros dificultan el despliegue fuera de infraestructuras de clúster.
- Documentación escasa: la ficha no detalla arquitectura interna, datos de entrenamiento ni proceso de alineación, lo que complica la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paperinstruments/Ultramarine-1-Flash
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper, blog, repositorio o demo oficiales: no disponibles en la información proporcionada.
