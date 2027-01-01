# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantización en 4 bits (formato MXFP4 sobre MLX) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs el 18 de diciembre de 2026. El sufijo del identificador indica una variante MoE de 422.000 millones de parámetros totales y 24.000 millones activos, pero el recuento de parámetros no está verificado por la plataforma y no debe inferirse tamaño de pesos ni VRAM a partir de él. La etiqueta de arquitectura es `mistral_large5` y el pipeline declarado es `image-text-to-text`, por lo que el modelo base cubre entrada de imagen y texto.

El valor diferencial de esta publicación es doble: por un lado, ofrece una versión cuantizada a 4 bits pensada para ejecutarse en el ecosistema MLX de Apple Silicon, con pesos en safetensors y una librería `mlx`; por otro, aplica un proceso de "abliteration" y desbloqueo de contenido que elimina las capas de rechazo del modelo original. El repositorio ocupa 236,6 GB y está sujeto a acceso restringido (gated), lo que obliga a aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia ahora es acotada pero clara: es una de las primeras adaptaciones MLX de un modelo de la familia Mistral de etiqueta `large5`, y sirve para evaluar inferencia local de un MoE de gran escala en hardware Apple, así como para estudiar el efecto de la abliteration sobre modelos de este tamaño. La licencia es la mistral-5-ecosystem-open-weight-license, que impone condiciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de la familia Mistral (`mistral_large5`), según etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 422B según el identificador del modelo (recuento no verificado por la plataforma) |
| Parametros activos | 24B según el identificador del modelo (recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con formato MXFP4 (microscaling floating point, grupo de 32) sobre MLX |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license:other`) |
| Formato de pesos | safetensors, librería mlx; tamaño del repo 236,6 GB |

Otros metadatos: pipeline `image-text-to-text`, modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, autor Xylolabs, 107 descargas y 1 like en el momento de la consulta, creado el 2026-12-18 y actualizado el 2026-12-31, región `us`, acceso restringido (gated).

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de una mezcla de expertos de la familia Mistral, etiquetada como `mistral_large5`, con 422B parámetros totales y 24B activos según el nombre del modelo. No se han publicado en la información disponible detalles sobre el número de capas, número de expertos, ratio de activación, mecanismo de atención, uso de atención lineal o decodificación especulativa. Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF, DPO o aprendizaje por refuerzo con verificación.

El artefacto publicado es una conversión, no un entrenamiento nuevo. Xylolabs ha tomado el modelo base de Mistral y ha aplicado dos transformaciones: cuantización a 4 bits en formato MXFP4 compatible con MLX y un proceso de abliteration que, según las etiquetas `uncensored` y `abliterated`, suprime direcciones de activación asociadas al rechazo de peticiones. La cuantización MXFP4 usa bloques de 32 elementos con una escala de precisión reducida compartida, un esquema de microscaling que reduce el peso en memoria respecto a FP16 a costa de una pérdida de precisión que depende de la sensibilidad del modelo a cada capa. Al ser una versión cuantizada de un modelo base restringido, hereda las condiciones de acceso y licencia del original.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Mistral.
- Entrada multimodal de imagen y texto: el pipeline declarado es `image-text-to-text`, por lo que admite prompts con imágenes.
- Capacidad de mezcla de expertos con activación dispersa (24B activos sobre 422B totales según el identificador), lo que reduce el coste por token respecto a un modelo denso del mismo tamaño.
- Manejo de contenido sin filtros de rechazo como consecuencia de la abliteration: responde a peticiones que el modelo base rechazaría.
- Ejecución local en Apple Silicon mediante la librería MLX y el formato MXFP4.
- Tool calling, function calling, modo de razonamiento explícito, audio, agentes y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de inferencia local de un MoE de gran escala en Apple Silicon: el modelo está convertido a MLX con pesos MXFP4, por lo que se puede cargar directamente con la librería MLX en equipos con memoria unificada grande y medir latencia y throughput reales frente a la versión en FP16 o BF16.
- Investigación sobre abliteration y seguridad en modelos MoE: permite comparar las respuestas del modelo base con las de esta variante sobre el mismo conjunto de prompts maliciosos y medir la degradación de capacidades tras eliminar las capas de rechazo.
- Estudio de la pérdida de precisión de MXFP4 frente a safetensors en FP16: la cuantización a 4 bits es la variable controlada, de modo que se puede aislar el impacto de la microscaling en benchmarks de razonamiento y conocimiento.
- Generación con imágenes como entrada en entornos de escritorio: al declarar el pipeline `image-text-to-text`, es adecuado para experimentos de descripción, extracción de información y preguntas sobre capturas o diagramas sin depender de servicios en la nube.
- Prototipado de asistentes sin filtros de contenido para entornos controlados: equipos de red teaming o de investigación sobre modelos de lenguaje pueden usar la variante `uncensored` para generar cargas adversarias y probar sus propios clasificadores de seguridad.
- Reducción de memoria en nodos de laboratorio: como aproximación, un artefacto de 4 bits del modelo tiene un peso en disco de 236,6 GB, lo que permite alojar el MoE en un solo nodo de memoria unificada o en un par de GPUs donde el modelo sin cuantizar no cabría (cálculo orientativo derivado del tamaño del repo, no una especificación verificada).
- Reproducibilidad de versiones en pipelines de evaluación: el repositorio está congelado con pesos safetensors y ligado a un modelo base concreto, lo que permite fijar la versión en experimentos comparativos entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La página no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y la ficha no reproduce ningún número de rendimiento aparte de las métricas de la plataforma (107 descargas, 1 like).

## Requisitos de hardware

- El tamaño del repositorio es de 236,6 GB. Esa cifra es el peso aproximado de los pesos cuantizados en disco; la VRAM necesaria añade la caché KV y los buffers de activación, que no están cuantificados en la información disponible.
- Con un MoE de 422B totales y 24B activos según el identificador, la memoria requerida se sitúa en el orden de cientos de GB de memoria unificada o VRAM agregada para cargar todos los expertos; el cálculo exacto no se puede derivar de forma fiable de los datos disponibles.
- GPU recomendadas: no disponibles en la información proporcionada. No se confirma ninguna lista de GPUs (H100, A100, RTX 4090 u otras) en la página.
- Compatibilidad con GPU de consumo: no disponible. El formato es MLX con pesos MXFP4, una librería orientada a Apple Silicon (series M), por lo que el despliegue esperado no es en GPUs de consumo convencionales; no hay confirmación en la información proporcionada.
- Opciones de despliegue: la librería declarada es MLX, así que el despliegue principal es a través de MLX en macOS con memoria unificada. Soporte de vLLM, llama.cpp, Ollama, TGI u otros motores: no disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo ni de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422B totales / 24B activos según identificador (no verificado) | No disponible | MXFP4 4 bits, MLX, safetensors | mistral-5-ecosystem-open-weight-license | Restringido (gated) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | Mismo modelo, misma arquitectura (no disponible en detalle) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | No disponible |
| Otros modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos de referencia en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Recuento de parámetros no verificado: la plataforma advierte expresamente que los valores de 422B y 24B provienen del identificador y no han sido validados, y que no se debe inferir el tamaño de los pesos ni la VRAM a partir de ellos. El único dato medido es el tamaño del repositorio (236,6 GB).
- Ausencia de benchmarks: no hay evaluaciones publicadas que permitan estimar la calidad de la cuantización MXFP4 ni la degradación por abliteration.
- Modelo abliterado: la supresión de las capas de rechazo reduce las salvaguardas y aumenta la probabilidad de generación de contenido dañino, ilegal o factualmente incorrecto. No es adecuado para sistemas en producción con usuarios finales sin un filtro posterior propio.
- Riesgo de alucinación: inherente a un modelo de lenguaje de gran escala y no medido en esta variante; la cuantización a 4 bits puede agravarlo en tareas sensibles a la precisión numérica.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license no es una licencia de código abierto permisiva; el uso comercial y la redistribución están sujetos a condiciones que deben revisarse antes de integrar el modelo.
- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face, lo que impide la descarga automatizada sin credenciales y limita la reproducibilidad en pipelines de CI.
- Idiomas y contexto: no disponibles. No se puede confirmar el soporte multilingüe ni la longitud máxima de contexto efectiva tras la cuantización.
- Plataforma: la cuantización está orientada a MLX (Apple Silicon); no hay evidencia de que los pesos sean portables a otros motores sin reconversión.
- Procedencia y confianza: el autor es un usuario de la comunidad, no el desarrollador del modelo base, por lo que no se ha auditado la conversión ni la fiabilidad del proceso de abliteration.
- Tamaño de descarga: 236,6 GB de repositorio exigen espacio en disco y ancho de banda considerables, así como memoria unificada o agregada muy grande para la carga en memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Librería MLX: https://github.com/ml-explore/mlx
- Papers, blog posts, repositorios adicionales y demos: no disponibles en la información proporcionada.
