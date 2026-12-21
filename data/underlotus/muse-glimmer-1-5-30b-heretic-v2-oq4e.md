# underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-heretic-v2-oQ4e es una cuantización mixta de precisión del modelo Muse-Glimmer-1.5-30B, publicada por el usuario underlotus en Hugging Face. Se trata de un checkpoint multimodal (lenguaje y visión) de aproximadamente 29,777 mil millones de parámetros lógicos, convertido al formato MLX para su ejecución en hardware de Apple Silicon mediante la librería mlx.

La cuantización se realizó con la herramienta oQ (oMLX v0.8.7), que aplica una distribución heterogénea de bits por tensor: la mayor parte de los pesos (70,019 %) se almacena en 4 bits afines con grupo de 64, mientras que una fracción menor se conserva en 5, 6 y BF16 bits. El resultado es un checkpoint de 19,147 GiB (20,558 GB) con una media efectiva de 5,523 bits por peso, lo que permite cargar un modelo de casi 30B en equipos con memoria unificada limitada sin renunciar por completo a la precisión en las capas más sensibles.

El interés de esta ficha radica en que documenta un caso real de cuantización mixta orientada a MLX, una alternativa práctica a las cuantizaciones uniformes de 4 bits. No obstante, la información pública disponible es escasa: no se especifican licencia, idiomas, pipeline ni resultados de benchmarks, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint multimodal con componente de lenguaje y componente de visión; no se detalla el tipo de transformer) |
| Parametros totales | 29,777B lógicos (27,855B en el modelo de lenguaje y 1,922B en visión) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (70,019 %), affine 5-bit grupo 64 (18,983 %), affine 6-bit grupo 64 (4,539 %) y BF16 (6,459 %); media efectiva 5,523 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx); tamaño del repo 20,6 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: la model card únicamente describe el proceso de cuantización, no la estructura del transformer, el número de capas, la dimensión de los estados ocultos ni el mecanismo de atención. Sí se deduce, a partir del desglose de almacenamiento, que el checkpoint combina un componente de lenguaje de 27,855B parámetros lógicos con un componente de visión de 1,922B parámetros lógicos, lo que confirma su naturaleza multimodal.

Tampoco se documentan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas del modelo original. La única información técnica relevante es la relativa a la cuantización: la herramienta oQ de oMLX v0.8.7 asigna precisiones distintas según el tensor, manteniendo en BF16 un 6,459 % de los pesos (1,923B parámetros, 3,582 GiB) y en 4 bits el grueso del modelo. El componente de visión se almacena íntegramente en BF16 (1,922B parámetros, 3,580 GiB), lo que sugiere que el cuantizador excluyó la torre visual de la reducción de precisión.

## Capacidades

- Generación de texto y razonamiento: el componente de lenguaje de 27,855B parámetros permite tareas generativas, aunque no hay documentación específica sobre su rendimiento en razonamiento o matemáticas.
- Procesamiento de imágenes: la presencia de un componente de visión de 1,922B parámetros indica soporte multimodal de entrada visual, si bien no se detallan tareas concretas (VQA, captioning, OCR).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 19,147 GiB permiten cargar el checkpoint en equipos Mac con memoria unificada de 32 GB o superior, lo que facilita prototipos de modelos de casi 30B sin GPU dedicada.
- Evaluación de técnicas de cuantización mixta: investigadores que comparen cuantizaciones uniformes de 4 bits frente a esquemas heterogéneos como oQ pueden usar este checkpoint como referencia para medir la degradación de calidad en tareas de lenguaje y visión.
- Experimentación multimodal en escritorio: la combinación de torre visual en BF16 y lenguaje cuantizado permite probar flujos de imagen más texto en un entorno local, por ejemplo para describir capturas o extraer información de documentos escaneados.
- Desarrollo de pipelines de generación aumentada por recuperación (RAG): el modelo de lenguaje de 27,855B puede integrarse en un pipeline local que recupere fragmentos de documentación y genere respuestas, siempre que se valide previamente su calidad, no documentada.
- Base para ajuste fino con LoRA en MLX: al estar en formato MLX y safetensors, el checkpoint puede servir como punto de partida para adaptaciones ligeras en tareas específicas de dominio.
- Banco de pruebas de despliegue en memoria limitada: equipos de infraestructura pueden usar este checkpoint para estimar latencia y consumo de memoria de un modelo de 30B cuantizado a 5,523 bits/peso antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el checkpoint ocupa 19,147 GiB en disco; en carga se requiere al menos esa cantidad más el espacio de trabajo para el contexto KV y buffers de activación, por lo que se recomienda un mínimo de 24 GB de memoria unificada y, con holgura, 32 GB o más.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1, M2, M3 y M4 con memoria unificada); no es un formato directamente ejecutable en GPU NVIDIA sin conversión previa.
- Compatibilidad con GPU de consumo: en el ecosistema Apple, los Mac con 32 GB o 64 GB de memoria unificada son los candidatos naturales; en el ecosistema NVIDIA no se ha validado este checkpoint concreto.
- Opciones de despliegue: librería mlx (MLX de Apple) y el ecosistema oMLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en el formato publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-heretic-v2-oQ4e | 29,777B lógicos | no disponible | Mixta 4/5/6/BF16 (5,523 bits/peso) | no disponible | MLX safetensors |
| Muse-Glimmer-1.5-30B (base) | 30B (según nombre) | no disponible | BF16 (presumible) | no disponible | no disponible |
| Alternativas de 30B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en el mismo formato para establecer una comparativa cuantitativa fiable. Los datos de parámetros del modelo base se infieren únicamente del nombre del repositorio y no están verificados.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo base ni de la cuantización, por lo que no puede confirmarse la legalidad de un uso comercial sin consultar al autor original de Muse-Glimmer-1.5-30B.
- Idiomas no declarados: se desconoce qué lenguas cubre el modelo, lo que impide garantizar un rendimiento adecuado en castellano.
- Sin benchmarks: no hay evidencia publicada sobre la degradación de calidad introducida por la cuantización mixta respecto al modelo original.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta; no hay señales de validación por parte de la comunidad.
- Formato MLX: el checkpoint está atado al ecosistema Apple Silicon, lo que limita su portabilidad a infraestructura con GPU NVIDIA o AMD sin conversión adicional.
- Componente de visión en BF16: aunque preserva la precisión visual, eleva el peso del checkpoint a 3,580 GiB solo en la torre de visión, lo que puede ser un cuello de botella en equipos con memoria ajustada.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no hay documentación sobre mitigaciones aplicadas en el modelo base.
- Ausencia de model card del modelo original: no se detallan sesgos conocidos, restricciones de contexto ni caveats de producción del modelo Muse-Glimmer-1.5-30B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/underlotus/Muse-Glimmer-1.5-30B-heretic-v2-oQ4e
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
