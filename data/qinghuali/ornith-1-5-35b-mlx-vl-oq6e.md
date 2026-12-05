# qinghuali/Ornith-1.5-35B-MLX-VL-oQ6e

## Resumen

Ornith-1.5-35B-MLX-VL-oQ6e es una conversión al formato MLX del modelo multimodal Ornith-1.5-35B-A3B, publicada por el usuario qinghuali. No se trata de un modelo entrenado desde cero, sino de una cuantización de precisión mixta en 6 bits (denominada oQ6e) del checkpoint original de ornith-ai, realizada con la herramienta oMLX v0.6.3rc2. El resultado es un artefacto de 29,5 GB pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX.

El modelo subyacente emplea una arquitectura de mezcla de expertos (MoE) con 35.107.181.936 parámetros totales y la etiqueta qwen3_5_moe, lo que sugiere una variante de la familia Qwen 3.5. La designación "A3B" en el nombre del modelo base indica aproximadamente 3.000 millones de parámetros activos por token, un ratio de activación bajo que reduce el coste computacional por inferencia pese al tamaño total.

La relevancia de esta ficha radica en que documenta una pieza de infraestructura práctica: la preservación de la multimodalidad (visión-lenguaje) tras la cuantización, algo que no todas las conversiones MLX garantizan. La licencia MIT del modelo base facilita su uso comercial, aunque la información pública disponible sobre el modelo original es muy limitada y no incluye datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia qwen3_5_moe; pipeline image-text-to-text |
| Parametros totales | 35.107.181.936 |
| Parametros activos | aproximadamente 3.000 millones (según el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (precisión mixta de 6 bits, oMLX v0.6.3rc2); existe variante oQ8 en otro repositorio |
| Idiomas soportados | inglés (según la etiqueta de idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 29,5 GB |
| Modalidad | texto e imagen (visión-lenguaje preservada) |
| Libreria de inferencia | MLX |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 35.107 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la convención de nomenclatura del modelo base Ornith-1.5-35B-A3B. La etiqueta qwen3_5_moe apunta a que deriva del diseño Qwen 3.5 MoE, aunque no se dispone de detalles publicados sobre el número de expertos, la estrategia de enrutamiento ni la composición exacta de las capas. El pipeline image-text-to-text confirma la presencia de un codificador visual y de proyección hacia el espacio de embeddings del modelo de lenguaje.

No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La innovación técnica documentada en este repositorio concreto es la cuantización oQ de oMLX: un esquema de precisión mixta que asigna bits de forma dinámica según la sensibilidad de cada capa, en lugar de aplicar una cuantización uniforme. El sufijo "e" en oQ6e no está explicado en la model card. La conversión preserva explícitamente la multimodalidad, de ahí la designación "VL".

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno.
- Comprensión de imágenes y respuesta en texto (image-text-to-text), incluyendo descripción de contenido visual y respuesta a preguntas sobre imágenes.
- Razonamiento y conocimiento general heredados del modelo base de 35B, con activación dispersa de aproximadamente 3B parámetros por token.
- Ejecución nativa en Apple Silicon mediante MLX, con acceso a memoria unificada.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta declarada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento local de documentos escaneados en Mac: el modelo puede recibir una imagen de una página y devolver texto estructurado o respuestas sobre su contenido, aprovechando la memoria unificada de los chips Apple para cargar los 29,5 GB sin GPU dedicada.
- Asistencia visual en escritorio para desarrolladores: integración en herramientas locales tipo editor o terminal que necesiten describir capturas de pantalla, diagramas de arquitectura o gráficos de resultados, sin enviar imágenes a servicios en la nube.
- Prototipado rápido de aplicaciones multimodales: al estar en formato MLX y con licencia MIT, sirve para validar pipelines de visión-lenguaje en un portátil antes de escalar a infraestructura de servidor.
- Transcripción y análisis de figuras en investigación: extracción de descripciones de gráficos, tablas e ilustraciones de papers en PDF convertidos a imagen, con el modelo corriendo íntegramente en local.
- Automatización de catalogación de imágenes: generación de descripciones y etiquetas textuales para bibliotecas de activos digitales, con la ventaja de que el procesamiento no sale del dispositivo.
- Evaluación comparativa de cuantizaciones: este checkpoint permite medir la pérdida de calidad de oQ6e frente a oQ8 sobre el mismo modelo base, útil para decidir el equilibrio entre 29,5 GB y mayor fidelidad numérica.
- Chat conversacional con contexto visual en entornos sin conectividad: despliegue en portátiles Apple para escenarios de campo donde no hay acceso a API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio de cuantización ni los datos proporcionados incluyen métricas de MMLU, HumanEval, GSM8K, MMMU ni evaluaciones equivalentes para el modelo base o para esta versión cuantizada.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 29,5 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre, más el espacio para el contexto y las cachés KV. En la práctica, un Mac con 36 GB o 48 GB de memoria unificada es el mínimo razonable; 64 GB ofrece margen cómodo.
- GPU compatibles: exclusivamente Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro, Max y Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) en este formato.
- GPU de consumo: sí cabe en equipos de consumo Apple, concretamente en configuraciones de 36 GB o superiores. No cabe en Macs de 16 GB ni de 24 GB.
- Opciones de despliegue: MLX y mlx-lm / mlx-vlm como vía nativa. El formato safetensors-MLX no es directamente cargable por llama.cpp, Ollama, vLLM ni TGI sin una conversión previa a GGUF u otro formato.
- Latencia y throughput: no disponible en la información proporcionada. Dependerá del chip concreto y del ancho de banda de memoria; los chips Max y Ultra ofrecen mayor throughput por su mayor ancho de banda.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-MLX-VL-oQ6e | 35,1B | ~3B | no disponible | MLX safetensors 6 bits | MIT | Objeto de esta ficha; solo Apple Silicon |
| Ornith-1.5-35B-A3B (base) | 35,1B | ~3B | no disponible | safetensors | MIT | Checkpoint original sin cuantizar; mayor huella de memoria |
| Ornith-1.5-35B-MLX-VL-oQ8e | 35,1B | ~3B | no disponible | MLX safetensors 8 bits | MIT | Misma conversión con mayor precisión y mayor tamaño en disco |

No se dispone de información suficiente para comparar con alternativas de otros autores de la misma categoría (modelos MoE multimodales de ~35B), ya que no se han proporcionado datos de rendimiento ni especificaciones del modelo base más allá de los parámetros.

## Limitaciones y advertencias

- Idiomas: la etiqueta declara únicamente inglés; el rendimiento en castellano u otras lenguas no está documentado y probablemente sea inferior.
- Sesgos: no hay información publicada sobre evaluación de sesgos del modelo base ni del proceso de cuantización.
- Alucinación: el riesgo es inherente a los modelos generativos; la cuantización a 6 bits puede incrementar ligeramente las inconsistencias frente al checkpoint original en tareas de razonamiento numérico o de extracción precisa.
- Contexto: se desconoce la longitud máxima de contexto soportada, lo que impide planificar con seguridad casos de uso con documentos largos o muchas imágenes.
- Licencia: MIT permite uso comercial y modificación, pero conviene verificar la licencia del modelo base original (ornith-ai/Ornith-1.5-35B-A3B) por si impone condiciones adicionales sobre los pesos derivados.
- Portabilidad: al ser un artefacto MLX, queda atado al ecosistema Apple. No es desplegable en servidores NVIDIA sin reconversión.
- Procedencia: el repositorio lo publica un tercero (qinghuali), no el equipo de ornith-ai; no hay garantía de validación oficial de la calidad de la cuantización.
- Trazabilidad: la model card no documenta el proceso de calibración de la cuantización mixta ni el significado exacto del sufijo "e", lo que dificulta reproducir el resultado.
- Producción: con 153 descargas y 0 likes, el artefacto tiene muy poca validación comunitaria; no se recomienda como dependencia crítica sin pruebas propias.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/qinghuali/Ornith-1.5-35B-MLX-VL-oQ6e
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante oQ8: https://huggingface.co/liqinghhua/Ornith-1.5-35B-MLX-VL-oQ8e
- Herramienta de conversión oMLX: https://github.com/jundot/omlx
- Documentación de la cuantización oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/qinghuali
