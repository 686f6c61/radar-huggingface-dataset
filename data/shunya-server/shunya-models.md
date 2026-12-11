# Shunya-server/shunya-models

## Resumen

Shunya-models es un repositorio de modelos publicado por el usuario Shunya-server en Hugging Face bajo licencia Apache 2.0. El dato más fiable disponible es el recuento de parámetros en formato safetensors, que asciende a 278.042.881 parámetros (aproximadamente 278 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo. El repositorio ocupa 33,9 GB, un tamaño desproporcionado respecto al número de parámetros, lo que sugiere que contiene múltiples artefactos (posiblemente varias cuantizaciones GGUF y los pesos originales) más que un único conjunto de pesos.

La model card publicada es prácticamente vacía: solo declara la licencia Apache 2.0, sin descripción, sin arquitectura declarada, sin idiomas y sin datos de entrenamiento. El pipeline no está especificado, aunque las etiquetas incluyen `feature-extraction`, lo que apunta a un uso previsto como extractor de representaciones (embeddings) más que como modelo generativo, si bien esto no puede confirmarse con la información disponible.

Por tanto, esta ficha debe leerse con cautela: la ausencia de documentación por parte del autor impide verificar arquitectura, datos de entrenamiento, capacidades reales y rendimiento. Se recomienda tratar el modelo como experimental y validar su comportamiento empíricamente antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 278.042.881 |
| Parametros activos | no aplica (no hay indicios de arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repositorio); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tamano del repositorio | 33,9 GB |
| Pipeline declarado | no disponible (etiqueta `feature-extraction`) |
| Descargas | 2.228 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El recuento de parámetros (278 millones) es compatible con un transformer de tamaño pequeño, pero no puede confirmarse el tipo de arquitectura (encoder, decoder o encoder-decoder), ni si emplea mecanismos de atención lineal, mezcla de expertos o arquitecturas híbridas.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni técnicas de alineación. La etiqueta `feature-extraction` sugiere que el modelo podría estar orientado a producir embeddings, lo que implicaría un entrenamiento con objetivos tipo contrastivo o de enmascaramiento, pero esto es una inferencia a partir de metadatos y no un dato confirmado por el autor.

## Capacidades

- No hay documentación que confirme capacidades de generación de texto, razonamiento, código o matemáticas.
- La etiqueta `feature-extraction` apunta a la posible producción de representaciones vectoriales para tareas de recuperación o similitud semántica; sin validación empírica.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

Dada la falta de documentación, los casos de uso son hipotéticos y deben validarse antes de adoptarse:

- Búsqueda semántica y recuperación aumentada (RAG): si el modelo funciona como extractor de embeddings, podría indexar documentos y servir como recuperador en pipelines RAG; requiere evaluar la calidad de los vectores en el dominio objetivo.
- Clasificación de texto por similitud: usar los embeddings para agrupar o etiquetar documentos mediante vecinos más cercanos, sin necesidad de reentrenar un clasificador completo.
- Prototipado en hardware de consumo: con 278 millones de parámetros, el modelo cabe en GPU de gama media y permite experimentar con bajo coste.
- Filtrado y deduplicación de corpus: comparar representaciones para detectar documentos casi duplicados en conjuntos de datos de entrenamiento.
- Servicio de inferencia ligero: desplegar en CPU o GPU modesta mediante llama.cpp u Ollama si los artefactos GGUF son compatibles con dichos motores.
- Evaluación comparativa interna: servir como línea base pequeña frente a modelos mayores en tareas de representación, siempre que se mida con un benchmark propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 278 millones de parámetros, en FP16 se requieren aproximadamente 0,56 GB solo para pesos; en cuantización de 8 bits, unos 0,28 GB; en 4 bits, unos 0,14 GB. A ello hay que sumar memoria para activaciones y contexto, que depende de la longitud de secuencia (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para los pesos; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para lotes grandes, A100 o H100 no son necesarias por tamaño, pero podrían usarse para throughput masivo.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño de parámetros, aunque la compatibilidad exacta depende de la arquitectura no documentada.
- Opciones de despliegue: llama.cpp u Ollama si los GGUF son estándar; vLLM o TGI solo si la arquitectura es compatible y está documentada; para embeddings, bibliotecas como sentence-transformers o transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Documentación |
|---|---|---|---|---|
| Shunya-models | 278 M | no disponible | Apache 2.0 | Prácticamente inexistente |
| all-MiniLM-L6-v2 | 22,7 M | 256-512 tokens | Apache 2.0 | Completa (model card detallada) |
| BGE-small-en-v1.5 | 33 M | 512 tokens | MIT | Completa |
| E5-small-v2 | 33 M | 512 tokens | MIT | Completa |

La comparación se ofrece solo como referencia de categoría (modelos pequeños orientados a embeddings), ya que no se dispone de datos de rendimiento de Shunya-models que permitan una comparación cuantitativa. Los tres alternativos citados cuentan con documentación extensa y benchmarks públicos, ventaja significativa frente a la opacidad del modelo analizado.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre arquitectura, entrenamiento ni evaluación, lo que impide garantizar su comportamiento.
- Riesgo elevado de alucinación si se usa como modelo generativo sin validación previa.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no pueden evaluarse sesgos de género, raza, idioma o dominio.
- Idiomas no declarados: no puede asumirse soporte multilingüe ni siquiera monolingüe concreto.
- Contexto desconocido: no se puede planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero la ausencia de documentación traslada al integrador toda la responsabilidad sobre el comportamiento del modelo.
- Repositorio de 33,9 GB para 278 millones de parámetros: indica artefactos redundantes o múltiples cuantizaciones; conviene inspeccionar los archivos antes de descargar el repositorio completo.
- Cero likes y escasa tracción: no hay evidencia de comunidad que haya validado el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Shunya-server/shunya-models
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
