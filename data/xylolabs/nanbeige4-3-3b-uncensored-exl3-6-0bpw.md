# Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-6.0bpw

## Resumen

Nanbeige4.3-3B-Uncensored-EXL3-6.0bpw es una cuantización en formato EXL3 (EXL v3, librería exllamav3) a 6,0 bits por peso del modelo base Nanbeige/Nanbeige4.3-3B, publicada por el usuario Xylolabs. El modelo base es un transformer de 3.000 millones de parámetros de la familia Nanbeige, orientado a generación de texto y conversación. Esta versión aplica una cuantización de 6,0 bpw y una modificación de estilo "uncensored" (eliminación o atenuación de rechazos en la generación), orientada a despliegues locales con GPU de consumo mediante el motor EXL3 de exllamav3.

El repositorio se publica bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y ocupa 3,8 GB. Los metadatos del Hub indican 1.884.425.472 parámetros en pesos completos, un dato que no coincide con los 3B nominales del nombre del modelo y que conviene verificar antes de planificar el despliegue.

Su relevancia es acotada: se trata de una cuantización comunitaria con 0 descargas y 0 "likes" en el momento de la consulta, sin model card detallada ni resultados de evaluación publicados. Resulta útil únicamente como opción de inferencia local de bajo coste si se necesita el comportamiento "uncensored" sobre un modelo de 3B con EXL3, y debe tratarse como artefacto no auditado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base Nanbeige4.3-3B; detalles concretos no disponibles) |
| Parametros totales | 3B nominales; 1.884.425.472 según metadatos del Hub |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (bpw); cuantizacion 6-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería exllamav3, requiere custom_code) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del modelo Nanbeige/Nanbeige4.3-3B. La arquitectura subyacente es un transformer de 3B parámetros de la familia Nanbeige, pero la información disponible no detalla número de capas, dimensión oculta, mecanismo de atención ni tamaño de vocabulario. La cuantización utiliza EXL3, el formato de cuantización de pesos de la librería exllamav3, con un objetivo de 6,0 bits por peso. El repo carga con código personalizado (`custom_code`), por lo que requiere exllamav3 para la carga y no es compatible con llama.cpp ni con vLLM en formato GGUF/safetensors estándar.

No hay información sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si se aplicaron RLHF, DPO u otras fases de alineamiento. La etiqueta "uncensored" indica una modificación posterior orientada a reducir negativas o rechazos, pero no se documenta el procedimiento (fine-tuning, edición de pesos, prompt modificado, etc.) ni su alcance.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Reducción de rechazos y negativas en la generación, por la naturaleza "uncensored" declarada.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponibles como datos verificables; dependen del modelo base, del que no hay model card accesible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: el formato EXL3 a 6,0 bpw permite cargar un modelo de 3B en una RTX 3060 de 12 GB o superior con exllamav3, útil para prototipos sin conexión a la nube.
- Generación de texto creativo con menor tasa de rechazos: la variante "uncensored" permite generar contenido que modelos alineados rechazarían; debe aplicarse con revisión humana y cumplimiento legal.
- Chatbot personal de escritorio: el pipeline conversacional y el tamaño reducido permiten un asistente de bajo coste en una estación de trabajo, aunque sin garantías de contexto ni idioma documentados.
- Experimentación sobre cuantización: sirve para comparar la calidad de EXL3 a 6,0 bpw frente al modelo base en tareas de generación, siempre que se disponga del original para la comparación.
- Evaluación de pipelines exllamav3: útil como modelo de prueba para validar la integración de exllamav3 con código personalizado en un entorno de desarrollo.
- Filtrado o reescritura de textos en lote: con contexto no documentado, solo es adecuado para documentos cortos y bajo supervisión; no se recomienda para entradas largas sin verificar primero la ventana real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el repositorio en disco: 3,8 GB; en GPU, los pesos a 6,0 bpw ocupan aproximadamente 1,4 GB para 1.884.425.472 parámetros (o cerca de 2,25 GB si se cuantizan 3B reales), más la caché KV, que depende del contexto (no disponible).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 6-8 GB de VRAM para un uso cómodo con contexto moderado; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 son opciones válidas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores; en 8 GB el margen es ajustado y depende de la longitud de contexto.
- Despliegue: exclusivamente exllamav3 (formato EXL3 con `custom_code`); no es compatible con llama.cpp, Ollama ni vLLM en sus formatos habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-6.0bpw | 3B nominales (1,88B en metadatos) | No disponible | Apache 2.0 | EXL3 (safetensors) | Gated |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | No disponible en la información | Safetensors estándar | No disponible |
| Otras cuantizaciones comunitarias del mismo base (EXL3, GGUF, AWQ) | ~3B | No disponible | Según autor | GGUF, AWQ, EXL3 | No disponible |

No hay datos de rendimiento comparado para establecer una comparativa cuantitativa; la única diferencia documentada frente al base es el formato de cuantización y la etiqueta "uncensored".

## Limitaciones y advertencias

- Artefacto comunitario con 0 descargas y 0 "likes": no hay evidencia de validación por terceros ni de calidad de la cuantización.
- Inconsistencia de parámetros: el nombre indica 3B y los metadatos del Hub 1.884.425.472; conviene verificar el modelo antes de confiar en el tamaño esperado.
- Riesgo de alucinación: no se han publicado evaluaciones; el modelo base tampoco aporta datos verificables en la información disponible.
- Contenido sin filtrar: la variante "uncensored" puede generar material sensible o inapropiado; requiere salvaguardas externas y revisión humana.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal sobre contenido generado recae en el usuario.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face para descargar, y no se detallan las obligaciones asociadas.
- Compatibilidad limitada: requiere exllamav3 y no funciona en motores de inferencia estándar; sin versión GGUF ni integración en Ollama o vLLM.
- Idiomas y contexto no documentados: no se recomienda su uso en producción para entradas largas o multilingües sin pruebas previas.
- Código personalizado: `custom_code` implica ejecutar código del modelo al cargarlo; debe auditarse antes de su uso en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Librería exllamav3: no disponible en la información proporcionada.
