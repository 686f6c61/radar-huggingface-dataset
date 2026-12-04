# Sherazahmad634/swedish-grammaticality-scorer

## Resumen

Swedish grammaticality scorer es un modelo de clasificación de texto derivado de KB-BERT, el BERT base entrenado específicamente para sueco por el laboratorio KBLab (Biblioteca Nacional de Suecia). Lo publica el usuario Sherazahmad634 y su función es asignar una puntuación continua entre 0 y 1 a una frase en sueco, donde los valores altos indican corrección gramatical y los bajos indican errores. Se trata de un ajuste fino con una única salida sigmoidea sobre el encoder de 124,7 millones de parámetros.

El modelo resuelve un problema concreto: la evaluación automática de gramática en sueco, útil tanto para correctores ortográficos y gramaticales como para sistemas de aprendizaje de lenguas (errática de aprendices) y filtrado de calidad de corpus. A diferencia de un clasificador binario de aceptabilidad, devuelve una puntuación calibrada que permite ordenar candidatos o aplicar umbrales ajustables.

Es relevante por su especialización lingüística: parte de un modelo base ya adaptado al sueco (no un multilingüe genérico) y se entrena con errores reales de aprendices del corpus DaLAJ, el corpus ScaLA-sv y errores sintéticos inyectados en texto de Wikipedia en sueco. Con 125 M de parámetros y un repositorio de 0,2 GB, es ligero y desplegable en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base), cabeza de clasificación con salida sigmoidea única |
| Parametros totales | 124.691.713 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por el tokenizador de KB-BERT; típicamente 512 tokens, no confirmado en la información) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas, no documentada) |
| Idiomas soportados | sueco (sv) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de KBLab/bert-base-swedish-cased, un BERT base (12 capas, 768 dimensiones ocultas, ~125 M de parámetros) preentrenado con texto sueco por KBLab. Sobre el encoder se añade una cabeza de clasificación con una sola unidad y activación sigmoidea, de modo que la salida es una probabilidad de corrección gramatical en lugar de una etiqueta discreta. El tokenizador es el del modelo base, con casing preservado.

El entrenamiento combina tres fuentes: errores reales de aprendices del corpus DaLAJ, el corpus ScaLA-sv y errores sintéticos generados sobre texto de Wikipedia en sueco. El conjunto de datos asociado es Sherazahmad634/swedish-grammaticality-data. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros ni si se aplicó alguna fase de preferencia (RLHF/DPO); esa información no está disponible. No se documentan innovaciones arquitectónicas adicionales más allá del ajuste fino supervisado.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 por frase, útil para ranking y umbrales.
- Detección de errores gramaticales reales de aprendices (concordancia, morfología, orden de palabras) gracias al entrenamiento con DaLAJ.
- Evaluación de aceptabilidad en texto nativo con errores sintéticos, orientada a filtrado de corpus.
- Clasificación de texto a nivel de frase (no generación).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de razonamiento (thinking mode), visión ni audio.
- Capacidad monolingüe: solo sueco; no se documenta transferencia a otras lenguas.

## Casos de uso

- Corrección gramatical en producción: integrar el modelo como filtro o reranker que puntúa frases candidatas generadas por un corrector y selecciona la de mayor puntuación; su salida continua permite umbrales ajustables por dominio.
- Evaluación de aprendices de sueco: puntuar redacciones y detectar frases con errores típicos de interlengua, aprovechando el entrenamiento con el corpus DaLAJ de errores reales.
- Filtrado de calidad de corpus: descartar oraciones mal formadas en pipelines de recopilación de texto sueco antes del preentrenamiento o del ajuste fino de modelos mayores.
- Aseguramiento de calidad en traducción automática: puntuar las hipótesis de un sistema sueco y marcar segmentos sospechosos para revisión humana.
- Generación aumentada con verificación: en un pipeline RAG en sueco, validar que las respuestas generadas son gramaticalmente aceptables antes de mostrarlas.
- Herramientas educativas de escritura: ofrecer retroalimentación inmediata al estudiante con una puntuación por frase y señalar las oraciones por debajo de un umbral.
- Control de calidad editorial: precribar textos enviados por usuarios en plataformas suecas y priorizar la revisión humana de las frases con menor puntuación.

## Benchmarks y rendimiento

| Conjunto de evaluación | Spearman | ROC-AUC |
|---|---|---|
| Assignment toy test (120) | 0.835 | 0.977 |
| DaLAJ-GED test | no disponible | 0.940 |
| ScaLA-sv test | no disponible | 0.954 |

No se han publicado en la información disponible comparaciones con otros modelos en estos conjuntos, ni resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB para los pesos (124,7 M de parámetros), más memoria para activaciones y tokenización; con lotes pequeños cabe holgadamente en 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; exportación a ONNX o TorchScript para servir; integración en pipelines de Hugging Face. No se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI para este modelo de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia en GPU y throughput alto con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sherazahmad634/swedish-grammaticality-scorer | 124,7 M | no disponible | Puntuación de gramaticalidad en sueco | cc-by-4.0 | Hugging Face |
| KBLab/bert-base-swedish-cased | ~125 M | no disponible | Modelo base de representaciones en sueco | no disponible en la información | Hugging Face |
| Correctores gramaticales comerciales para sueco | no disponible | no disponible | Corrección gramatical | propietaria | servicios comerciales |

No se dispone en la información proporcionada de otros modelos públicos de puntuación de gramaticalidad en sueco con los que comparar parámetros, contexto o rendimiento; esa comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card reconoce fallos concretos: no detecta expresiones idiomáticas verbo-preposición incorrectas, comparativos perifrásticos erróneos como "mer gammal" y formas de imperativo incorrectas.
- También infravalora algunas formas de imperativo correctas, lo que puede generar falsos negativos en ese fenómeno.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí de calibración imperfecta: la puntuación no es una probabilidad perfectamente calibrada y requiere umbrales validados por dominio.
- Sesgos potenciales derivados de los datos: predominio de errores de aprendices (DaLAJ) y de errores sintéticos sobre Wikipedia, lo que puede no representar el registro coloquial, técnico o dialectal.
- Limitación de idioma: solo sueco; no debe usarse con otras lenguas sin validación.
- Limitación de longitud: la ventana efectiva depende de KB-BERT y no está documentada en la ficha; frases muy largas pueden truncarse.
- Licencia cc-by-4.0: permite uso comercial con atribución; conviene revisar los términos de los corpus de entrenamiento (DaLAJ, ScaLA-sv) por si imponen condiciones adicionales.
- Advertencia para producción: validar el modelo con un conjunto propio antes de desplegarlo, dado el reducido número de descargas (22) y la ausencia de validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sherazahmad634/swedish-grammaticality-scorer
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/Sherazahmad634/swedish-grammaticality-data
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios o demos adicionales.
