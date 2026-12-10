# tencent/WeMM-Decision-4B

## Resumen

WeMM-Decision-4B es un modelo multimodal de tipo image-text-to-text publicado por Tencent en Hugging Face. Con 4.539.265.536 parámetros totales (aproximadamente 4,54 mil millones), se distribuye en formato safetensors y utiliza la librería transformers con código personalizado (`custom_code`). El identificador de arquitectura declarado en los tags es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada por Tencent para tareas de decisión multimodal.

El modelo está etiquetado para `feature-extraction` e `image-text-to-text`, con pipeline conversacional, lo que indica que acepta entradas conjuntas de imagen y texto y produce salidas de texto en formato de diálogo. Su nombre ("Decision") apunta a un uso orientado a toma de decisiones o razonamiento sobre entradas visuales, aunque la información pública disponible no detalla el dataset de entrenamiento ni los benchmarks.

Es relevante por su licencia Apache 2.0 (permisiva para uso comercial), su tamaño contenido de 4B que permite despliegue en hardware moderado, y su naturaleza multimodal. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 9,2 GB y acumula 11 descargas y 7 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en qwen3_5 (según tag del repo) |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se desconoce si hay GGUF oficial) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers (custom_code) |
| Tamano del repo | 9,2 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se apoya en la arquitectura etiquetada como `qwen3_5`, un transformer multimodal con codificador visual y decodificador de lenguaje, orientado a la extracción de características y a la generación de texto condicionada por imagen. El tag `feature-extraction` sugiere que también puede emplearse para obtener representaciones vectoriales de entradas multimodales, además de la generación conversacional.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO, ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Tampoco se documenta el proceso de alineación ni las fases de entrenamiento multimodal. Cualquier afirmación sobre estos aspectos sería especulativa y no se incluye.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en formato conversacional multi-turno.
- Extracción de características (feature-extraction): representaciones vectoriales de entradas imagen-texto.
- Razonamiento multimodal orientado a decisión, según el nombre del modelo (no documentado en detalle).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (thinking mode, visión, audio): visión confirmada por el pipeline; audio y thinking mode no disponibles.

## Casos de uso

- Asistencia visual conversacional: el modelo puede mantener diálogos multi-turno sobre imágenes, respondiendo preguntas sobre su contenido, lo que encaja con su pipeline image-text-to-text y su formato conversacional.
- Extracción de embeddings multimodales: gracias al tag feature-extraction, puede usarse para generar representaciones conjuntas de imagen y texto en sistemas de búsqueda o recuperación (retrieval) multimodal.
- Moderación de contenido visual: clasificación y descripción de imágenes para pipelines de revisión, aprovechando su tamaño de 4B que permite despliegue con latencia moderada.
- Automatización de soporte con capturas de pantalla: el modelo puede interpretar capturas enviadas por usuarios y generar respuestas textuales en un flujo de atención al cliente.
- Análisis de documentos escaneados o formularios: descripción y extracción de información de imágenes de documentos en flujos internos, sujeto a validación humana por riesgo de alucinación.
- Prototipado de agentes visuales: al ser un modelo de 4B con licencia Apache 2.0, sirve como componente de percepción en prototipos de agentes que necesitan interpretar imágenes antes de decidir acciones.
- Investigación en razonamiento multimodal: su carácter de modelo "Decision" lo hace candidato para experimentos académicos sobre toma de decisiones basada en evidencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 16 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB de pesos, con margen adicional para activaciones.
- VRAM estimada en cuantización de 4 bits: en torno a 3-4 GB de pesos, aunque la cuantización no está documentada oficialmente.
- GPU recomendadas: A100, H100 o L40S para producción con throughput alto; RTX 4090 (24 GB) para desarrollo e inferencia en FP16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB requeriría cuantización, no confirmada oficialmente.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada (custom_code); vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Decision-4B (Tencent) | ~4,54 B | no disponible | Apache 2.0 | Sí (imagen-texto) | Gated en HF |
| Qwen2.5-VL-3B | ~3,75 B | 32k (según versión) | Apache 2.0 (versiones abiertas) | Sí | Abierto en HF |
| Phi-3.5-vision | ~4,2 B | 128k | MIT | Sí | Abierto en HF |
| InternVL2-4B | ~4 B | 8k-16k | MIT/Apache según variante | Sí | Abierto en HF |

Nota: los datos de los modelos comparables provienen de conocimiento general y deben verificarse en sus respectivas model cards; la información proporcionada no incluye benchmarks de WeMM-Decision-4B que permitan una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan sesgos conocidos, pero al ser un modelo multimodal entrenado con datos no especificados, puede heredar sesgos visuales y culturales de dichos datos.
- Riesgo de alucinación inherente a modelos generativos multimodales; se recomienda validación humana en aplicaciones críticas.
- Longitud de contexto, idiomas soportados y comportamiento multilingüe no están documentados, lo que dificulta planificar su uso en producción con requisitos de contexto largo o idiomas específicos.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de desplegarlo.
- No hay benchmarks publicados en la información disponible, por lo que no puede evaluarse su rendimiento relativo frente a alternativas.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), deben revisarse los términos adicionales del acceso gated y las posibles restricciones de uso aceptable de Tencent.
- El número de descargas (11) y likes (7) es muy bajo, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Decision-4B
- Tencent (sitio corporativo): https://www.tencent.com/
- Tencent (acerca de): https://www.tencent.com/en-us/about.html
- Tencent Hunyuan 3D: https://hy3d.tencent.ai/
- Wikipedia (Tencent): https://en.wikipedia.org/wiki/Tencent
