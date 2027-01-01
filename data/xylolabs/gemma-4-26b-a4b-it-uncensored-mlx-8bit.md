# Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-8bit

## Resumen

Gemma-4-26B-A4B-it-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo google/gemma-4-26B-A4B-it, publicada por el usuario Xylolabs. Se trata de una variante "abliterated" o sin censura del modelo instructivo de Gemma 4, pensada para ejecución local en hardware Apple Silicon mediante el framework MLX. El modelo base es un Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos por token, lo que lo sitúa en la categoría de modelos de razonamiento eficientes en cómputo.

La relevancia de esta publicación reside en que combina tres características poco habituales en el catálogo de Gemma: cuantización nativa para MLX (lo que permite ejecutarlo en Macs con memoria unificada), reducción de los mecanismos de rechazo del modelo instructivo original y una arquitectura MoE que reduce el coste de inferencia. El repositorio ocupa 26,8 GB y su acceso está restringido, requiriendo aceptar condiciones en Hugging Face antes de la descarga.

El modelo se distribuye bajo licencia Apache 2.0 según los metadatos del repositorio, aunque la model card original de Google Gemma suele imponer términos adicionales que conviene verificar antes de un uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base gemma-4-26B-A4B-it |
| Parametros totales | 26.000 millones (segun el nombre del modelo base) |
| Parametros activos | 4.000 millones (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en formato MLX (esta publicacion); el modelo base puede ofrecer otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun metadatos del repo; verificar terminos del modelo base) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con mezcla de expertos (MoE), heredada del modelo base google/gemma-4-26B-A4B-it: 26.000 millones de parámetros totales con 4.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Esta publicación aplica una cuantización de 8 bits en el formato nativo de MLX, orientada a la ejecución en Apple Silicon con memoria unificada.

No se dispone de información detallada sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre el procedimiento concreto de "abliteration" aplicado por Xylolabs para eliminar los mecanismos de rechazo. El tag `arxiv:2607.02770` apunta a un paper asociado, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y resolución de problemas, heredados del modelo instructivo base.
- Generación de código y matemáticas: capacidades típicas del modelo base Gemma 4 instructivo, aunque no se detallan métricas concretas.
- Comportamiento "uncensored": el ajuste de abliteration reduce los rechazos del modelo instructivo original, permitiendo respuestas a solicitudes que el modelo base declinaría.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta cuantización.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no confirmado para esta versión.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar en formato MLX con cuantización de 8 bits, el modelo puede ejecutarse en equipos con memoria unificada de 32 GB o más mediante la librería MLX, sin necesidad de GPU dedicada.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin los filtros de rechazo del instructivo original, por ejemplo comparando tasas de cumplimiento de solicitudes sensibles.
- Prototipado de asistentes conversacionales en local: para desarrolladores que quieren un MoE de 26B con 4B activos en su estación de trabajo, con menor coste por token que un modelo denso equivalente.
- Generación de texto en entornos sin conexión: al ejecutarse íntegramente en local, es adecuado para escenarios con requisitos de privacidad donde los datos no pueden salir del equipo.
- Evaluación de cuantización: útil para comparar la calidad de una cuantización de 8 bits MLX frente al modelo base en prensa o en tareas de generación.
- Experimentación académica con arquitecturas MoE: el modelo permite estudiar el comportamiento de expertos activos (4B de 26B) en tareas de razonamiento, siempre que se cumplan los términos de acceso.
- Generación de contenido creativo sin restricciones editoriales: el ajuste uncensored reduce los rechazos en tareas de escritura ficcional o de tono adulto, aunque requiere supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,8 GB en cuantización de 8 bits; se necesita memoria unificada o VRAM algo superior a esa cifra para cargar los pesos, más overhead de contexto KV. No se dispone de estimaciones oficiales de VRAM por contexto.
- GPU recomendadas: el formato MLX está optimizado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 32 GB o más). Para GPUs NVIDIA no es el formato nativo; sería necesario reconvertir a GGUF o safetensors estándar.
- ¿Cabe en GPU de consumo? En Macs con 32 GB o más de memoria unificada sí; en GPUs de consumo con 24 GB de VRAM (RTX 4090) no cabría en 8 bits sin técnicas de offload, dado el tamaño de 26,8 GB.
- Opciones de despliegue: MLX (librería nativa de esta publicación); para otros entornos sería necesario usar el modelo base google/gemma-4-26B-A4B-it con vLLM, llama.cpp, Ollama o TGI, no disponible en esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-8bit | 26B totales / 4B activos | no disponible | apache-2.0 (segun repo) | MLX 8-bit safetensors | Gated, descargas: 331 |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | terminos Gemma (verificar) | safetensors | Gated en HF |
| google/gemma-4-26B-A4B-it (cuantizaciones GGUF) | 26B totales / 4B activos | no disponible | terminos Gemma | GGUF | segun publicacion |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los rechazos del modelo instructivo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; requiere filtros adicionales si se despliega en producción.
- Riesgo de alucinación presente, como en todo modelo de lenguaje de esta escala; no hay datos de evaluación disponibles.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; las condiciones pueden incluir restricciones de uso.
- La licencia apache-2.0 figura en los metadatos del repo, pero el modelo base de Google suele estar sujeto a los términos de Gemma; verificar la compatibilidad antes de un uso comercial.
- La cuantización de 8 bits puede degradar ligeramente la calidad respecto al modelo base en tareas de razonamiento y código; no hay benchmarks publicados que lo confirmen.
- Formato MLX: no es directamente portable a entornos NVIDIA o servidores Linux con GPU; requiere conversión.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe sin verificar.
- No se ha confirmado el soporte de tool calling ni de modo de razonamiento extendido en esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper asociado (tag arxiv:2607.02770): https://arxiv.org/abs/2607.02770
